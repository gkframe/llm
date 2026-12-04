# Length caps on every field: a whole Werewolf game on Gemma, 2026-12-04 10:43 EST

A real-model check of agent-playground `d7bf2cf` (length caps on every free-text field,
and each local reply's token budget worked out from the caps), before it was deployed
with `1c889ef`. One six-player in-character Werewolf game, every seat `gemma`, played
with `../../2026-12-03/playground-seasons/bench.py` (unchanged) on the live server with
nobody on the game servers:

    BENCH_ROOT=~/src/agent-playground-caps python3 -I bench.py DATA caps-werewolf werewolf - 6 gemma

`events.jsonl.gz` is the game log, `calls.jsonl.gz` the calls log (`bin/calls` reads it),
and `run.log` the script's summary line.

**Result: nothing failed and nothing was cut off.** 147 calls, none failed, no fallbacks.
The wolves won on the second night, after 14 minutes. Every reflection came back
whole: six lessons, five opinions and a diary each.

Each kind of call's longest reply against the budget the caps now give it (before, every
budget was three times the longest word limits in tokens, at most 2,048: the open floor's
was 896):

| Call | Calls | Mean tokens | Longest | Budget |
| --- | --- | --- | --- | --- |
| Open floor (private, urge, say) | 120 | 134 | 182 | 566 |
| Day vote (private, vote, say) | 11 | 100 | 139 | 457 |
| Wolves' kill (private, whisper, kill) | 4 | 106 | 121 | 547 |
| Wolves' whisper | 2 | 86 | 101 | 535 |
| Seer | 2 | 101 | 132 | 363 |
| Healer | 2 | 90 | 108 | 363 |
| Reflection (diary, lessons, opinions) | 6 | 370 | 425 | 1,696 |

The longest reply used a third of its budget, so the tighter budgets leave plenty of room;
they only stop a runaway sooner. Speed was ordinary for Gemma: 12.0 s a call, 73% of
prompt tokens from the cache (`bin/calls`). Spoken lines ran to 61 words at most (median
43) against Werewolf's 45-word limit, which the viewer trims at 65.

Not covered: Outlast. Its journals and council turns get the same treatment, but the
first local Outlast season after `1c889ef` is their first real test.
