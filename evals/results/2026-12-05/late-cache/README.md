# Late-season cache size, 8 GiB against 12 GiB, 2026-12-05

The 2026-12-04 season (`../../2026-12-04/gemma-plus-season/`) had 64% of its prompt
tokens from the cache, against 78% in the day-1 replay of 2026-12-04, and the server
evicted 437 cache entries. Late-season prompts are bigger and the jurors add callers, so
a larger `cache-ram` was the candidate fix. This replays a late-season stretch at the
live 8 GiB and at 12 GiB.

## How it was run

- **Capture:** `late.jsonl.gz`, a synthetic 12-player `full` season of 8 days (2,232
  calls) from agent-playground 3a56384, made with
  `evals/capture_playground.py outlast-new late.jsonl --players 12 --preset full --days 8 --fake-long`
  (random-word replies at real lengths). Day 5 starts at wave 273.
- **Replay:** waves 273 to the end (days 5–8, 863 calls, jurors included) with
  `evals/replay.py ... --serve "--cache-ram N"`: a throwaway container with the live image
  and Gemma options, the live server's model unloaded, no game running. Fixed 160-token
  replies. `run.sh` is the sequence (gunzip `late.jsonl.gz` first).
- `mem.log` samples host memory, the iGPU's and the container's once a minute during both
  runs. `free -g` with the live Gemma loaded showed 35 GB available beforehand.

## Result

| | 8 GiB (live) | 12 GiB |
| --- | --- | --- |
| Wall time | 118.9 min | 119.0 min |
| Prompt tokens from the cache | 80.3% | 80.2% |
| Reading, per call | 5.18 s | 5.19 s |
| Seconds per call | 15.15 | 15.16 |
| Cache entries evicted (mean size) | 53 (725 MiB) | 43 (723 MiB) |
| Container memory at the end | 9.0 GiB | 12.6 GiB |

Every step's cached share and seconds per call match to within 1%. Elapsed time at the
same wave never differed by more than a few seconds. The lowest host memory available
during the replays was 23.7 GB.

**Verdict:** no gain; `cache-ram` stays 8192, and `models.ini` is unchanged.

The replay's 80% is well above the live season's 64%. One likely reason, not tested here:
in that season each `gemma+` seat kept two cache entries, one with Gemma's thinking marker
at the top of the system prompt and one without, so the cache held fewer characters. The
capture has no `gemma+` seats, and agent-playground now keeps the switch on for every
`gemma+` call (`../think-switch/`). If a real season with that change still evicts
heavily, replay a capture that seats `gemma+`.

## Files

- `ram8.json`, `ram12.json`: `replay.py` results (totals, per step, per call, evictions).
- `ram8.log`, `ram12.log`: progress per wave.
- `mem.log`: memory samples. `run.sh`: the commands. `late.jsonl.gz`: the capture.
