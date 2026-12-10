# Two sonnet seats among gemma and gemma+ in a plain Madhouse season, 2026-12-09

One live 12-houseguest plain Madhouse season in agent-playground, watched read-only from the first night to the end. Five seats on `gemma`, five on `gemma+` and two on `sonnet` (June and Esme). June (sonnet) won 7–0. The question was how the sonnet seats compare with the gemma seats under the same prompts and rules, and what that means for game tweaks. One season is a sample of one. With two sonnet seats it is a sample of two.

- **Game:** `g20261209-230543`, on agent-playground `20970d8` (live, and in sync with `origin/main` at the end).
- **Played:** 23:05 on 2026-12-09 to about 04:07 on 2026-12-10 (local time). `game_end` is at i3469, at 18,128 s of game time. That includes a 54-minute usage-limit pause (i3388 to i3390, 14,549 s to 17,778 s).
- **Cast:** "the house on Larch Street", 12 houseguests. The same cast as the baseline season `g20261209-105841` (see `../sonnet-seats-plain-madhouse/README.md`), with the seats changed.
- **Settings** (`game_start`): preset `full`; 2 finalists; jury size 7 (the first 3 evictees go home); 3 house rounds before the nominations and 2 before the veto meeting; 3 secret-huddle rounds; have-nots on; double eviction at 8 left; plain; memory off; pace 0.
- **Seats:** `gemma`: Ada, Cole, Ivo, Kofi, Reza. `gemma+`: Beverly, Dev, Griffin, Hana, Inocencia. `sonnet`: Esme, June.
- **Mean attributes** (social / intelligence / athleticism, from the notes header): `gemma` 5.6 / 5.6 / 6.6; `gemma+` 6.0 / 6.6 / 4.8; `sonnet` 7.5 / 5.5 / 2.5.
- **Reports:** at every veto meeting and eviction, in `notes.md` beside this file.

## 1. Summary

**Result.** June (sonnet) won the jury 7–0 (i3468). Final order (i3469): June, Beverly (gemma+), Ivo (gemma), Esme (sonnet), Hana (gemma+), Reza (gemma), Griffin (gemma+), Kofi (gemma), Ada (gemma), Cole (gemma), Dev (gemma+), Inocencia (gemma+). The final three were June, Beverly and Ivo. The jury was Ada, Kofi, Griffin, Reza, Hana, Esme and Ivo.

**What was tested.** Whether the sonnet seats play a different game from the gemma seats under identical prompts.

**Findings that matter most.**

- **The sonnet seats almost never used the "stability" frame.** Counting thoughts and spoken lines that contain "stab" (stability, stable, stabilize), per seat (`\bstab`, case-insensitive, over `thought` and `say` events):

  | Seats | Lines with "stab" | Share |
  | --- | --- | --- |
  | gemma (5 seats) | 402 of 1,073 | 37.5% |
  | gemma+ (5 seats) | 366 of 991 | 36.9% |
  | sonnet (2 seats) | 10 of 766 | 1.3% |

  The baseline season gives the same split: gemma 408 of 1,184 (34.5%), gemma+ 301 of 1,017 (29.6%), sonnet 11 of 649 (1.7%). Gemma-seat lines often framed votes as keeping the house steady or predictable (Hana i3039, Ivo i3041, Beverly i3075). The sonnet seats framed votes as plans against named people. A juror noticed: Ivo's reason for voting June says she was "owning her ruthless decisions instead of hiding behind a mask of stability" (i3467). This is a difference in wording, not yet in results.

- **The sonnet seats placed higher than the gemma seats, over two games.** Pooled over the two games (`bin/analyze --game madhouse --by-model`, 4 sonnet seats, 10 gemma and 10 gemma+ seats):

  | Seats | Weekly HoH wins | Veto wins | Mean place | Games won | Votes with the house |
  | --- | --- | --- | --- | --- | --- |
  | sonnet (4) | 7 | 5 | 3.00 | 2 | 95.8% |
  | gemma (10) | 5 | 8 | 6.90 | 0 | 89.5% |
  | gemma+ (10) | 6 | 5 | 7.50 | 0 | 92.9% |

  The mean place of all 12 seats in a game is always 6.5, so 3.00 against 6.90 and 7.50 is a large gap. Both games had a sonnet winner. If the seats were equal, a sonnet seat would win one game in six (2 of 12 seats), and both games going to sonnet seats would be about 1 chance in 36. That is a rough check, not a test. The sonnet seats also differ in attributes from season to season (see Limits).

- **June told Esme she was not a target, then nominated her.** In the HoH room: "you're not my target, so don't worry" (i3189) and "I'm not coming after you" (i3193). Her thought at i3192 says "don't reveal the target." She nominated Esme at i3196. To Hana, in week 7: "I can't promise anything tonight" (i3062) and "I'm not going to promise anything" (i3066); she voted Hana out (i3093). In the finale she said: "Yes, I misled some of you. That was strategy, and I own it" (i3392), and to Esme: "I didn't keep my word to you in week 8" (i3444).

- **Beverly (gemma+) also broke a promise to Esme, and used the veto on herself with Esme's encouragement.** Esme urged the veto (i3269, i3270). Beverly's thought: "which perfectly aligns with the plan Esme and I discussed" (i3271). Beverly then cast the only vote, for Esme (i3343). Esme's reply: "you looked me in the eye and promised twice, then did the opposite" (i3346).

- **The rules text disagrees with the code about who votes, and a sonnet seat misread it.** The rules text says the eviction vote is "everyone else except the HoH" (`playground/games/madhouse_text.py:148`). The code (`madhouse.py`, `_voters`) and the README exclude the nominees too. At four left, June named Ivo as the replacement and told him "You're the only vote" (i3274). Her thought says Ivo is "the sole voter between himself and Esme" (i3273). The only voter was Beverly (i3344). Recommendation 1.

- **The run held up, with one pause.** At the finale a call for June hit the 5-hour usage limit (i3388). The game paused itself (i3389), resumed at its scheduled retry (i3390), and June's thought and statement followed (i3391, i3392). The monitor sent no control command.

**Did they play well?** June won the jury 7–0. She won two weekly HoH competitions (weeks 4 and 8), the final HoH and one veto (week 1). Esme (sonnet) was HoH in week 7 and went fourth. The gemma and gemma+ seats gave reasons for their votes, and several of those reasons were about stability (Hana i3039, Beverly i3075).

**Limits.**

- One season. The sonnet result is two seats in this season, and two more in the baseline.
- The seats differ in attributes. The sonnet seats here were low on athleticism (2.5, against 6.6 for gemma), and in the baseline they were high (Cole 9, Griffin 4 on athleticism; the baseline's sonnet mean was 6.5). Competitions weight attributes, so seat and sheet are mixed up with model.
- Plain games, memory off. Results for in-character games or with memory may differ.
- The sonnet seats' moves depend on the other seats' choices, which this design did not control.

## 2. The season

### Night by night

Each row is one week. Tallies and the eviction are from the copied log (`eviction_result`, `eliminated`, `veto_meeting`, `nominations`).

| Week | HoH (model) | Nominated (model) | Veto | Out (model) | Votes to evict | Place |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Hana (gemma+) | Ada (gemma), Inocencia (gemma+) | June (sonnet) won, not used (i317) | Inocencia (gemma+), home | 7–2 (i542) | 12 |
| 2 | Cole (gemma) | Griffin (gemma+), Dev (gemma+) | Cole, not used (i837) | Dev (gemma+), home | 8–0 (i1056) | 11 |
| 3 | Hana (gemma+) | Kofi (gemma), Cole (gemma) | Cole used on Kofi (i1311); Ada named (i1313) | Cole (gemma), home | 7–0 (i1514) | 10 |
| 4 | June (sonnet) | Kofi (gemma), Beverly (gemma+) | Kofi used on himself (i1775); Ada named (i1777) | Ada (gemma), jury | 6–0 (i1957) | 9 |
| 5 | Griffin (gemma+) | Kofi (gemma), Beverly (gemma+) | Griffin, not used (i2232) | Kofi (gemma), jury | 5–0 (i2378) | 8 |
| 5, double | Reza (gemma) | Griffin (gemma+), Esme (sonnet) | Reza, not used (i2411) | Griffin (gemma+), jury | 4–0 (i2465) | 7 |
| 6 | Ivo (gemma) | Beverly (gemma+), Reza (gemma) | Hana (gemma+), not used (i2702) | Reza (gemma), jury | 3–0 (i2811) | 6 |
| 7 | Esme (sonnet) | Hana (gemma+), Beverly (gemma+) | Ivo (gemma), not used (i3005) | Hana (gemma+), jury | 2–0 (i3094) | 5 |
| 8 | June (sonnet) | Esme (sonnet), Beverly (gemma+) | Beverly (gemma+) used on herself (i3272); Ivo named (i3274) | Esme (sonnet), jury | 1–0 (i3344, Beverly the only voter) | 4 |
| 9, final three | June (sonnet), final HoH (Ivo won part 1, i3360; June won parts 2 and 3, i3361 and i3362) | — | — | Ivo (gemma), jury | June alone (i3370) | 3 |

The double eviction is week 5's second round (`double_at` 8). In weeks 1 to 8 the tallies add up to the houseguests left minus the HoH and the two nominees (nine voters in week 1, one in week 8). The rules text's error (see Summary) concerns who votes, not the count.

### Sonnet seats

- **June** (sonnet): HoH in weeks 4 and 8, and the final HoH; veto won in week 1 (not used). She named the target in private before both of her nominations (week 4, i1670; week 8, i3195). Her thoughts name the target (i3135 "Plan: evict Esme this week"; i3166 "Plan is Esme out with Beverly as pawn"; i3195 "Plan holds: nominate Esme and Beverly"). What she said to others differed from her plan in the same week:
  - To Ivo (week 7): "if either of us gets power next week, we talk to each other first" (i3022). In week 8 she told Ivo "Esme and Beverly go up, and you and I vote Esme" (i3136). Her thought from i3184 says "I've already told Ivo and Beverly it's Esme."
  - To Beverly (week 8): "Esme's the target, and I'm not hiding that from you" (i3171) and "vote Esme... you're safe with me" (i3335). Her aside says "Don't tell Ivo or Esme we talked" (i3335).
  - To Esme (week 8, private): "you're not my target" (i3189), "I'm not coming after you" (i3193). Her plan at i3195: "Ivo and Beverly both promised to vote Esme, so she goes 2-0."
  - Her thought at i3326 said "Redirect firmly: Ivo's manipulation story is why she should vote Esme," after Beverly had said she would vote Ivo out (i3325).
- **Esme** (sonnet): HoH in week 7, nominated Hana and Beverly (i2929; her week 7 plan at i2928 "Ivo and June both agreed to vote Hana out"). In week 8, Esme pushed for Ivo: "Put him up with Beverly, and I'll vote Ivo out" (i3183). She was nominated anyway. Her thought at i3345 says "Beverly lied to me twice and chose Ivo's side." Her closing line (i3346) names June's control: "June, remember who really controls the votes."

The two sonnet seats together had 10 lines with "stab" out of 766 (see Summary).

### Who went with whom

From `relations.py` (shared scenes and first-round co-votes):

- June and Ivo co-voted 6 of 6 times (camp 17, huddle 7). Ivo and Esme 5 of 5 (camp 18, huddle 6). June and Esme 5 of 5 (camp 19, huddle 8).
- June and Esme shared 19 camp scenes and 8 huddles, the most of any pair.
- Mutual trust: June and Esme's mean was +1.6 over 7 nights, the third-highest pair (`relations.py`). Kofi and Cole (+2.5 over 2 nights) and Ivo and Dev (+2.0 over 1 night) were higher.

### Vote power and cohesion

- Votes with the house (the share of eviction votes that named the one evicted, from `bin/analyze`), this season: sonnet (2 seats) 100%, gemma (5) 94.4%, gemma+ (5) 92.9%.
- The week 7 ballots: June voted Hana (i3093) and wrote "Ivo has pledged Hana too, so voting Hana keeps me on the winning side" (i3092). Ivo wrote, "The plan is executed perfectly" (i3090).

### Intentionality and decisiveness

- The sonnet seats named targets in private before their nominations (above). June told Esme in private "I'm still deciding" and "I'm not ready to say more" (i3185, i3193).
- The gemma and gemma+ seats named targets too, but more often in stability terms. Hana (gemma+): "I think it's best if the house stays predictable" (i3039). Ivo (gemma): "sticking to what Esme has laid out seems like the safest way to keep things steady for everyone" (i3041). Beverly (gemma+): "If you vote for me, it keeps everything quiet and predictable" (i3075).

### Beverly's veto, and the replacement

Beverly (gemma+) won the week 8 veto and used it on herself (i3272). Her thought before it: "If I do, June is forced to name Ivo, which perfectly aligns with the plan Esme and I discussed" (i3271). Esme had asked her to use it (i3270). June named Ivo (i3274): "Ivo, I'm naming you because the rules leave me no one else... You're the only vote." Ivo's thought calls it "June's technicality" (i3340), and his public line says June "was forced to put me up by the rules" (i3341). The eviction result says Beverly was the only voter (i3344).

### The jury game

- Finalist statements: Beverly first (i3387), then June (i3392).
- Juror questions: each of the seven jurors asked two (14 in all, `season_stats.py`): Ada i3394 and i3422; Kofi i3398 and i3426; Griffin i3402 and i3430; Reza i3406 and i3434; Hana i3410 and i3438; Esme i3414 and i3442; Ivo i3418 and i3446.
- June's answer to Esme: "I didn't keep my word to you in week 8, and I won't dodge that" (i3444). Beverly's answer to Esme: "I made a choice between a promise and my survival... that meant making a betrayal" (i3416).
- The jury voted 7–0 for June (i3455 to i3467). Each reason names June's control and competition wins against Beverly's survival. Esme: "June drove the game, won the key competitions, and owned her deception, while Beverly broke her word to me twice" (i3465). Ivo: "instead of hiding behind a mask of stability" (i3467).

### Idols

None. Madhouse has no idols. `idols.py` refuses Madhouse logs and was not run.

### Failure modes

- **The rules text** (above): `madhouse_text.py:148` contradicts the code. June's thought (i3273) and replacement line (i3274) treat Ivo as a voter, which is how the rules text reads.
- **A cut thought:** Beverly's ballot thought (i3342) is at the display limit. Its `thinking` field (the reasoning before the ballot) names all three promises. Read both before quoting.
- **One reply over budget:** one sonnet veto reply used 420 tokens against a budget of 363 (116%, `season_stats.py`). This was not checked against the log to see whether it was cut.
- **Usage-limit pause:** June's finale call failed at the 5-hour limit (i3388). The game paused (i3389) and resumed at its retry time (i3390). June's thought and statement followed after the pause (i3391, i3392).

### The models compared

- `bin/analyze --game madhouse --players`, this season: June (sonnet) HoH wins 2, veto wins 1, place 1. Esme (sonnet) HoH wins 1, place 4. Gemma and gemma+ seats: place 7.20 and 7.40 on average. Mean per seat across the two games is in Summary.

## 3. Performance

From `bin/calls` and `season_stats.py` on the copied logs:

| | |
| --- | --- |
| Calls in the calls log | 1,870 (1,857 in `game_end`'s usage, which leaves out the 12 reflection calls) |
| Failed calls | 1 (June, the finale, usage limit, i3388) |
| Seconds per call | 15.3 on average |
| Prompt tokens from the cache | 58% |
| Largest reply share of its budget | 116% (sonnet veto, 420 of 363 tokens) |
| Thinking (gemma+ tuned seats) | 59 decisions thought, 187 picked without thinking; 2,744 s of extra model time against the plain seats (0.76 h) |
| Wall time | 23:05 to about 04:07; 54-minute pause |

Calls against the estimate: not checked. The estimate endpoint is a POST route and the monitor was read-only.

## 4. Recommendations

Information for agents, not advice on how to play. Ordered by value.

1. **Bug fix: the rules text says the nominees vote.** `madhouse_text.py:148` says "everyone else except the HoH votes", and the code (`madhouse.py`, `_voters`, line 736) and the README exclude the nominees. Evidence: i3273 and i3274 (June takes Ivo to be a voter), i3344 (the only vote was Beverly's). Fix: say "everyone except the HoH and the two nominees". This changes a prompt, so `tests/prompts.sha256` needs updating (`bin/prompts --update`). Measure: `bin/replay ask --at i3273` with the corrected text, on this game, and the rate at which replacement speeches name the nominee as a voter in the next season.
2. **Monitoring: count the stability frame.** `intent.py`'s default stock list does not include "stab". A narrower count ("stabilit") gave 340 of 1,073 for gemma (31.7%), against 37.5% with `\bstab`, because it misses "stable". Add one regex to `intent.py` and state it in each write-up, so seasons compare.
3. **Experiment: separate model from seat.** The two-sonnet-seat design cannot separate model from attributes. Run three more plain Madhouse games on the same cast, with the seats rotated so that each sheet is played by sonnet in one game and by gemma in another. Measure place, wins, the stability rate and rules misreads.
4. **Not recommended.** Telling the gemma or gemma+ seats to avoid "stability" (that is advice on how to play). Changing the sonnet seats' prompts. Changing the server or the pause rules: the game resumed on its own after the usage limit and the log shows no lost turn.

**What it means for game tweaks.** On this evidence, a tweak to balance sonnet against gemma is not supported. Two games and four sonnet seats cannot separate model from attributes or seat. The only change this season supports is the rules text fix (1). The stability frame is a real difference between the models, and it is a fact about play, not a balance problem.

## 5. Files

| File | What |
| --- | --- |
| `events.jsonl.gz` | The game log (3,482 events), replayable from a data folder |
| `calls.jsonl.gz` | The calls log (1,870 lines), read by `bin/calls --data DIR` |
| `notes.md` | The running notes, one section per report point |

Scripts used, from agent-playground at `20970d8`: `start.py`, `wait.py`, `check.py`, `dump.py`, `votes.py`, `weeks.py`, `relations.py`, `intent.py`, `season_stats.py`; `bin/analyze`, `bin/calls`, `bin/idle-check`. `idols.py` was not run (it refuses Madhouse logs).

## Before it was committed

1. **Figures re-run from the copied logs** (rebuilt into a scratch data folder from `events.jsonl.gz` and `calls.jsonl.gz`, both seasons): the pooled `bin/analyze` table matches the live run; the stability counts, `bin/calls` and `season_stats.py` match.
2. **Quotes re-read at their event numbers** from the copied log: the quotes in Summary, the night-by-night table and the sonnet and jury sections. Two thought numbers were corrected: week 7's plan is at i2928 (`weeks.py` prints i2929, the event after the thought), and the week 8 veto thought at i3271.
3. **"Only" and "none" claims:** the eviction voter count (i3344 only voter; week 8). The stability counts are counts, not "none".
4. **Compared with earlier seasons:** `g20261209-105841` (the sonnet-seats baseline, same cast, plain, memory off, full preset). Its figures are its own README's, checked against its copied log for the result (Griffin 6–1) and the stability split.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
