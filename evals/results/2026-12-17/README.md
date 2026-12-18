# Trial of three new labs' models for agent-playground, 2026-12-17 18:37–20:11 EST

GLM-4.7-Flash (Z.ai), gpt-oss-20b (OpenAI) and Nemotron 3.5 Lightning (NVIDIA), each
measured the same three ways on the live server, with nobody on the game servers and no
playground game running. `drive.sh` ran everything; `drive.log` is its output.

1. **llama-bench** (`speed/llama-bench.txt`): `-p 512 -n 128 -d 0,16384 -fa 1 -t 4`, as in
   the 2026-11-26 runs.
2. **Server measurements** (`speed/server-<model>.json`): `speed/bench.py server`, copied
   unchanged from 2026-11-26.
3. **The 6 playground eval tasks**, 2 samples each, sent exactly as the playground sends
   them (`evals/run.py --only ...`): `<model>.jsonl`. Gemma's figures are from
   `../2026-11-26/`.
4. **One 6-player in-character Werewolf game per model**, every seat that model, played with
   `../2026-12-03/playground-seasons/bench.py` against a scratch copy of agent-playground
   `61774e3` that only adds the seats `glm`, `gptoss` and `nemotron` to `LOCAL`. Then a
   Gemma game on the same code as the baseline. Same seed, so the same cast and roles every
   time: Silas seer, Bram healer, Wren and Mercy wolves. `werewolf/<seat>-events.jsonl.gz`
   (game log) and `-calls.jsonl.gz` (calls log); `werewolf/summarize.py <seat> [--full]`
   prints a game.

## Speed and memory

| | GLM-4.7-Flash Q4_K_M | gpt-oss-20b MXFP4 | Nemotron 3.5 Lightning Q4_K_S | Gemma (2026-11-26) |
| --- | --- | --- | --- | --- |
| File | 17.1 GiB | 11.3 GiB | 21.6 GiB | 13.4 GiB |
| Reading 512 tokens | 385 tok/s | **639** | 506 | 574 |
| Writing 128 tokens | 28.5 | 28.0 | 25.9 | 28.2 |
| Reading, at 16k context | **65** | **422** | 414 | 326 |
| Writing, at 16k context | **12.2** | 23.3 | **24.9** | 22.3 |
| Cold request | 8.5 s | 3.5 s | 6.4 s | 10.2 s |
| Through the server, one / two at once | 27.5 / 18.8 tok/s | 27.5 / 18.6 | 26.0 / 17.8 | 27.1 / 20.3 |
| iGPU memory, loaded | 22.0 GB | **13.9 GB** | 23.2 GB | 17.2 GB |

GLM falls off sharply with long context: its attention (DeepSeek-style MLA, llama.cpp's
`deepseek2`) reads 5x slower than the others at 16k on Vulkan, and its 64k context makes it
use 22 GB despite the small file. Nemotron's Mamba layers barely slow down at 16k.

## Playground replies (6 tasks x 2)

| | GLM | gpt-oss | Nemotron | Gemma |
| --- | --- | --- | --- | --- |
| Valid JSON, finished | 10 of 12 | 12 of 12 | 12 of 12 | 12 of 12 |
| Cut off at 2,048 tokens | 2 (journal, wolf kill) | 0 | 0 | 0 |
| Thought although told not to | 6 of 12 | 0 | 0 | 0 |
| Median tokens / seconds per reply | 417 / 60 s | 132 / 11 s | 167 / 13 s | 149 / 20 s |

- **GLM ignores the thinking switch half the time.** Its template honours
  `enable_thinking: false` (it closes the think block at once), but the model writes its
  analysis anyway and closes the block again before the JSON; llama.cpp files it as
  reasoning. `thinking_budget_tokens: 0` doesn't stop it either. The same failure as Flint,
  milder.
- **gpt-oss needs `thinking_budget_tokens: 0`** (which the playground sends): with only
  `enable_thinking: false` it reasons at its default effort, and all 4 of bench.py's
  400-token JSON replies ran out. With the budget at 0 it doesn't think at all. Its voice is
  casual and modern ("Hey guys", "mate"). One wolf-kill reply held fragments of JSON inside
  its private thought.
- **Nemotron** gave the most specific replies: journals with the vote tally and who promised
  what, votes that name the pattern in the conversation. One wolf-kill reply was muddled
  ("keep the seer alive").

## Werewolf games

Every game, Gemma's included, ended in a wolf win: in this six-player setup the village
rarely finds them. So one game each says nothing about who wins, only how each model plays.
Every call succeeded in all four games: no failures, no fallbacks.

| | GLM | gpt-oss | Nemotron | Gemma |
| --- | --- | --- | --- | --- |
| Length, days | 23.2 min, 2 days | 14.0 min, 2 | 11.5 min, 1 | 15.8 min, 2 |
| Calls, seconds each | 162, 13.1 s | 147, 10.9 s | 90, 14.2 s | 147, 12.3 s |
| Prompt tokens from the cache | 87% | 73% | 72% | 73% |
| Spoken words, median / longest (limit 45; viewer trims at 65) | 41 / 66 | 35 / 48 | **56 / 71** | 45 / 53 |
| Day votes | tie; then Fenn (villager) out | "no one" both days | Bram (healer) out | "no one" both days |
| Seer's information | found both wolves, never said so, voted the healer | found both wolves, never said so | cleared Bram, then led the vote against him | cleared two, found Wren on the last night |

- **GLM** has the most dramatic, distinct voices (Bram's bluster, Mercy's scripture) and
  commits to votes, but loses track: Bram's "sweating buckets" speech three times nearly word
  for word, Silas once repeating Bram's line as his own, Mercy (wolf) voting for her packmate
  Wren, and Fenn (villager) ending with "I'm the wolf! Vote him out!"
- **gpt-oss** is fast and passive: the village voted "no one" twice and the wolves won by
  killing alone. Bram announced in public that he was guarding, and was killed that night.
  The talk circled vaguely ("guard the quiet, no, the loud"). One public line leaked its
  chat format: `…<|end|><|start|>assistant<|channel|>commentary<|message|>We need to follow
  format:`, which the viewer would show.
- **Nemotron** looped on one idea all day: everyone accused everyone of "being silent since
  the night fell", and Silas and Mercy used the same sentence verbatim ("what were you doing
  when the fog first lifted, and can you say it plainly without looking away?"). The seer
  checked Bram, learned he was innocent, and then voted him out. Lines ran over the word
  limit.
- **Gemma** (baseline) was coherent and in character with distinct voices (Silas's "wouldn't
  you say?", Odile's "Let us be clear"), understood the rules (Odile explains that a dead
  player's role is revealed), and kept to the word limit. It played no better: two "no one"
  votes.

Limits: one game per model with one seed and cast, and a reading by Claude, not a blind
judging. Treat the gameplay notes as impressions.
