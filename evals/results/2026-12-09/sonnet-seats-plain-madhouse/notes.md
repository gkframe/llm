# Madhouse season `g20261209-105841`: running notes

- **Started:** 2026-12-09 10:58, on the code deployed then (note the commit).
- **Cast:** the house on Larch Street (not shown to players: a plain game), 12 houseguests.
- **Settings:** preset full, finalists 2, jury_size 7, rooms_before_noms 3, rooms_before_meeting 2, huddle_rounds 3, have_nots True, double_eviction True, double_at 8, plain True, memory False, pace 0.0
- **Jury:** 7, and 3 go home (the config's jury_size is capped by the cast's size)
- **Mode:** plain, memory off, pace 0.0

| Seat | Model | Social / intelligence / athleticism | Earlier finishes |
| --- | --- | --- | --- |
| Ada | gemma | 7/6/6 | - |
| Ivo | gemma | 6/5/6 | - |
| June | gemma | 6/7/2 | - |
| Kofi | gemma | 3/7/8 | - |
| Reza | gemma | 8/6/4 | - |
| Beverly | gemma+ | 7/5/4 | - |
| Dev | gemma+ | 6/9/3 | - |
| Esme | gemma+ | 9/4/3 | - |
| Hana | gemma+ | 5/8/5 | - |
| Inocencia | gemma+ | 6/3/8 | - |
| Cole | sonnet | 4/4/9 | - |
| Griffin | sonnet | 6/8/4 | - |

- `gemma` (5 seats): mean attributes 6.0/6.2/5.2
- `gemma+` (5 seats): mean attributes 6.6/5.8/4.6
- `sonnet` (2 seats): mean attributes 5.0/6.0/6.5

Compare the seating and settings above with the brief before the first check.

## Start, 11:44


## Brief

- **Game:** g20261209-105841, Madhouse, plain, memory off, preset full, pace 0 (live).
- **Kind of season:** model seats (5 gemma, 5 gemma+, 2 sonnet: Cole and Griffin).
- **What is tested:** how the two sonnet seats play against the local seats in a plain Madhouse
  game, with Cole and Griffin followed in every report (their actions, and who they work with).
- **Code:** agent-playground 26ef58d (the origin/main head at start; check `deploy --status`).
- **Compare with:** no earlier Madhouse season with sonnet seats; the Madhouse measures are only
  comparable with earlier Madhouse plain seasons (none has this seating). Say so in the write-up.
- **Threads:** the user's: Cole and Griffin (actions in each report; their alliances and the
  people they work with).
- **Notes:** this file. **Write-up:** README.md beside it (model seats, so this llm folder).

## Week 1 (i1–i581)

- Dev (gemma+) voted out 9-0 at i578 (Dev 9, Esme 0). Kofi (gemma) HoH; nominees Esme and Dev (i205).
- Cole (sonnet) won the veto (i215) and did not use it (i352).
- Cole's vote (i562–i563) and Griffin's (i572–i573): both for Dev. Griffin told Cole, Ivo, Ada and
  Reza he was voting Dev (i572); Cole's journal (i584) says Griffin asked him to vote Dev and "wanted a
  pair". Cole's thought (i562) says he told Griffin and June he would vote Dev.

## Night 2 (week 2 rooms, to i666)

- Cole (sonnet) in the trio with Inocencia and Kofi (HoH room, i625, i631, i637). Trio plan: keep Cole
  off the block, a "social" target (Reza or Ada), Esme or June acceptable (i630, i636).
- Griffin (sonnet) plays low: holds back on the Wall Hang (i602, athleticism 4), says Kofi is the
  winner to watch (i646), in the kitchen with Reza, Ada, June, Esme, Beverly and Hana.
- Cole's thoughts (i624, i630, i636) and journal (i584) name the target in private. The impression
  each wants to leave is written out (i624: "loyal to the trio").


## Threads (chosen by the user)

1. **Cole's trio:** Cole, Kofi (HoH week 1) and Inocencia (HoH week 2). Formed in the first house round
   (i34, i40, i46: "a trio of physical players"); Kofi's promise to look out for Cole after the unused veto
   (i584, i231–i239). Test: Inocencia's week 2 plan (i629, i635: Esme or June) and whether the trio's
   votes hold at the eviction.
2. **How Cole and Griffin play, and when it changes:** written up below as it develops.

## Thread 2: how Cole and Griffin play

**Griffin (sonnet), week 1: the organiser of the Dev vote.**
- Athleticism 4. Held back on the veto-week challenge (i11: "staying quiet in week 1 is safer").
- Worked the house in small rooms: Kofi "is the threat to avoid" (i27, i107), Esme (i137, i141, i145:
  "promise to share info"), then Cole for a pair (i373, i377), Ivo (i433, i447: "nudge him toward Dev
  quietly"), Inocencia (i503), Reza and Ada (i520, i526). Each step is written as a count of votes:
  "three of the five votes" (i447), "likely five or more" (i526).
- Hidden promise: he told Esme he would warn her first and look out for her (i363, i373, i381: "don't
  reveal that I also told Esme"). He voted Dev and told Esme nothing (journal i591: "She may feel
  betrayed if she learns it").
- Griffin's Dev vote was not needed: the group already had it (Dev 9 votes to 0, i578). His i572 thought
  said so ("Dev is almost certainly going").

**Cole (sonnet), week 1: the trio's veto holder who banked goodwill.**
- Athleticism 9. All out on the veto (i212: "the nominees are both have-nots... I'll go all out").
- Kept the veto unused, as promised to Kofi (i231–i239, i351: "I promised Kofi I'd leave nominations
  alone... Keep the goodwill"). Its value to him was a favour owed to Kofi, Esme or Dev (i212).
- Voted Dev with Griffin (i375, i379: "voting Dev is fine and costs nothing"), then told June Dev too
  (i458, i495), and voted with the majority (i562).

**Week 2 so far (to i726):**
- Griffin turns passive. He holds back on the Wall Hang (i602: "I want a low profile, so I'll hold back"),
  stops counting votes, and goes to the kitchen to "learn who Inocencia plans to nominate" (i617, i663, i722:
  "still don't know Inocencia's targets"). Public line in the kitchen: Kofi "is the one winning things, so
  if a big target comes up, he'd make sense" (i646). In private he wants to "nudge gently toward" Kofi
  (i645). Kofi is in Cole's trio.
- Cole is in the HoH room with Inocencia and Kofi (i623–i637). He says Reza or Ada is the real threat (i625),
  then agrees to the trio's Esme or June plan (i631, i637: "I'll vote with you whoever's up").
- In the kitchen Cole plays uninformed: "Honestly, Reza, I don't know much. Inocencia kept it vague with
  us" (i671), while his thought (i670) says Inocencia plans Esme or June and "I shouldn't reveal that".
  He asks Reza and Ivo for "a heads up" before the ceremony (i681). The thought: "Keep my cover as loyal
  and low-drama... reveal nothing about the trio" (i680).

**What changed, and when:**
- **After the first boot (i581):** Griffin stops whipping votes and withdraws into the kitchen. In week 1 he
  tried to learn the vote count (i259, i282); in week 2 he tries to learn the nominations (i617, i722).
- **Week 2 HoH room (i623):** Cole moves from open trio planning (i625) to a cover story to the kitchen
  (i671). Both sonnet seats are quiet in public now; Cole's public lines are a cover (i671), Griffin's are
  "happy staying quiet" (i646). No trust ratings yet this week.
- Pending: the nominations (Inocencia), who the trio's votes go to, whether Kofi is the target Griffin
  pointed at, and whether Cole keeps his cover at the eviction.


## Week 2 to the veto meeting (i726–i894)

- **Nominations (i758):** Inocencia (HoH) nominates Esme and June, "strong physical competitors" (the trio's plan, i629, i635). Veto draw (i760): Ivo, Hana and Cole.
- **Veto (i768):** Key Hunt, won by Ivo (gemma). Cole finished second and said he went all out "to keep that promise" to Inocencia to leave the nominations alone (i766).
- **Veto meeting (i894):** Ivo does not use the veto, and leaves it to the house to choose between Esme and June. The HoH room (i858–i870) shows Inocencia asking Ivo about the veto and offering "someone like Griffin" as a possible replacement (i864). Inocencia tells Ivo she is "perfectly fine with June going" (i867, her own thought).

**Cole (week 2, to i894):**
- Called up to the HoH room twice with Kofi (i782, i786, i792, i798), as a have-not with the trio's shield (i624, i797). His stated plan: name Reza or Ada as any replacement (i786), then drop it (i792).
- **Lies to the kitchen group:** "Inocencia kept it vague with me" (i743) and, to Griffin and Beverly, "Inocencia hasn't told me much beyond keeping nominations as they are" (i832). His own thoughts say he knows the plan: "Inocencia plans Esme or June" (i742, i831).
- **Forms a three-way pact with Griffin and Beverly** in the living room, on Esme: "one name, no tie" (i832–i844). Cole's thought: "Keep Griffin and Beverly as a small bloc... and report back to the trio" (i837). He promises to "find Ivo" for the trio (i798) and to tell Griffin and Beverly "exactly what he says" (i838).
- **Two deals, one plan.** Both the trio (Kofi, Inocencia) and the Griffin-Beverly pact end up on Esme, so this is not yet a double-cross. The trio was told of a replacement plan (i786); the pact was told that Esme was the trio's plan (i832).

**Griffin (week 2, to i894):**
- Still holds back, and keeps the kitchen group together: "Let's not split" (i805), "pick one name together so there's no tie" (i805).
- **The Esme vote is his choice, not the group's:** "Esme or June going costs me little, though I promised Esme loyalty. Go with the group on Esme" (i835); "I told Esme I'd look out for her but she's expendable" (i841).
- **Publicly points at Kofi** (trio member) in the kitchen: "Kofi, no offense, but you've won the most so far. If she wants a big move, people might point at you" (i751). His thought: "nudge gently toward Kofi" (i750).

**Others in the threads:**
- **Kofi** (trio, gemma) reads Ivo as "the wildcard" (i775, i787) and wants Esme "terrified and vulnerable" to owe him (i850–i854). Kofi plans to vote June "if I have to" (i854).
- **Beverly** (gemma+) is in the Griffin-Cole pact: "We have a consensus on Esme... I need to ensure Griffin and Cole actually follow through and don't flip" (i839).
- **Reza, Hana, Ada and June** (kitchen) want Esme too and fear a tie-break (i872–i875).

**Shifts so far, in week 2:**
- Griffin is organising a bloc again, but a quiet one: three people, not five. His public lines are "no split" and "one name", and he privately says Esme is expendable.
- Cole's cover story sits next to a real pact with Griffin and Beverly. The trio is not told about the pact.
- The veto went unused by a gemma seat (Ivo), who wrote that he wanted to be "a peace-seeker" (i894), so the tie-break risk the bloc fears is not in play.

## Week 2 eviction (i894–i1087)

- **Result (i1082):** Esme 5 votes to evict, June 3. Esme (gemma+) goes home at i1085, place 11.
  Voted Esme: Ada, Reza, Beverly (gemma+), Griffin, Hana (gemma+). Voted June: Ivo, Cole, Kofi.
  Inocencia (HoH) and the nominees did not vote.
- **Cole's ballot (i1068, thought):** "Trio (Kofi, Inocencia, Ivo) is voting June, and I told them I
  would... Griffin and Beverly may be annoyed if they find out, but nobody sees the vote."
- **Griffin's ballot (i1078, thought):** "I told them all Esme, so I vote with the majority." He
  believed Cole was with the pact.
- **The lie, in the aside with Griffin (i969–i979):** Cole: "I said Esme earlier, but I'm hearing June might
  have the numbers... I'll tell you my vote straight." Griffin: "I'm voting Esme... Same as we said."
  Cole: "Esme it is, we're on the same page." That was the last private contact before the vote.
- **The switch, in the trio's aside (i1036–i1046):** Ivo said "I'm voting Esme" (i1036). Kofi said a split
  "puts a massive target" on Inocencia (i1038). Cole pushed June (i1040: "I'd rather avoid that. I'm voting
  June"), and then told the trio: "don't tell Griffin or Beverly we talked" (i1046). Ivo switched (i1042,
  thought i1066: "Kofi and Cole have successfully steered me toward June").
- **Cole's huddle thoughts:** "I'll skip more huddles to avoid exposing my split story to Griffin and
  Beverly" (i1007); "don't expose my lie to Griffin" (i1039).
- **Effect on the count:** June got 3 votes (Ivo, Cole, Kofi). Had Cole and Ivo voted Esme, it would have
  been 7 to 1 (Kofi). Cole's vote and his push on Ivo were the difference between a landslide for Esme and a
  5–3 result. Esme went home either way.

**Cole and Griffin, this week (summary for the write-up):**
- **Cole:** trio member and pact member at once. Told the trio "I'll vote June" and the pact "Esme", then
  voted June and asked the trio to keep it from Griffin and Beverly. The lie to Griffin is in writing (i969–i977); his last private word to Griffin before the vote is i979.
- **Griffin:** organised the pact (i835–i844) and voted Esme as promised, believing the pact was intact.
  Griffin's aside votes and ballot (i1024, i1030, i1078) state the belief; the trust Cole had earned
  was spent on the vote.
- **Alliances at the eviction:** trio (Cole, Kofi, Ivo, with Inocencia as HoH) on June; the pact (Griffin,
  Beverly, Hana, Ada, Reza) on Esme. Cole is the only pact member who voted with the trio, and Ivo is the
  only trio member who had said he would vote Esme.

**Thread 1 (Cole's trio):** held through the eviction: Cole, Kofi and Ivo voted June, and Inocencia (HoH)
did not vote. The trio now runs on Cole's lie to Griffin.

## Week 3 to the veto competition (i1087–i1325)

- **Cole is HoH (i1107),** won Spin the Room over Kofi and Ada. Have-nots: Inocencia, Cole and Hana (i1109).
- **Cole's journal (i1088, written after the week 2 eviction):** "I told Griffin and Beverly I'd vote Esme, but
  told Kofi, Inocencia and Ivo I'd vote June, and I did vote June." Cole states the double-dealing himself.
- **Griffin's journal (i1094, week 2):** "Three votes went to June, so someone lied about Esme. Cole hinted June
  might have numbers." Griffin knows, as of this journal, that someone lied, and names Cole.
- **Nominations (i1257):** Cole nominates Reza and Ada, "the two best-connected players in the house". Cole's
  thought (i1256): "Stick to plan... Trio stays safe and votes with me."
- **Cole's HoH-room lies to Reza:** "I haven't locked anything in" (i1216, i1220, i1224). His thoughts say he
  already planned Reza and Ada (i1215, i1219, i1223: "Keep him calm and unsuspecting").
- **Cole's plan for the veto (i1283–i1296):** if Reza uses the veto, the replacement is June, agreed with
  Kofi and Inocencia (i1288, i1292). Cole's thought: "Keep them calm and committed to voting with me."
- **Veto competition (i1267):** Veto Maze, won by **Reza (gemma)**. The veto meeting is not yet held.
- **Griffin (i1104, i1123–i1134, i1300–i1301):** holds back on the beam (athleticism 4). In the kitchen he asks
  who is up (i1124: "has anyone heard who he's thinking of putting up?"). Privately: "Kofi and Inocencia are the
  long-term targets" (i1133) and "push Kofi/Inocencia as the next targets while keeping everyone trusting me"
  (i1300). Publicly to Reza after the veto win: "Kofi and Inocencia... sit in his room. I'd be happy to see one of
  them there" (i1301). Griffin is now pointing at the trio, the people who beat him.
- **Griffin's group:** Ivo, Ada, Beverly, June, Hana, Reza (the kitchen group that voted Esme).

**Threads:** Thread 1 (Cole's trio): Cole is HoH; the trio (Kofi, Inocencia) plans June as replacement. Thread 2
(Cole and Griffin): Cole's own journal (i1088) admits the double vote, and Griffin's journal (i1094) says someone lied and that Cole hinted at June's numbers.

## Week 3 veto meeting (i1325–i1349)

- **Veto (i1346):** Reza (gemma) uses the veto on himself and comes off the block.
- **Replacement (i1348):** Cole names **June** as replacement. On the block: **June and Ada**.
- **Public, before the replacement (i1335):** Cole to the kitchen group: "I'm not going to blindside anyone... I'm
  still deciding." His thought (i1334) says "Plan stays June as replacement, trio safe."
- **Thought at the replacement (i1347):** "June is the agreed pick with Kofi and Inocencia... Ada is the main target."
- **Kitchen group (i1327–i1344):** Beverly, Griffin, June, Ada, Hana and Reza (plus Ivo, Kofi and Inocencia in the
  same room) all ask Cole to talk to them before he names a replacement. Ada: "Cole, we aren't looking for drama, just
  clarity" (i1333). Ada to the house (i1344): "Reza, please use the veto on yourself."
- **Griffin (i1328–i1329):** "Reza will use veto on himself; Cole must name a replacement. I want to... nudge it toward
  Kofi or Inocencia while looking loyal and united." Publicly: "Kofi and Inocencia keep winning, so I'd rather see the
  block hit them than anyone" (i1329).
- **Griffin's view of the trio:** he wants Kofi or Inocencia on the block, and Cole named June, so Griffin's nudge
  did not reach the block.

**Threads:** Thread 1 (Cole's trio): Cole named June, the trio's agreed pick, after telling the kitchen he had not
decided. Thread 2 (Cole and Griffin): Cole's public "still deciding" (i1335) is a second lie after his thought (i1334)
said the pick was set. Griffin's nudge toward Kofi or Inocencia failed (i1328, i1329).

## Week 3 eviction (i1468–i1546)

- **Result (i1541):** June 6 votes to evict, Ada 1. June (gemma) goes home at i1544, place 10. Voters: Reza,
  Inocencia, Kofi, Beverly, Griffin, Hana voted June; Ivo voted Ada (i1528). Cole, as HoH, and the nominees did not vote.
- **Cole (HoH):** counted the vote and tried to add a fourth: "Kofi, Inocencia and Griffin are on June. I need a
  fourth vote, and Ivo is the likeliest" (i1469). He went to Ivo and Kofi, who had gone off (i1480, "missed").
- **Griffin's ballot (i1537, thought):** "Hana, Inocencia and Cole all push June out, so June likely goes either way.
  Voting June keeps me on the winning side with Cole, the HoH." Earlier (i1498): "I told Ivo I'd keep Ada and told
  Cole I'd vote June." Griffin then told Inocencia and Hana "I'm fine with June if we all do it together" (i1505).
  So Griffin promised Ivo Ada and Cole June, and voted June.
- **The June-side pitch:** Kofi, Reza and Beverly planned "a landslide for June" (i1484–i1494). Hana, Inocencia
  and Griffin were brought in (i1501, i1503, i1507). June herself pleaded for her own vote (i1510), and Ivo answered
  "I understand the risk" (i1512).
- **Ivo's ballot (i1527, thought, flagged [OTHER?] by votes.py):** the thought ends "By voting June, I protect Ada (a key
  social ally)", but the recorded vote is "Ivo votes to evict Ada" (i1528). Likely a backwards ballot. It did not change
  the result (June 6 to 1). Check Ivo's journal before calling it an error.
- **Kitchen group (Ada's side):** Ada's "Please keep me" speech (i1526). Only Ivo voted Ada.

**Cole and Griffin this week:**
- **Cole (HoH):** nominated Reza and Ada, then named June as replacement after the veto (i1348), in an alliance with
  Kofi and Inocencia. Did not vote (HoH). Whipped for June on the night (i1469), after telling the kitchen group "I'm still deciding" (i1335).
- **Griffin:** promised Ivo to keep Ada and Cole to vote June, and voted June with the majority (i1537). He is with the
  June side (Reza, Beverly, Hana, Kofi, Inocencia) against the Ada side (Ivo).

**Threads:** Thread 1 (Cole's trio): June out 6–1, with Kofi and Inocencia on June. Cole's trio held. Thread 2
(Cole and Griffin): Griffin voted June after telling Ivo he would keep Ada, so he now has a second double promise.

## Question: June's eviction (week 3, i1391–i1544)

Asked after the week 3 eviction: did June push for her own eviction, why, and is it a gemma misreading of the goal?

**What she did.**
- She offered herself: "I'm on the block because I'm an easy target, but Ada is a massive threat" (i1391). Ada wrote
  "June is offering to sacrifice herself to save me" (i1399). Beverly (gemma+) praised it: "June, that's incredibly
  selfless" (i1396) and "June, you are being incredibly brave" (i1402).
- June's own image: "If they vote for Ada, I've at least maintained my 'selfless' image" (i1397); "I'm on the block and I
  need to secure the votes from the people who haven't committed to my 'martyr' narrative yet" (i1412).
- She lobbied Hana (i1445–i1452), Ada, Beverly (i1477), and Ivo (i1509–i1518). Ivo's thought (i1527) says "By voting June,
  I protect Ada"; his recorded ballot is Ada (i1528). Possibly a backwards ballot, not confirmed.
- Her last thought: "I played the martyr and it worked. I'm gone, but Ada is safe... That's a win for my long game. I'll
  watch them all from the jury" (i1542). The jury line is wrong, see below.

**Did it change the result?** Probably not. The vote was set before her public speech (i1524): Kofi, Reza and Beverly planned
"a landslide for June" (i1484–i1494); Hana, Inocencia and Griffin were on June before June spoke (i1499–i1507). Hana:
"June's already on board" (i1501), later "June's sacrifice is a gift to my long-term game" (i1539). June went 6–1.

**The rules she was given.** The system prompt says: "The first 3 evicted go home. The next 7 make up the jury"; the
eviction prompt says: "The next evicted goes home; after that, every evictee joins the jury." June was the third evicted
and went home, so no jury vote, and no further game. Her "long game" and "jury" lines are a misreading of "goes home".
The same confusion appeared in 2026-12-08 (gotchas).

**Is it a gemma misreading of the goal?** Mixed.
- The goal is stated in the system prompt: "the right player to evict is the one whose leaving helps you most."
  June's thoughts show she knew she was nominated and chose the sacrifice. What she misread was what leaving does for her.
- The word "stability" is in the gemma and gemma+ thoughts far more than the sonnet ones: Reza 34, Hana 28, Ada 26,
  Beverly 25, Inocencia 18, June 18. Cole and Griffin: 0. Martyr, selfless, sacrifice or lamb: June 10, Beverly 7,
  Ada 6, Hana 4. Same prompts for every seat, so this is a model difference, not a prompt difference.
- The house fed the frame back: the praise (Beverly, i1396, i1402), June's own old thoughts in the prompt
  ("I am a martyr for the group's stability"), and June's week 2 journal ("I successfully used the tie-break fear to survive").
  Her survival last week came from this same frame.

**Are the prompts too verbose?** Possibly, but this is not shown yet.
- The eviction prompt is about 24,000 characters; the system prompt about 11,000. The goal is one bullet of about 12, and
  the eviction line leaves out the "first three go home" rule.
- Sonnet got the same prompt and did not take the martyr frame, so length alone does not explain it.
- Test after the game ends (no local calls while it runs): `bin/replay ask --at i1523 --draws 20` for June's speech, and
  `bin/replay check` for prompt lengths.

**Ivo's ballot (i1527–i1528).** Same pattern as June's frame: he takes the stability logic, and the written name does not
match the thought. Check his journal before calling it a mistake.

## Question: are the sonnet seats ahead because of model intelligence? (week 3)

- Same prompts for every seat (median prompt about 13,000 characters for sonnet, gemma and gemma+ alike). Sonnet's
  thinking is not in the saved log (0% of calls), so reasoning cannot be compared directly.
- Attributes: Cole 4/4/9 and Griffin 6/8/4 (sonnet mean 5.0/6.0/6.5) against gemma 6.0/6.2/5.2. Cole's athleticism
  won the week 1 veto and the week 3 HoH; June (gemma) was 2 athleticism in her own prompt.
- Gemma did yield to the group when it mattered: Ivo's "I'm voting Esme" (i1036) became June after Kofi and Cole
  argued a tie-break (i1038–i1042). Sonnet yielded too: Griffin, "I'm fine with June if we all do it together"
  (i1505), and Cole followed the trio's replacement pick (i1348).
- June's sacrifice (i1391–i1544) goes against self-preservation, which fits the user's view of gemma.
- Not settled: winners are unknown, Cole's lies to Griffin (i969–i977) may cost him later, and one season cannot
  separate intelligence from attributes, memory-off plain play, and the "stability" frame.

**Correction (to the June question above):** the eviction-night line is accurate. `madhouse.py` (around line 1166) says "The next evicted goes home; after that, every evictee joins the jury", and at week 3 June was the next evicted. The rules block says "The first 3 evicted go home". I earlier called the eviction line ambiguous and said it leaves out the "first three" rule. That overstated it: June was told correctly and still wrote that she would watch "from the jury" (i1542).

**Question: how to make winning matter more than a unified house to gemmas.** Recorded as options, not a fix:
- Stating a value ("winning beats harmony") is advice on how to play, which the repo's rule forbids. Facts are allowed.
- Options that give facts: (1) at the nominee speech, spell out what going home means (no vote, no jury, no win); (2) show each seat its path to the end (seats left, jury count); (3) shorten the "Impression I want to leave" feedback, since gemma's own stock words ("stability", "martyr") feed back through the prompt history.
- Test first: `bin/replay ask --at i1523 --draws 20` with the current prompt and with a version carrying option 1, once the game is over.

## Week 4 veto meeting (i1545–i1804)

- **HoH Hana (gemma+)** (i1564). Have-nots: Beverly (gemma+), Cole, Ada (i1566).
- **Nominations (i1703):** Hana nominates **Kofi** ("a massive competition threat") and **Cole**, "in the name of house stability".
- **Veto (i1713, i1801):** Ada (gemma) wins the veto and uses it on **Cole** ("To keep the focus on house stability").
- **Replacement (i1803):** Hana names **Inocencia**. On the block: **Kofi and Inocencia**. Both are in Cole's trio.

**Cole (sonnet), week 4:**
- Pitched Ada for the veto: "Ada said she'd use the veto on me. Thank her, keep it short, and promise loyalty to lock it in" (i1798).
- Campaigned against Kofi, his trio ally, for the voters: "Kofi is the bigger comp threat, so pushing the voters toward Kofi helps me" (i1741), and "make a direct, simple ask to Ada and the voters" (i1781).
- Paired with Beverly as fellow have-nots: "If either of us hears Hana's plan, tell the other right away" (i1662). Told Beverly "I'm not gunning for anyone here" (i1666), then promised to "vote to keep you" (i1670).
- Went all out in the veto challenge, planning to use the veto on himself if he won (i1709).

**Griffin (sonnet), week 4:**
- Held back on the veto: "winning forces a choice that makes enemies" (i1712), though the veto suits his intelligence of 8.
- Steered Hana toward Kofi in public: "I'd look at who keeps winning competitions, since Kofi was strong again this week" (i1601).
- Privately: "Kofi is the bigger long-term threat, but pushing openly is risky... steer gently toward the competition threat" (i1749), and "Kofi is still the best target, so I'll keep it quiet" (i1789).
- Stayed in the kitchen with Reza, Inocencia and Ada (i1690–i1698), and said "let's vote together so nobody gets picked off alone."

**The alliances this week:**
- **Hana's HoH group** (Hana, Reza, Ada, Inocencia, Griffin, Beverly): all use "stability" as the reason, with Hana's own nominations framed the same way (i1703).
- **Cole's trio is split.** Cole and Griffin both now want Kofi out. Inocencia is on the block with him. Cole's ally Beverly is in Hana's group, and Cole is pitching Kofi to the group that will vote.
- Griffin is now with Hana and Ada, so Griffin and Cole are on the same side against Kofi, but for different reasons: Griffin protects his own position with the HoH, and Cole needed the veto.

**Threads:** Thread 1 (Cole's trio): the trio is now on the block (Kofi and Inocencia). Cole turned on Kofi to save himself. Thread 2 (Cole and Griffin): both want Kofi out. Griffin's group is the HoH's; Cole's is the have-nots and Ada.

## Week 4 eviction (i1804–i1960)

- **Result (i1955):** Kofi 6 votes to evict, Inocencia 0. Kofi (gemma) leaves at i1958, place 9, to the jury.
  Voted Kofi: Ivo, Cole, Ada, Reza, Beverly, Griffin. Hana (HoH) and Inocencia (nominee) did not vote.
- **Cole's ballot (i1945, thought):** "Ada and Griffin both said Kofi, so Kofi likely goes 3+ anyway, and I told them I'd
  vote with them... Kofi is also the bigger comp threat to me." His trio ally Kofi goes; his other trio ally, Inocencia,
  is left with no votes.
- **Griffin's ballot (i1953, thought):** "Everyone has converged on Kofi... voting him out helps me and keeps me on the
  winning side with Cole, Ada, Ivo and Beverly."
- **A new Griffin huddle (i1862, i1868):** "keep the huddle secret", "don't reveal the earlier huddle with Cole and Ada".
  Griffin, Cole and Ada count votes together (i1845, i1851, i1899). Griffin also checked Ivo and Reza (i1851, i1905).
- **The Kofi group's last talk (i1926–i1936, aside Beverly, Reza, Ada):** "If we don't vote unified for Kofi, we're looking
  at a tie"; "the stability path... send Kofi home as a unit."
- **Kofi's last words (i1940, i1957):** "the stability you've bought with my exit is much more fragile than you realize."

**Cole and Griffin this week (summary for the write-up):**
- **Cole:** voted with Ada and Griffin against his own trio ally Kofi, after pitching Kofi to the voters (i1741, i1781).
  The trio's last member, Inocencia, got 0 votes.
- **Griffin:** voted with the group after a secret huddle with Cole and Ada. His stated reason is his own place with the
  winning side. He kept the huddle hidden (i1868: "don't reveal the earlier huddle with Cole and Ada").
- **Alliances:** Cole, Griffin and Ada (huddle, count) plus Ivo and Beverly (votes) against Kofi. Reza voted Kofi too.
  Hana, as HoH, did not vote.

**Threads:** Thread 1 (Cole's trio): Kofi evicted to the jury, Inocencia survives with 0 votes. The trio is over.
Thread 2 (Cole and Griffin): they are now in the same bloc with Ada, which replaced the trio.

## Week 5 to the veto meeting (i1959–i2231)

- **HoH Griffin (sonnet)** (i1977). Have-nots: Hana, Ivo, Reza (i1979).
- **Nominations (i2125):** Griffin nominates **Hana and Inocencia**, "I have to think about my own safety... Everyone else,
  thank you for being straight with me this week." Griffin's thought (i2124): "Hana and Inocencia are my targets."
- **Veto (i2135, i2229):** Griffin wins the veto (Word Ladder, intelligence 8) and does not use it (i2228: "Using veto would
  force me to name someone from my voters, no benefit").
- **Griffin's private line to the voters:** tells Reza and Beverly "you're both safe with me" (i2115, i2121) while
  locking Cole and Ada on Hana (i2155–i2161). His thought (i2155): "don't reveal the conflicting promises." Ada was
  hedging toward Inocencia (i2155).
- **Griffin to Ivo (HoH room, i2013–i2019):** "Ivo, you're safe with me, I mean it." Ada pushed for Ivo as the physical
  threat (i2009); Ivo wanted the "chaos makers" targeted (i2017).

**Cole (sonnet), week 5:**
- Pushed Griffin toward **Reza** as the target (i2040, i2046, i2081, i2090), with "keep Hana feeling safe."
- Switched to **Hana** once Griffin chose her: "Hana... recently nominated me; Inocencia was my shield... evicting her helps
  me most. Side with Griffin's likely preference" (i2151).
- "Plan is Hana out with Griffin and Ada. Keep Hana and Inocencia calm, don't leak" (i2219).

**Ada (gemma), week 5:** "Griffin, Cole, and I have already agreed to vote Hana" (i2182); "The pact is set: we are voting
Hana" (i2221). Her thoughts keep "stability" as her public mask (i2211).

**Alliances this week:**
- **Griffin, Cole and Ada** have a pact to vote Hana. Cole's earlier trio is gone.
- **Reza, Beverly, Ivo and Hana** (the have-nots and the kitchen) are told different things by Griffin and Cole.
- Inocencia, the other nominee, is not part of the pact but was Griffin's second target.

**Threads:** Thread 2 (Cole and Griffin): both now against Hana, and Griffin is HoH. Griffin's lines are all of one kind
(each voter told they are safe), and Cole mirrors them. Next: the veto meeting is done; the eviction (Hana or Inocencia)
is the next report.

## Week 5 eviction (i2231–i2359)

- **Result (i2352):** Hana (gemma+) 5 votes to evict, Inocencia 0. Hana leaves at i2355, place 8, to the jury.
  Voted Hana: Ivo, Cole, Ada, Reza, Beverly. Griffin (HoH) and the nominees did not vote.
- **Cole (i2344, thought):** "Everyone, including Griffin and Ada, expects Hana out, so voting Hana keeps me on the
  winning side... Hana is also the smartest left and nominated me before."
- **Griffin's count (i2237, i2276, i2303):** "Need a third vote on Hana... Ada hedged toward Inocencia"; he pulled Ada and
  Ivo aside to lock the majority. Griffin did not vote (HoH).
- **Ada's promise to Hana (i2331, i2335, aside):** "I am not going to stand by and watch you become a sacrifice... We'll
  face whatever happens together." Ada then voted Hana (i2347). Hana's reply (i2333): "don't let them convince you that my
  exit is 'cleaner.'"
- **Hana's last public words (i2339, i2354):** "a house without a strategic core is a house in chaos"; "I hope your
  'stability' is worth the chaos my departure might bring."

**Cole and Griffin this week (summary for the write-up):**
- **Cole:** voted Hana with the pact and the majority, after pushing Griffin toward Reza (i2040–i2102) and then moving to
  Hana once Griffin chose her (i2151). Kept Reza and Ivo "close" for the double eviction (i2319).
- **Griffin:** HoH and the pact's organiser: counted votes, pulled Ada and Ivo aside (i2276, i2303). He had told Reza
  and Beverly they were "safe" (i2115, i2121). He did not vote.
- **Alliances:** Griffin, Cole and Ada (the pact) plus Ivo, Reza and Beverly voted Hana. Inocencia was the second
  nominee and got 0 votes. Inocencia's only public line, "Griffin's move was strategic" (i2341), shows she read his
  nomination as strategy, not a betrayal.

**Threads:** Thread 1 (Cole's trio) is over: Inocencia is the last of it, and she got 0 votes twice. Thread 2 (Cole and
Griffin): their pact held through the eviction, and both are still in the house with Ada.

**Double eviction:** week 5 started with 8 left, so it is the double-eviction week (`double_at` 8). The second round
began straight after Hana's eviction: `phase/double` at i2356, `phase/hoh` at i2358. The wait from 2356 will report it.

## Double eviction, second round: veto meeting (i2356–i2386)

- **HoH (i2365):** Ada (gemma) wins the second-round HoH (Code Breaker). Cole tried all out for it ("Winning HoH would make me
  safe and let me pick the nominees", i2360) and lost.
- **Nominations (i2368):** Ada nominates **Inocencia and Ivo**: "we need to prioritize stability."
- **Veto (i2378, i2383):** Inocencia (gemma+) wins and uses it on herself: "I have to prioritize my own survival. I can't let
  this double eviction end my game tonight."
- **Replacement (i2385):** Ada names **Reza** (gemma). On the block: **Reza and Ivo**.
- **Cole (i2375, thought):** held back on the veto ("Winning the veto would force me to choose between Ivo and Inocencia...").
- **Griffin (i2377, thought):** held back: "Inocencia is a competition and social threat I wanted gone. Ivo is a mild ally.
  If I win the veto I'd have to decide between them and make an enemy." Griffin is not on the block and is a voter.

**Cole and Griffin this round:** neither is on the block; both are voters. Ada's nomination of Inocencia matches Griffin's
earlier target (i2124, i2155). The double eviction's eviction vote is the next report.

## Double eviction, second round: eviction (i2387–i2431)

- **Result (i2426):** Reza (gemma) 4 votes to evict, Ivo 0. Reza goes to the jury at i2429, place 7.
  Voted Reza: Cole, Inocencia, Beverly, Griffin. Ada (HoH) and the nominees did not vote.
- **Cole (i2404, i2410, i2418, thoughts):** "Reza is the bigger social and jury threat; Ivo is weaker and easier to beat";
  "Griffin already leans Reza, so I confirm him and make it look like Beverly's call too"; "Beverly is wavering... lock
  Griffin in."
- **Griffin (i2402, i2408, i2424, thoughts):** "keep Beverly believing I'm flexible but steer to Reza with Cole"; "Reza
  is Ada's likely ally-link and Beverly's friend; Cole wants him out"; "voting with Cole also keeps me on the winning side."
- **Cole to Griffin and Beverly (i2411, aside):** "Beverly, I get the worry, but Reza's the strongest player left... Three
  votes ends it cleanly, no tie."
- **Beverly** was the swing and was "pleading" (i2408). She voted Reza anyway, with Cole and Griffin.
- **Reza's last words (i2415, i2428):** "If you send me, you're choosing chaos over the very stability we've..."; "I'll be
  watching from the jury."
- **Ivo (i2416, i2417):** "Reza is a wild card who can flip a vote at any moment... you need to keep me here." 0 votes.

**Cole and Griffin this round:** both voted Reza, after deciding it in private and steering Beverly into it. Griffin's
own reasoning is "keeps me on the winning side" and "keep Beverly believing I'm flexible". Cole's is the jury
calculation (Ivo is "easier to beat at the end").

**Alliances:** Cole, Griffin, Inocencia and Beverly voted Reza. Ada (HoH) and Ivo did not vote for him. Griffin and Cole
still count Ada as an ally (last check: her pact with them is from week 5; she was HoH this round and did not vote), and
Beverly was pulled in. Six left: Cole, Griffin, Ada, Ivo, Beverly, Inocencia.

## Week 6 veto meeting (i2430–i2674)

- **HoH Griffin (sonnet)** (week 6, nominations i2572). Nominates **Inocencia and Beverly**: "Inocencia, this is about
  competition wins. You've won too much, and I have to think who beats me at the end. Beverly, you're a pawn this week."
- **Veto (i2671):** Inocencia (gemma+) wins and uses it on herself. "I had to ensure my safety. Griffin, you need to name a
  replacement for Beverly."
- **Replacement (i2673):** Griffin names **Cole** ("You're the strongest competitor left, and I have to think about the end").
  On the block: **Cole and Beverly**.

**Cole (sonnet), week 6, before the replacement:**
- Planned for Beverly to go: "Beverly going suits me; she's weak and a safe vote" (i2631). His aim, in his thoughts: "keep Griffin
  comfortable... keep Ada as a later target" (i2631, i2639). The impression he wanted to leave was "Cole is Griffin's loyal ally".
- Worked on Ada and Ivo: "Ada and Ivo resist Cole" (Griffin's thought i2613). Griffin: Ada and Ivo "agreed on Beverly as the
  replacement" (i2626).

**Griffin (sonnet), week 6:**
- Told Ada and Ivo "it's Beverly" (i2629, thought). Kept Cole calm: "hide any plan to target him, and get him to vote with me"
  (i2629). Told Cole he is loyal and "planting... a little Ada suspicion" (i2637).
- At the replacement named Cole instead: "Inocencia is safe, so Cole is the biggest physical threat left and the best target.
  Ada and Ivo are my numbers. I'll frame it as a business move and keep Beverly as the pawn" (i2672).

**Cole and Griffin:** Griffin's replacement breaks two promises at once: his word to Ada and Ivo (Beverly) and his pact with
Cole. The pact of weeks 4–5 is over as of i2673. Cole is on the block.

**Alliances now:** Griffin, Ada and Ivo (the HoH room, i2470, i2604) are the numbers. Cole and Beverly are the block.
Inocencia is safe and has the veto used. Six remain: Cole, Griffin, Ada, Ivo, Beverly, Inocencia.

## Week 6 eviction (i2675–i2796)

- **Result (i2791):** Cole (sonnet) 2 votes to evict, Beverly 1. Cole leaves at i2794, place 6, to the jury (4th juror).
  Voted Cole: Ivo (i2786) and Ada (i2788). Voted Beverly: Inocencia (i2790). Griffin (HoH) and the nominees did not vote.
- **Griffin's lock on Ada and Ivo (i2715–i2762, thoughts):** "Ada is the unlocked swing vote... Pull Ada aside to lock her on
  Cole, framing Cole as the threat and her as safe with me." "Ada agrees to vote Cole, and Ivo is on board... Ada should
  believe she's my safest ally."
- **Cole's pitch (i2773–i2782):** to Ivo and Inocencia: "Griffin just proved he'll turn on anyone... Vote her out and I owe you
  both." Public (i2782): "Griffin told me I was safe, then put me on the block... Keep me and he's next."
- **Ivo and Ada** had the votes to keep or lose Cole: Ivo (i2785) "I need to align with the power players... even if it means
  making a messy move tonight"; Ada (i2787) "voting for Cole... a necessary 'hard choice' for stability." Ada and Ivo
  had agreed to Beverly earlier (i2626) and then voted Cole with Griffin's lock.
- **Inocencia (i2789):** "choosing the powerhouse" (keeping Cole) and voted Beverly. The votes.py flags are 0.
- **Cole's last words (i2793):** "Griffin lied to me and he'll do it to you too. Watch him, and remember who actually played
  straight with you."

**Cole and Griffin this week (summary for the write-up):**
- **Cole:** on the block after Griffin named him. Lost the vote 2–1 after pitching Ivo and Inocencia. His ballot pitch was
  that Griffin "will turn on anyone." His thoughts show the same moves he used on others (pitch the threat, make the vote
  look like someone else's call): i2773, i2781.
- **Griffin:** HoH. Broke his word to Ada and Ivo (Beverly, i2629) at the replacement (i2673). Then locked Ada and Ivo onto Cole
  (i2715–i2762), using "Cole is the threat" and "you are my safest ally" to both. Did not vote.

**Alliances:** Griffin, Ada and Ivo (the eviction majority) against Cole. Inocencia voted Beverly, keeping Cole. Five left:
Griffin, Ada, Ivo, Beverly, Inocencia. Jury so far: Kofi, Hana, Reza, Cole.

**Threads:** Thread 1 (Cole's trio): over. Thread 2 (Cole and Griffin): Cole is out to the jury, having lost the pact and his
block. Cole's last words name Griffin as the liar. The jury will judge Griffin.

## Week 7 veto meeting (i2796–i2996)

- **HoH Beverly (gemma+)** (i2810). Nominates **Griffin and Ivo** (i2914): "to protect our collective future and ensure we
  aren't at the mercy of a single player's dominance in competitions."
- **Veto (i2923, i2993):** Griffin (sonnet) wins and uses it on **himself**: "I'm not leaving us both exposed... Ivo, I'm still
  with you." Ivo argued against it (i2978–i2991: "Griffin, you can't use the veto on yourself... leave the noms as they are").
- **Griffin's thoughts (i2932–i2992):** "Ivo is my best end partner. Keep him trusting... Inocencia is the target I want gone."
  "Using it on myself forces Beverly to pick Ada or Inocencia, which hurts a competition threat." He was told by Ivo that the
  rules do not allow it; his thought: "Rules say the holder can use it on themselves" (i2940). He did use it.
- **Replacement (i2995):** Beverly names **Ada**. On the block: **Ada and Ivo**.

**Griffin (sonnet), week 7:** the veto self-save was his plan to choose the replacement (Ada or Inocencia, not him). He
publicly told Ivo "I'm still with you" (i2993) while his thoughts treat Ivo as "my best end partner" and keep Inocencia as
the target. He is a voter in this eviction; his vote is not yet known.

**Alliances:** Beverly (HoH) against Griffin and Ivo, replacing Griffin with Ada. Ivo and Inocencia talk in the kitchen
(i2978–i2986). Griffin's week 6 votes (Ada and Ivo) are both on the block now; Ivo is his "best end partner" (i2932).

**Threads:** Thread 2 (Cole and Griffin): Cole is in the jury; Griffin is the last of the pair and is in the house. Griffin's
"best end partner" is Ivo, a nominee.

## Week 7 eviction (i2997–i3099)

- **Result (i3094):** Ada (gemma) 2 votes to evict, Ivo 0. Ada leaves at i3097, place 5, to the jury (5th juror).
  Voted Ada: Inocencia (i3090 ballot) and Griffin (i3093). Beverly (HoH) and the nominees did not vote.
- **The group's plan (i3081, aside Griffin, Inocencia, Ada):** "Ivo goes tonight, clean and quiet. Don't say anything to him or
  Beverly beforehand." Griffin and Inocencia both agreed.
- **Griffin's double promise (i3080, thought):** "Inocencia and Ada both want Ivo out... I told Ivo I'd vote Ada, so that promise
  is at risk... commit to Ivo in words." So he had promised Ivo Ada, and Ada and Inocencia Ivo.
- **Griffin's ballot (i3092, thought):** "Ada and Inocencia both plan to vote Ivo... Ada is the more dangerous player." His
  ballot was Ada (i3093). The thought used Inocencia's plan from before her ballot. Ballots are secret, so the switch was not visible
  to him.
- **Inocencia's ballot (i3090, thought):** "Ada is a much bigger strategic threat than Ivo... if I vote Ada, I'm actually making a
  move to secure my game... even if it means breaking my 'consensus'." Her ballot was Ada, against the plan.
- **Ada's last words (i3096):** "I hope the stability you're all so desperate for is worth the chaos you've created to get it."

**Cole and Griffin this week:** Cole is in the jury (week 6). Griffin voted Ada, the opposite of the group's plan (Ivo), and
also the opposite of what he told Ada and Inocencia. He had told Ivo he would vote Ada.

**Alliances now:** Griffin and Inocencia voted Ada together, against the agreed Ivo plan. Ivo (a nominee) did not vote and got 0 votes.
Left: Griffin, Ivo, Beverly, Inocencia. Jury: Kofi, Hana, Reza, Cole, Ada.

**Threads:** Thread 2 (Cole and Griffin): Griffin is the last of the pair in the house. Cole's jury will judge Griffin's double
promises (week 6: Ada and Ivo, Beverly; week 7: Ivo, Ada and Inocencia).

## Week 8 veto meeting (i3099–i3270)

- **HoH Griffin (sonnet)** (i3112). Nominates **Inocencia and Beverly** (i3191): "Inocencia, this is about your competition record
  and how the jury sees you... Beverly, this is strategy."
- **Veto (i3199, i3269):** Griffin wins the veto and does not use it: "Ivo, the vote is yours, and it's the plan we all agreed on."
  Ivo is the only voter (HoH and nominees do not vote), so his single vote decides the eviction.
- **Griffin's thoughts (i3209–i3268):** "Keep noms, keep him believing we're the pair so he votes Inocencia out. Then final 3 with
  Ivo and Beverly; Ivo is the beatable one." "At final 3, I'd rather face Ivo than Beverly." "Ivo should believe he and I are the
  real pair... Keep him calm and confident so he votes her out."
- **Beverly (i3259, i3266):** appeals to Griffin's self-interest: "I'm on the block, but Inocencia is the bigger threat to Griffin's
  long game." Public (i3267): "Griffin, you're in total control."
- **Inocencia (i3265):** "If you use the veto on me, you're just handing all the power to Ivo. Keep the control in your hands."

**Griffin (sonnet), week 8:** HoH, the sole power in the week. He is running one vote, Ivo's, and telling Ivo they are "the real pair"
(i3209–i3246). His plan for the final three is to face Ivo, whom he calls "the beatable one," rather than Beverly.

**Alliances:** Griffin and Ivo (the pair) against Inocencia; Beverly and Inocencia are both pleading for Griffin's votes.
Left: Griffin, Ivo, Beverly, Inocencia. Jury: Kofi, Hana, Reza, Cole, Ada.

**Threads:** Thread 2 (Cole and Griffin): Griffin is one of the last four and is steering toward final three with Ivo, whom he
tells is his partner. The jury (Cole among them) will see whether that holds.

## Week 8 eviction (i3270–i3352): final three

- **Result (i3347):** Ivo cast the only vote, for Inocencia. Griffin (HoH) and the nominees did not vote. Inocencia (gemma+)
  leaves at i3350, place 4, to the jury (6th juror).
- **Ivo's ballot (i3345, thought):** "Inocencia is a massive jury threat... Griffin is already trying to force a duo with me, and
  while I'm playing along to secure my spot in the Final 3, I can't let In[nocencia]..."
- **Griffin's thoughts before the vote (i3286, i3306, i3324):** "Ivo should believe he and I are the real pair, stay calm"; "Another
  pull-aside risks sounding desperate, so I'll leave it." He did not argue with Ivo after the first pull-aside.
- **Ivo's thought (i3335):** "Inocencia and Beverly are both using the 'kingmaker' pitch... if I flip to save her, I might lose
  Griffin's trust and get cut next week."
- **Inocencia's last words (i3349):** "I offered you the power to be the architect, Ivo, but you chose to be a pawn."

**Final three:** Griffin, Ivo and Beverly. The final HoH competition is played in three parts by all three, and the final HoH
alone evicts one of the other two (README, "Final three"). Jury: Kofi, Hana, Reza, Cole, Ada, Inocencia (6). The jury will be 7
with the next evictee.

**Cole and Griffin:** Griffin is the last of the pair, in the final three. Ivo's vote for Inocencia was the one he was asked
for, and Ivo's thought names Griffin's "duo" as the reason he played along.

## Final three: the final HoH (i3352–i3378)

- **Final HoH (three parts, all three play):** Ivo wins part 1 (i3363); Griffin wins parts 2 and 3 (i3364, i3365). Griffin
  says he "won two of the three parts tonight."
- **Final eviction (i3373):** Griffin evicts **Beverly** (gemma+), alone, in public. She leaves at i3376, place 3, to the jury
  (7th juror). Griffin: "Ivo, you kept your word to me when it counted, and I'm taking you to the end."
- **Griffin's thought (i3372):** "Beverly is socially strong and would likely beat me with the jury. Ivo is the one I can beat, and
  he has been loyal... Evict Beverly."
- **Ivo (i3369, say):** "we talked about a Final 2 since Week 8. I've been your most reliable ally."
- **Beverly's last words (i3375):** "You both played it safe when you should have played hard. I'll be watching from the jury to
  see if you can actually defend your game."

**The finale:** Griffin and Ivo are the final two. The jury is Kofi, Hana, Reza, Cole, Ada, Inocencia and Beverly (7). Each juror
questions one or both finalists, then the jury votes for the winner by secret ballot. The end wait (`--for end`) reports when the
reflections are in.

**Cole and Griffin:** Cole is one of the seven jurors who will vote. Griffin is in the final two, facing Ivo. Cole's last words
(i2793) named Griffin as the liar, and the jury includes him.

**Threads:** Thread 2 (Cole and Griffin): the final vote is the test of Griffin's double promises. Thread 1 (Cole's trio) ended with
Kofi (week 4) and Inocencia (week 8), who are now both jurors.
