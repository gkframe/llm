# gemma+'s think switch kept on, 2026-12-05

agent-playground's tuned Gemma seat (`gemma+`) thinks before its big decisions (ballots,
the jury vote, idols, challenge effort: `think` calls) and not otherwise. Gemma's chat
template puts `<|think|>` at the very top of the system turn when thinking is on, so each
switch between thinking and not thinking changed the start of the prompt and the cache
missed. In the season of 2026-12-04 (`../../2026-12-04/gemma-plus-season/`), 270 of 284
such calls had nothing cached, against 219 of 1,279 other calls.

The change (agent-playground branch `phase-a-5b`, `_run_local`): every `gemma+` call sends
`enable_thinking: true`, with `thinking_budget_tokens: 0` unless it is a `think` call. The
marker is then always in the prompt.

## How it was checked

`thinkswitch.py` calls agent-playground's real `_run_local(tuned=True)` twice over: the
old code (3a56384, saved here as `llm_3a56384.py`) and the new. A spy on `urlopen` keeps
the body sent and the raw reply. Each part starts its own throwaway container with the
live image and Gemma options (`evals/replay.py`'s `serve()`), with the live server's
models unloaded, no game running and nobody on the game servers. The prompts come from
`../late-cache/late.jsonl.gz` (a synthetic 12-player `full` season, random-word replies at
real lengths), plus the real playground tasks in `evals/tasks/playground/`. `run.sh` is the
sequence that ran; `summary.txt` is the output of `analyse.py` and `lexical.py`. The large
results were gzipped afterwards.

**0. The switch survives a zero budget** (`template.json`). With thinking on, the
template adds `<|think|>\n` at the top of the system turn and leaves out the empty
`<|channel>thought\n<channel|>` it otherwise pre-fills after `<|turn>model\n`. The server
reported a 6,213-token prompt for a council call from the new code against 6,215 from the
old, so llama.cpp (b12602) does not turn a zero budget back into thinking off.

**1. The cache now carries across** (`cache-*.json.gz`). Two players' calls over days 2–3,
in order, one player per slot, 138 calls per side:

| | Old | New |
| --- | --- | --- |
| Prompt tokens from the cache | 68% | 73% |
| After a `think` call: cached (calls under half cached) | 31% (8 of 12) | 78% (1 of 12) |
| Into a `think` call: cached (under half) | 19% (9 of 11) | 39% (7 of 11) |
| Other calls after other calls | 76% | 75% |
| Reading, total | 592 s | 523 s |
| Wall time | 20.8 min | 20.0 min |

Ballots after the council talk went from nothing cached (4 of 4) to 6,000+ tokens cached
in 3 of 4. One case got worse: the immunity-challenge effort after the camp rounds now
starts cold (0 tokens cached instead of 2,400–2,900). The old code found its morning
`think` call's cache entry, whose checkpoint sat at the end of the system prompt. In the
new code that line of the cache has moved on through the camp calls, and with two
checkpoints neither is usable for the immunity prompt. Plain `gemma` has the same miss.
The reward challenge's effort, first call of a day, misses in both, as expected.

**2. A zero budget means no thinking** (`speech.json.gz`). None of 165 non-think replies
from the new code had any `reasoning_content`. All finished `stop` and began with `{`. The
reply used 10.0 tokens beyond the JSON itself, against 7.4 with the old code: the model
writes the empty thought block itself (about 3 tokens) instead of having it pre-filled.

**3. Speech is unchanged** (`speech.json.gz`). 55 non-think prompts (5 of each step and
schema in the capture, picks included, plus 5 real playground tasks), each sent greedy
(temperature 0) and at two fixed seeds, by both codes:

| | Old | New |
| --- | --- | --- |
| Words per reply, greedy | 93.1 | 93.2 |
| Words per reply, seed 0 / seed 1 | 94.8 / 95.1 | 93.7 / 92.0 |
| `say` / `private` / `journal` words | 40.0 / 38.5 / 150.9 | 39.2 / 37.6 / 149.4 |

The paired differences have a standard deviation of about 15 words, so a mean difference
of 0 to 3 words is noise. Wording: replies from the two codes at the same seed have a text
similarity (difflib) of 0.24, the same as two seeds of the same code (0.24). Greedy
replies from the two codes score 0.31, and none were identical. So the marker changes the
words about as much as drawing another sample does, and no more. The words used are
alike too (1,550 distinct words against 1,506; no `think`, `channel` or `<|` added). Picks
agreed at the same seed 11 of 30 times, against 7 of 15 between two seeds of the same
code. The capture's random-word histories make those choices near-arbitrary.

## Verdict

Shipped on agent-playground `phase-a-5b`. The gain is small: about 12% less reading for a
`gemma+` seat, mostly on the call after each decision. Across a 12-seat season with half
the seats `gemma+` the plan estimated about 14 minutes.
