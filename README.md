# llm

A self-hosted open-weight LLM on **Minerva**: a chat page on the tailnet and an
OpenAI-compatible API for other Minerva services. It is llama.cpp's `llama-server` in one
Docker container, running on the Radeon 780M iGPU through Vulkan. There is no code of ours
in the request path. This repo holds the configuration, the model list and a download
script.

## How it works

```
 browser (tailnet) ──https :8740──> tailscale serve ──> 127.0.0.1:8741
 Minerva services ─────────── http://127.0.0.1:8741/v1 ─────────┘
                                                                 │
                         container "llm": llama-server in router mode
                           · models.ini lists the models; one is in memory at a time
                           · a model loads on its first request and unloads after
                             15 min without requests
                           · Llama Chat page, OpenAI and Anthropic APIs, /health
                           · /dev/dri (the iGPU) and data/models (read-only) mounted
```

- **Router mode.** The main `llama-server` process loads no model itself. On a request it
  starts a child process for the model named in the request, and forwards to it. With
  `--models-max 1`, asking for the other model unloads the first.
- **Sleeping.** After `--sleep-idle-seconds 900` without requests the model is unloaded
  and its memory (about 24 GB for Qwen, 24.5 GB for Flint, 17 GB for Gemma, 14 GB for
  gpt-oss, 23 GB for Nemotron) goes back to the machine. The next request reloads it, which
  takes a few seconds while the file is still in the page cache and longer after a reboot. `/health`, `/props`, `/models` and `/metrics` don't
  count as requests, so the status page doesn't keep a model awake.
- **Alongside the games.** Every layer runs on the iGPU, and the container is capped at 4
  CPUs and 4 threads. Generating text still competes with the game servers for memory
  bandwidth, so expect some effect on them while it runs. It hasn't been measured with
  players online yet.
- **After the 04:30 reboot** the container starts with no model loaded.
- **Prompt cache.** Each slot keeps its last prompt, and up to 8 GiB more go to RAM
  (`--cache-ram`, the default), so a caller whose prompt starts like an earlier one has
  that start served from the cache instead of read again. These models can restart only
  from a context checkpoint, and `ctx-checkpoints = 2` keeps each cached prompt to about
  0.5 GB, so a whole 12-player game's characters fit
  ([tuning](#prompt-cache-tuning-2026-12-04)).

## Models

| Name (the API's `model`) | File | Size | Speed on Minerva |
| --- | --- | --- | --- |
| `qwen3.6-35b-a3b` | Qwen3.6 35B-A3B, unsloth UD-Q4_K_M | 20.6 GiB | 465 tok/s reading, 23.7 tok/s writing (llama-bench); through the server 22.7 tok/s, or 17 tok/s each with two requests at once; 12.8 s for a cold request from the page cache; ~23 GB of iGPU memory loaded (2026-11-21) |
| `gemma-4-26b-a4b` | Gemma 4 26B-A4B-it, Google's QAT Q4_0 | 13.4 GiB | 574 tok/s reading, 28.2 tok/s writing (llama-bench); through the server 27.1 tok/s, or 20.3 tok/s each with two requests at once; 10.2 s for a cold request; ~17 GB of iGPU memory loaded (2026-11-26, [details](#gemma-and-qwen-q5-benchmark-2026-11-26)) |
| `flint-40b-a2.5b` | Recursive Flint 40B-A2.5B, ggml-org Q4_K_M | 21.8 GiB | 466 tok/s reading, 28.3 tok/s writing (llama-bench); through the server 28.0 tok/s, or 22.8 tok/s each with two requests at once; 16.8 s for a cold request; ~24.5 GB of iGPU memory loaded (2026-11-26, [details](#flint-benchmark-2026-11-26)) |
| `gpt-oss-20b` | OpenAI gpt-oss-20b (21B-A3.6B), ggml-org native MXFP4 | 11.3 GiB | 639 tok/s reading, 28.0 tok/s writing (llama-bench); through the server 27.5 tok/s, or 18.6 tok/s each with two requests at once; 3.5 s for a cold request; ~13.9 GB of iGPU memory loaded (2026-12-17, [details](#trial-of-three-new-labs-2026-12-17)) |
| `nemotron-3.5-lightning` | NVIDIA Nemotron 3.5 Lightning 30B-A3B, bartowski Q4_K_S | 21.6 GiB | 506 tok/s reading, 25.9 tok/s writing (llama-bench), and the least slowdown at 16k (414 and 24.9); through the server 26.0 tok/s, or 17.8 tok/s each with two requests at once; 6.4 s for a cold request; ~23.2 GB of iGPU memory loaded (2026-12-17, [details](#trial-of-three-new-labs-2026-12-17)) |

All of them are mixture-of-experts models: large in total, but only 2.5–4B parameters work on
each token, which is what makes them quick on this machine. Memory speed (dual-channel DDR5,
about 70 GB/s in practice) is the limit; a dense model of similar quality (e.g. a 27B)
manages about 4 tok/s.

Each request can use **32k tokens of context**, and two requests are served at once (64k
in total, split between two slots). A full 32k prompt takes over a minute to read.

All the models **think before answering** by default. The thinking comes back in
`reasoning_content`, separately from `content`. If `max_tokens` is too small the answer can
be empty because the limit ran out while thinking. For quick jobs, turn thinking off per
request with `"chat_template_kwargs": {"enable_thinking": false}`. Flint's chat template
ignores that switch; for Flint send `"thinking_budget_tokens": 0` instead. gpt-oss ignores
it too: send `"thinking_budget_tokens": 0`, or `"chat_template_kwargs": {"reasoning_effort":
"low"}` for a little thinking. Sending both switches, as agent-playground does, works for every
model here. The chat page's thinking control uses the template switch, so Flint and gpt-oss
always think in chat; their reasoning is short.

### Flint benchmark (2026-11-26)

Measured on Minerva with nobody on the game servers and the live model unloaded, Qwen3.6
alongside under the same conditions. llama-bench (`-p 512 -n 128 -fa 1 -t 4`, also at 16k
tokens of context already in the cache):

| tok/s | Flint Q4_K_M | Qwen3.6 UD-Q4_K_M | Flint vs Qwen |
| --- | --- | --- | --- |
| Reading 512 tokens | 466 | 465 | same |
| Writing 128 tokens | 28.3 | 23.9 | +18% |
| Reading, at 16k context | 302 | 336 | −10% |
| Writing, at 16k context | 23.6 | 21.5 | +10% |

Through the server (thinking off unless stated):

| | Flint | Qwen3.6 |
| --- | --- | --- |
| Cold request (from the page cache) | 16.8 s | 20.4 s (incl. unloading Flint) |
| One request, code or prose | 28.0 tok/s | 23.0 tok/s |
| Two at once | 22.8 tok/s each | 18.8 and 16.9 tok/s |
| iGPU memory, loaded | ~24.5 GB | ~23 GB |
| Playground-style JSON-schema reply, `max_tokens` 400, `enable_thinking: false` | 0 of 4 valid: it thought anyway and ran out (570–710 tokens with room) | 8 of 8 valid, 83–140 tokens |
| Same, with `thinking_budget_tokens: 0` | 6 of 6 valid, 82–131 tokens | |
| Bat-and-ball question, thinking on | right, 323 characters of reasoning, 7 s | right, 1145 characters, 21 s |

Summary: Flint writes about 20% faster than Qwen3.6 in every case measured, reads long
prompts about 10% slower, and needs 1.5 GB more memory. Answer quality was only spot
checked. Kept after this trial. The agent playground seats it as `flint` and sends
`thinking_budget_tokens: 0` with its local calls.

### Gemma and Qwen Q5 benchmark (2026-11-26)

The same protocol as the Flint benchmark, with Qwen3.6 Q4_K_M re-measured alongside as the
baseline (its figures match the earlier run within 3%). Nobody on the game servers, the
playground paused, the live model unloaded. Raw output and the script are in
`evals/results/2026-11-26/speed/`. llama-bench, tok/s:

| tok/s | Gemma Q4_0 | Qwen3.6 Q5_K_M | Qwen3.6 Q4_K_M | Flint Q4_K_M (above) |
| --- | --- | --- | --- | --- |
| Reading 512 tokens | 574 | 441 | 466 | 466 |
| Writing 128 tokens | 28.2 | 21.8 | 23.9 | 28.3 |
| Reading, at 16k context | 326 | 322 | 325 | 302 |
| Writing, at 16k context | 22.3 | 19.6 | 21.5 | 23.6 |

Through the server (thinking off unless stated):

| | Gemma | Qwen3.6 Q5 | Qwen3.6 Q4 |
| --- | --- | --- | --- |
| Cold request (from the page cache) | 10.2 s | 25.7 s | 20.4 s |
| One request, code or prose | 27.1 tok/s | 21.0 tok/s | 23.0 tok/s |
| Two at once | 20.3 tok/s each | 15.0 tok/s each | 16.8 tok/s each |
| iGPU memory, loaded (GTT + VRAM in use, against nothing loaded) | 17.2 GB | 28.2 GB | 23.8 GB |
| Playground-style JSON-schema reply, `max_tokens` 400, `enable_thinking: false` | 4 of 4 valid, 61–71 tokens | 4 of 4 valid, 78–102 tokens | 4 of 4 valid, 72–101 tokens |
| Bat-and-ball question, thinking on | right, 720 characters of reasoning, 18 s | right, 1518 characters, 36 s | right, 1396 characters, 28 s |

Summary: Gemma is the quickest reader by a wide margin (23% faster than the others on short
prompts) and writes as fast as Flint, in the least memory. Qwen3.6 at Q5 is 9% slower than
Q4 at writing and 5% slower at reading short prompts, the same at 16k, and needs 4.4 GB more
memory: about 28 GB of the roughly 33 GB the iGPU can address, which leaves little for the
game servers. Answer quality: see the next section.

### Answer quality (2026-11-26)

The eval suite in `evals/` (see `evals/README.md`) runs 36 tasks: 12 coding (4 easy,
4 medium, 4 hard, scored by hidden unit tests), 6 creative, 6 real agent-playground prompts
and 12 chat. Each task is run twice per model, with the settings used in practice: thinking
on, except the playground tasks, which are sent exactly as the playground sends them.
Creative, playground and chat answers were judged blind by Claude against
`evals/rubric.md`: each task's 8 answers under shuffled labels, without model names or
thinking. Raw answers: `evals/results/2026-11-26/<model>.jsonl`; automatic scores
`auto.json`, judgments `judgments.json` (with a note per answer) and means `summary.json`
there. Report page with side-by-side answers: https://claude.ai/artifact/WNMCuCgPcJVqE3suUK3wrL
(private to the owner).

| | Gemma | Flint | Qwen3.6 Q4 | Qwen3.6 Q5 |
| --- | --- | --- | --- | --- |
| Coding, unit tests passed (easy / medium / hard, of 8 each) | 8 / 8 / 8 | 8 / 8 / 6 | 8 / 5 / 5 | 8 / 6 / 2 |
| Playground replies, valid JSON | 12 of 12 | 11 of 12 | 12 of 12 | 12 of 12 |
| Answers cut off by `max_tokens` (16384; 2048 in the playground) | 1 of 72 | 2 of 72 | 2 of 72 | 1 of 72 |
| Time for the 72 tasks, two at a time | 2 h 06 min | 1 h 27 min | 2 h 39 min | 2 h 40 min |
| **Judged, all (1–5)** | **4.14** | 3.57 | 3.84 | 3.82 |
| Chat (12 tasks) | **4.57** | 4.31 | 4.25 | 4.36 |
| Creative (6 tasks) | **3.61** | 3.22 | 3.53 | 3.36 |
| Playground (6 tasks) | **3.79** | 2.42 | 3.33 | 3.21 |

**Recommendations** (each needs the user's OK before anything changes):
- **Gemma: keep, and lead with it** on the chat page and in playground seats. It passed every
  coding test, has the top judged score in all three categories, reads fastest and uses the
  least memory. Its one weakness: word-count constraints can send its thinking into a loop.
- **Flint: keep for chat and quick coding, not the playground.** It is the fastest writer
  and good at chat (4.31) and code (22 of 24), but the worst playground player by a wide
  margin: 5 of 12 replies broke the length limits, one leaked its reasoning into the reply
  until the JSON broke, and it mixed up earlier games with the current one.
- **Qwen3.6 Q4: optional.** Middle of the field on judged tasks, weakest but one on code,
  and it thinks longest. Nothing here needs it once Gemma leads.
  Kept on 2026-12-03 by the user's choice.
- **Qwen3.6 Q5: drop.** No better than Q4 on any measure, 9% slower and 28 GB loaded.
  Removed on 2026-12-03 by the user's choice; Flint kept.

Limits: one judge and two samples per task, so category differences under about 0.3 are a
tie. The blinding was imperfect: a few answers (Gemma's blurbs, the fact answers, Flint's
broken journal) had been seen with model names while checking the run.

**Closed (2026-12-03).** The user spot-checked 8 of the 15 blind items, and the eval and
the comparison are closed. On chat the scores agreed. On creative and playground items
they diverged by up to 1.7 points, so read those two columns as rough.

**Gemma** (16:01–18:07):
- **Coding.** It passed every test, including the hard tasks: a TTL cache, an expression
  evaluator without `eval`, a refactor and a cheapest-route search. It thinks at length on
  them, though: 7,000–14,000 tokens each, 7–13 minutes per hard task at about 17.5 tok/s.
- **Facts and reasoning.** The fact questions and the two-trains word problem (12:00,
  168 km) were right in both samples. Formatting checks passed: JSON-only output, three
  bullets, word limits.
- **One thinking loop.** The product blurb (60–80 words, three benefits) sent it into
  counting words one per line, draft after draft. Sample 1 used all 16,384 tokens without
  answering. Sample 0 gave a good 67-word blurb, but only after 14,000 tokens
  (13.5 minutes). With thinking on, a word-count constraint can trap it.

**Flint** (18:56–20:23):
- **Coding.** It passed every easy and medium test, and 6 of 8 hard ones. One
  cheapest-route answer spent all 16,384 tokens checking its own reasoning and never wrote
  the code. One TTL-cache answer used `time` without importing it. It is the quickest of the
  three so far: a median of 1 minute per easy task, 3.5 per medium, 9.5 per hard.
- **Facts and reasoning.** The fact questions and the two-trains problem were right in both
  samples, and every formatting check passed.
- **One playground reply was broken.** In one of the two Outlast journal samples it started
  reasoning inside the journal text ("Cole voted for Dev on day 1? No, …") and ran on until
  the 2,048-token limit, so the JSON was never closed. With thinking turned off, its thinking
  can leak into the answer. The playground would have dropped that turn.

**Qwen3.6 Q4** (20:43–23:22):
- **Coding.** It passed every easy test but only 5 of 8 medium and 5 of 8 hard, the weakest
  so far. Two answers spent all 16,384 tokens thinking and never wrote working code (the
  expression evaluator; the parse-duration fix). The other four were real bugs: a CSV parser
  that mishandles empty fields, a range expander that rejects valid input, a route search
  that returned a 700 route over the 600 one, and a cache that compared a list with a float.
  It also thinks the longest: a median of 4.5 minutes per easy task (Flint: 1), 9 per medium,
  10 per hard.
- **Facts and reasoning.** The fact questions and the two-trains problem were right in both
  samples, and every formatting check and all 12 playground replies passed.

**Qwen3.6 Q5** (23:43–02:23):
- **Coding.** It passed every easy test, 6 of 8 medium and only 2 of 8 hard, so no better
  than Q4 and worse on the hard tasks. That's within the noise of two samples per task, but
  there's no sign that Q5's extra precision helps with code. The failures are wrong answers,
  not cut-offs (only one hit the limit): an evaluator that rejects `--1`, a route search
  that picked the 700 route over the 600 one (the same mistake Q4 made), a refactor that
  dropped the BULK10 discount, caches that expire entries at the wrong moment, a CSV parser
  that rejects a valid quoted field, and a parse-duration fix that rejects valid input.
  Its thinking times match Q4's: a median of 5 minutes per easy task, 8 per medium, 11 per
  hard.
- **Facts and reasoning.** The fact questions and the two-trains problem were right in both
  samples, and every formatting check and all 12 playground replies passed.

### Prompt cache tuning (2026-12-04)

The agent-playground sends a 12-player Outlast day as about 400 calls of 5,000 tokens or
more, most of them in batches of 3 to 12 characters at once. Each character's prompt only
grows at the end, so most of it could come from the cache. With 12 characters cycling
through 2 slots, it mostly didn't: each cached prompt carried up to 32 context checkpoints
(about 250 MB each for Gemma's sliding-window layers), so entries were 0.9–3.3 GB, the
8 GiB cache held only a few characters, and they evicted each other.

Measured by replaying one synthetic 12-player `full` day against a throwaway Gemma
container with the options under test: `evals/replay.py` and the capture made with
`evals/capture_playground.py outlast-new --fake-long` (from agent-playground 1bda56f,
seed cast, random-word replies at real reply lengths). Waves 20–50 were replayed (late camp,
the immunity challenge and the secret huddles: 151 calls), with fixed 160-token replies.
The figures per call are for waves 29–50 (132 calls), after the cache had warmed. Nobody
was on the game servers. Raw results: `evals/results/2026-12-04/replay/`. `replay.py
--serve ARGS` now starts from the live image and Gemma options (`Dockerfile`, `models.ini`,
read by `evals/serverutil.py`) with ARGS on top, so `--serve ""` replays what is deployed;
the runs above passed every option explicitly, as their `serve` fields show.

| | 32 checkpoints (before) | 4 | **2 (now)** | 2, 3 slots | 2, 4 slots |
| --- | --- | --- | --- | --- | --- |
| Replay, wall time | 36.3 min | 31.5 min | **22.5 min** | 21.7 min | 21.0 min |
| Prompt tokens from the cache | 26% | 46% | **78%** | 79% | 79% |
| Reading, per call | 11.8 s | 9.3 s | **4.6 s** | 6.3 s | 8.3 s |
| Writing 160 tokens, per call | 12.1 s | 10.9 s | **9.4 s** | 12.7 s | 16.4 s |
| Writing speed, per slot | 14.5 tok/s | 15.9 | **17.7** | 13.3 | 10.8 |
| Cache entries evicted (mean size) | 114 (953 MiB) | 81 (884 MiB) | 4 (511 MiB) | 0 | 0 |

- **Two checkpoints** cut the replay by 38%. The one that matters is about 516 tokens
  before the end of the prompt: the status and instruction at the end change on every
  call, so the next call can resume from there. One checkpoint would keep only the newer
  one, 4 tokens before the end, which no later call can use. Less reading also stalls the
  other slot's writing less, so writing got faster too.
- **More slots** (with `kv-unified`, so a request can still use 32k of the shared 64k)
  gained only 4–6% more: each call gets slower as decoding is shared. Four slots would
  also let four late-season prompts of 14k or more plus a chat fill the shared pool. So
  `parallel` stays 2.
- **Not changed:** `cache-ram` (all 12 characters fit at 2 checkpoints), `batch-size`
  (512 instead of 2048 replayed in 23.0 minutes against 22.5, the same), `ubatch-size`
  (1024 reads 11% faster in llama-bench, but moves the near-end checkpoint to ~1,028
  tokens before the end, so every cache hit would re-read ~500 more tokens).
- Chat is affected only when a conversation is edited far back: fewer checkpoints mean
  more of it is read again.
- **A whole live season doesn't fit** (2026-12-04, `evals/results/2026-12-04/gemma-plus-season/`).
  The replay was day 1. In a real 12-player season, prompts grew from 4,400 tokens on
  day 1 to 8,300 by day 9, and cache entries were 680–770 MiB, so about 11 fit in 8 GiB.
  The steps that ask all 12 players at once, plus up to 9 jurors, made the server evict
  437 entries over the season. 64% of prompt tokens came from the cache, against the
  replay's 78%. A larger `cache-ram` (about 16 GiB) is the candidate fix. Replay a
  late-season capture with jurors before changing it.
- **A larger `cache-ram` made no difference** (2026-12-05, `evals/results/2026-12-05/late-cache/`).
  Days 5–8 of a synthetic 12-player season with jurors (863 calls) replayed in 118.9
  minutes with 8 GiB and 119.0 with 12 GiB, 80% of prompt tokens cached both times; 12 GiB
  evicted 43 entries instead of 53 and used 3.7 GiB more RAM. `cache-ram` stays 8192. The
  live season's lower share (64%) more likely came from `gemma+` seats keeping two cache
  entries each, one with the thinking switch and one without, which agent-playground no
  longer does (`evals/results/2026-12-05/think-switch/`). Look again after a real season
  if evictions are still high.
- **In a real game:** a whole 6-Gemma season on the live server took 72.6 minutes with
  2 checkpoints, against 74.3 before, with 74% of prompt tokens cached both times. With
  6 characters everything already fitted in the cache, so the gain is for bigger casts.
  Raw runs and per-step tables: `evals/results/2026-12-03/playground-seasons/`.
- **Raw writing speed with more slots** (`llama-batched-bench`, before the replay): four
  sequences write 54 tok/s together against 41 for two. The replay above shows what is
  left of that once the cache is shared. Results: `evals/results/2026-12-03/speed/`.
- **`gemma+`** (agent-playground's Gemma seat that thinks before votes): thinking with a
  strict JSON schema gave valid replies with the thinking kept apart, at about 10 s more
  per decision. The length caps (`maxLength`) cost no writing speed.
  `evals/results/2026-12-04/gemma-plus/`.
- **Length caps on every field** (agent-playground `1c889ef`, whose local reply budgets
  now follow the caps): a whole Gemma Werewolf game, 147 calls, none failed or cut off;
  the longest reply of each kind used at most a third of its budget.
  `evals/results/2026-12-04/caps-werewolf/`.

### Adding or changing a model

1. Find the GGUF on Hugging Face. Pick the repo's current commit and the file's size and
   sha256 from `https://huggingface.co/api/models/<repo>/tree/main` (the `lfs.oid`).
2. Add a `live` line to `models.list`, with a URL of the form
   `https://huggingface.co/<repo>/resolve/<commit>/<file>`.
3. Add a `[name]` section to `models.ini` with `model = /models/<file>` and the model
   card's recommended sampling settings.
4. `bin/test`, commit, push, `deploy llm`. The deploy downloads the file before restarting
   (`pre_apply = bin/fetch-models`), which can take half an hour. If the download or the
   checksum fails, nothing changes.

### Trial of three new labs (2026-12-17)

Three models from labs not yet at the agent-playground table, to see whether they can play:
`glm-4.7-flash` (Z.ai GLM-4.7-Flash 30B-A3B, Q4_K_M, 17.1 GiB), `gpt-oss-20b` (OpenAI,
21B-A3.6B, native MXFP4, 11.3 GiB) and `nemotron-3.5-lightning` (NVIDIA Nemotron 3.5
Lightning 30B-A3B, Q4_K_S, 21.6 GiB). Measured with llama-bench, the 6 playground eval
tasks and one 6-player Werewolf game each against Gemma; results in
`evals/results/2026-12-17/README.md`. gpt-oss ignores `enable_thinking`: its switch is
`chat_template_kwargs: {"reasoning_effort": "low"}`, or `thinking_budget_tokens: 0`.

- **GLM-4.7-Flash:** the most dramatic voices, but it thinks in half its replies although
  told not to (2 of 12 playground tasks cut off), loses track of who said what, and reads
  5x slower than the others at 16k context. 22 GB loaded.
- **gpt-oss-20b:** the fastest reader (639 tok/s; 422 at 16k) and the least memory
  (13.9 GB), every reply valid, but passive and vague in play, and one spoken line leaked
  its chat-format tokens.
- **Nemotron 3.5 Lightning:** every reply valid and the most specific, fastest at long
  context, but its game looped on one accusation, ran over the word limits, and its seer
  voted out a player it had cleared. 23.2 GB loaded.
- Every Werewolf game, Gemma's included, was a wolf win, so one game each shows style, not
  strength. None played as coherently as Gemma.

**Outcome:** gpt-oss-20b and Nemotron kept by the user's choice, and offered in
agent-playground as `gpt-oss` and `nemotron`; GLM-4.7-Flash removed. Its file stays in
`/srv/llm/data/models` until deleted by hand (see below).

### Candidates not yet added

Researched 2026-11-21 and left for later by the user's choice. Figures are vendor-reported
or from third-party roundups, not measured here. Re-check what is current before adding one,
and benchmark it against Qwen3.6 (Operations: Benchmark a model).

| Candidate | Why | Trade-off |
| --- | --- | --- |
| Qwen3.6 35B-A3B at UD-Q5_K_M (24.6 GiB) | Tried 2026-11-26 and removed. Benchmark and quality eval above | No better than Q4_K_M on any measure: 9% slower writing, ~28 GB loaded |
| Qwen3.6 35B-A3B, MTP variant (`unsloth/Qwen3.6-35B-A3B-MTP-GGUF`) | Tried 2026-11-22 and removed. One request at a time it wrote 22% faster (27.9 vs 22.9 tok/s; +32% on code, +6% on prose) with 2 draft tokens; 3 was slower | Agent-playground-style calls were 10% slower: long prompts, JSON schema replies (40–50% of drafts accepted), two at a time. It also read prompts 4–6% slower and gained nothing with two requests at once |
| Qwen3.8 27B (dense, ~17 GB at Q4) | Called the strongest open model of its size in several roundups | About 4 tok/s here (dense models are bound by memory speed): batch jobs, not chat |
| qwen3-coder 30B | Recommended for coding quality per GB | Coding only |

Not found with benchmarks: Nemotron 3.5 Lightning, Laguna XS. Too large for this machine:
gpt-oss-120b, Llama 4 Scout, anything much over 25 GB.

For perspective: on third-party comparisons, Qwen3.6 trails Claude Opus 5.5 on every shared
benchmark, narrowly on knowledge (GPQA Diamond 86% vs 90.6%) and widely on hard math
(FrontierMath 20% vs 91%). It holds fewer facts and loses the thread sooner on long
multi-step tasks. Local models earn their place with privacy and no per-token cost, so they
suit private data more than work that needs the most capable model.

A model removed from `models.list` leaves its file in `/srv/llm/data/models`. Deleting it
is a step for the user: `sudo -u deploy rm /srv/llm/data/models/<file>
/srv/llm/data/models/.verified/<file>`. Memory limits: the iGPU can address about 33 GB,
and the game servers need their share, so stay under about 25 GB per model file.

## Everyday use

**Chat:** `https://minerva.beluga-brill.ts.net:8740/` on the tailnet. Pick a model at the
top. Conversations are kept in your browser, not on the server, so they don't follow you
between devices. Anyone on the tailnet can use it; there is no login.

**API, from a Minerva service:** base URL `http://127.0.0.1:8741/v1`, OpenAI's chat
completions format, no key. `model` is required and picks the model. Standard-library
example:

```python
import json, urllib.request
req = urllib.request.Request(
    "http://127.0.0.1:8741/v1/chat/completions",
    data=json.dumps({
        "model": "qwen3.6-35b-a3b",
        "messages": [{"role": "user", "content": "Summarise: ..."}],
        "chat_template_kwargs": {"enable_thinking": False},
    }).encode(),
    headers={"Content-Type": "application/json"},
)
reply = json.load(urllib.request.urlopen(req, timeout=300))["choices"][0]["message"]["content"]
```

- **Timeouts:** allow at least a minute. The first request after a sleep loads the model,
  and a third request waits until one of the two slots is free.
- **Switching models** unloads the other one, so a service should stick to one model and
  leave the other for chat when it can.
- **Containers:** a service running in Docker reaches the host through
  `extra_hosts: ["host.docker.internal:host-gateway"]`, but the port is bound to
  127.0.0.1 only, so that also needs a change here. Not set up yet.
- **Flint** ignores `enable_thinking`; send `"thinking_budget_tokens": 0` to skip its
  thinking.
- The Anthropic Messages API is at `/v1/messages` as well.

## Local agent

`local-agent` runs [OpenCode](https://github.com/anomalyco/opencode) on these models, for
simple code changes and questions about the machine, in a sandbox. The finance mode, for
categorizing transactions, is described in the finance repo's README ("Local model
sessions"). Set up 2026-12-05. All three models passed all four smoke tasks (a function plus
tests, a bug fix, a two-file refactor, a question about the server) with no failed tool calls,
in 355–411 s for the four (`evals/agent_smoke.py`; `evals/results/2026-12-05/local-agent/`
for Gemma, `2026-12-06/local-agent/` for Qwen3.6 and Flint). Gemma stays the default: none
clearly won, and it is the model the playground and chat keep loaded.

| Command | What it does |
| --- | --- |
| `local-agent [DIR]` | The TUI, in the git repo containing DIR (default: the current folder) |
| `local-agent run [-C DIR] [--json] "prompt"` | One prompt, no questions; the answer goes to stdout (`--json`: OpenCode's event stream, with every tool call and its result) |
| `local-agent shell [-C DIR] [COMMAND]` | bash, or COMMAND, in the same sandbox, to see what it can reach |
| `local-agent finance` | The finance TUI, with the Firefly gate (the user only, never a Claude session) |
| `--model NAME[#nothink]` | Another model from `models.ini` (default `gemma-4-26b-a4b`). `#nothink` skips thinking |

- **Sandbox** (bubblewrap): there is no network. The only way out is a socket forwarded to
  llama-server, so OpenCode can't reach the internet even if it tries. The filesystem is
  read-only except the repo, OpenCode's own data folders and a private `/tmp`. `/srv`,
  `/run` (Docker, Tailscale, D-Bus, Claude's session sockets), `/var/log`, `~/.ssh`,
  `~/.config/gh`, `~/.claude` and other credentials are hidden. sudo can't work there
  (no_new_privs), and neither can Docker, `deploy` or `git push`. The environment is built
  from scratch, not inherited.
- **Review:** the agent commits on a `local/<topic>` branch (`agent/AGENTS.md` tells it to)
  and never pushes. Read its commits (`git log -p main..`), then merge and push yourself.
- **Configuration:** `agent/opencode.json` (the provider, models, denied tools), filled in
  per session by `bin/local-agent` (model, instructions). The configuration in
  `~/.config/opencode` and a repo's own OpenCode files are ignored. So is `CLAUDE.md`:
  loading the READMEs would fill the 32k context. `agent/AGENTS.md` is a short page of
  ground rules instead, and the agent reads README sections when it needs them.
- **Context:** OpenCode's prompt and tools take about 5k tokens of the slot's 32k. Longer
  sessions are compacted automatically.
- **Sharing the server:** the agent uses the same two slots as chat and the playground.
  Choosing a model other than the one loaded unloads it (see Everyday use), so stay on
  Gemma while a playground game runs. Each session's title is generated by the same model
  without thinking.
- **Transcripts** are in `~/.local/share/opencode`; finance sessions keep theirs apart in
  `~/.local/share/local-agent/finance`.
- **Install or update:** `bin/install-agent` downloads the release pinned in
  `agent/opencode.lock`, checks its sha256, and links `~/.local/bin/opencode` and
  `~/.local/bin/local-agent`. To update, put a new release's version, size, sha256 and
  URL in the lock (GitHub's release page shows the digest), run `bin/test` and
  `bin/install-agent`, then check with `local-agent shell`. OpenCode 2.x runs a background
  service by default; `local-agent` always starts it with `--standalone`, so its server
  runs inside the sandbox.

## Operations

| Task | Command |
| --- | --- |
| Deploy a change | Push to `main`, then `deploy llm` |
| Status, logs | `docker ps --filter name=llm`, `docker logs llm` (as gavin) |
| Which model is loaded | `curl -s 127.0.0.1:8741/models` (each model's `status`) |
| Unload now | `curl -s -X POST 127.0.0.1:8741/models/unload -d '{"model":"qwen3.6-35b-a3b"}'` |
| Download missing models by hand | `deploy llm` (deploy runs `bin/fetch-models`) |
| Tests | `bin/test` |
| Dev instance | `bin/dev up`: the same image on `127.0.0.1:8841` with a 0.8B model in `data-dev/` (`models-dev.ini`). `bin/dev down` stops it |
| Benchmark a model | `docker run --rm --device /dev/dri --group-add 993 -v /srv/llm/data/models:/models:ro --entrypoint /app/llama-bench ghcr.io/ggml-org/llama.cpp:full-vulkan -m /models/<file> -ngl 99 -fa 1 -p 512 -n 128` (only while the live model is unloaded) |
| Update llama.cpp | Change the image tag in `Dockerfile`, try it with `bin/dev up`, then deploy |
| Local agent | `local-agent`, `local-agent run "..."`; install or update with `bin/install-agent` (see Local agent) |

Monitoring: Gatus has `apps / llm` (`/health`), `portals / llm-8740` and `deploys / llm`.
Beszel shows the container's CPU and memory.

## Layout

```
docker-compose.yml   the container; bin/dev reuses it via LLM_* variables
Dockerfile           the pinned llama.cpp image plus models.ini, so a presets change
                     recreates the container on deploy (the router reads them only at start)
models.ini           live presets: global settings, then one [section] per model
models-dev.ini       the dev instance's presets
models.list          files to download: set, file, bytes, sha256, pinned URL
bin/fetch-models     downloads and verifies models.list (deploy's pre_apply)
bin/dev, bin/test    dev instance on 8841; the tests (no network or Docker)
bin/local-agent      OpenCode in a bubblewrap sandbox on these models (Local agent)
bin/install-agent    installs the OpenCode release pinned in agent/opencode.lock
agent/               opencode.json (provider, models, denied tools), AGENTS.md (its ground
                     rules), opencode.lock (pinned release, sha256)
tests/               unittest: presets match models.list; fetch-models against file:// URLs;
                     the agent config, sandbox command line and install-agent
data/models/         (not in git) live model files, owned by deploy; .verified/ holds checksums
data-dev/models/     (not in git) the dev model
```

## Rules for agents

The `minerva` repo's README rules apply. In addition:

- **Deploy after a push without asking**, like the other services. A deploy that changes
  `models.ini`, `Dockerfile` or `docker-compose.yml` restarts the container, which cuts off
  a chat or a service request in progress. If one is likely to be running (check
  `curl -s 127.0.0.1:8741/slots?model=<name>` for busy slots), wait. The agent-playground
  game uses the local models too: pause it from its Table tab first.
- **Don't load a second large model beside the live one.** Use `bin/dev` (0.8B model) to
  test changes. Benchmark a large model only while the live one is unloaded, and never
  while players are on a game server without asking.
- **Hold the 04:30 reboot for long runs.** A benchmark, replay or eval that may still be
  running at 04:30 runs under `reboot-hold run --max 8h --reason "what it is" -- <command>`
  (at most 24 h). The hold ends when the command exits. See the minerva README, "Daily reboot".
- **Model files are data:** never commit them. They live in `/srv/llm/data/models`
  (owned by deploy) and arrive only through `models.list` and `deploy llm`.
- **Prompts can be private.** Don't turn on prompt logging (`--log-prompts-dir`,
  verbose logs) or read other services' requests out of logs.
- Ask before adding an API key, opening the port beyond localhost, or making a model load
  at startup.
- **Never run `local-agent finance`**, and never read `~/.local/share/local-agent/` or
  `~/.config/local-agent/`: a local model sees financial rows there (finance README, "Local
  model sessions"). Testing `local-agent` itself is fine with `--llm` pointed at a stub or
  the dev instance, and `local-agent shell` for the sandbox.
