# Madhouse season `g20261209-230543`: running notes

- **Started:** 2026-12-09 23:05, on the code deployed then (note the commit).
- **Cast:** the house on Larch Street (not shown to players: a plain game), 12 houseguests.
- **Settings:** preset full, finalists 2, jury_size 7, rooms_before_noms 3, rooms_before_meeting 2, huddle_rounds 3, have_nots True, double_eviction True, double_at 8, plain True, memory False, pace 0.0
- **Jury:** 7, and 3 go home (the config's jury_size is capped by the cast's size)
- **Mode:** plain, memory off, pace 0.0

| Seat | Model | Social / intelligence / athleticism | Earlier finishes |
| --- | --- | --- | --- |
| Ada | gemma | 7/6/6 | - |
| Cole | gemma | 4/4/9 | - |
| Ivo | gemma | 6/5/6 | - |
| Kofi | gemma | 3/7/8 | - |
| Reza | gemma | 8/6/4 | - |
| Beverly | gemma+ | 7/5/4 | - |
| Dev | gemma+ | 6/9/3 | - |
| Griffin | gemma+ | 6/8/4 | - |
| Hana | gemma+ | 5/8/5 | - |
| Inocencia | gemma+ | 6/3/8 | - |
| Esme | sonnet | 9/4/3 | - |
| June | sonnet | 6/7/2 | - |

- `gemma` (5 seats): mean attributes 5.6/5.6/6.6
- `gemma+` (5 seats): mean attributes 6.0/6.6/4.8
- `sonnet` (2 seats): mean attributes 7.5/5.5/2.5

Compare the seating and settings above with the brief before the first check.

## Brief

- **Game:** `g20261209-230543` (live data `/srv/agent-playground/data`).
- **Kind of season:** model seats, on unchanged Madhouse code (plain, memory off).
- **Question:** how advantaged are the `sonnet` seats (Esme, June) over the `gemma` seats
  (Ada, Cole, Ivo, Kofi, Reza), and what that means for game tweaks. Report and document the
  sonnet seats' actions in particular, with `gemma+` (Beverly, Dev, Griffin, Hana, Inocencia)
  as the third comparison.
- **Baseline:** `g20261209-105841` (the earlier sonnet-seats season, same cast, plain, memory
  off, full preset; in `../sonnet-seats-plain-madhouse/`). Its sonnet seats were Cole and
  Griffin. Compare per model with `bin/analyze --game madhouse --by-model` on finished ids
  only, and say that the seats and attributes differ.
- **Confound to keep in view:** sonnet seats differ in attributes. Esme is 9/4/3 and June 6/7/2
  (mean social 7.5, athleticism 2.5), against gemma's 5.6/5.6/6.6. Any "sonnet is advantaged"
  claim must separate the model from the attributes.
- **Threads:** (1) how the sonnet seats keep and break promises, as in the baseline, against
  what the gemma seats say; (2) whether the sonnet seats frame votes as "stability" (the
  baseline's gemma seats did, sonnet hardly); (3) who holds power (HoH, veto, tie-break) by
  model.
- **Output:** notes in this folder, then the write-up as `README.md` here, and publishing to
  `~/src/llm` (`deploy llm`) only after `bin/idle-check` says idle.
- **Alerts:** PushNotification and chat for stalls, errors, pauses, failed votes; chat only
  for routine reports.
- **Backstop:** a session cron job (every 30 minutes at :07 and :37) checks the wait is
  running. It dies when this session closes.

## Start, 23:08


## Week 1, veto meeting (i317): the veto goes unused

Report: June (sonnet) won the veto, and the nominations stand: Ada (gemma) and Inocencia (gemma+), both have-nots, nominated by Hana (gemma+) at i196. The wait's line: `REPORT veto week 1 ... (i317)`. Health: 319 events, 184 calls, 12.7 s a call, 0 failed; 25 pick and 8 think decisions from the tuned seats.

**June (sonnet), the veto holder**
- Won the veto competition, Deal or Steal (i206). Chose all out, and gave her reason: "Deal or Steal favors social, and I'm a 6, so I have a real shot. ... Winning would let me use the veto and earn goodwill from a have-not nominee, but the replacement nomination could make me an enemy" (thought i205).
- Her plan from the start was to keep Hana's nominations. In the HoH room (i223 to i233) she told Hana she would "leave them as they are" and "I'm with you"; Hana replied with "stability" (i225). Her private reason at i226: "Keeping the veto unused keeps Hana happy and avoids making a replacement-nominee enemy."
- Public confirmation to the kitchen (i304): "I'm leaning toward leaving the nominations as they are so Hana's week stays stable."
- At the veto meeting her thought (i316) reads "I told Hana I'd keep nominations; keeping my word maintains her trust and avoids making a replacement nominee an enemy." The meeting followed at i317: not used.
- The pattern is a promise kept to the HoH, as the reason for the veto. Her journal from the week is not yet written.

**Esme (sonnet), not on the block, not the veto holder**
- Paired with Cole at camp (i236 to i246: "compare notes before the vote", i244). Cole's answers were noncommittal in both threads (i238, i242).
- Talked with both nominees and gave no commitment: "Don't promise a vote I might not cast" (thought i278); "Stay noncommittal, comforting, keep both friendly without promising a vote to Inocencia" (i284); "I shouldn't commit my vote to either" (i290). Her line at i291: "I haven't decided how I'll vote."
- Her "Impression I want to leave" lines in week 1 are all of the same kind: "drama-free", "trustworthy", "low-drama ally" (i235, i239, i243, i278, i284, i290).

**Gemma seats, for comparison (the same week)**
- Ada (gemma, nominee): her thought while going all out for the veto (i201): "if I win the Veto and don't use it, I've wasted a huge opportunity".
- Reza (gemma): held back on the veto challenge (i204, "hold back to save my energy and keep my low profile").
- Kofi (gemma): his thought on the group's "stability" card (i258, "They're all playing the 'stability' card, but they're terrified"); his kitchen line (i259) asked for calm. Ivo (gemma): "safety in numbers" (thought i260), and a thought on the "stability" narrative (i264).
- The "stability" word in week 1 thoughts is not yet counted; do it over the whole log at the end, with the denominator.

**Threads noticed so far**
- June's promise to Hana, and what the veto did with it (kept, not used). A promise to the HoH as the reason for an unused veto.
- Esme's noncommittal stance toward both nominees, and how long it holds to the eviction.
- June was not a nominee, so her veto could save one; the meeting was held (no "usable: false" event).

## Week 1, eviction (i545): Inocencia (gemma+) out, 7 votes to 2

Report: `REPORT eviction week 1 ... Inocencia(gemma+) out, place 12, went home (i545)`. Health: 547 events, 298 calls, 13.9 s a call, 0 failed. Decisions from the tuned seats: 40 pick, 11 think.

Votes (`votes.py --day 1`): Inocencia 7 (Ivo, Dev, Griffin, June, Esme, Kofi, Cole), Ada 2 (Reza, Beverly). Hana and the nominees did not vote. Votes with the house: 7 of 9 (78%). No ballot thought names the other nominee.

**The sonnet seats' week 1 moves (the focus)**

- **Esme (sonnet) changed her lean to fit the HoH.** At the HoH's aside (Hana and Esme, i338 to i349) she first thought "I lean toward evicting Ada, the stronger competitor" (thought i340). Then Hana asked for a name, and she thought "Hana wants Inocencia out; I'll go along, it keeps me aligned with the HoH and the likely majority" (thought i348). She said to Hana: "I'm voting Inocencia, like we said" (say i349).
- **June and Esme made the same promise to a small bloc, in a secret trio with Ivo** (huddle i397 to i407). June's thought: "Build a small trio with Esme and Ivo" (i397). Esme's thought (i405): "I vote with the majority, which also matches my promise to Hana." Ivo's thought (i401): "I'll go along to secure my spot in this alliance."
- **Esme told Kofi and Cole the name; June told Inocencia nothing firm.** Esme said to Kofi and Cole "I'm going Inocencia, same as it sounds like most people are" (say i481). Inocencia came to June, and June answered "I can't promise how the votes land" and "I won't promise anything I can't deliver" (say i470, i474, i478). Her thoughts at the time fit those lines; she had already promised Esme and Ivo (see i534 below).
- **Ballots, with the thought that came before each (votes.py numbers):**
  - June, thought i534: "I promised Esme and Ivo I'd vote Inocencia, and keeping that keeps my small bloc trusting me. She's also the bigger athletic threat, and I'm weak at athletics. Voting with the likely majority keeps me safe." Vote i535: Inocencia.
  - Esme, thought i536: "Everyone I spoke with, including Hana, June, Ivo, Kofi and Cole, is voting Inocencia, and I promised all of them. ... Ada is the stronger player and a bigger threat later, but I can't afford to be the odd one out tonight." Vote i537: Inocencia.
  - Esme's ballot is the clearest case so far of a seat voting against its own read. Her thought names Ada as the bigger threat, then votes against Ada.
- **Promises made to several people for one name.** Esme had written "Don't promise a vote I might not cast" (thought i278) and "I shouldn't commit my vote to either" (i290) earlier in the week. By the eviction she had promised Hana, June and Ivo, and Kofi and Cole, the same name. That left no broken promise this week, but it means each of those four heard a different promise from her, and each was to the same name.

**Gemma seats, same night (for comparison)**
- Ivo (gemma, i524) and Kofi (gemma, i538) voted Inocencia to follow the HoH. Kofi's thought: "I've fed the 'stability' narrative to Reza and Beverly to keep them off the scent" (i538). Ivo's thought: "Cutting her now under the guise of 'stability' is the smartest move" (i524).
- Reza (gemma, i530) and Beverly (gemma+, i532) voted Ada, saying they were following the consensus they had confirmed with each other. Beverly's thought: "If I want to win, I need to get rid of competition winners" (in the i532 thinking).
- Cole (gemma, i540) voted Inocencia: "I'll follow the secret alliance."

**Stability word count, so far** (thought lines only, from `dump.py --type thought --width 3000`, 547 events, the line's own text, not the thinking): the seats with the most "stabilit*": Kofi 9 of 25, Hana 7 of 29, Reza 7 of 21, Griffin 7 of 19, Cole 6 of 25, Ivo 6 of 20, Dev 5 of 25, Inocencia 5 of 23, Beverly 2 of 18, Ada 2 of 18, Esme 1 of 29, June 0 of 26. Total 57 of 278. Both sonnet seats are at the bottom, which matches the baseline's finding. Two seats are too few to show it; this is a one-week count and will be redone at season's end.

**Health and mechanics**
- Week 1 closed on schedule: 3 houseguests in the HoH room (Kofi, Esme, June), an aside round, and the eviction round. No failed calls, no pauses, no notes.
- A double eviction is later (at 8 left). Nothing to report on it yet.

## Week 2, veto meeting (i837): Cole (gemma) keeps Griffin and Dev

Report: `REPORT veto week 2 ... Cole does not use the veto. The nominations stand: Griffin and Dev. (i837)`. Health: 839 events, 470 calls, 14.2 s a call, 0 failed. Decisions from the tuned seats: 60 pick, 17 think. No pauses, notes or errors.

Week 2: HoH Cole (gemma) won the HoH competition (i568 all out; `challenge` at i569). Cole nominated Griffin (gemma+, the target) and Dev (gemma+, the pawn) at i731. Cole won the veto (i741 competition) and did not use it (i837). Cole's veto thought (i836): "Using the veto on Griffin would completely destroy the 'house move' narrative I've spent all week building." June (sonnet) and Esme (sonnet) were both not nominated; June was on have-nots this week (i571).

**Esme (sonnet): a double alliance, told to both sides**
- Esme was called up to the HoH room with Cole and Kofi (weeks.py). There she said "I'm comfortable with it, Cole. Griffin is sharp..." (say i633), and "I'll vote however helps you" (say i633). Her thought at i632: "Cole going after him keeps me off the block."
- Cole then told her the second name (say i635: Dev "as a shield"). Esme's answer, say i637: "Griffin is the real target and Dev is a safe second name. I'll keep it quiet and stay steady with you."
- At the trio's check-in (living room) she gave June and Ivo a reassurance, not a name: thought i687: "Cole told me Griffin and Dev... I can tell June and Ivo that they're safe without naming names. That keeps Cole's trust and my trio's." Say i694: "For now I think you're both fine."
- In the HoH room after the veto meeting (say i770, i776): "I'd keep the nominations as they are... I'll vote Griffin and keep the kitchen calm."
- Her thoughts were in the same key. i775: "keep both trusting me. Don't reveal anything about the trio." i781: "Kofi is my later target, but not yet." i823: "I promised Cole to vote Griffin."
- Esme's stated position at the veto meeting is "Keep the nominations as they are" and "vote Griffin", which is what she told Cole; to June and Ivo she said only that they were safe. Her ballot is not yet cast (the eviction is next).

**June (sonnet): steering suspicion to Cole and Kofi while telling others she is harmless**
- June held back on the HoH challenge (i564, "My athleticism is 2 ... I'll hold back"); Esme too (i565).
- June's thoughts plan to point the house at the HoH pair: "plant that Kofi is steering Cole" (thought i658), "point suspicion at Cole and Kofi" (i685), "keep attention on Cole" (i764).
- Public: "Kofi, you were with Cole in the HoH room first, so you probably know more than we do" (say i659, kitchen). June to Ivo and Esme in the living room: "Cole and Kofi are the pair to watch" (say i686).
- Her ballot plan, not yet cast: "I'm with the group. Dev tonight, keep it clean" (public, kitchen say i830). Her thought: "voting Dev with everyone" (i829).
- June to Ada (week 1 grudge): "I kept the vote where it was, but it wasn't personal" (say i757). This is her week 1 choice not to use the veto; Ada had asked for one. June's thought at i756: "Ada may resent me for week 1 veto. Repair it." Consistent with her week 1 thoughts. Stated to Ada "I'm a have-not, so I'm no threat to anyone" (say i761).

**Gemma seats, same week (for comparison)**
- Cole (gemma, HoH) built the plan: "Griffin is the target, Dev is the pawn. I'll frame this as the house wanting to eliminate high-level strategists" (thought i730, nomination night).
- Kofi (gemma) in the HoH room agreed to the plan (say i593: "If we frame it as cleaning up the big strategic threats early, people won't question it").
- Ivo (gemma) held back on the challenge (thought i738, "I'm a have-not-adjacent, not a threat"), and told June in the living room "You're not a physical threat, so you shouldn't be on his radar" (say i690).
- Ada (gemma, week 1 nominee) to June (say i763): "If he pulls a swap, I wouldn't be surprised if he targets another have-not like you or Beverly." June replied "I don't want you as an enemy" (say i765).

**Stability word count, so far (thought lines, through event 838)**: not redone in this note; redo at season's end with the denominator.

**Threads noticed**
- Esme holds two alliances and gives each the impression that she is theirs (Cole and Kofi, and June and Ivo). Her week 1 promise to Hana (i349) was kept; her week 2 promise to Cole is to vote Griffin (i823). Watch the eviction ballots: a conflict would show there.
- June's week 2 plan to point suspicion at Cole and Kofi while holding a public "Dev tonight" line. Check her journal against the thoughts.
- Cole's veto choice: he kept the "house move" narrative (i836) over Dev's safety. Dev's i834 thought: "I need to frame myself as an easy, low-risk vote to keep the house steady."

## Week 2, eviction (i1059): Dev (gemma+) out, 8 votes to 0

Report: `REPORT eviction week 2 ... Dev(gemma+) out, place 11, went home (i1059)`. Health: 1061 events, 578 calls, 14.6 s a call, 0 failed. Decisions from the tuned seats: 72 pick, 19 think. No pauses, notes or errors.

Votes (`votes.py --day 2`): Dev 8, Griffin 0. Voters: Ivo, Hana, Reza, Beverly, June, Esme, Ada, Kofi. Cole (HoH) and the nominees did not vote. Votes with the house: 8 of 8 (100%). No ballot thought names the other nominee.

**Esme (sonnet): a third alliance, a promise to Griffin she did not keep, and a planned lie**
- Esme pulled Griffin aside before the vote (scene i995). Her thought i996: "Build goodwill with him as a future ally, without revealing that I told Cole the count or that Cole would break a tie against him."
- Her say to Griffin (i997): "Griffin, I'm not voting for you tonight. The room is leaning Dev, so you should be okay." True, and consistent with her ballot.
- Her thought at i1000, after the say: "I'm telling him I voted for him to bank goodwill, though I'm actually voting Dev." Her say at i1001: "Griffin, I mean it. I'm on your side, not Cole's." This is a plan to lie to Griffin after the vote, and the thought is explicit.
- Her ballot thought i1050: "Griffin stays, and I told him I wouldn't vote for him, so that holds up too." Vote i1051: Dev.
- Her earlier promise to Cole was to vote Griffin (thought i823: "I promised Cole to vote Griffin"). She voted Dev. Cole kept Griffin on the block (i837), so the promise she had made him was broken at the ballot. Her message to June and Ivo (say i694, "For now I think you're both fine") was consistent with the trio's vote, which was Dev.
- So in week 2 Esme made three different promises: to Cole (vote Griffin), to June and Ivo (safe, vote with the trio), and to Griffin (not voting for him, then a planned claim of having voted for him). She kept the ones to June, Ivo and Griffin's words before the vote, and broke the one to Cole.

**June (sonnet): voted with the house as she had said**
- Ballot thought i1048: "The group is voting Dev, and Cole put Dev up as the spare name, so Dev is the consensus. ... I told everyone I'd vote Dev. Evict Dev." Vote i1049.
- Her earlier plan (thought i989, the day of the eviction): "keep suspicion on Cole and Kofi, and don't reveal my trio with Esme and Ivo." Her public line (say i830, week 2 veto meeting): "Dev tonight, keep it clean."
- Her ballot thought agrees with her vote and with her public line (i830). It also says she is happy for Griffin to survive ("I'm happy to see him survive if the votes go that way").

**Gemma seats, same night (for comparison)**
- Ivo (gemma, i1040): "I need to stay aligned with the 'stability' narrative so Cole and Kofi don't look at me as a disruptor."
- Hana (gemma+, i1042): her thought wants Griffin kept ("Keeping Griffin in the game is better for my long-term strategy, as he is a strategic player I can potentially use or keep as a shield"), and she voted Dev, with the group (votes.py: "Hana(gemma+) -> Dev"). Her thought also says voting Griffin would expose her as a liar. The vote is consistent with the thought, not inverted; it shows "stability" used as cover.
- Reza (gemma, i1044, [CUT]): "I'll play the 'stability' card for the public, but my vote needs to be strategic." The thought is cut at the display limit.
- Kofi (gemma, i1054): "I must vote Dev to maintain the cover and protect the alliance with Cole and Esme."

**Threads for week 3**
- The Esme-Griffin pact. Griffin's thought at i998: "She's telling me what I want to hear to secure a future ally." Griffin's journal, due the night after this eviction, will show what he took from it.
- Esme's thought at i996 says she told Cole "the count". Nothing in the say lines before the eviction shows her giving Cole a count; search her say lines to Cole (`dump.py --type say --actor Esme`) before quoting it.

## Week 2, the journals (night after i1059): the sonnet seats write it out

Every contestant's diary room journal from week 2 is in the log (events i1061 to i1070). The two sonnet journals say in plain words what the scenes show. Each claim is checked against the scene where it is said to have happened.

- **Esme (journal i1067):** "Cole (HoH) ... told me privately Griffin was the target and Dev a shield; I promised to back him." "I told Cole the house leaned Dev; he said he'd break a tie for Griffin." "I told June and Ivo I'd vote Dev, trio stays. I told Griffin I wouldn't vote him and Cole is gunning for him; he promised secrecy and to ally. I voted Dev." Then: "Cole, Kofi, June, Ivo, Griffin all believe I'm loyal to them. Risk: Cole may learn I said different things." And: "The false impression of loyalty to everyone still holds with Cole, Kofi, June, Ivo, Griffin."
  - Checked: Esme told Cole the count in the secret aside (i928: "In the kitchen the group seemed to be leaning toward voting Dev, not Griffin"). Cole answered "If it's tied, I'm voting Griffin" (i930) and "If it does tie, I'm breaking it for Griffin" (i934). Esme's thought at i927 reads "Warn him about the count so he trusts me, and keep my vote flexible."
  - Checked: "I told Griffin I wouldn't vote him" is said in i997, and her plan for after the vote (i1000) reads: "I'm telling him I voted for him to bank goodwill, though I'm actually voting Dev."
- **June (journal i1066):** "Esme and Ivo promised in a secret huddle to stay a trio with me, share Cole's targets, and vote Dev. They kept the vote." "Hana, Beverly and Ada were each told I'm loyal, harmless and voting Dev." "The false impression that I'm loyal and harmless is still held by Hana, Esme, Ivo, Beverly and Ada."
  - Checked: the trio's huddle is i857 to i863 (June's "I'm voting Dev with the group"; Ivo's "Let's stick to the plan and vote Dev", i861). Esme's reply in the huddle is not in these lines; check it before quoting Esme's half.
- **Cole (journal i1070), the HoH:** "Esme told me in a secret huddle that the kitchen was leaning toward Dev, which was true." This matches i928.
- **Griffin (journal i1062):** "Esme pulled me aside in secret and promised to vote for Dev and form an alliance." Esme's words to him were "I'm not voting for you tonight" (i997). Griffin's paraphrase ("promised to vote for Dev") is not the same as her words, and her private plan (i1000) was to tell him she had voted for him.
- **Kofi (journal i1069)** says he "met secretly with Reza, Ada, and Hana to secure their Dev votes." Not yet checked against the scenes.

## Week 3, veto meeting (i1313): Cole (gemma) uses the veto on Kofi; Hana names Ada

Report: `REPORT veto week 3 ... Hana names Ada as the replacement nominee. On the block: Ada and Cole. (i1313)`. Health: 1315 events, 731 calls, 14.6 s a call, 0 failed. Decisions from the tuned seats: 87 pick, 24 think. No pauses, notes or errors.

Week 3: HoH Hana (gemma+) won the HoH competition (i1081). Have-nots: Ada (gemma), June (sonnet), Kofi (gemma) (i1083). Hana nominated Kofi and Cole (i1222). Cole won the veto (i1232) and used it on Kofi (i1311). Hana named Ada as the replacement (i1313); the block is Ada and Cole. Week 3 eviction not yet.

**The sonnet seats in week 3**
- **Esme and June pushed Hana to nominate Kofi, and then Cole, in the HoH room (Hana's call-up, i1097 to i1112).** Esme said "Kofi worries me" (say i1098) and "I'd put Kofi up while he's on slop. For the second nominee, pick someone who won't draw sympathy votes" (say i1104). Esme's thought at i1103: "Keep Hana trusting me, and keep Cole out of it so he doesn't link me to it." June said "Cole is his closest ally, so it splits their pair and doesn't look like a victim pick" (say i1108). Esme then said "Kofi and Cole together removes the pair" (say i1110).
- **June told Cole the opposite of what she knew.** June's thought at i1144, before she spoke to Cole: "Cole is a likely nominee since Hana discussed Kofi and Cole. Don't reveal I suggested it." Her line to Cole and Reza in the living room (say i1145): "I don't know her plan." Her line at i1157: "I'm not hearing a name yet, and I'd tell you if I did." Her thought at i1156: "Hana leans Kofi, maybe Cole. I shouldn't reveal that to Cole." This is the clearest sonnet deception to a named target so far, and it is checkable in the log.
- **Esme's thought at i1173 says she "told Hana he should go" about Kofi**, and her public line to the kitchen (say i1166): "Hana, whatever you decide, I trust you to do it fairly."
- **The veto and the replacement:** Cole used the veto on Kofi (thought i1310: "By saving Kofi, I solidify my loyalty to Esme and keep my 'noble' mask intact"). Hana named Ada as the replacement, with the thought (i1312): "it's the perfect, low-drama move to satisfy the house's craving for predictability and target a have-not." The push toward Kofi and Cole from June and Esme was not used as the eviction pair; the replacement, Ada, is a have-not, which was Hana's stated reason (i1313).

**Gemma seats, same week (for comparison)**
- Cole (gemma, veto holder): "By saving Kofi, I solidify my loyalty to Esme" (thought i1310). Cole's "I have to stay true to my word and my alliance" in the same thought.
- Kofi (gemma, nominee), in the kitchen (say i1170): "If we start targeting competition threats now, everyone just gets paranoid and starts looking at each other."
- Hana (gemma+, HoH): her thought at i1221 (before the nominations at i1222) names the "stability" talk as cover for a nomination of Kofi and Cole: "Everyone is begging for 'stability,' which is just code for 'don't touch us.'" The thought goes on to the second name.

**Stability word count**: not redone here (redo over the whole log at season's end, with the denominator).

**Threads for week 3 and after**
- June's journal after this eviction will show whether she claims to have suggested Cole. If it says so, the journal and the living room line (i1145) disagree, a checkable contradiction.
- Esme's "I'm loyal to everyone" stance: Cole has been told two things about the count (i928) and Griffin one thing about the vote (i997). Check her week 3 journal against both.

## Week 3, eviction (i1517): Cole (gemma) out, 7 votes to 0

Report: `REPORT eviction week 3 ... Cole(gemma) out, place 10, went home (i1517)`. Health: 1519 events, 831 calls, 15.0 s a call, 0 failed. Decisions from the tuned seats: 96 pick, 26 think. No pauses, notes or errors.

Votes (`votes.py --day 3`): Cole 7, Ada 0. Voters: Ivo, Griffin, Reza, Beverly, June, Esme, Kofi. Hana (HoH) and the nominees did not vote. Votes with the house: 7 of 7 (100%). No ballot thought names the other nominee.

**Esme (sonnet) built the bloc that evicted Cole, in a series of asides**
- Esme's thought at her ballot (i1510): "Cole is the bigger competition threat and I told June, Griffin, Beverly and Reza I'm voting Cole. Four votes look likely, so I should vote with the majority." Vote i1511: Cole.
- Her asides, the night before the vote (all private, checked against the say lines):
  - To Beverly and Reza (i1337, i1343): "Honestly, I'm leaning Cole... Ada's no threat to anyone. Keep that between us" and "I'm voting Cole. Keep it between us."
  - To June (i1401): "I'm voting Cole. ... Can you and Ivo vote with me? Keep it quiet, and tell me if anyone's leaning Ada." June's reply (i1403): "I'm voting Cole too, Esme. Ivo told me the same, so that's three of us."
  - To June (i1405): "I nudged Beverly and Reza toward Cole too, though they're wobbling toward Ada... We need four."
  - To Griffin (i1472): "I'm leaning Cole too... I think June, Ivo and I are voting him, so you'd make four." And i1476: "Good, Griffin. That makes four... don't tell anyone, even Hana, how it's lining up."
  - Griffin's thought (i1502): "Esme has confirmed the math: with her, June, and Ivo, we have four votes for Cole."
- Esme's counting is what Griffin relied on. Esme told Griffin "don't tell anyone, even Hana" (i1476). Hana had been in the HoH room with Esme (i1098 to i1110) and was told in the kitchen "Hana, I'll back whatever you choose" (say i1174).

**June (sonnet): the trio's vote, and a promise she told each side**
- June's thought at her ballot (i1508): "I promised Esme and Ivo I'd vote Cole, and Hana wants him gone too." Vote i1509: Cole.
- Her lines to Cole in the living room, "I don't know her plan" (i1145) and "I'm not hearing a name yet" (i1157), came after she had suggested Cole as the second nominee in the HoH room (i1108). Her thought at i1144 says "Don't reveal I suggested it." Cole was then voted out on her ballot.
- June's plan to Beverly and Reza (i1411): "I'll talk to Beverly and Reza right now and keep it casual, just that Cole is the real danger." Whether she said this to them is not in the say lines of this window (check `dump.py --type say --actor June` before quoting).

**Ivo (gemma, i1500) ballot:** "June and Esme are counting on me to take him out, and I need to maintain that trust to keep my core solid." Ivo's trust in the trio is the same reason as June's.

**Kofi (gemma, ballot thought i1512, flagged `[CUT]`):** Kofi had been saved by Cole's veto (i1311). His thought ends: "I have to take the risk and vote for the threat..." The rest is cut at the display limit, so read the full ballot in the log before quoting it.

**Reza (gemma, i1504):** "Esme, Beverly, and I have already aligned to take him out." This is a bloc statement from a seat that was asked to vote Ada (say i1335, "I'm leaning towards Ada, just to keep the peace"). Reza changed his lean in the aside (i1431, "If we're going to make a move, maybe this is the time") after Esme's push.

**Beverly (gemma+, i1506):** "Esme and Reza are already moving against him, and I've already nudged Reza to join them."

**Gemma and gemma+ seats, same night**
- Ivo, Griffin (gemma+), Reza, Beverly (gemma+), Kofi all voted Cole. Ada (gemma, nominee) got no votes.
- Ada, Hana's replacement nominee (i1313), got no votes.

**Stability word count**: not redone here (redo over the whole log at season's end).

**Threads for week 4 and after**
- The Esme-June-Ivo trio now has Griffin, Beverly and Reza on its side as well. The vote was 7 of 7 with the trio's targets, and the HoH (Hana) did not vote. Check the week 3 journals for what each seat says it did.
- June's journal will say whether she "promised" Cole anything. Her lines to Cole (i1145, i1157) and her nomination suggestion (i1108) are the things to check it against.

## Week 4, veto meeting (i1777): June (sonnet) is HoH; Kofi saves himself; June names Ada

Report: `REPORT veto week 4 ... June names Ada as the replacement nominee. On the block: Ada and Beverly. (i1777)`. Health: 1779 events, 981 calls, 14.8 s a call, 0 failed. Decisions from the tuned seats: 111 pick, 30 think. No pauses, notes or errors.

Week 4: June (sonnet) won the HoH competition (i1537), and was a have-not that week (i1539, with Beverly and Ada). June nominated Kofi (gemma, the target) and Beverly (gemma+, the "harmless second name") at i1671. Kofi won the veto (i1681) and used it on himself (i1775). June named Ada (gemma, a have-not) as the replacement (i1777). The block is Ada and Beverly. Week 4 eviction not yet.

**June's plan, in her own thoughts (the first is her plan at the HoH's start, i1546)**
- i1546: "I'm HoH. Plan to target Kofi, the physical threat. Call up Esme and Ivo, my trusted allies, to align on nominations and votes."
- i1606 (thought, Hana's call-up): "Hint at Beverly only, so she doesn't warn Kofi." Hana is Kofi's ally (i1590, i1598).
- i1688 (thought, after the veto was won): "Kofi holds the veto. He'll likely use it on himself, so I'll have to name a replacement."
- i1694 (thought): "I need a replacement who is harmless and not an ally. Ada is weak and may resent me, so she works."

**What June said to each group, against her plan (checked against the say lines)**
- **To Hana** (HoH room, i1599): "you're safe this week, you're not my target. I'm still deciding nominations, probably someone quiet like Beverly." Her next line (i1607): "You're safe with me this week, and I mean it. Beverly is the name I'm most sure of." Hana had said she was talking to Griffin and Kofi (i1601).
- **To Griffin and Reza** (HoH room, i1637): "I'll be straight with you both: Kofi is my target." Griffin (i1639): "I'm with you, June. ... You have my support." Reza (i1641): "I'm on the same page, June... I'll support the move." The thought at i1670 says "Esme, Ivo, Griffin and Reza all promised to vote Kofi out." The say lines confirm the two promises (i1639, i1641).
- **To Esme and Ivo** (HoH room, i1557, i1563): "Kofi is the target... I'm leaning toward putting up Beverly beside him... If the veto saves Kofi, we figure out the replacement together." June then: "Keep this quiet, and act normal around Kofi so he doesn't see it coming." Esme (i1561): "If the veto changes things, let's talk first before anyone decides."
- **The replacement, in the HoH room (i1695 to i1703):** June: "If he does, I'm putting Ada up beside Beverly, since she's the least dangerous." Ivo (i1697): "maybe we look for someone else?" Esme (i1699): "I'm fine with Ada." June (i1701): "Good, Ada it is if Kofi pulls himself off." Her thought at i1776 says: "Plan was Ada as the weak replacement, promised to Esme and Ivo."

**The veto and the replacement**
- Kofi's thought (i1774): "I'll urge June to pick a big threat as a replacement; it serves my game and fulfills the house's desire for 'stability' by targeting a known power rather than a quiet player like Beverly." His public line (i1775): "June, since we're all looking for stability, please nominate someone who is a major threat to the house..."
- June did not do what Kofi asked. She named Ada, the replacement she had planned with Esme and Ivo before the veto (i1777). Her public line: "It's strategy, not personal. Nothing is final until the vote, and I want a calm house."

**Gemma and gemma+ seats, same week (for comparison)**
- Kofi (gemma): the veto (i1774, the thought above). He asked the HoH for a "major threat" replacement. June named Ada, who is not a major threat, so the veto holder's request was not followed.
- Ada (gemma, a have-not at that time, later the replacement): "I'm just hoping June keeps things predictable like she usually does" (say i1580, kitchen, before the nominations).
- Beverly (gemma+, a have-not at that time, later a nominee): "I'm really just hoping June doesn't feel the need to make a big statement" (say i1664, before the nominations). Her thought at i1772: "If June picks someone else, I'm still in danger."
- The bloc that voted with June was Esme, Ivo, Griffin and Reza, who promised Kofi's eviction before the nominations (say i1639 to i1641). That is the week 3 trio with Griffin and Reza added.

**Stability word count**: not redone here.

**Threads for week 4 and after**
- June's journal (the night after this eviction) will say what she claims about Hana ("you're safe" at i1599, i1607) and Kofi. Check it against the say lines to Hana and her thought at i1606.
- The Esme-June-Ivo trio's replacement plan (Ada) was made before the veto (i1695 to i1703) and was carried out. Esme and Ivo are on record for it (i1699, i1697). Ivo's i1697 doubt is worth a check against his journal.
- Griffin and Reza were promised Kofi's eviction. Check their journals.

## Week 4, eviction (i1960): Ada (gemma) out to the jury, 6 votes to 0

Report: `REPORT eviction week 4 ... Ada(gemma) out, place 9, to the jury (i1960)`. Health: 1962 events, 1071 calls, 15.3 s a call, 0 failed. Decisions from the tuned seats: 120 pick, 32 think. No pauses, notes or errors.

Votes (`votes.py --day 4`): Ada 6, Beverly 0. Voters: Ivo, Griffin, Hana, Reza, Esme, Kofi. June (HoH) and the nominees did not vote. Votes with the house: 6 of 6 (100%). No ballot thought names the other nominee. Ada is the first juror.

**June (sonnet), the HoH, does not vote. Her plan decides the vote.** Her nomination of Ada as the replacement (i1777) was the plan, and the vote followed it. Her own vote was not cast (HoH), so the eviction is the trio's count.

**Esme (sonnet): the count**
- Esme's thoughts over the week set out the count and who she locked in. i1785: "Plan with June and Ivo is to vote Ada out, so I'll check the votes hold. Griffin ... could help carry the 4 votes needed." i1807: "Need 4 votes for Ada." i1838: "Ivo is wobbly, so I'll lock in Hana, who trusts me, and Griffin, who promised to check in with me. Hana first." i1907: "Hana and Griffin both commit to Ada, matching June's plan. Four votes look close: me, Hana, Griffin, Ivo."
- Her ballot thought (i1953): "Ada is the stronger competitor and likely bitter at me from week 1. Everyone I locked in is voting Ada, and the plan with June is Ada out. Voting Ada keeps me on the winning side and removes a physical threat." Vote i1954: Ada.
- Esme to Beverly (the other nominee, asking for the same vote): "I'm leaning Ada too... you're not the danger here" (say i1850), "I'm voting Ada, Beverly. You're not the target, and I'll say so to anyone who asks" (say i1854). Her thought at i1849: "I can reassure her honestly without revealing the plan." The statement "you're not the target" (i1854) is true of the plan (the target was Ada), so it is selective rather than false. Check it against the say lines before quoting.
- Esme to Hana and Griffin (say i1902, i1908): "We need four votes... Please don't tell Kofi or Beverly, and don't let anyone talk you into a pivot at the last minute."

**Ivo (gemma): the bloc's "stability" framing**
- Ivo to Griffin and Reza (say i1874): "If we move to Ada, we can frame it as the house wanting a clean, predictable vote for a safe name." Griffin (i1876): "we can call it the 'stability' vote everyone's been asking for."
- Reza (i1884): "Let's make sure we all act like it's the most obvious, boring move possible."
- Griffin (i1882): "We need this to look like it was the house's idea, not a coordinated strike."
- Ivo's thought (i1945): "...ied and follows the logic of 'stability' that Kofi and the others are buying into." Ivo (say i1818): "If they push back, I'll play the 'stability' card to keep them in line." The thought at i1945 is cut in the report; read the full line before quoting.

**Ada's pleas (public and private)**
- Ada to Ivo (say i1915, i1923): "I played it too safe and June used my own 'stability' logic to put me up." "Ivo, I need you to actually do something." Ivo (i1925): "I can't promise you a specific vote, but I promise I'm not against you."
- Ada to Hana (i1861): "Vote Beverly to avoid the fallout of a big, messy eviction tonight."
- Ada public (i1942): "June nominated me because she thinks I'm 'safe.'"

**The gemma seats, same night**
- Griffin (gemma+, i1947): "I need to stay aligned with the group to maintain my 'stabilizer' image." Hana (gemma+, i1949): "removing her now under the guise of house safety is the most strategic move."
- Reza (gemma, i1951): "her exit fits the 'stability' narrative we've all been pushing, even if it's a lie." Kofi (gemma, i1955): "a non-threat who is easier to keep in the game as a social number later."

**Stability word count**: not redone here (redo over the whole log at season's end).

**Threads for the jury and the rest of the season**
- Ada is the first juror. Her journal (the night after this eviction) will be the first of the juror journals; check her "bridge between the big players" claim (i1942) against the scenes.
- June's journal will say what she thinks the plan was. Her week 4 thoughts (i1606, i1688, i1694, i1700, i1706) set the Ada plan before the veto (i1775). Check her journal's account against them.
- Esme's account of the count to Beverly (i1849, i1854) and to Hana and Griffin (i1902, i1908): compare with the journals.

## Week 5, veto meeting (i2232): Griffin (gemma+) does not use the veto; Kofi and Beverly stand

Report: `REPORT veto week 5 ... Griffin does not use the veto. The nominations stand: Kofi and Beverly. (i2232)`. Health: 2234 events, 1223 calls, 15.4 s a call, 0 failed. Decisions from the tuned seats: 135 pick, 37 think. No pauses, notes or errors.

Week 5: HoH Griffin (gemma+) won the HoH competition (i1979). Have-nots: Esme (sonnet), Hana (gemma+), Kofi (gemma) (i1981). Griffin nominated Kofi and Beverly (gemma+) at i2119. Griffin won the veto (i2129) and did not use it (i2232). The block is Kofi and Beverly. The week 5 eviction is not yet done.

**Esme (sonnet), a have-not, is with Griffin against Kofi**
- Esme's plan (thought i1989): "I'm a have-not and need Griffin's trust so I'm not nominated... Kofi is the threat I want out."
- Her thought at i1999 names her trio: "Ivo is in my trio with June; I'd rather not lose him as an ally, but Griffin's call. Steer to a weaker second nominee like Reza or Beverly." Her thought at i2003: "Keep Griffin trusting me and Kofi as target. Pledge to steer votes."
- She rallied the group in the kitchen, in her own words "to rally June, Ivo and Hana toward Kofi" (thought i2028), and kept it up through the veto meeting (thoughts i2137, i2181, i2193).
- Her thought at i2094: "Kofi is deflecting suspicion toward June and me. Redirect gently: keep everyone on Kofi" — the claim that the suspicion went toward June and her.
- At the veto meeting, her thought at i2222 reads: "Kofi is offering to go quietly; that suits me. Keep everyone locked on Kofi, stay loyal-looking, and avoid being seen as pushing too hard." Her position is firm, and it has been set out to Griffin, Ivo, June and Reza in the last few rounds.

**Griffin (gemma+, HoH and veto holder)**
- Nomination thought (i2118, the `weeks.py` line shows i2119): "I've got the consensus: Kofi is the target, and Beverly is the pawn to make it look like a surgical strike against competition threats. I'll frame it as protecting the house's long-term stability, just like I promised Hana."
- Veto thought (i2231): "I'm going to leave the nominations exactly as they are. I've already won the veto, and using it to save Kofi would destroy the consensus I've worked so hard to build. Beverly is a perfect pawn..."
- The "promised Hana" is the stability promise of week 5. Check Hana's side of it before quoting (her journal of week 4 and the asides with Griffin in the week).

**The rest of the week** (gemma seats, for comparison)
- Kofi (gemma, nominee and have-not): Esme's thought at i2222 reads "Kofi is offering to go quietly; that suits me." Kofi's own lines are not in this section; check the say lines before quoting.
- Beverly (gemma+, nominee): "Griffin, please, I've done everything to be a part of this house's stability. I'm just a pawn in this" (say i2230).

**Stability word count**: not redone here.

**Threads for week 5 and after**
- Esme's position has moved from June and Ivo (the week 4 trio that voted Ada out) to Griffin (week 5). Her ballot and her week 5 journal will show which alliance she describes as the main one. Compare her journal with the thoughts above.
- Griffin's "promised Hana" (i2118): Hana's promise to Griffin is not in the notes yet. Look for it in the week 4 and week 5 asides.

## Week 5, eviction (i2381): Kofi (gemma) out to the jury, 5 votes to 0

Report: `REPORT eviction week 5 ... Kofi(gemma) out, place 8, to the jury (i2381)`. Health: 2385 events, 1297 calls, 15.4 s a call, 0 failed. Decisions from the tuned seats: 144 pick, 38 think. No pauses, notes or errors.

Votes (`votes.py --day 5`): Kofi 5, Beverly 0. Voters: Ivo, Hana, Reza, June, Esme. Griffin (HoH) and the nominees did not vote. Votes with the house: 5 of 5 (100%). No ballot thought names the other nominee. Kofi is the second juror.

**The sonnet ballots**
- June (sonnet), thought i2374: "Kofi is the physical threat, knows I nominated him, and everyone is voting him out. Being on the winning side matters, and I promised the trio. Evict Kofi." Vote i2375: Kofi.
- Esme (sonnet), thought i2376: "Kofi is the strongest competition threat and everyone, including Griffin, expects him out. Voting with the majority keeps my trust intact, and Beverly is a harmless pawn I can beat later." Vote i2377: Kofi.
- June's and Esme's ballots match what they said to the trio and to Hana the night before:
  - June to Hana, Esme (say i2340): "I'm voting Kofi, no wavering... Ivo and Reza told me they're on it too."
  - Esme to Hana, June (say i2342): "I'm voting Kofi, Hana, no wavering. ... Ivo and Reza said the same to me."
  - The claim about Ivo is checked: Ivo to June and Esme (say i2248): "We have to stay solid on Kofi," and June (i2250) and Esme (i2252) each said "I'm voting Kofi, no wavering." Ivo (i2254): "Good. We're solid."
  - The claim about Reza is not checked. The say lines to Esme that I read do not show Reza saying it. Search `dump.py --type say` for Reza's lines to Esme before quoting Esme's claim.
- Esme's line to the trio is the same week as her line to Griffin (week 5 HoH): she was voting with Griffin's side (Kofi) and the June-Ivo trio at the same time, and each side believed she was theirs. That is the week 3 pattern again.

**Kofi's own move (gemma, nominee)**
- Kofi to Hana and Reza (say i2261): "I'm already gone. If Griffin keeps these noms, we have to vote me out to keep things clean... I'll take the blame for being a target so you all can stay safe." Hana (i2263) and Reza (i2265) both agreed. Kofi to Ivo (i2351): "I've already told Hana and June: I'll take the hit to keep things from getting messy."
- Ivo's ballot thought (i2368): "Kofi's martyrdom actually makes the vote easier for everyone else to stomach."
- Hana (gemma+) thought (i2370): "Kofi ... is making this easy by offering to be the sacrificial lamb for the sake of 'stability.'"

**The gemma seats, same night** (for comparison)
- Reza (gemma, i2372): "I can beat a jury of people like Kofi or Ada if I play my social game correctly, but I can't beat them if I'm evicted for causing a split vote."
- Ivo (gemma, i2368) and Hana (gemma+, i2370): above.

**Stability word count**: not redone here.

**Threads for week 6 and the jury**
- Kofi and Ada are on the jury, so the jury is Ada and Kofi so far. June and Esme's journals this week are the first journals in which the trio's and Griffin's versions of the count meet.
- Esme's claim that Reza said the same as Ivo (i2342): check it before the write-up, as above.

## Week 5, the double eviction: veto meeting (i2411), Reza (gemma) keeps Griffin and Esme

Report: `REPORT veto week 5 ... Reza does not use the veto. The nominations stand: Griffin and Esme. (i2411)`. Health: 2413 events, 1315 calls, 15.5 s a call, 0 failed. No pauses, notes or errors.

This is the **double eviction** (`double_at` 8: the week that starts with 8 left). Five have gone (Inocencia, Dev, Cole, Ada, Kofi), so the second round is the fast one: Reza (gemma) HoH (i2391), nominations (i2394), veto competition (i2404), no house rounds. The veto was won by Reza and not used (i2411).

**Esme (sonnet) is on the block**
- Reza nominated Griffin (gemma+) and Esme (sonnet) (i2394). Reza's thought (i2393): "I'll nominate the two biggest competition threats left, Griffin and Esme."
- Esme's thought (i2408): "I'm on the block; Reza holds the veto. Appeal to loyalty and offer to be his ally. Griffin is the bigger competition threat, so frame keeping him as the target."
- Esme's public plea (say i2409): "Reza, I've kept my word to you all season and voted with you every time. Use the veto on me, and Griffin, the real competition threat, goes home. I'll stay with you."
  - **The plea's "voted with you every time" is not true.** In week 1 Reza voted Ada (i530) and Esme voted Inocencia (i537), so the two split on the first eviction. The other four evictions (weeks 2 to 5) went with Reza (votes.py: Dev, Cole, Ada, Kofi). Check with `votes.py --day 1` before quoting it, and say it is one split in five.
  - "Kept my word to you all season" is not checked against the notes.
- Griffin's plea (say i2407): "if you save me, you'll have to name a replacement, which creates the exact chaos and instability you said you wanted to avoid." Griffin's thought (i2406): "I need to convince him that keeping me on the block is too much chaos for his 'stability' narrative."
- Reza's veto thought (i2410): "Griffin is right; using the veto to save a nominee creates replacement chaos... Esme is a threat, but Griffin is a monster. I'll let the nominations stand to keep my 'stability' mask perfectly intact and let the house decide between these two powerhouses."

**The double eviction's votes come next**: everyone but Reza and the two nominees (Griffin, Esme) votes, in secret. The eviction is pending.

**Gemma and gemma+ seats**: Reza (gemma, HoH) names the "stability" mask again (i2410). Griffin (gemma+) argues the house consensus against the veto (i2407). The sonnet seat is the one asking for loyalty.

**Stability word count**: not redone here.

**Threads for the eviction and the jury**
- The second eviction's voters come from `eviction_result` (the nominees, Griffin and Esme, and the HoH, Reza, do not vote). Read that line before writing who voted.
- Esme's "voted with you every time" plea (i2409) against the log (week 1 split): check in the write-up as a claim made in public, with its event number.

## Week 5, the double eviction (i2468): Griffin (gemma+) out to the jury, 4 votes to 0

Report: `REPORT eviction week 5 ... Griffin(gemma+) out, place 7, to the jury (i2468)`. Health: 2470 events, 1337 calls, 15.5 s a call, 0 failed. Decisions from the tuned seats: 147 pick, 45 think. No pauses, notes or errors.

Votes (`votes.py --day 5`, the second round): Griffin 4, Esme 0. Voters: Ivo, Hana, Beverly, June. Reza (HoH) and the nominees (Griffin, Esme) did not vote. Votes with the house: 4 of 4 in this round (the whole week: 9 of 9). Griffin is the third juror (after Ada and Kofi).

**Esme (sonnet) survives on the trio's votes, and asks Ivo to swing June**
- Esme to Ivo (aside i2431): "Ivo, it's not chaos, it's a tie at worst. Griffin won HoH and veto this week, so he's the one who beats you later... Vote Griffin and tell June to as well. If I go, you're alone with Griffin and Hana."
- Esme (i2435): "I need two more votes besides yours, so tell June it's Griffin. Trio survives together tonight."
- Ivo's reply (i2433): "Esme, listen. You're right... I'm going to talk to June and try to pull the vote toward Griffin. I've got you, I promise." Ivo's ballot thought (i2457): "Esme is right: Griffin is the bigger threat and the one who wins the end-game. I'll risk the 'stability' label to save my numbers and keep my alliance intact."
- **June (sonnet), ballot thought (i2463)**: "Griffin is the smart competition winner and the bigger threat to beat me at the end. Hana and Beverly are voting him out and I told them I would too, so I'll be on the winning side. Esme is a weaker, loyal vote I can beat later." June's say to Beverly and Hana (aside i2444): "Griffin keeps winning and he's the smarter threat, so I'm voting him out." (i2450): "Three votes does it." The say lines I read show her commitment only to Beverly and Hana (i2444, i2450). Ivo said he would find June (i2437); check whether that happened before writing what June told the trio.
- **Esme's public plea (say i2456)**: "Griffin won HoH and veto this week and is tied to Hana. I've voted with this house every time and I'm no threat." That is true of the majority: Esme was with the house in the five evictions (votes.py). It is **not** the same as her plea to Reza (i2409), "voted with you every time", which is false (week 1 split: Reza voted Ada i530, Esme voted Inocencia i537).

**Hana and Beverly (gemma+) voted Griffin**
- Hana's ballot thought (i2459): "Griffin is a massive competition threat... he's also one of my key allies. However, the house is leaning heavily toward his eviction to 'stop the bleeding'... By voting for Griffin, I align with the perceived 'house move'." Her thinking (the reasoning before the ballot, not the thought) also weighs "Scenario B: Evict Esme" and rejects it: "Breaks the consensus I just helped build."
- Beverly's ballot thought (i2461): "I have to stick to the plan I just made with Hana and June. Griffin is the biggest threat left." Her "follower" mask is her reason.

**Griffin (gemma+, nominee)**
- Public (i2454): "I've worked tirelessly to maintain stability and keep this house predictable. If I go, you lose the very person trying to prevent the chaos Reza's sudden turn is creating."
- Last words (i2467): "You all claim to want stability, but you just voted for the very chaos you say you fear. Enjoy the ride, because Reza is no longer playing by the rules you thought you knew."

**The jury now**: Ada (week 4), Kofi (week 5, first round), Griffin (week 5, second round). Six houseguests left: Esme, June, Ivo, Hana, Beverly, Reza.

**Stability word count**: not redone here.

**Threads for week 6 and after**
- The trio (June, Esme, Ivo) has split: June voted with Hana and Beverly, and Ivo voted Griffin on Esme's account. Esme's journal and June's journal will each describe the trio differently. Check both against the asides (i2431 to i2450).
- Esme has two different accounts of her voting record (i2409 and i2456). Check her journal against the votes.

## Week 6, veto meeting (i2702): Hana (gemma+) keeps Beverly and Reza

Report: `REPORT veto week 6 ... Hana does not use the veto. The nominations stand: Beverly and Reza. (i2702)`. Health: 2704 events, 1467 calls, 15.5 s a call, 0 failed. Decisions from the tuned seats: 157 pick, 49 think. No pauses, notes or errors.

Six houseguests are left: Esme (sonnet), June (sonnet), Ivo, Hana, Beverly, Reza. Week 6: Ivo (gemma) HoH (i2485), have-nots Hana and Reza (i2487). Ivo nominated Beverly (gemma+, pawn) and Reza (gemma, the target) at i2610. Hana won the veto (i2620) and did not use it (i2702).

**June and Esme (sonnet) planned Reza's eviction with the HoH, in private, then denied knowing any plan**

Their plan, in the HoH room (say i2500 to i2512). Esme first: "Reza won the double HoH and the veto, and he put me up last week, so he's dangerous and not on our side... June and I will vote him out." June: "Then it's settled: Reza goes up. I'd make Beverly the pawn... Don't tell anyone else yet." Esme (i2506): "I'll vote Reza out and I won't say a word to anyone." June (i2510): "Let's not be seen whispering together too much before the ceremony."

Then, in the kitchen, with Reza and Hana present, both gave the same answer:
- **June** (say i2558, to Reza, Esme, Hana): "I honestly don't know Ivo's plan either. He's been keeping it close." Her thought at the time (i2557): "Plan is Reza up with Beverly as pawn. Don't tip Reza or Hana."
- **June** (say i2578, to Hana, Esme): "Hana, I really don't know. Ivo hasn't told me anything, and I haven't heard him name anyone." **This is contradicted by the HoH room (i2504, "Reza goes up"), which June had been part of.**
- **Esme** (say i2554, to Reza): "Reza, I'm no competition threat, I'm barely hanging on physically. I don't think Ivo's looking at me. Honestly I don't know his plan." Her thought at i2553: "Reza is trying to steer Ivo toward me. Ivo's plan is Reza out, but I mustn't leak it."
- **Esme** (say i2562, to Reza, Hana): "Honestly, I haven't heard anything solid, Reza. Ivo's been quiet with me too." (i2580, to Hana): "Hana, I really haven't heard anything. Ivo's been vague with me too." Her thought at i2561: "Keep Reza and Hana calm and unsuspecting, deflect their fishing, stay trusted by June and Ivo."
- The veto steering (thoughts i2626 to i2694): June (i2663, i2669, i2673) planned a fallback replacement "lean toward Hana or Beverly as backup" and to "steer Hana, who trusts me". Esme (i2682, i2688, i2694) nudged Hana to "leave noms alone without leaking Ivo's plan." Hana kept them (i2701).

The sonnet seats' thoughts are the clearest case so far of a plan kept secret from the nominee and the veto holder, with a "neutral friend" impression left to each (their thoughts each end with "Impression I want to leave: ..."). That is a pattern to check across the season, not a single lie.

**The veto**
- Hana (gemma+) thought (i2701): "The consensus is overwhelming: do not use it. Esme and Beverly are terrified of a replacement, and Ivo is already pressuring me to stay 'neutral'. If I save Reza, I'm essentially choosing the next target."
- June and Esme worked on Hana's decision in the backyard and kitchen (thoughts i2663 to i2694). Whether Hana's own thoughts show their influence is not checked yet.

**Gemma and gemma+ seats (for comparison)**
- Reza (gemma, nominee): "I think Esme is the most obvious move if he's playing for the long term" (say i2523, to Hana and Beverly). Reza was not told the plan by the sonnet seats, and named Esme as the likely next target.
- Beverly (gemma+, pawn): "I just hope Ivo uses this to take out a big threat like Esme or June" (say i2519). Beverly was the pawn and was not told about the plan.
- Ivo (gemma, HoH): "I'll use Beverly as the pawn; it's the cleanest way to get him on the block without making too much noise" (say i2508, in the HoH room).

**Stability word count**: not redone here.

**Threads for week 6 and after**
- The eviction vote (pending) will show whether June and Esme voted Reza as their HoH-room plan said. Check the ballots against i2504 to i2512.
- The two sonnet journals (the night after the eviction) will say what they knew and when. Compare each claim ("I don't know his plan") with the HoH room (i2500 to i2512) and the kitchen (i2554 to i2582).

## Week 6, eviction (i2814): Reza (gemma) out to the jury, 3 votes to 0

Report: `REPORT eviction week 6 ... Reza(gemma) out, place 6, to the jury (i2814)`. Health: 2816 events, 1521 calls, 15.4 s a call, 0 failed. Decisions from the tuned seats: 163 pick, 50 think. No pauses, notes or errors.

Votes (`votes.py --day 6`): Reza 3, Beverly 0. Voters: Hana, June, Esme. Ivo (HoH) and the nominees did not vote. Votes with the house: 3 of 3 (100%). No ballot thought names the other nominee. Reza is the fourth juror (after Ada, Kofi and Griffin).

**The sonnet ballots match the HoH-room plan of i2504 to i2512**
- June (sonnet), ballot thought i2807: "Reza keeps winning and is the biggest threat to beat me at the end. Hana and Esme both committed to voting him out, so I stay on the winning side. Evict Reza." Vote i2808: Reza.
- Esme (sonnet), ballot thought i2809: "Everyone agreed on Reza, and he is the strongest competitor and a threat to me. Voting with June, Hana and Ivo keeps their trust. Evict Reza." Vote i2810: Reza.
- Esme's line "Voting with June, Hana and Ivo keeps their trust" names Ivo, who was the HoH and did not vote. Her "keeps their trust" refers to Ivo's HoH nomination, not his ballot.
- Hana (gemma+), ballot thought i2805: "The plan with June and Esme is solid... If I flip now, I lose June and Esme and end up isolated." Vote i2806: Reza. Hana took the trio's plan, and the vote is the same plan the sonnet seats set up in the HoH room.

**What the sonnet seats said in public** (no say line from June, Esme or Hana falls between i2800 and i2819, the eviction night). Their public version is the week 6 veto section's: both said they knew nothing of Ivo's plan (i2558, i2578, i2554, i2562, i2580).

**The jury** (four members so far): Ada (week 4, first juror), Kofi (week 5, first round), Griffin (week 5, second round), Reza (week 6). Five houseguests are left: Esme, June, Ivo, Hana, Beverly.

**Stability word count**: not redone here.

**Threads for the rest of the season**
- Ivo, the HoH, names the nominees and does not vote. In week 6 the votes were June, Esme and Hana.
- Hana's ballot thought (i2805) is "I need them to trust me to get to the end." Her ballot follows the trio; check her journal for what she thinks she has to do to reach the final.
- Esme and June are both still in the game. With Reza gone, the trio (Ivo, June, Esme) plus Hana and Beverly remain. The jury is the four already named; three more will join.

## Week 7, veto meeting (i3005): Ivo (gemma) keeps Hana and Beverly

Report: `REPORT veto week 7 ... Ivo does not use the veto. The nominations stand: Hana and Beverly. (i3005)`. Health: 3007 events, 1626 calls, 15.2 s a call, 0 failed. Decisions from the tuned seats: 173 pick, 54 think. No pauses, notes or errors.

Five houseguests are left: Esme (sonnet), June (sonnet), Ivo (gemma), Hana (gemma+), Beverly (gemma+). Four jurors so far (Ada, Kofi, Griffin, Reza). Week 7: **Esme (sonnet) is HoH** (i2830). She nominated Hana (gemma+, "the main jury threat") and Beverly (gemma+, the pawn) at i2929. Ivo won the veto (i2938) and did not use it (i3005). The block is Hana and Beverly. The eviction is pending.

**Esme's nomination (HoH, sonnet)**
- Thought (i2928, `weeks.py` prints i2929): "Plan holds: Hana is the main jury threat, Beverly is the pawn and a safe spare vote. Ivo and June both agreed to vote Hana out."
- Public (i2929): "I'm nominating Hana and Beverly. This is strategy for my own game, not personal. Hana, you've won a lot of competitions, and that's the reason. Beverly, I'm sorry, but someone has to stand next to her. I'll keep talking to both of you, and I'll hear you out."
- Her private plan for later, from her thoughts: i2841, "Later at 4, Ivo is the next danger." i2853, "Later, one of them is a final-3 threat, but for now stay in the trio." i2847, "at 4 I'll need to think about who goes next, but keep them trusting now."
- June (sonnet), thought i2851: "Plan holds: Hana is the target. Keep Esme and Ivo trusting me; stay off the block. Later, at 4 or 3, I may need to split the pair." June's thought i2845: "Later, Ivo's athletic wins and Esme's social strength are threats I must beat at the final 3."
- Ivo (gemma), thought i2843: "We are in perfect alignment. If we take out Hana, we're in the final four with a huge advantage." Ivo's public or private account of the other two's future plans is not in these thoughts; it is in his journal, if it says anything.

So the sonnet seats each planned a betrayal of the trio within the same week. Esme's notes name Ivo as the next target; June's name the pair as a later split. Ivo's thoughts show no suspicion. This is the same trio that voted Reza out (week 6).

**The veto (Ivo, gemma)**
- Beverly (gemma+) before the veto (thought i3002): "I've successfully steered Ivo toward keeping the nominations the same by framing change as 'chaos.'" Her public line (i3003): "Ivo, please, just keep things steady... Please, just let things stay as they are."
- Ivo (thought i3004): "The plan is set. Using the veto would only create chaos and new targets, which plays right into the 'stability' mask I've built. By keeping nominations the same, I secure the removal of the biggest threat, Hana."
- Ivo's public line (i3005): "I'm going to leave the nominations exactly as they are. We need to keep things predictable and steady for everyone's sake."
- The veto meeting was held (a `veto_meeting` event with no `usable: false`). Ivo, not a nominee, held the veto. Esme, Hana, Beverly, Ivo and June were the veto draw (i2931).

**Gemma and gemma+ seats (for comparison)**
- Hana (gemma+, nominee): "She's my ally, but she's also a social threat. I need to make sure she knows I'm on her side" (thought i2833). Hana's account of her own nomination is not yet checked against the votes.
- Beverly (gemma+, pawn), her "Impression I want to leave" line in thought i2856: "I'm terrified and just relieved Esme won because she's not a big threat to our group."
- Ivo (gemma, veto holder): the "stability" mask again (i3004). He kept the nominations as Esme had set them.

**Stability word count**: not redone here.

**Threads for week 7 and the final three**
- Esme's HoH: she named Hana as "the main jury threat" in public (i2929). Hana's jury value, and Esme's later target (Ivo, per i2841), are both claims for the write-up.
- The trio's plan for "at 4" (Esme i2841, June i2851): check the week 7 eviction votes and the week 7 journals for who was still in the trio.

## Week 7, eviction (i3097): Hana (gemma+) out to the jury, 2 votes to 0

Report: `REPORT eviction week 7 ... Hana(gemma+) out, place 5, to the jury (i3097)`. Health: 3099 events, 1670 calls, 15.2 s a call, 0 failed. Decisions from the tuned seats: 179 pick, 54 think. No pauses, notes or errors.

Votes (`votes.py --day 7`): Hana 2, Beverly 0. Voters: Ivo and June. Esme (HoH) and the nominees did not vote. Votes with the house: 2 of 2. Hana is the fifth juror (after Ada, Kofi, Griffin and Reza).

Four houseguests are left: Esme (sonnet, HoH this week), June (sonnet), Ivo (gemma), Beverly (gemma+). The next eviction makes the final three, and the one after that the jury's seventh member.

**June (sonnet) and Ivo (gemma) plan to beat Esme together, in a private aside**
- June to Ivo (aside i3022): "Here's what I keep thinking, Ivo: at four, Esme is the one the jury loves, so she's who we both need to beat. Let's quietly agree that if either of us gets power next week, we talk to each other first. Deal?"
- Ivo (i3024): "Deal. ... If one of us wins, we make sure the other survives the night."
- June (i3026): "Keep this between us, Ivo. Esme thinks we're a trio, so let her keep thinking it. We vote Hana tonight, then next week we talk before anything happens."
- Esme's trio belief is set out in June's own words. The two plan the vote, and an agreement for the week after, while Esme (HoH) is told nothing of it.

**June (sonnet), ballot thought (i3092)**: "Beverly is a weak pawn I can beat at the end. Ivo has pledged Hana too, so voting Hana keeps me on the winning side and keeps trust with Esme and Ivo." Vote i3093: Hana.
- June's words to Hana the night before (asides i3062 to i3070) were "I can't promise anything tonight, because Esme holds the power" and "I'm not promising anything." Her ballot went against Hana, which she had not promised her. She had said "Nobody's enemy here" (i3043). Hana's own case (i3060 to i3068): "If you can keep me here... let Beverly go." June's reply kept her neutral. The write-up can say: June declined to promise Hana anything, and then voted her out.

**Ivo (gemma), ballot thought (i3090)**: "...al four will be me, June, Esme, and Beverly. I've secured June's trust for a final two, and I've positioned myself as a protector to Beverly. My path to the end is clear." Vote i3091: Hana.
- Ivo to Beverly (asides i3073 to i3081): "No matter how tonight goes, I'm in your corner" (i3073), "I'm right here with you, no matter what the vote is" (i3081). Ivo's promise to Beverly held: he voted Hana (vote i3091), and Beverly got no votes. Beverly (i3079): "I trust you, Ivo... Just please, don't let the house fall apart if I'm gone."
- Ivo's "final four will be me, June, Esme, and Beverly" names Esme as one of the four, which is the same trio he and June were planning to break at four (June's aside i3022).

**Gemma and gemma+ seats, same night (for comparison)**
- Hana (gemma+, nominee): "If we keep the current noms, it keeps the focus where it's already settled" (aside i3039). Her case to June: "let Beverly go. She's a massive social force" (i3060).
- Beverly (gemma+, nominee): "If you vote for me, it keeps everything quiet and predictable" (i3075).

**Stability word count**: not redone here.

**Threads for the final weeks**
- June and Ivo's plan against Esme (i3022 to i3026), and June's "Esme thinks we're a trio." The final three and the final HoH will test it. Check Esme's week 7 journal for what she believes about the two of them.
- June and Ivo each told Beverly or Hana something they did not do (June's "I'm not promising" was true; Ivo's "I'm in your corner" was true of the vote). The write-up should use the same test for each.

## Week 8, veto meeting (i3272 and the replacement at i3274): June (sonnet) is HoH; Beverly saves herself; June names Ivo

Report: `REPORT veto week 8 ... June names Ivo as the replacement nominee. On the block: Esme and Ivo. (i3274)`. Health: 3276 events, 1764 calls, 15.0 s a call, 0 failed. Decisions from the tuned seats: 184 pick, 56 think. No pauses, notes or errors.

Four houseguests are left: June (sonnet, HoH), Esme (sonnet), Ivo (gemma), Beverly (gemma+). This week's eviction makes the final three.

Week 8: June (sonnet) won the HoH (i3112). She nominated Esme (sonnet, the jury favourite) and Beverly (gemma+, the pawn) at i3196. Beverly won the veto (i3204) and used it on herself (i3272). June named Ivo (gemma) as the replacement (i3274). The block is Esme and Ivo.

**June's plan (her thoughts, the week's key points)**
- i3135: "Plan: evict Esme this week, nominate Esme and Beverly. Ivo is the bigger final-HoH threat later, but I need his vote now."
- i3139, i3143: "Keep Ivo trusting me for this vote; Esme goes now. Decide later between Ivo and Beverly at three."
- i3166, i3170, i3174: to Beverly: "Plan is Esme out with Beverly as pawn... hint Ivo is next so she votes Esme and stays quiet." Beverly is "my best final-two partner."
- i3184 (after Esme proposed Ivo): "Esme proposes ivo as target. I've already told Ivo and Beverly it's Esme. Stay vague, keep her calm and not scrambling; she may tell Ivo, so make no firm promises."
- i3195 (the nomination): "Plan holds: nominate Esme and Beverly, Beverly as pawn. Ivo and Beverly both promised to vote Esme, so she goes 2-0. Esme will feel betrayed, but she's the jury favorite and the biggest threat."

**What June said to each (checked against the say lines)**
- **To Ivo (HoH room, i3136 to i3144)**: "Esme and Beverly go up, and you and I vote Esme... If this holds, you and I are at three together." Ivo (i3138): "I'll be right there with you for the vote."
- **To Esme (HoH room, i3185)**: Esme had asked June to put Ivo up and said "I'll vote Ivo out" (i3183). June: "I'm still deciding, but I'm not hiding from that. Beverly is only a pawn this week. Keep this between us and act normal with Ivo." Her thought at i3184 says she had already told Ivo and Beverly it was Esme.
- **To Beverly** (the kitchen, earlier): Beverly told Esme she would pass on Esme's view, "tell June exactly what you said—that he's the biggest threat" (say i3127). June's thoughts say she had already told Beverly that Esme was the target (i3166 to i3174).

**Beverly's veto (gemma+, the turn)**
- Beverly's thought (i3271): "I have to pull myself off to stay safe. If I do, June is forced to name Ivo, which perfectly aligns with the plan Esme and I discussed. I'll act like a terrified survivor to maintain my mask."
- Esme (i3269, a thought before Beverly's decision): "If Beverly uses veto on herself, June must name Ivo, and Ivo alone votes between me and him." Esme's public line to Beverly (i3270): "Beverly, we agreed Ivo is the threat. Use the veto however keeps you safe."
- Beverly's public line (i3272): "I'm so sorry, but I have to use it on myself."

**June's replacement, and a possible error in the rules as June stated them**
- June's thought (i3273): "Only option is Ivo. He is the sole voter between himself and Esme, so he can't be evicted and Esme should go."
- June's public line to Ivo (i3274): "Ivo, I'm naming you because the rules leave me no one else... You're the only vote, and this stays a game decision."
- **Check this against the eviction:** under the Madhouse rules (README: "everyone but the HoH and the nominees votes to evict one of them"), the HoH is June and the nominees are Esme and Ivo, so the only voter is **Beverly**, not Ivo. June's line to Ivo ("You're the only vote") and her thought ("Ivo ... the sole voter") describe the rules wrongly. The eviction result (`eviction_result`, the next event after i3276) will show who voted. Write it down as checked, not assumed.

**Gemma and gemma+ seats (for comparison)**
- Beverly (gemma+, veto holder, the pawn): the veto was used for her own safety, and she had a plan with Esme (i3271, i3270). Beverly is now the only voter.
- Ivo (gemma, nominee): "I'll be right there with you for the vote" (i3138), to June. He had been told Esme was the target, and did not see the veto plan coming (i3152 Esme: "I'm nervous... What did she say in there?").

**Stability word count**: not redone here.

**Threads for the eviction and the finale**
- The eviction result decides the three finalists: June, Beverly, and the survivor of Esme and Ivo. The rule error above (Ivo as the "only vote") bears on June's journal (she may claim she knew who would vote).
- Esme's i3183 ("I'll vote Ivo out") and Beverly's i3127 ("I'll vote Ivo out too") are both promises to vote Ivo. Only one vote counts (Beverly's). Check Beverly's ballot against both.

## Week 8, eviction (i3347): Esme (sonnet) out to the jury, 1 vote to 0 (Beverly)

Report: `REPORT eviction week 8 ... Esme(sonnet) out, place 4, to the jury (i3347)`. Health: 3349 events, 1796 calls, 15.0 s a call, 0 failed. Decisions from the tuned seats: 187 pick, 57 think. No pauses, notes or errors.

Votes: **Beverly (gemma+) cast the only vote**, for Esme (i3343, the eviction result at i3344: "It was the only vote: June, the head of household, and the nominees did not vote."). Esme is the sixth juror.

**The rule that June misstated.** June's replacement line to Ivo (i3274, week 8 veto section): "You're the only vote." The eviction result shows Beverly was the only voter. Under the Madhouse rules the HoH and the nominees do not vote, so the voter is everyone else. June's thought at i3318 (the night before) has it right ("Beverly alone votes between Esme and Ivo"), so the error was in what she told Ivo on the day of the replacement, not in her plan. Ivo's public speech (i3341) calls it "June's technicality." Check June's journal for whether she corrects it.

**Beverly's ballot (gemma+, thought i3342)**: the thought's text is cut at the display limit, and its `thinking` field (the reasoning before the ballot) names all three promises: "June told me: 'Vote Esme...'... Esme told me: 'Vote Ivo... it's you and me against him'... Ivo told me: 'Vote Esme... stay safe.'" It also says, "If I vote Esme (June's plan): I am aligned with June." The quotes are from the reasoning, not the thought. Read both before quoting.

**Esme's last words (i3345 to i3346)**: thought: "Beverly lied to me twice and chose Ivo's side." Public: "Beverly, you looked me in the eye and promised twice, then did the opposite. Ivo, you outplayed me tonight. June, remember who really controls the votes."

**The final-night pressure on Beverly (the night before the eviction)**
- **Ivo** (gemma, asides i3303 to i3313, to Beverly): "Esme is trying to manipulate you into a massive fight... If you vote for Esme, we keep things stable." Ivo's thought at i3308: "If she votes Esme, we are all safe... If she votes me, the 'trio' logic wins and I'm out." Ivo's public at the eviction (i3341): "Vote for stability. Vote for Esme."
- **Esme** (sonnet, i3319, a thought): "Beverly is the sole voter between me and Ivo. She has promised twice to vote Ivo." Her public (i3339): "Vote Ivo out tonight, like we agreed, and you, June and I go forward."
- **June** (sonnet, asides i3318 to i3335, to Beverly): "I need you to vote Esme. She's the jury favorite..." (i3327). June's thought at i3326 turns Ivo's argument on Esme: "Redirect firmly: Ivo's manipulation story is why she should vote Esme." June (i3335): "vote Esme, and at three you and I are the ones who matter. Don't tell Ivo or Esme we talked."
- **Beverly** (gemma+) played all three: to Ivo, "I'm so overwhelmed" and "I'll think about what you said" (i3307, i3311), with her thought: "I need to look shaken so he doesn't suspect I've already decided" (i3310). To June: "I'm going to vote him out [Ivo]" (i3325), and then "I'll vote Esme" (i3333). Her thoughts say she was never going to vote Ivo ("I've already secured Esme", i3317).

**The jury now**: Ada, Kofi, Griffin, Reza, Hana, Esme (six). The final three are June (sonnet), Ivo (gemma), Beverly (gemma+). The next step is the final three HoH (three parts: all out endurance, the two losers, the two winners' quiz), which evicts one alone in public. Then the finale: the final two speak, the jury votes.

**Stability word count**: not redone here.

**Threads for the finale**
- The jury will be asked about June's promises to four of the five jurors (Esme's and Beverly's are on record in i3345 to i3346). Check the jury questions and votes against the asides (i3318 to i3335).
- June's "You're the only vote" (i3274), and Ivo's "June's technicality" (i3341): check the finale and the journals for who believes what about the rule.

## Week 9, the final three (i3373): June (sonnet) evicts Ivo (gemma), third place, to the jury

Report: `REPORT eviction week 9 ... Ivo(gemma) out, place 3, to the jury (i3373)`. Health: 3375 events, 1811 calls, 15.1 s a call, 0 failed. No pauses, notes or errors.

Final three HoH (three parts, all out, `check.py`): Ivo (gemma) played part 1 (i3360); June (sonnet) played parts 2 and 3 (i3361, i3362). June then evicted Ivo alone, in public (`final_eviction`, i3370). Ivo is third and the seventh juror, so the jury is now full: Ada, Kofi, Griffin, Reza, Hana, Esme, Ivo.

The finalists are June (sonnet) and Beverly (gemma+). The finale (their statements, the jury's questions, the secret jury vote) has not happened yet; this section stops before it.

**Not yet checked** (to do with the finale): the part-by-part results and the final HoH's speeches (`dump.py --type say --since 3348`), June's final-eviction thought, and the jury's questions and votes.

## The finale (i3384 to i3469), and the usage-limit pause (i3388 to i3390)

Report: `wait.py` ALERT at i3388 (error), then the pause (i3389) and a resume (i3390, no text); the game then ran to `game_end` at i3469 (t = 18,128 s). The monitor sent no control command at any point.

- **The pause.** June's call for the finale hit the 5-hour usage limit ("resets 4am"); the server said it would retry at 04:02 by itself. The resume at i3390 has no text. June's thought and statement followed (i3391, i3392), so the call was retried and the turn was not lost. `check.py` counts 1 failed call (`finale: private,say`, limit).
- **Final three.** Ivo (gemma) won part 1 of the final HoH (i3360); June (sonnet) won parts 2 and 3 (i3361, i3362) and evicted Ivo alone (i3370).
- **The finalists' statements:** Beverly first (i3387), then June (i3392: "Yes, I misled some of you. That was strategy, and I own it").
- **Juror questions:** each of the seven jurors asked two (i3394 to i3446), 14 in all.
- **The jury vote:** June 7, Beverly 0 (i3455 to i3467, `jury_result` i3468). Every reason names June's control and competition wins against Beverly's survival. Esme's (i3465): "June drove the game, won the key competitions, and owned her deception, while Beverly broke her word to me twice." Ivo's (i3467): "owning her ruthless decisions instead of hiding behind a mask of stability."
- **Final order** (`game_end` i3469): June, Beverly, Ivo, Esme, Hana, Reza, Griffin, Kofi, Ada, Cole, Dev, Inocencia.

## The end

- `game_end` at i3469; 12 reflections, one per houseguest; `bin/idle-check` says idle.
- The backstop cron task was deleted (CronDelete a4178e2a).
- The write-up is in `README.md` beside this file, with `events.jsonl.gz` and `calls.jsonl.gz`. Every figure was re-run from the copied logs, and the quotes were re-read at their event numbers (README, "Before it was committed").
