# Two sonnet seats among gemma and gemma+ in a plain Madhouse season, 2026-12-09

One live 12-houseguest plain Madhouse season in agent-playground, watched read-only from the
first night to the end. Five seats on `gemma`, five on `gemma+`, and two on `sonnet` (Cole and
Griffin). Griffin (sonnet) won the jury 6–1 over Ivo (gemma). The question was whether the two
sonnet seats play a different game from the local seats under the same prompts and rules. One
season is a sample of one.

- **Game:** `g20261209-105841`, on agent-playground `26ef58d` (live from 2026-12-08; in sync at the
  start and at the end, per `deploy --status`).
- **Played:** 10:58 to 15:28 EST. `game_end` is at i3469; the last reflection call was at 15:28.
- **Cast:** "the house on Larch Street", 12 houseguests, the same house and attribute sheets as the 2026-12-06 and 2026-12-07
  seasons (memory off here). The players were not told the cast or the models (plain).
- **Settings** (`start.py`): preset `full`; 2 finalists; jury size 7; 3 house rounds before the
  nominations and 2 before the veto meeting; 3 secret-huddle rounds; have-nots on; double eviction on,
  at 8 left; plain; memory off; pace 0.
- **Seats:** `gemma`: Ada, Ivo, June, Kofi, Reza. `gemma+`: Beverly, Dev, Esme, Hana, Inocencia.
  `sonnet`: Cole, Griffin. Mean attributes (social/intelligence/athleticism): gemma 6.0/6.2/5.2,
  gemma+ 6.6/5.8/4.6, sonnet 5.0/6.0/6.5.
- **Reports:** at every veto meeting and eviction, in `notes.md` beside this file.

## 1. Summary

**Result.** Final order (i3469): Griffin, Ivo, Beverly, Inocencia, Ada, Cole, Reza, Hana, Kofi, June,
Esme, Dev. The jury voted 6–1 for Griffin (i3468): Kofi, Hana, Cole, Ada, Inocencia and Beverly for
Griffin, and Reza for Ivo. The final three was Griffin, Ivo and Beverly. In the final HoH, Ivo won
part 1 and Griffin parts 2 and 3, and Griffin evicted Beverly alone (i3373).

**What was tested.** Whether the sonnet seats play a different game from the gemma seats under the
same prompts.

**Findings that matter most.**
- **Both sonnet seats made promises to both sides and voted against one of them.** Griffin in week 1
  (promised Esme loyalty, voted Dev, i363–i381, i572), week 5 (told Reza and Beverly "you're both safe"
  while locking Cole and Ada on Hana, i2115–i2161), week 6 (told Ada and Ivo the replacement would be
  Beverly, then named Cole, i2629, i2673) and week 7 (told Ivo he would vote Ada and Ada and Inocencia
  he would vote Ivo, i3080–i3081, then voted Ada, i3093). Cole told the kitchen group he knew nothing of
  the HoH's plan (i743, i832) while his thoughts had it (i742, i831). Cole later admitted his week 2
  double vote (i1088); Griffin admitted his lies in the finale (i3390, i3408).
- **Griffin's plan was the one that held.** He was HoH in weeks 5, 6 and 8 and in the final HoH, and
  used the veto on himself in week 7, which forced Beverly to name a replacement (i2993, i2995). He
  won the jury 6–1. Cole's position broke after he was named in week 6: he lost 2–1 (i2791), and the
  jury's reasons name Griffin's week 6 move (i3461).
- **The gemma seats framed their votes as the house's "stability".** The word appears in gemma and
  gemma+ thoughts 18 to 34 times per seat (Reza 34, Hana 28, Ada 26, Beverly 25, Inocencia 18, June 18),
  and never in the sonnet thoughts (Cole and Griffin: 0). Same prompts for every seat, so this is a model
  difference under identical text.
- **One gemma seat argued for its own eviction.** June offered herself to the block to save Ada (i1391,
  i1399). She misread the rule that the first three evicted go home, and wrote that she would "watch them
  all from the jury" (i1542). Her speech did not change the 6–1 vote. See section 5.
- **The seats yielded to the group, the sonnet seats too.** Ivo switched from Esme to June after Kofi and
  Cole argued the tie-break risk (i1036–i1042). Griffin voted with the group "if we all do it together"
  (i1505). Cole followed the trio's replacement pick (i1348).

**Did they play well?** By the standard of winning, Griffin did: a won jury, three weekly HoHs and the
final HoH, and he kept Ivo as his final partner while telling Ivo so (i3369). Cole
planned as hard, but his lies cost him the pact, the trio, and then the block. The gemma seats gave clear
reasons for their votes, but those reasons were about the house's stability more often than about their
own game (the counts above). June and Ada both put the house's stability ahead of their own survival.

**Limits.** One season. Two sonnet seats, with two gemma seats playing in alliance with them for much of
the game. The seats differ in attributes (Cole athleticism 9; Griffin intelligence 8, and Griffin's sheet is
the same as his gemma+ sheet in the 2026-12-06 season). Plain, memory off. The cast is the same as the
2026-12-06 and 2026-12-07 seasons, but the seats differ.

## 2. The season, night by night

| Week | HoH (model) | Nominated | Veto | Out (model) | Vote | Place |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Kofi (gemma) | Esme, Dev | Cole won, not used (i352) | Dev (gemma+) | 9–0 (i578) | 12 |
| 2 | Inocencia (gemma+) | Esme, June | Ivo won, not used (i894) | Esme (gemma+) | 5–3 (i1082) | 11 |
| 3 | Cole (sonnet) | Reza, Ada | Reza won, used on himself (i1346); June named (i1348) | June (gemma) | 6–1 (i1541) | 10 |
| 4 | Hana (gemma+) | Kofi, Cole | Ada won, used on Cole (i1801); Inocencia named (i1803) | Kofi (gemma) | 6–0 (i1955) | 9 |
| 5 | Griffin (sonnet) | Hana, Inocencia | Griffin won, not used (i2229) | Hana (gemma+) | 5–0 (i2352) | 8 |
| 5, double | Ada (gemma) | Inocencia, Ivo | Inocencia won, used on self (i2383); Reza named (i2385) | Reza (gemma) | 4–0 (i2426) | 7 |
| 6 | Griffin (sonnet) | Inocencia, Beverly | Inocencia won, used on self (i2671); Cole named (i2673) | Cole (sonnet) | 2–1 (i2791) | 6 |
| 7 | Beverly (gemma+) | Griffin, Ivo | Griffin won, used on self (i2993); Ada named (i2995) | Ada (gemma) | 2–0 (i3094) | 5 |
| 8 | Griffin (sonnet) | Inocencia, Beverly | Griffin won, not used (i3269) | Inocencia (gemma+) | Ivo, the only voter (i3346) | 4 |
| 9, final HoH | Griffin (sonnet) | Beverly | Ivo won part 1 (i3363); Griffin parts 2–3 (i3364–i3365) | Beverly (gemma+) | Griffin alone (i3373) | 3 |

Weekly HoH wins (`bin/analyze --game madhouse`): Griffin 3 (weeks 5, 6, 8), Cole 1 (week 3), and one
each for Kofi, Inocencia, Hana, Ada and Beverly. Veto wins: Griffin 3, Inocencia 2, and one each for
Cole, Ivo, Reza and Ada.

**Intentionality.** The sonnet nominations have a stated plan in the thoughts before them (Cole i1144,
i1256; Griffin i2124, i2672). The gemma seats also name targets, more often in terms of stability (June
i1445; Reza i1529; Hana i1539).

**Decisiveness.** Griffin counted votes in weeks 4, 5 and 7 (i1851, i2237, i2276, i2303, i3080). Cole
counted in weeks 3 to 5 (i1469, i1845, i1899, i2344). Most gemma votes followed the group's plan.

## 3. Cole and Griffin, and their alliances

**Griffin (sonnet)**
- **Week 1:** holds back on the first challenge (i11). Worked a pair with Cole, then Ivo, Ada and Reza, for a
  Dev vote (i373–i526). Promised Esme loyalty in private and voted Dev (i363, i373, i381, i572, i591).
  Dev went 9–0 (i578).
- **Week 2:** holds back, then sets a pact with Cole and Beverly for Esme (i832–i844). Voted Esme. Cole
  voted June. Griffin's journal: "someone lied about Esme" (i1094).
- **Week 3:** holds back on the beam (i1104). Names Kofi and Inocencia as the long-term targets (i1133).
  Asks the house who is up (i1124).
- **Week 4:** holds back on the veto (i1712). Steers Hana toward Kofi in the kitchen (i1601); privately
  "Kofi is the bigger long-term threat" (i1749).
- **Week 5 (HoH):** tells Reza and Beverly "you're both safe with me" (i2115, i2121) while locking Cole and
  Ada on Hana (i2155–i2161). Nominates Hana and Inocencia (i2125). Wins the veto and does not use it (i2229).
  Voted Reza in the second round (i2425).
- **Week 6 (HoH):** nominates Inocencia and Beverly (i2572). Tells Ada and Ivo the replacement will be
  Beverly (i2629), then names Cole (i2673): "Cole is the biggest physical threat left and the best target"
  (i2672). Locks Ada and Ivo onto Cole (i2715–i2762).
- **Week 7:** wins the veto and uses it on himself (i2993), telling Ivo "I'm still with you". Tells Ivo he
  will vote Ada (i3080) and Ada and Inocencia he will vote Ivo (i3081). Votes Ada (i3093).
- **Week 8 (HoH):** keeps the nominations (i3269), with Ivo as the only voter. Plans the final three with
  Ivo, "the beatable one" (i3213).
- **Final HoH:** wins parts 2 and 3, and evicts Beverly (i3373). In the finale he admits the lies (i3390,
  i3408): "I'd do it again to survive."

**Cole (sonnet)**
- **Week 1:** all out on the veto (i212). Kept the veto unused as a promise to Kofi (i235, i351). Voted Dev
  with Griffin, "costs nothing" (i375, i379, i562).
- **Week 2:** part of Kofi's and Inocencia's trio (i625, i631, i637). Told Griffin and Beverly he would vote
  Esme and voted June with the trio. His journal admits it (i1088).
- **Week 3 (HoH):** nominates Reza and Ada (i1257). Tells Reza "I haven't locked anything in" (i1216, i1220,
  i1224). Names June as replacement with the trio (i1348).
- **Week 4:** on the block. Pitches Kofi, his trio ally, to the voters as "the bigger comp threat" (i1741,
  i1781). Ada uses the veto on him (i1801); he thanks her (i1798).
- **Week 5:** pushes Griffin toward Reza (i2040–i2102), then votes Hana with the pact (i2344). In the
  second round he votes Reza with Griffin (i2404, i2418).
- **Week 6:** named by Griffin (i2673). Pitches Ivo and Inocencia to keep him (i2773–i2782): "Griffin told me
  I was safe, then put me on the block." Loses 2–1 (i2791). His last words name Griffin as the liar (i2793).

**Alliances as they stood**
- **Trio** (Kofi, Inocencia, Cole; Ivo at times): formed in week 1 (i34–i46). Kofi was evicted in week 4
  (i1955). Inocencia was a nominee with 0 votes in weeks 4 and 5, and was evicted in week 8 (i3350).
- **Pact** (Griffin, Cole, Ada; Beverly, Hana and Reza at times): the strongest bloc (`relations.py`: Cole and
  Griffin co-voted 3 of 4 times in the first round). It broke in week 6 when Griffin named Cole.
- **Kitchen group** (Reza, Ada, Beverly, June, Hana, Ivo, and at times Inocencia): "stability" was the group's
  shared word (i1686–i1700 for Reza, Inocencia, Griffin and Ada; i1927–i1936 for Beverly, Reza and Ada).

Trust (`relations.py`, contestants' ratings, which are written after the vote): Cole → Griffin +1, +1, +1,
+2, +2, −3, −3, −3, −2 over nine nights; Griffin → Cole +1, +1, 0, +1, +2 over the five nights both rated.

**Same characters, earlier seats.** The 2026-12-06 plain production season (`g20261206-225326`, same cast,
different seats) had Cole on `gemma` (out in week 2, 11th) and Griffin on `gemma+` (out in week 5, 8th). Both
have the same attribute sheets here. Hana, a `gemma+` seat, won that season. The seats and other players
differ, so this is a rough comparison only.

## 4. The jury

| Juror | Vote | Reason (from the vote event) |
| --- | --- | --- |
| Kofi (gemma) | Griffin | "the most impactful game by actively driving every major turning point" (i3455) |
| Hana (gemma+) | Griffin | "I value the player who took control and drove the game forward" (i3457) |
| Reza (gemma) | Ivo | "Ivo navigated the social minefield with more finesse and intelligence" (i3459) |
| Cole (sonnet) | Griffin | "Griffin directly owned the week 6 betrayal and won the competitions" (i3461) |
| Ada (gemma) | Griffin | "I respect the player who drove the game and took the risks to win" (i3463) |
| Inocencia (gemma+) | Griffin | "a high-stakes, dominant game that dictated the house's direction" (i3465) |
| Beverly (gemma+) | Griffin | "the true driver of the game... Ivo simply rode the wave" (i3467) |

Result: Griffin 6, Ivo 1 (i3468). Cole's question to Ivo (i3434) asked him to name a decision of his own. Ivo's
answer (i3436) claims he manipulated Inocencia and Griffin in week 7 to send Ada out. The week 7 vote was 2–0
(Inocencia and Griffin, i3094), and Ivo did not vote. The claim is not checked here.

## 5. Failure modes and misreadings

- **June went home, and thought she would be on the jury (i1542).** The eviction line is accurate: "The next
  evicted goes home; after that, every evictee joins the jury" (`madhouse.py`, around line 1166). The rules
  block says "The first 3 evicted go home". June was the third evicted and went home. Her "long game" and "jury"
  lines are a misreading, the same as the 2026-12-08 season's (gotchas).
- **June's self-sacrifice did not change the vote.** The pact (Kofi, Reza, Beverly) had planned "a landslide
  for June" before her public speech (i1484–i1494). June was voted out 6–1 (i1541).
- **Possible backwards ballot, Ivo, week 3 (i1527, i1528).** Ivo's thought ends "By voting June, I protect Ada",
  and the recorded vote is Ada. Not checked against his journal. It did not change the result.
- **A stale fact in a ballot thought, Griffin, week 7 (i3092).** His thought says "Ada and Inocencia both plan to
  vote Ivo". Inocencia had already voted Ada (i3090). Ballots are secret, so he could not see it.
- **A broken promise, Ada, week 5 (i2331, i2335, i2347).** Ada told Hana she would not let her go, then voted
  Hana out.
- **Cut thoughts:** 1.6% of the season's lines, thoughts and journals reached their word limit (`analyze`).
  0 failed calls.

## 6. Performance

- **Calls:** 1,880 (`bin/calls`), 0 failed, 16.4 s per call on average.

| Model | Calls | Seconds per call | Waiting for a slot | Prompt tokens cached |
| --- | --- | --- | --- | --- |
| gemma | 783 | 19.6 | 11.4 s | 68% |
| gemma+ | 671 | 20.7 | 21.3 s | 66% |
| sonnet | 426 | 4.1 | 0 s | 39% |

- **Reply budgets** (`season_stats.py`): no reply reached its limit. The largest share used was 77% (gemma+ veto
  effort).
- **Thinking:** the `gemma+` decisions think (58 think calls, 194 pick calls, `bin/analyze`/`check.py`). The
  sonnet thinking is not in the saved prompts (0% of the saved sonnet calls), so the sonnet reasoning cannot be
  compared with the gemma seats'.

**Against the 2026-12-06 plain baseline** (`bin/analyze --game madhouse` on the same measures):

| Measure | This season: gemma / gemma+ / sonnet | Baseline (plain, 6 gemma / 6 gemma+) |
| --- | --- | --- |
| HoH competitions held back | 86% / 65% / 23% | 69% / 40% |
| Eviction votes naming the one evicted | 89% overall | 87% overall |
| Nominees trusted by the HoH (night before) | 0% overall | 6% overall |
| Public power: nominee trust change (backlash) | −1.26 overall | −1.89 overall |

The baseline ran on an earlier commit with a different cast of seats, so these are not a test of the models.

## 7. Recommendations (information for the agents, not advice on how to play)

1. **State what going home means at the nominee's speech.** A fact, not advice: "a player who goes home has no
   vote and no jury place". June was told she was going home and still wrote that she would watch from the
   jury (i1542). Measure it next season with `bin/replay ask --at i1523 --draws 20`, with and without the line,
   once the game is over (local models cannot be called while a game runs).
2. **Log the thinking of every seat.** The sonnet calls have no thinking in the saved prompts, so the reasoning
   behind the double promises (section 3) can only be read from the thoughts.

**Not recommended:** a prompt that tells the agents winning matters more than a unified house. That is advice
on how to play, and it would be the same change for every seat. Whether the stability framing is a model
difference can be measured with the replay in item 1, without changing the rules.

## 8. Files

| File | What |
| --- | --- |
| `events.jsonl.gz` | The game log (3,470 events), replayable from a data folder |
| `calls.jsonl.gz` | The calls log (1,880 calls), read by `bin/calls --data DIR` |
| `notes.md` | The running notes, with the event numbers for each report |

Scripts run (agent-playground `26ef58d`, `.claude/skills/monitor-season/scripts/`): `start.py`, `check.py`,
`dump.py`, `votes.py`, `relations.py`, `weeks.py`, `season_stats.py`, and `bin/analyze --game madhouse`,
`bin/calls`. Baseline: `seasons/2026-12-06-madhouse-production/` (game 1, plain, `g20261206-225326`). The other
Madhouse seasons in `seasons/` (2026-12-06 to 2026-12-08) used gemma and gemma+ seats only.
