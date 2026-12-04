# agent-playground speed runs, 2026-12-03/04

Whole games played straight through the playground's engine with no pacing (`bench.py`), on
the playground's seed cast, to measure its prompt-caching changes (agent-playground
`1bda56f`) and this server's `ctx-checkpoints = 2` (`4edb524`). Nobody was on the game
servers during the local runs. Summaries come from agent-playground's `bin/calls`.

    python3 bench.py <abs data dir> <game id> outlast full 6 gemma
    bin/calls --data <data dir> <game id>          # in agent-playground

## Outlast, 6 contestants on `gemma`, `full` preset, same seed (7)

| Run | Code | Server | Files |
| --- | --- | --- | --- |
| o1 | `e888295` plus the calls log (old prompt layout) | 32 checkpoints | `base-outlast.*` |
| o2 | `1bda56f` (prompts grow only at the end) | 32 checkpoints | `new-outlast.*` |
| o3 | `8c6c1e5` (same game code as o2) | 2 checkpoints | `ckpt2-outlast.*` |

`*.calls.jsonl.gz` has one line per model call (step, kind, tokens, cache hits, seconds; no
prompts). `*.events.jsonl.gz` is the game log, which the playground's Archive can replay.

| | o1 | o2 | o3 |
| --- | --- | --- | --- |
| Calls | 514 | 503 | 489 |
| Whole season | 100.6 min | 74.3 min | 72.6 min |
| Minutes per day 1 / 2 / 3 / finale | 30.9 / 32.9 / 31.0 / 5.0 | 24.4 / 25.2 / 18.5 / 5.3 | 22.2 / 23.5 / 21.1 / 4.9 |
| Prompt tokens from the cache | 45% | 74% | 74% |
| Seconds per call | 21.8 | 15.7 | 15.5 |
| Reading / writing per call | 9.1 s / 12.3 s | 4.5 s / 10.9 s | 4.6 s / 10.6 s |

Per step, seconds per call (cached share):

| Step: kind | o1 | o2 | o3 |
| --- | --- | --- | --- |
| reward: effort | 17.6 (9%) | 17.2 (0%) | 17.2 (0%) |
| camp: move | 11.1 (66%) | 10.0 (73%) | 14.6 (42%) |
| camp: private talk | 12.9 (77%) | 12.3 (78%) | 11.3 (81%) |
| immunity: effort | 19.9 (37%) | 22.4 (28%) | 17.4 (51%) |
| asides: huddle pick | 23.3 (29%) | 15.3 (67%) | 17.6 (58%) |
| asides: private talk | 18.0 (66%) | 14.3 (81%) | 12.7 (87%) |
| council: open floor | 33.2 (24%) | 19.1 (78%) | 18.5 (78%) |
| vote: ballot | 32.1 (23%) | 18.5 (70%) | 13.5 (85%) |
| journals: journal | 53.6 (11%) | 32.0 (76%) | 35.8 (75%) |
| journals: juror journal | 47.8 (5%) | 28.6 (60%) | 31.0 (42%) |
| jury: diary, lessons, opinions | 29.5 (84%) | 35.4 (57%) | 28.4 (85%) |

o2 against o1 is the prompt layout: 26% less time. o3 against o2 is the checkpoint
setting: no real difference at 6 characters, because all of them already fitted in the
8 GiB prompt cache. The 12-character gain is in `../../2026-12-04/replay/`.

## Werewolf, 6 players on `haiku`

Same seed cast. The raw logs were in a scratch folder that the 04:30 reboot cleared; these
are the `bin/calls` summaries recorded in the session at the time.

| | w1 (`e888295` plus the calls log) | w2 (thought window, CLI start-up fix, 12 Claude calls at once) |
| --- | --- | --- |
| Calls | 132 | 161 |
| Seconds per call | 5.4 | 4.6 |
| Prompt tokens from Claude's cache | 34% | 39% |
| CLI overhead per call | 1.0 s | 0.5 s |
| Cost (plan-equivalent) | $0.138 | $0.165 |

The games differ in length (they are not the same game), so compare per call.

## Claude CLI start-up (2026-12-03, 20:41)

Six one-word `haiku` calls through `llm._run_cli`, each way, run twice in opposite order.
"Outside the CLI" is wall time minus the CLI's own `duration_ms`.

| Run | Default | `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1` |
| --- | --- | --- |
| 1 (default first) | 0.95 s | 0.30 s |
| 2 (the setting first) | 0.84 s | 0.27 s |

The setting is now always on in agent-playground's `llm.py`.
