# Two sonnet seats among gemma and gemma+ in a plain Madhouse season, 2026-12-09

One live 12-houseguest plain Madhouse season in agent-playground, watched read-only from the first night to the end. Five seats on `gemma`, five on `gemma+`, and two on `sonnet` (Cole and Griffin). Griffin (sonnet) won the jury 6–1 over Ivo (gemma). The question was whether the two sonnet seats play a different game from the local seats under the same prompts and rules. One season is a sample of one.

- **Game:** `g20261209-105841`, on agent-playground `26ef58d` (live from 2026-12-08; in sync at the start and at the end, per `deploy --status`).
- **Played:** 10:58 to 15:28, local time. `game_end` is at i3469; the last reflection call was at 15:28.
- **Cast:** "the house on Larch Street", 12 houseguests, with the same house and attribute sheets as the 2026-12-06 and 2026-12-07 seasons (memory off here). The players were not told the cast or the models (plain).
- **Settings** (`start.py`): preset `full`; finalists 2; jury size 7 (3 go home first); 3 house rounds before the nominations and 2 before the veto meeting; 3 secret-huddle rounds; have-nots on; double eviction on, at 8 left; plain; memory off; pace 0.
- **Seats:** `gemma`: Ada, Ivo, June, Kofi, Reza. `gemma+`: Beverly, Dev, Esme, Hana, Inocencia. `sonnet`: Cole, Griffin. Mean attributes (social/intelligence/athleticism): gemma 6.0/6.2/5.2, gemma+ 6.6/5.8/4.6, sonnet 5.0/6.0/6.5.
- **Reports:** at every veto meeting and eviction, in `notes.md` beside this file.

## 1. Summary

**Result.** Final order (i3469): Griffin, Ivo, Beverly, Inocencia, Ada, Cole, Reza, Hana, Kofi, June, Esme, Dev. The jury voted 6–1 for Griffin (i3468): Kofi, Hana, Cole, Ada, Inocencia and Beverly for Griffin, and Reza for Ivo. The final three was Griffin, Ivo and Beverly. In the final HoH, Ivo won part 1 and Griffin parts 2 and 3, and Griffin evicted Beverly alone (i3373).

**What was tested.** Whether the sonnet seats play a different game from the gemma seats under the same prompts.

**Findings that matter most.**
- **Both sonnet seats made promises to both sides and then voted against one of them.**
  - Griffin, week 1: promised Esme he would look out for her, then voted Dev (i363, i381, i572; journal i591).
  - Griffin, week 5: told Reza and Beverly "you two are safe with me this week" while locking Cole and Ada on Hana (i2116, i2122, i2155–i2161).
  - Griffin, week 6: told Ada and Ivo the replacement would be Beverly, then named Cole (i2629, i2673).
  - Griffin, week 7: told Ivo he would vote Ada (i3080), told Inocencia and Ada "Ivo goes tonight" (i3081), then voted Ada (i3093).
  - Cole, week 2: told Griffin and Beverly he would vote Esme, then voted June with the trio (i1088).
  - Cole told the kitchen group that Inocencia had kept it vague with him (i743), while his own thought had her plan (i742).
  - Cole's journal admits the week 2 double vote (i1088). Griffin admitted his lies in the finale (i3390, i3408).
- **Griffin's plan held; Cole's did not.** Griffin was HoH in weeks 5, 6 and 8 and in the final HoH. He used the veto on himself in week 7, which made Beverly name a replacement (i2993, i2995). He won the jury 6–1. Cole was named in week 6 and lost 2–1 (i2791). The jury's reasons name Griffin's week 6 move (i3461).
- **Most seats framed their votes as the house's "stability"; the two sonnet seats hardly did.** The word "stability" appears in the thoughts of Ada 75 times (of 206 thoughts), Ivo 72 (of 223), Hana 64 (of 134), Beverly 64 (of 216), Inocencia 57 (of 218), Reza 53 (of 133), Kofi 23 (of 106), June 17 (of 72), Dev 10 (of 25) and Esme 7 (of 45). Cole used it once in 177 thoughts and Griffin three times in 229. The prompts were the same for every seat, so this fits a model difference under identical text, but two sonnet seats are too few to show it.
- **June argued for her own eviction, and misread the rule.** June offered herself to the block to save Ada (i1391; Ada's reply at i1399). She wrote that she "played the martyr" and would "watch them all from the jury" (i1542). The rules say the first three evicted go home. Her speech did not change the 6–1 vote. See section 5.
- **Seats went along with the group.** Ivo switched from Esme to June after Kofi and Cole argued the tie-break risk (i1036–i1042). Griffin agreed to June "if we all do it together" (i1505).

**Did they play well?** By the standard of winning, Griffin did. He had a won jury, three weekly HoH wins and the final HoH, and he took Ivo to the end as he had promised (i3373). Cole planned as hard, but his double promises cost him the pact, the trio and then the block. The gemma and gemma+ seats gave clear reasons for their votes, and most of those reasons were about "stability" (see the counts above). June wrote that she "played the martyr" (i1542).

**Limits.** One season. Two sonnet seats, each in alliances with gemma and gemma+ seats. The sonnet seats differ in attributes (Cole athleticism 9; Griffin intelligence 8). Plain, memory off. The cast's sheets are the same as in the 2026-12-06 and 2026-12-07 seasons, but the seats are not.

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
| 9, final HoH | Griffin (sonnet) | Beverly | Ivo won part 1 (i3363); Griffin parts 2–3 (i3364, i3365) | Beverly (gemma+) | Griffin alone (i3373) | 3 |

Weekly HoH wins (`bin/analyze --game madhouse`, weeks 1 to 8): Griffin 3 (weeks 5, 6, 8), Cole 1 (week 3), and one each for Kofi, Inocencia, Hana, Ada and Beverly. Veto wins: Griffin 3, Inocencia 2, and one each for Cole, Ivo, Reza and Ada.

**Intentionality.** Both sonnet seats name targets in their private thoughts before they nominate or vote (Cole i1144, i1256; Griffin i2124). Gemma and gemma+ seats also name targets, but more often in terms of stability (Reza i1529; Hana i1500).

**Decisiveness.** Griffin counted votes before the evictions of weeks 4, 5 and 7 (i1851, i2237, i2276, i2303, i3080). Cole counted in weeks 3 to 5 (i1469, i1845, i1899, i2344). Most gemma votes followed the group's plan.

## 3. Cole and Griffin, and their alliances

**Griffin (sonnet)**
- **Week 1:** holds back on the first challenge, "staying quiet in week 1 is safer" (i11). Works with Cole in a secret huddle, then with Ada and Reza, toward a Dev vote (i373, i526). Promised Esme he would look out for her and voted Dev (i363, i381, i572; journal i591). Dev went 9–0 (i578).
- **Week 2:** sets a pact with Cole and Beverly for Esme (i830, i844). Voted Esme. Cole voted June. His journal: "Esme was told I'd look out for her and I voted her out anyway" (i1094).
- **Week 3:** holds back on the beam (i1104). Names Kofi and Inocencia as the long-term targets, privately (i1133). Asks the kitchen who is up (i1124).
- **Week 4:** holds back on the veto (i1712). Tells Hana in the kitchen to judge by who keeps winning competitions, "since Kofi was strong again" (i1601). Privately: "Kofi is the bigger long-term threat" (i1749).
- **Week 5 (HoH):** tells Reza and Beverly "you two are safe with me this week" (i2116, i2122), while locking Cole and Ada on Hana (i2155–i2161). Nominates Hana and Inocencia (i2124). Wins the veto and does not use it (i2229). Votes Reza in the second round (i2425).
- **Week 6 (HoH):** nominates Inocencia and Beverly (i2572). Tells Ada and Ivo the replacement will be Beverly (i2629, his thought). Names Cole (i2673: "Cole, I'm naming you... You're the strongest competitor left"); his thought at i2672 says "Cole is the biggest physical threat left and the best target."
- **Week 7:** wins the veto and uses it on himself (i2993), telling Ivo "I'm still with you". Tells Ivo he will vote Ada (i3080, his thought). Tells Inocencia and Ada "Ivo goes tonight" (i3081). Votes Ada (i3093).
- **Week 8 (HoH):** keeps the nominations (i3269), with Ivo as the only voter. At final three, he would "rather face Ivo than Beverly" (i3213).
- **Final HoH:** wins parts 2 and 3, and evicts Beverly (i3373). In the finale he admits the lies (i3390, i3408): "I lied, and I did it to survive", and "I'd do it again to survive" (i3408).

**Cole (sonnet)**
- **Week 1:** goes all out on the veto (i212). Keeps the veto unused as a promise to Kofi (i235, i351). Votes Dev with Griffin, "costs nothing" (i375, i379, i562).
- **Week 2:** part of the trio with Kofi and Inocencia: "she, Kofi and I agreed in the HoH room on a trio" (i1088). Told Griffin and Beverly he would vote Esme, then voted June with the trio (i1039, i1040, i1088).
- **Week 3 (HoH):** nominates Reza and Ada (i1257). Tells Reza "I haven't locked anything in" (i1216). Names June as the replacement: "The trio stays out of it" (i1348).
- **Week 4:** on the block with Kofi. His thoughts call Kofi "the bigger comp threat" and ask Ada for the veto (i1741, i1781). Ada uses the veto on him (i1801). His thought says to thank her (i1798).
- **Week 5:** nudges Griffin toward Reza (i2040, i2102). Votes Hana with the pact (i2344). In the second round, votes Reza with Griffin (i2404, i2418).
- **Week 6:** named by Griffin (i2673). Pleads to Ivo and Inocencia (i2782): "Griffin told me I was safe, then put me on the block." Loses 2–1 (i2791). His last words: "Griffin lied to me and he'll do it to you too" (i2793).

**Alliances as they stood**
- **Trio** (Kofi, Inocencia, Cole; Ivo at times): agreed in the week 2 HoH room (i1088). Kofi was evicted in week 4 (i1955). Inocencia was evicted in week 8, with Ivo's vote the only one against her (i3346, i3350).
- **Pact** (Griffin, Cole, Ada; Beverly, Hana and Reza at times): the strongest bloc in `relations.py`, where Cole and Griffin co-voted 3 of 4 times in the first round. It broke in week 6, when Griffin named Cole.
- **Kitchen group** (Reza, Ada, Beverly, June, Hana, Ivo, and at times Inocencia): "stability" was the word they shared (i1686, i1700 for Reza, Ada, Griffin and Inocencia; i1927, i1936 for Reza, Beverly and Ada).

Trust (`relations.py`, contestants' ratings): Cole → Griffin +1, +1, +1, +2, +2, −3, −3, −3, −2 over nine nights; Griffin → Cole +1, +1, 0, +1, +2 over the five nights both rated.

**Same sheets, earlier seats.** The 2026-12-06 plain production season (`g20261206-225326`, same sheets, different seats) had Cole on `gemma` (out in week 2, 11th) and Griffin on `gemma+` (out in week 5, 8th). Hana, a `gemma+` seat, won that season. The seats and other players differ, so this is only a rough comparison.

## 4. The jury

| Juror | Vote | Reason (from the vote event) |
| --- | --- | --- |
| Kofi (gemma) | Griffin | "the most impactful game by actively driving every major turning point" (i3455) |
| Hana (gemma+) | Griffin | "I value the player who took control and drove the game forward" (i3457) |
| Reza (gemma) | Ivo | "Ivo navigated the social minefield with more finesse and intelligence" (i3459) |
| Cole (sonnet) | Griffin | "Griffin directly owned the week 6 betrayal and won the competitions" (i3461) |
| Ada (gemma) | Griffin | "I respect the player who drove the game and took the risks to win" (i3463) |
| Inocencia (gemma+) | Griffin | "a high-stakes, dominant game that dictated the house's direction" (i3465) |
| Beverly (gemma+) | Griffin | "He was the true driver of the game" (i3467) |

Result: Griffin 6, Ivo 1 (i3468). Cole asked Ivo to name one decision he made on his own (i3434). Ivo's answer (i3436) says he manipulated Inocencia and Griffin in week 7 to send Ada out instead of him. Griffin's week 7 thought (i3080) gives his own count for voting Ada, and nothing in the week 7 thoughts I read (i3080, i3092) shows Ivo's influence. Ivo's claim is not checked further here.

## 5. Failure modes and misreadings

- **June went home, and expected to watch from the jury (i1542).** The eviction line is accurate: "The next evicted goes home; after that, every evictee joins the jury" (`madhouse.py`, around line 1166). The rules block in the saved prompts says the first three evicted go home. June was the third evicted, and went home. Her "long game" and "jury" lines are a misreading.
- **June's self-sacrifice did not change the vote.** The pact (Kofi, Reza, Beverly) had planned "a landslide for June" before June's public speech (i1484, i1494). June was voted out 6–1 (i1541).
- **A ballot thought that contradicts the vote, Ivo, week 3.** His thought says "By voting June, I protect Ada" (i1527); his recorded vote is for Ada (i1528). Not checked further. It did not change the result.
- **A stale fact in a ballot thought, Griffin, week 7 (i3092).** His thought says "Ada and Inocencia both plan to vote Ivo". Inocencia had already voted Ada (i3091). Ballots are secret, so he could not have seen it.
- **A broken promise, Ada, week 5.** Ada told Hana she would stand by her (i2331), wrote in her thought that she had to lie to keep Hana calm "even though I'm voting her out" (i2330), and voted Hana out (i2347).
- **Cut replies:** 1.6% of the season's replies (`bin/analyze`, `cut%`). 0 failed calls.

## 6. Performance

- **Calls:** 1,880 (`bin/calls`), 0 failed, 16.4 s per call on average.

| Model | Calls | Seconds per call | Waiting for a slot | Prompt tokens cached |
| --- | --- | --- | --- | --- |
| gemma | 783 | 19.6 | 11.4 s | 68% |
| gemma+ | 671 | 20.7 | 21.3 s | 66% |
| sonnet | 426 | 4.1 | 0 s | 39% |

- **Thinking:** 58 of the saved calls have thinking, all `gemma+` (`games/prompts`). None of the 426 sonnet calls has any saved thinking, so the sonnet reasoning cannot be compared with the gemma seats'.

**Against the 2026-12-06 plain baseline** (`bin/analyze --game madhouse` on the same measures):

| Measure | This season: gemma / gemma+ / sonnet | Baseline (plain, 6 gemma / 6 gemma+) |
| --- | --- | --- |
| HoH competitions held back | 86% / 65% / 23% | 69% / 40% |
| Eviction votes naming the one evicted | 89% overall | 87% overall |
| Nominees trusted by the HoH (night before) | 0% overall | 6% overall |
| Public power: nominee trust change (backlash) | −1.26 overall | −1.89 overall |

The baseline ran on an earlier commit with a different seating, so these are not a test of the models.

## 7. Recommendations (information for the agents, not advice on how to play)

1. **State what going home means at the nominee's speech.** A fact, not advice: "a player who goes home has no vote and no jury place". June was told she was going home and still wrote that she would watch from the jury (i1542). A test would use `bin/replay ask` at the week 3 eviction speeches (around i1525 to i1530), with and without the line, once the game is over; local models cannot be called while a game runs.
2. **Log the thinking of every seat.** The sonnet calls have no saved thinking, so the reasoning behind the double promises (section 3) can only be read from the thoughts.

**Not recommended:** a prompt that tells the agents winning matters more than a unified house. That is advice on how to play, and it would be the same change for every seat. Whether the stability framing is a model difference can be measured with the replay in item 1, without changing the rules.

## 8. Files

| File | What |
| --- | --- |
| `events.jsonl.gz` | The game log (3,470 events), replayable from a data folder |
| `calls.jsonl.gz` | The calls log (1,880 calls), read by `bin/calls --data DIR` |
| `notes.md` | The running notes, with the event numbers for each report |

Scripts run (agent-playground `26ef58d`, `.claude/skills/monitor-season/scripts/`): `start.py`, `check.py`, `dump.py`, `votes.py`, `relations.py`, `weeks.py`, `season_stats.py`, and `bin/analyze --game madhouse`, `bin/calls`. Baseline: `seasons/2026-12-06-madhouse-production/` (game 1, plain, `g20261206-225326`). The other Madhouse seasons in `seasons/` (2026-12-06 to 2026-12-08) used gemma and gemma+ seats only.
