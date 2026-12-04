# gemma+ and length-cap check, 2026-12-04 02:23 EST

A live check, before agent-playground `c3983ba` was deployed, of two things it relies on.
It used prompts from the 12-player capture in `../replay/` against the live server, with
nobody on the game servers. `livecheck.py` is the script that ran (with paths made
relative); `output.txt` is what survived of its output.

**1. Thinking with a strict JSON schema (the `gemma+` seat).** Four day-1 ballots, with
`enable_thinking: true`, `thinking_budget_tokens: 300`, temperature 0.6 and the reply held
to the ballot schema, as `llm._run_local` sends them for `gemma+`:

- Every reply was valid JSON with `finish: stop`. The thinking came back apart, in
  `reasoning_content` (about 980–1,000 characters), and none of it leaked into the reply.
- About 400 reply tokens and 28.6–29.1 s a ballot with a cold prompt. A rerun of one ballot
  with the prompt cached took 17.4 s (407 tokens). Plain `gemma` ballots took 18.5 s on
  average in a whole season (`../../2026-12-03/playground-seasons/`, run o2), so thinking
  adds roughly 10 s per decision once the cache is warm.

**2. Length caps (`engine.upto`, `maxLength` in the grammar).** Two journal prompts, each
with and without the caps, thinking off:

| | Uncapped | Capped |
| --- | --- | --- |
| Journal 1 | 29.7 s, 401 tokens, 24.2 tok/s | 16.0 s, 385 tokens, 24.3 tok/s |
| Journal 2 | 27.8 s, 364 tokens, 24.3 tok/s | 16.6 s, 398 tokens, 24.2 tok/s |

Writing speed is the same, so the caps cost nothing. The time gap is prompt reading: each
uncapped call ran first, against a cold cache. These replies stayed under their caps.

Not yet measured: whether `gemma+` plays better. Planned as 2–3 plain seasons of 6 `gemma`
against 6 `gemma+`, memory off, compared with agent-playground's
`bin/analyze --by-model --plain`.
