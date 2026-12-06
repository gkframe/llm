# Quick real check of agent-playground phase A, 2026-12-06

A whole 6-contestant `full` Outlast season on the live llm server (52702b4), every seat
`gemma+`, no pacing, same seed as the 2026-12-03 runs (`../../2026-12-03/playground-seasons/`),
played by agent-playground ad5a32f (phase A: a `gemma+` decision's thinking kept on its
`thought` event; the think switch kept on for every `gemma+` call). It checks for broken
replies before the 12-player season. `run.sh` ran it under a reboot hold.

- 491 calls in 80 minutes (4,798 s of game time), none failed, no `error` or `note`
  events, no empty lines. 75% of prompt tokens came from the cache. `game_start` has
  `pace: 0`.
- All 48 `think` calls left their thinking on the matching `thought` event; no other call
  logged any thinking (`thought_chars`).
- The call after a `think` call is mostly cached now: `give_to,say` after the reward
  effort 89%, `say` after the ballot 94%, the idol `say` 93%.
- For comparison, the 2026-12-03 run on plain `gemma` took 72.6 minutes; `gemma+` thinks
  up to 300 tokens before 48 of these calls.

`calls.txt` is `bin/calls` per step. `quick-gplus.events.jsonl.gz` is the game log and
`quick-gplus.calls.jsonl.gz` the calls log.
