# local-agent smoke test, Qwen3.6 and Flint (2026-12-06)

The same four tasks as Gemma's run (`../../2026-12-05/local-agent/`), with
`evals/agent_smoke.py --timeout 300 --parallel 2 --model <name>`, thinking left at each
model's default. They ran on the live server at 06:34–06:41, after the playground's season A
had ended, with the playground idle and nobody on the game servers. Gemma's run had a
240 s limit. No task came near either limit. Raw event streams, final answers and
`results.jsonl` are in `<model>/`.

| | Gemma (12-05) | Qwen3.6 Q4 | Flint |
| --- | --- | --- | --- |
| Tasks passed | 4 of 4 | 4 of 4 | 4 of 4 |
| Wall time: add-function / fix-test / refactor / question | 145 / 78 / 153 / 35 s | 136 / 111 / 102 / 37 s | 142 / 105 / 81 / 27 s |
| Wall time, all four | 411 s | 385 s | 355 s |
| Steps (model requests) | 39 | 22 | 29 |
| Tool calls (failed) | 35 (0) | 26 (0) | 34 (0) |
| Prompt tokens: new / from cache | 20.7k / 182.6k | 21.1k / 93.9k | 18.8k / 120.8k |
| Tokens written | 5.0k | 3.6k | 3.7k |

- **Every model passed every check**: the hidden tests, the test file left alone in
  fix-test, the rate moved out of both files, and one commit on a `local/` branch. The
  three code changes look alike across models (the same slugify regex, the same one-line
  `+=` fix, an `add_tax` module imported by both files).
- **Differences are in style, not in results.** Qwen3.6 makes several tool calls per
  request (22 requests for 26 calls), so it needs the fewest round trips. Gemma calls one
  tool at a time and spent 5 extra steps undoing a commit that had swept in
  `__pycache__/`. Flint rewrote whole files with `write` instead of editing them in the
  refactor, correctly; it named the multiplier `TAX_RATE = 1.0825`.
- **No tool-call format problems** with any model: no malformed calls, no failed calls,
  nothing cut off.
- OpenCode reported 0 reasoning tokens for all three, so whether a model thought isn't
  visible here (see Gemma's note).

**Decision: Gemma stays the default.** No model clearly won: all passed, and the spread in
time (355–411 s for four tasks) is within what one sample per task can tell apart. Gemma
is also the model the playground and chat keep loaded, so an agent session on it doesn't
unload anything. Qwen3.6 (`--model qwen3.6-35b-a3b`) and Flint (`--model flint-40b-a2.5b`)
work as well when the server is free. These tasks are small; a harder set would be needed
to separate the models.
