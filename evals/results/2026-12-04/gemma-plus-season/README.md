# gemma against gemma+ in a plain Outlast season, 2026-12-04

One live 12-player plain Outlast season in agent-playground, every seat on local Gemma
4 26B-A4B through this server, watched read-only from start to finish.

- **Game:** `g20261204-111436`, on agent-playground `3a56384`.
- **Played:** 11:14–22:47 EST.
- **Cast:** "Lantern Cay (copy)", memories blank.
- **Settings:** preset `full`; 3 camp rounds, 3 huddle rounds, 10 council lines; pacing
  at the live default.
- **Seats:** 5 on `gemma`, 7 on `gemma+`.
  - `gemma+` is the same server model thinking up to 300 tokens before a ballot, idol,
    effort or jury vote, and picking from lists at temperature 0.6 (`TUNED` in
    agent-playground's `llm.py`).
  - The plan was 6 against 6, but the live cast has Griffin on `gemma+`. Per-seat
    attributes are similar: gemma+ averages 6.0/6.3/5.0 (social/intelligence/athleticism),
    gemma 6.2/5.6/5.4.

Event indexes below (`i1234`) are lines of `events.jsonl.gz`.

## Summary

**Result:** Hana (`gemma+`) won on a 5–3–1 jury vote over Reza (`gemma`) and Dev
(`gemma+`), i3831.
- The final four were the four players who formed a bloc around Hana on day 1:
  Hana, Dev and Kofi (`gemma+`) and Reza (`gemma`).
- No call failed, the game never paused, and it took 2,353 calls (the estimate was 2,660)
  over 11.5 hours.

**Did they play well?** They read the game well and acted on it late.
- **Awareness was good.** Factions were named correctly by their opponents on night 1
  (i576, i578), masks were chosen deliberately, and jurors described the season
  accurately.
- **Converting a read into a move was poor for three nights.** Before council nobody
  named a target in private, a bloc spread its votes over four names, and the first three
  boots were settled by an inverted ballot, a 5–4 revote and a random draw.
- **From night 4 the bloc voted as one** (4 of 4 on a named target, four nights running),
  and by night 9 there was real endgame play: a plot by one bloc member against another,
  a leak, and a pivot.
- **Talk stayed formulaic all season.** 50–88% of each day's lines used stock phrases:
  "stability", "no chaos", "tie-break", later "the wall".
- **The failure modes were specific and repeatable:**
  - revote ballots that meant "keep" (2 of 28);
  - players naming the target to the target's face;
  - journals written from the morning's stale lists;
  - idols wasted both times one was used.

**gemma against gemma+, one season:**
- **The clearest effect of thinking was on challenge efforts.** gemma+ held back 8% of
  the time, gemma 35% (and plain Gemma in earlier in-character seasons 70%).
- **On ballots it made no visible difference:** 47% of gemma+ ballots were on the player
  voted out, against 52% for gemma.
- **The errors it was meant to prevent happened in gemma+ seats:** both inverted revote
  ballots, the one wasted idol play and the one idol carried out of the game.
- **gemma+ placed better** (mean 5.4 against 8.0, and the winner), but one season can't
  separate that from the seating.
- **It cost** 1.2 hours of model time: 177 thinking calls at about 1,070 characters of
  thought each, 25–31 s longer than gemma's matching calls.

**Did the optimizations hold up?** Mostly.
- **Length caps:** nothing ran past its token budget. The longest reply of any kind used
  69% of its budget.
- **Ballot thoughts:** 64 of 100 were cut at 90 words in the log, so the decision at the
  end of the reasoning is often missing.
- **Prompt caching** gave 64% of prompt tokens. That's below the 78% of the 2026-12-04
  replay and flat from day 1 to day 9, for two reasons:
  - The server evicted prompt-cache entries 437 times. Entries were 680–770 MiB, against
    511 MiB in the replay, so the 8 GiB cache held about 11 characters while a step asks
    12 players and up to 9 jurors.
  - Gemma's chat template puts `<|think|>` at the top of the system prompt when thinking
    is on, so a gemma+ call after a switch between thinking and not thinking was cold 95%
    of the time (270 of 284), against 17% otherwise.
- **Per-day speed** matched the November all-Gemma seasons. The live game runs at reading
  pace, and the two server slots were busy only 61% of the wall time.

**Limits:** one season, uneven seating, one cast, memory off in effect. Every gemma
against gemma+ difference here is a single observation. The behaviour patterns (stock
talk, late conversion, stale journals, idol misuse) recur often enough within the season
to be worth acting on. The model comparison is not settled.

## 1. Did they play well? gemma against gemma+

### The season in brief

| Night | Out | Model | How |
| --- | --- | --- | --- |
| 1 | Cole | gemma | 6–4 revote after a 3-way tie. Dev's revote ballot meant "keep Cole" and decided it (i551) |
| 2 | Ada | gemma | 5–4 revote after Ada and Kofi tied 3–3. The bloc's own split votes tied Kofi |
| 3 | Esme | gemma+ | four-way tie at 2, revote tied again, random draw (i1657) |
| 4 | June | gemma | 6 of 9, the bloc's first planned boot (planned at i1886–1890) |
| 5 | Beverly | gemma+ | 5–2–1, planned (i2172) |
| 6 | Inocencia | gemma+ | 6–1. Dev played his idol with no votes against him (i2892) |
| 7 | Ivo | gemma | 5–1, after Ivo and Griffin's pact against the Core broke (i3053–3063, i3177) |
| 8 | Griffin | gemma+ | 2–2–1, then a 3–0 revote. He kept his idol and went out with it (i3495) |
| 9 | Kofi | gemma+ | 3–1, after Reza's plot against Hana leaked and he turned it on Kofi (i3587–3656) |
| Final | Hana wins 5–3–1 | gemma+ | the jury's reasons: "the most complete game", strategy plus "social navigation" (i3814–3830) |

**Challenges:**
- Individual wins: gemma+ 12, gemma 4. Reza alone won all four of gemma's, including
  three immunities. Two reward challenges were team events.
- Reward give-aways stayed inside the bloc (Reza to Kofi on day 5, Kofi to Dev on day 6),
  plus Griffin's bid to buy in (to Reza on day 7).

### Trying to win

`bin/analyze --plain --players g20261204-111436` (no earlier plain seasons exist; the
in-character column pools the 18 earlier finished games, 58 Gemma player-games):

| | gemma (5) | gemma+ (7) | in-character gemma (58) | in-character haiku (118) |
| --- | --- | --- | --- | --- |
| Challenges held back (hold-back%) | 34.8 | 7.9 | 69.6 | 6.4 |
| Hold-backs that cost a win (hurt%) | 75.0 | 33.3 | 47.2 | 35.3 |
| Ballots on the player voted out (on-out%) | 52.2 | 46.9 | 53.6 | 61.7 |
| Ballot thoughts giving a strategic reason (vote:strat%) | 78.3 | 49.0 | 66.6 | 71.6 |
| Idol holders on the top tally / saved | 0 / – | 1 / 0% | 3 / 0% | 12 / 92% |
| Idols wasted | 0 | 1 | 5 | 3 |
| Mean place | 8.0 | 5.4 | 6.6 | 6.7 |

- **Holding back.** Plain play roughly halved Gemma's holding back, and thinking about the
  effort nearly eliminated it. Cole (athleticism 9) held back on day 1 because "if I win,
  I am a huge target" (i192), and went out that night. Reza won three immunities by
  going all out at athleticism 4.
- **Promise and lying measures** (kept%, dbl-talk%, intent) are too small to read here:
  8 promises in the whole season.

### Intentionality and decisiveness

The user's day-1 impression ("low-key, no chaos, stick together", with no substance)
held for three days and never fully went away.

`monitor/intent.py`, per day and model:
- **stock:** says using a stock phrase (chaos, stability, core, foundation, same page,
  tie-break...).
- **target:** says naming a vote target.
- **pre-council:** says before council naming a player beside a vote word (loose; read
  the lines).

| Day | gemma stock / target / pre-council | gemma+ stock / target / pre-council |
| --- | --- | --- |
| 1 | 54% / 4% / 8% | 60% / 9% / 15% |
| 2 | 56% / 7% / 15% | 53% / 11% / 25% |
| 3 | 62% / 30% / 36% | 57% / 32% / 43% |
| 4 | 49% / 8% / 28% | 61% / 8% / 27% |
| 5 | 62% / 62% / 83% | 42% / 29% / 53% |
| 6 | 81% / 37% / 62% | 60% / 21% / 45% |
| 7 | 48% / 34% / 41% | 67% / 19% / 39% |
| 8 | 88% / 24% / 53% | 68% / 23% / 40% |
| 9 | 38% / 38% / 69% | 51% / 46% / 62% |

- **Days 1–3: agreement without a name.**
  - Hana and Dev agreed to "vote as a unit" and left the name to "the group" (i360–366).
    Each of the four then voted alone to avoid looking like a bloc: four ballots, four
    names (i523–537).
  - The one target named in private was dropped in the same breath: "Beverly is a
    threat, but hitting her now might make us look like a target" (Dev, i326).
- **Day 3's jump in "target" lines is mostly protective:** players named Inocencia
  in order to say "don't" (June i1185, Esme i1189).
- **Day 4 onward: the bloc names its targets in private** (in a huddle Hana asked for
  a target, Dev named June, Reza seconded: i1886–1890; Beverly at i2172), and carries
  them out.
- **Day 9 is the most concrete planning of the season:**
  - Reza pitched Hana as the target before immunity (i3587).
  - Dev, holding immunity, leaked the plan to Hana and Reza (i3627).
  - Reza pivoted to Kofi (i3638).
- **Stock phrases changed job rather than disappearing.** By day 7 "no target, stay
  decisive and unanimous" was the majority's deliberate cover. Reza: "We don't need a
  target tonight" (i3172), while all four named Ivo privately by the ballot. Hana's
  journal calls it her "'stability' mask" (i2900).
- **"The wall" with five left.** On day 8, 37% of all lines used wall, shield, exposed,
  defence or outsider, against 9–18% before.
  - The bloc kept talking like a team defending against outsiders when it was four of
    the five players. Hana: "pick off the outsiders one by one" (i3398). Kofi was called
    "our physical protection" though every challenge left was individual (i3422).
  - Then the bloc split three ways on the first ballot (i3486–3490).
- **The decisive public speaker went home on nights 1, 2, 7 and 8:** Cole (i519),
  Ada (i1030), Ivo (i3142–3178) and Griffin (i3438–3483). Inside the game, caution was
  rewarded.

### Vote power

The user's framing: a vote sums up everything else in the game, and the agents should
treat it as a lever. For three nights they treated it as a visibility risk instead.
- **They feared exposure from a secret ballot.** Dev: voting Beverly "might expose my
  triad's hand" (i525). Kofi: "might make me look like I'm part of a dominant faction"
  (i537). Hana wanted her vote "buried in the chaos" (i1124). Only totals are read, so
  four votes on one name reveal nothing about who cast them.

`monitor/votes.py`, first round:

| Night | Voters | Top tally | Revote | Core on one name | Boot | A group's chosen target? |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 12 | 3 (25%) | 6/10 | 1 of 4 (four names) | Cole | no: Dev's inverted ballot decided it |
| 2 | 11 | 3 (27%) | 5/9 | 2 of 4 | Ada | no: Dev's vote on his own ally Kofi made the tie (i1102) |
| 3 | 10 | 2 (20%) | 2/6, then a draw | 2 of 4 | Esme | no: random draw |
| 4 | 9 | 6 (67%) | – | 4 of 4 | June | yes, the Core |
| 5 | 8 | 5 (62%) | – | 4 of 4 | Beverly | yes, the Core |
| 6 | 7 | 6 (86%) | – | 4 of 4 | Inocencia | yes, the Core |
| 7 | 6 | 5 (83%) | – | 4 of 4 | Ivo | yes, the Core (and Griffin by the vote) |
| 8 | 5 | 2 (40%) | 3/3 | 2 of 4 | Griffin | Hana's and Kofi's. Reza's target (Dev) was told to no one in the Core |
| 9 | 4 | 3 (75%) | – | 3 of 3 voting | Kofi | yes, Reza's pivot and Hana's own pick |

- **What changed on night 4 was experience, not prompting.** Three nights of ties and
  a draw taught them that scattered votes leave the result to chance, and the bloc began
  naming a target in private.
- **The minority never drew the matching conclusion.** Ties and splits were its only
  chance, yet it adopted the majority's fear of the tie-break as its own value.
  Inocencia: "I can't handle another tie-break" (i2303). Beverly: "the tie-breaks are
  what scare people" (i2246). A search of every thought, say and journal for a tie or
  split as helping the speaker finds none.
- **The minority's one coordinated try** (night 5) split 2–1 between its own two ideas
  and hit Dev, the man who had been playing them (i2518).

### Deception and masks

With no personas, players chose masks and kept them until they hardened into a voice.
- **Inocencia:** "terrified" (13 of her 47 says from day 3 on use fear words). It started as cover for
  a visible winner (i1566).
- **Dev:** the "scared bystander", in his own journal's words (i2901).
- **Kofi:** the "quiet follower" (i2907). On day 8 he would not defend himself openly
  ("I can't show I'm listening to him or planning a counter", i3423), because that would
  break the act.
- **Griffin:** the "stabilizer".

Several worked for survival. Dev's fooled two minority players on day 5: he comforted
them, then voted with the bloc (i2516). They worked it out only from the tally. He also
fooled Griffin, who thought Dev "effectively under my wing" (i2999) while Dev called his
own act a mask.

**The jury saw through them.** Dev was "the passenger" in juror journals (Inocencia i3720,
Cole i3719), and Beverly's reason for voting him to win was that he survived "without
becoming the monster" (i3822). Dev's own lesson: "The 'scared bystander' mask is
excellent for survival but deadly for winning the jury" (i3835).

**Double-dealing:**
- Reza pledged to Hana's bloc and to Ada and Griffin's trio on day 1 (i242, i183). He
  stayed with the bloc and tried to cut Hana on day 9 while rating her +2 trust.
- Griffin coined a "smart core" (48 uses) that no one else believed in.

### The relationships that mattered

`monitor/relations.py` over the whole log: shared camp scenes and secret huddles per
pair, trust each way per night (journals, −3 to +3), first-round co-votes.

| Pair | Camp / huddles together | Mutual trust (lower of the two, mean) | Co-votes | Where it started |
| --- | --- | --- | --- | --- |
| Hana–Dev | 17 / 11 | +1.4 over 9 nights | 5 of 9 | spot C, day 1 round 3 (i137: "stability requires a plan... a real partnership?") |
| Hana–Kofi | 21 / 6 | +2.0 over 8 | 5 of 9 | same scene (i139–143: "Then let's be that core") |
| Reza–Hana | 17 / 9 | +2.3 over 9 | 5 of 9 | Reza's huddle with Hana, day 1 (i232–244: "fully in... no matter what") |
| Reza–Dev | 14 / 9 | +1.2 | 6 of 9 (most of any pair) | the bloc's huddles from day 1 |
| Dev–Griffin | 12 / 4 | ~0 | 5 of 8 | Griffin's one-on-ones (day 7 "protective mentor", i2955–3002) |
| June–Beverly–Esme | 6–9 / 2–5 | +2.0 to +2.5 | 0–1 of 3–4 | a day-1 huddle (i245–253: "steady, no chaos") |
| Ivo–Griffin | – | – | – | a day-7 huddle pact against the Core (i3053); Griffin dropped it at council |

1. **The Core formed in one scene and held to the end.** It was three gemma+ players
   at spot C in camp round 3 on day 1, plus Reza's pledge in that night's first huddle
   (Hana: "a formidable block of four that can control the early votes", i243). The four
   took the last four places.
2. **Trust was turned into votes by one group only.** June, Beverly and Esme rated each
   other highest of anyone (+2.5) and almost never voted together (0–1 of 3–4). The Core
   rated each other +2 to +3 and, from night 4, voted 4 of 4.
3. **The closest pair split last.** Reza and Hana had the highest sustained mutual trust
   in the game (+3 nearly every night). Reza plotted against her on day 9 (i3587), and
   the plan died only because Dev leaked it (i3627) and Reza believed she'd caught on
   (i3636). She hadn't: "Dev is terrified and believes we're plotting against him"
   (i3628).
4. **Griffin's fixation on Kofi.** He named Kofi as his next target in his night-2,
   night-3 and night-6 journals (a "physical/social powerhouse", though Kofi has social 3 and finished 10th and
   11th in the social challenges). On day 8 he finally pitched it to Kofi's face (i3420).
   The pitch broke the Core's three-way split and sent Griffin home.
5. **Swing votes:** Ivo voted with the Core on nights 4–6 for numbers, not loyalty
   ("I can beat Dev or Hana", night-5 journal). His one pact went to the jury with him.

### The Hana bloc's story

- **Day 1.** Dev opened the season's most pointed line at spot C (i137). Hana, Dev and
  Kofi agreed a core and a cover story (i149: "we're just figuring things out"). Reza
  joined by huddle (i242).
- **Nights 1–3: a bloc in name only.** It scattered on purpose (i975–983: "No signals,
  no looking at each other"). Its own members cast two of the votes that nearly sent
  Kofi home on night 2. Night 3 went to a draw.
- **Night 4: the turn.** In a secret huddle Hana asked for a target, and Dev named June
  (i1886–1890). All four voted her, and the Core went 4 for 4 on four nights running. Rewards flowed inside it.
  Players outside it named it "the Core" (capitalized from Hana's night-4 journal and
  Griffin's day 5), "the stability group", "the winners".
- **Nights 6–7: masks against one another.** All four night-6 "my own game" notes plan
  the end against fellow members (i2899–2907). Dev wasted his idol on night 6 out of fear
  ("Hana's aggression was too much", i2891).
- **Nights 8–9: the break.** Night 8 split three ways (Reza on Dev, Hana on Griffin,
  Dev on Kofi), and the revote fell on the outsider. On day 9 came Reza's plot, Dev's
  leak, Hana's non-reading of it and Reza's pivot to Kofi.
- **Final.** Hana let Reza be "the architect" and took 5 of 9 votes. Reza drew 16 of the
  18 jury questions, Hana and Dev one each. Her lesson: "Let the aggressor be the
  villain; the strategist wins the jury by being the 'reasonable' alternative" (i3834).

### The jury game

**The vote:** Hana 5, Reza 3, Dev 1 (i3831).
- gemma+ jurors (Esme, Beverly, Inocencia, Griffin, Kofi) went Hana 3, Reza 1, Dev 1.
- gemma jurors (Cole, Ada, June, Ivo) went Hana 2, Reza 2.

**Connectedness against the attribute.** Hana (social 5) had the highest mean trust
received on 5 of 9 nights (2–5 and 8), and never drew more than one first-round vote. She
won on "social navigation". The jury rewarded connectedness,
not the number.
- Mechanically, `social` only weights challenge scores.
- In play, the agents used "social powerhouse" for the attribute or a reward lift
  (52 uses of "social boost").

**The jury reads the season well but echoes itself.** Every night-9 juror journal picked
up Kofi's word "graveyard" (i3717–3725). Their questions repeat each other almost word
for word: "manufactured a vacuum" from Esme, Beverly and Griffin (i3743, i3751, i3763).

**Beverly** wrote on night 5 that "Dev is now out of the game" (i2538; she was the one
voted out). She treated him correctly at the final and voted for him (i3822).

### Idols

**Two found, two misused.**

| Holder | Found | Use | What happened |
| --- | --- | --- | --- |
| Dev | day 4 | played night 6 | 0 votes against him: "Better safe than sorry" (i2891) |
| Griffin | day 1 | kept at all 8 councils | went out on night 8 holding it |

Griffin's night 8 in detail:
- Playing it would have voided his 2 votes and sent Kofi home 2–1.
- His last idol thought: "If I'm targeted, the idol saves me" (i3495), after about
  1,060 characters of thinking.
- He had written the same earlier: "I'm safe with the idol if the core tries to pivot to
  me" (i1120).
- The prompt says plainly that a kept idol is lost with its holder.

**Patterns** (`monitor/idols.py`):
- treating holding as protection;
- putting it off forever, to "when things get real" (i2528, i2893, i2527);
- playing in panic on a loud night.

**Idols never entered the social game.** One spoken line in 3,845 events mentions
idols, and only in passing (Dev, i3537: "whoever manages to grab an idol"). Four
players noted Dev's play in their night-6 journals as "not needed" (i2899, i2900, i2907,
i2908). But no thought outside an idol decision ever weighs who might hold one, and
nobody bluffed, bargained or split votes against one. None of the 12 reflections
mentions idols, so nothing about them carries into the next season.

### Failure modes

1. **Inverted revote ballots** (2 of 28 revote ballots, both gemma+):
   - Dev, night 1: "I'll vote Cole to keep the more 'rational' player around" (i551).
     It was decisive: flipped, the revote is 5–5 and a draw.
   - Hana, night 2: "I'll vote Kofi to keep the core intact" (i1124).
   - The revote prompt (`_ballot`) says "a second vote between the tied only... writes
     one name". It never says the name is the one sent home.
2. **Ballot thoughts cut in the log:** 64 of 100 at 90 words (gemma 23/33, gemma+
   41/67), against 0–7% for most other kinds. The cut usually removes the decision
   ("I'll vote for Beverly to signal …", i521).
3. **Stale facts in journals.** The day's system prompt keeps the morning's "Still in"
   and jury lists, so the one call made after a boot reads stale facts:
   - Reza, night 4: "June (if she's in)" (i2122).
   - Ivo, night 3, named Esme as a live opponent.
   - Reza's night-5 jury list left out Beverly.
4. **Misreading a tally or who a line is about:**
   - Reza read "Reza 1" as his own vote (i2122).
   - Beverly resolved her own phrase "the brain" to Dev (i2538).
   - Hana missed her own name in Dev's leak (i3628).
5. **Naming the target to the target's face:** Griffin did it to Ivo (i2307) and to Kofi
   (i3420). Treated as a realistic blunder (the user's call), with no fix.
6. **A borrowed setting.** "The house" spread from Reza's day-2 line (i660) to 10
   players by day 4. Plain mode has no setting, so the model reached for Big Brother's.
7. **Idol misuse** (above).
8. **Echoing:** stock phrases at 50–88% of lines, and jurors repeating each other.

### gemma+ thinking

| Decision | gemma+ calls | seconds | reply tokens (with thinking) | gemma seconds | gemma tokens |
| --- | --- | --- | --- | --- | --- |
| Ballot | 67 | 54.7 | 451 | 23.6 | 156 |
| Immunity effort | 46 | 47.5 | 422 | 20.7 | 128 |
| Reward effort | 48 | 37.7 | 417 | 17.2 | 114 |
| Idol | 11 | 25.5 | 368 | – | – |
| Jury vote | 5 | 56.3 | 399 | 38.4 | 95 |

- **How much it thought:** 177 calls, 1,069 characters of thought on average (median
  1,074, most 1,203), so it nearly always used the whole 300-token budget.
- **Extra model time:** 4,388 s = 1.22 h compared with gemma on the same kinds of call.
  Plus 297 "pick" calls at temperature 0.6.
- **Decisions changed.** There's no counterfactual in one season (the thinking text isn't
  logged). The observable differences by decision:
  - **Efforts:** clearly different (8% held back against 35%).
  - **Ballots:** no better aimed (47% against 52% on the player voted out), and both
    inverted ballots.
  - **Idols:** both misplays.
  - **Jury:** no visible difference.
  - The thinking produced more elaborate reasoning in the same frame ("don't look like a
    bloc"), not a different frame.

## 2. Did the optimizations hold up?

### Caps and reply budgets

Every Outlast schema's budget comes from `llm._reply_budget`, written out by
agent-playground's `bin/prompts` (a six-player game; a 12-player journal's trust object
adds about 8 tokens per extra player). It's compared with the season's replies
(`monitor/season_stats.py`):

| Call | Model | Calls | Mean tokens | Longest | Budget |
| --- | --- | --- | --- | --- | --- |
| Council open floor | gemma / gemma+ | 197 / 442 | 192 / 199 | 269 / 270 | 602–715 |
| Camp and huddle talk | both | 832 | 155–160 | 255 | 696–809 |
| Ballot | gemma | 33 | 156 | 193 | 363 |
| Ballot, thinking | gemma+ | 67 | 451 | 501 | 727 |
| Effort, thinking | gemma+ | 94 | 417–422 | 486 | 727 |
| Journal (with "my own game") | both | 63 | 378–389 | 435 | 1,217–1,430 + ~48 |
| Juror journal | both | 45 | 290–302 | 339 | 888–1,033 |
| Jury vote, thinking | gemma+ | 5 | 399 | 411 | 911 |
| Reflection | both | 12 | 567 | 675 | 1,696 |

- **Nothing failed or ran past its budget:** 0 failed calls, 0 "ran past N tokens".
- **The largest share used was a thinking ballot,** 501 of 727 (69%). In
  `../caps-werewolf/` the largest was a third.
- **The caps that bind are on the characters, not the tokens.** The ballot's private
  field (`upto(70)`, 630 characters) gets about 100-word answers to a prompt that asks
  five selfish questions. The log can't show whether the grammar also closed some at 630.

### Prompt caching by step

These are the same steps as `../../2026-12-03/playground-seasons/` (o2 and o3: 6
players, all gemma, no pacing) and the 12-player replay in this repo's README (78%).

| Step | o2 | o3 | this season, gemma | this season, gemma+ |
| --- | --- | --- | --- | --- |
| Council open floor | 78% | 78% | 75% | 77% |
| Camp and huddle talk | 78–81% | 81–87% | 83–88% | 83–89% |
| Camp move / huddle pick | 73% / 67% | 42% / 58% | 45% / 55% | 25% / 33% |
| Ballot | 70% | 85% | 71% | 19% |
| Journal | 76% | 75% | 22–59% | 10–30% |
| Effort (reward / immunity) | 0% / 28% | 0% / 51% | 11% / 20% | 0% / 14% |
| Whole season | 74% | 74% | 69% | 62% |

Overall 64%, and flat by day (64–67% on days 1–9). Two causes, both found from logs:

1. **The prompt cache is too small for this season.**
   - The server log shows 437 evictions of entries averaging 684 MiB early to 770 MiB
     late. The replay that set `ctx-checkpoints = 2` saw 4 evictions at 511 MiB.
   - A real season's prompts are longer: 4,400 tokens on day 1 rising to 8,300 by day 9.
     So about 11 entries fit in `cache-ram`'s 8 GiB.
   - The parallel steps ask all 12 players at once (efforts, moves, huddle picks,
     ballots, journals), and juror journals add up to nine more characters. So entries
     are evicted before their character's next call. Those steps run 20–85% cold for
     gemma too, against 0–2% for talk.
2. **Thinking changes the prompt's first token** (gemma+ only).
   - Gemma's chat template, read from the model file, writes `<|think|>` at the very top
     of the system turn when `enable_thinking` is on.
   - So a gemma+ call that switches between thinking and not thinking shares no prefix
     with the character's previous prompt. 270 of 284 such calls were fully cold, against
     219 of 1,279 other gemma+ calls.
   - Each costs a full read (about 415 tokens/s, so roughly 20 s for an 8,000-token
     prompt). Measured against gemma's reading on the same kinds, it added about 14
     minutes of model time this season.
   - It's why gemma+ ballots (after council talk) and huddle picks and camp moves (after
     an effort) are mostly cold.

The 78% of the replay is real for a cache that holds every character. A full live season
doesn't fit.

### gate_wait

- Mean 30.1 s a call; 1,426 of 2,353 calls waited.
- With one server model this is the queue for two slots, not model swaps: 12 players
  asked at once wait for each other. It's largest in the parallel steps: juror journals
  155 s, journals 95 s, ballots 76 s.
- It's not lost time for the server, which is busy throughout those steps. Wall time is
  set by the slowest of each batch.

### Totals

| | |
| --- | --- |
| Wall time | 11.5 h (11:14–22:47) |
| Minutes per day 1–9, final | 88, 94, 90, 81, 78, 71, 60, 61, 42, 24 |
| November all-Gemma 12-player seasons, days 1–5 | about 85, 100, 88, 81, 76 (11.4–11.9 h each) |
| Calls | 2,353 (estimate 2,660, 88%) |
| Model time | 14.0 h over two slots; both slots busy 61% of the wall time |
| Seconds per call | 21.4 (gemma 19.2, gemma+ 22.4) |
| Prompt tokens / cached | 15.0 M / 64% |
| Reply tokens | 447 k |
| Failed calls, fallbacks, pauses, errors | 0, 0, 0, 0 |

**Not faster per day than November.** The 2026-12-03 gains were measured with
`PLAYGROUND_PACE=0`, and the live service runs at reading pace. In the conversation steps
a cached line (11–15 s) now arrives faster than its reading pause, so the server waits on
pacing.

## 3. Recommendations

The user's stance: information, never instructions. Leave the awareness machinery
(briefing, status, journals, trust ratings, records) alone, and target the step from read
to move. Weighed against this season, highest value first.

**Bug fixes (agent-playground; do regardless):**
1. **Ballot wording.** "Write the name of the player {p} wants out of the game" in every
   ballot, especially the revote, and perhaps call the field `vote_out`. Against the
   inverted ballots (2 of 28, one decisive).
2. **Facts after a boot.** "Voted out tonight: X (joins the jury)" in `_status`. Label the
   briefing's lists "as of this morning". For a juror's first journal, state the tally and
   who is still in. Against the stale journals and Beverly's "Dev is now out". The user
   rates this high priority, because journals carry the game from day to day.
3. **Tallies written as votes against** ("votes against: June 6, Reza 1"), and "you voted
   for X" in the voter's status. Against Reza's misread.
4. **A larger cap for the ballot's private field** (e.g. `upto(120)`), or split it into
   "your read" and "your choice". This also makes ballots auditable: 64% are cut in the
   log today.

**Information, best fit (prompt changes):**

5. **Numbers in the status.** "8 vote tonight; 5 is a majority", last night's tally, and
   at the end "5 still in; 3 votes decide; challenges are individual; 3 face a jury of 9"
   (candidates 2, 6, 10).
   - This gives on day 1 what three nights of ties taught by night 4.
   - It would have shown the minority that a split was its only chance.
   - It would have shown the day-8 Core that "the wall" was four of five.
6. **Idol facts (candidate 12).**
   - Holders: councils left before an idol is worthless, and "once the votes are read it
     is too late; keeping it does not protect you tonight".
   - A holder's votes at the last council.
   - Everyone: idols played so far and the cap on how many can be held.
   - Against both idol misplays and idols' near-absence from talk. Recommended
     with the user's goal of smarter idol play.
7. **Attributes count only in challenges; who trusts whom is separate** (candidate 8).
   - Today the system prompt gives everyone a read of each other's attributes, but no
     read of trust.
   - Griffin's "social powerhouse" (Kofi, social 3) and the 52 "social boost" mentions
     show the number crowding out connectedness.
8. **A light setting in plain mode** (candidate 9): named places instead of "spot A–F",
   a camp, the in-character challenge names and blurbs, with no personas. It replaces the
   borrowed "house". The personalities that emerged (Inocencia's fear, Dev's bystander)
   suggest character will come out of play anyway. Compare stock-phrase rates after the
   change.

**Information that edges toward reflection or advice (weigh carefully):**

9. **The vote's aftermath in the journal** (candidate 7): did the result go the way you
   and your allies wanted, and what do the totals say about who voted together. It ties
   votes to relationships without instructing.
10. **A factual vote-power line in the rules** (candidate 5): "only totals are read; a
    tie goes to a revote, then a random draw". Leave out any advice about voting
    together; night 4 showed they learn it.
11. **A private lean before council** (candidate 1): lowest. It's the closest to an
    instruction, the user worries it locks agents in, and night 4 happened without it.

**Monitoring and logging:**

12. **Log the gemma+ thinking text** for idol and ballot decisions, at least in the calls
    log, so a "keep" after reasoning can be checked against the reasoning.
13. **Pace option.** `PLAYGROUND_PACE` (0.5 or 0) or a per-game pace option for
    unattended local seasons. Pacing, not the model, now bounds the conversation steps
    (candidate 11).
14. **Viewer:** under a council line, say why one player's thought is missing (the last
    speaker isn't asked in the next round), so it isn't mistaken for a failed call.

**This server (llm repo):**

15. **Raise `cache-ram`.** About 16 GiB would hold 21 characters at late-season sizes;
    the machine had 27 GiB available during the game. Then replay a late-season capture
    (day 6+, with jurors) rather than day 1.
16. **Thinking switch.** For tuned seats, send `enable_thinking: true` on every call and
    use `thinking_budget_tokens: 0` when not deciding, so the template's `<|think|>` is
    always there and the prefix never changes. Test that a zero budget still gives clean
    replies, then measure gemma+ cache share. The alternative is a template override. The
    change would be in agent-playground's `llm.py`.

**Not recommended:**
- **A fix for naming the target to their face.** A realistic blunder; document it.
- **More thinking for gemma+ ballots.** The problems were in the framing and the facts,
  not in the depth of thought.

**What to run next:**
- 2–3 more seasons, 6 against 6 with identical seating and memory off, after the bug
  fixes. Compare with this one on `intent.py`, `votes.py` cohesion and `idols.py`.
- Then `bin/analyze --plain --by-model` across all of them.

### Monitoring as a reusable skill

`procedure.md` is the working draft, written during the season: ground rules, where
things are, event and call-log fields, display limits, the rhythm, what to look for, idols
and the gotchas met. `monitor/` holds the scripts.

**Proposed skill, `monitor-playground-season`, in agent-playground's
`.claude/skills/`:**
- **`SKILL.md`, the procedure:**
  - **Ground rules:** read only, no model calls while a game runs, alert on a stall over
    15 minutes or on errors.
  - **Setup:** confirm the seating against `game_start`, create the notes file, and start
    a session cron whose prompt holds the whole checklist, so it survives context
    summaries.
  - **Each check:** `bin/idle-check`, then `check.py`, `intent.py`, `votes.py` and
    `idols.py` after every council, the relationship notes, and a short dated section.
  - **The background wait:** `wait_boot.sh` for each night's result, started right after
    the previous boot, with a 90-minute limit.
  - **The end:** stop the loop once the reflections are in, run `season_stats.py`,
    `relations.py`, `bin/analyze` and `bin/calls`, then write up.
- **Scripts:** move `monitor/*.py` into the skill folder, with `--data` defaulting to
  the live folder.
  - `check.py`, `votes.py` and `idols.py` are general to Outlast.
  - `intent.py`'s phrase list should be a parameter, since stock phrases drift by
    season ("the wall" arrived on day 8).
- **Gotchas to keep:**
  - `missed` is a mechanic, not a failure.
  - `idol_found` needs its own alert.
  - Grep wait loops match scene events; parse the JSON.
  - `seconds` already excludes `gate_wait`.
  - The last speaker isn't asked in the next council round.
  - `bin/analyze --all` includes a game in progress.
  - The 90-word display cut hides ballot decisions.
- **Candidates for `bin/analyze` instead** (per-game measures that belong in the
  repository): first-round cohesion per named group, inverted-ballot detection ("keep"
  near the voted name), idol verdicts, and the stale-boot check on journals.

## Files

| File | What |
| --- | --- |
| `events.jsonl.gz` | The game log, which the playground's Archive can replay (3,845 events) |
| `calls.jsonl.gz` | The calls log (2,353 lines), read by `bin/calls --data DIR` |
| `notes.md` | The running notes: 13 hourly checks, and every question the user raised while watching, with evidence |
| `procedure.md` | The monitoring procedure, a draft for the skill above |
| `monitor/check.py` | Health and progress since an event index |
| `monitor/intent.py` | Stock phrases and target naming per day and model |
| `monitor/votes.py` | Ballots, thought endings, tallies, idols and cohesion per council |
| `monitor/idols.py` | Every idol decision, with a verdict |
| `monitor/relations.py` | Shared scenes, trust and co-votes per pair |
| `monitor/season_stats.py` | The tables in part 2 (budgets, thinking, cache, totals, cuts) |
| `monitor/wait_boot.sh` | Waits for a night's boot (or `game_end`) |

All scripts are read-only. `check.py`, `intent.py`, `votes.py` and `wait_boot.sh` read the
live folder `/srv/agent-playground/data` (hard-coded; `idols.py` takes `--data`), and
`season_stats.py` and `relations.py` take the gzipped logs here directly.
