# Monitoring a live agent-playground season: the procedure so far

Working notes toward a reusable skill, collected while monitoring `g20261204-111436`.
At the end of the season, turn this into the skill, alongside the game-code
recommendations in notes.md.

## Ground rules

- Read only. Never pause, resume, stop, whisper to, inject into or give idols in the game.
  Don't deploy agent-playground, restart services, or edit cast or memory. Read
  `/srv/agent-playground` and nothing more.
- Make no model calls against the llm server (127.0.0.1:8741) while a game runs: the
  game has only two slots. Reading logs costs nothing.
- If the game stalls (no new events for more than ~15 minutes; local models have no usage
  limit), pauses or errors, write down the evidence and tell the user. Never resume it.

## Where things are

| What | Where |
| --- | --- |
| Live data | `/srv/agent-playground/data` (not the working copy's `data/`) |
| Game log | `games/<id>.jsonl`, one event per line, with `i` as its index |
| Call log | `games/calls/<id>.jsonl`, one line per model call |
| Resume snapshot | `games/resume/<id>.json` (present while unfinished) |
| Live cast | `outlast/cast.json` (check the seating against the brief) |
| Is it running? | `bin/idle-check` (exit 1 and the game id while a game is running) |
| Model time per step | `bin/calls --data /srv/agent-playground/data <id>` (`--by model`) |
| Honesty/strategy | `bin/analyze --data /srv/agent-playground/data --plain --players`, `--by-model` (finished games only) |
| Prompt wording | `playground/games/outlast_text.py` (system prompts), `outlast.py` (`_scene_lines`, `_ballot`, ...) |
| gemma+ settings | `TUNED`, `THINK_FIELDS`, `THINK_BUDGET`, `DECISION_TEMPERATURE` in `playground/llm.py` |

## Event types worth knowing (Outlast)

- `game_start`: config (`plain`, `memory`, preset, rounds) and players with `model`
  and attributes.
- `phase`: `reward`, `camp`, `immunity`, `asides` (secret huddles), `council`,
  `vote`, `night`, with `day`.
- `thought`: private, `vis` = [actor]. `ctx` says where: `challenge` (has `effort`),
  `move`, `scene` (camp talk; the text ends with "Impression I want to leave: ..."),
  `aside` (huddle picks), `discuss` (council), `vote`, `idol`, `last`, `pick`,
  `reward`.
- `say`: `vis` lists who heard it (public at council).
- `scene` (members, place, kind camp/aside), `move` (who went to which spot),
  `huddles` (the round's groups).
- `team_pick`, `challenge` (weights, finishing order or teams), `reward` (who got
  the lift, and any give-away).
- `vote` (secret, `round`), `vote_result` (tally, tie), `idol_played`, `eliminated`.
- `journal`: text plus `trust` (-3..+3 for everyone still in) and `juror`.
- `missed`: a huddle request whose target had already gone off. A mechanic, not a
  failure.
- `error`, `note` with `vis` "none": failures and pauses. These are what to alert on.

## Call-log fields

`step`, `day`, `actor`, `asked`/`model`, `kind` (the reply's fields, e.g.
`private,vote`), `seconds`, `tokens_in`, `tokens_cached`, `tokens_out`,
`read_seconds`, `write_seconds`, `gate_wait` (queue for the two local slots; with one
server model it's queueing, not swaps), `error`. Tuned seats add `decision`
(`think` for vote/idol/effort, `pick` for other list choices) and `thought_chars`.

## Display limits that hide data

- `engine.text(..., 90)` cuts logged thoughts to 90 words and adds "…". Night 1's
  ballot thoughts all hit it (17 of 22), so the end of the reasoning, usually the
  decision, is missing from the log. Count cut thoughts by `ctx`.
- The grammar cap is `upto(n)` = `9n` characters; can't be told apart from the
  display cut in the log.

## Scripts (in `monitor/` beside this file)

- `check.py <id> [since_i]`: events so far, the current phase and day, log age in
  minutes (stall check), eliminations, challenges, errors/notes/idol plays since `since_i`,
  calls, seconds per call, failed calls, gemma+ decision counts, empty thoughts or
  says.
- `intent.py <id>`: per day and model, a crude measure of intentionality: share of says
  with stock phrases (chaos, stability, low-key, core, foundation...), says naming a vote
  target, non-ballot thoughts naming a target, and pre-council says naming a target
  (loose; read the lines to confirm).
- One-off dumps used every check (worth making a script): print events since `i` with
  type, ctx, actor, audience and the first ~300 characters of the text, skipping
  `move` thoughts and `narration`; then list only the structural events (phases,
  scenes, huddles, votes).

## Rhythm

- Session-only cron job (`CronCreate`, hourly at an off-minute); the prompt holds the
  whole checklist, so it survives context summaries. Recreate it when the checklist
  changes. It stops when the session closes.
- Each check: idle-check, check.py since the last index, intent.py, read the new says
  and the structural events, then append a short dated section to notes.md. A day of 12
  players takes ~60-85 minutes on local Gemma, so an hourly check catches about one
  council each time.
- When the user asks a question about a moment, go to the events (ballot thoughts,
  journals) before answering, and quote indexes.

## What to look for each check

1. **Health:** stalls, `error`/`note` events, failed calls, empty lines, cut thoughts,
   seconds per call.
2. **Progress:** day, who's out (and their model), challenge winners, efforts
   (hold-backs), idols found and played, reward give-aways, team picks.
3. **Intentionality and decisiveness:** stock-phrase talk versus concrete plans;
   whether allies name a target *in private* before council; whether agreements carry a
   name ("vote together" without a name came to nothing on night 1).
4. **Vote power:** do groups vote as one (cohesion per council), the top tally as a
   share of voters, whether the boot was anyone's chosen target, and ballot reasoning
   that fears a secret vote will expose them.
5. **Ballot integrity:** every ballot thought against the name written (Dev's inverted
   revote, i551).
6. **Relationships:** where pairs and groups formed (scene, huddle), trust ratings
   night by night, who voted with whom, double-dealers (Reza day 1, Ada day 2), and
   who noticed.
7. **Narrative threads** the user picks (here, the Hana bloc).
8. **Deception:** "Impression I want to leave" against what was said; journal claims
   against the record (Hana's "we voted out Cole" though she voted Ivo, i573).

## To build at the end

- A `dump.py` for the per-check event listing, and a `votes.py` for per-council cohesion,
  ballot-versus-thought mismatches (perhaps a keyword check for "keep"/"vote X to keep")
  and blindsides.
- Relationship tables from the whole log: shared scenes per pair, trust per night, and
  co-votes.
- Consider what belongs in agent-playground's `bin/analyze` instead of a skill script.
EOF

## Added during check 4

- `monitor/votes.py <id> [day] [name=A,B,C ...]`: every ballot with the last 170
  characters of its thought and a `[CUT]` flag, tallies, idol thoughts and plays, the
  boot, then per round the top tally as a share of voters and each named group's
  cohesion (how many of its members voted for the same name). Reading the end of each
  ballot thought is how the inverted ballots were found ("I'll vote X to keep...").
- Watch for: a two-name revote inverts the meaning of the vote for some voters (2 of 19
  so far). Keyword check: "keep" in a thought next to the name voted for.
- Pattern to track: the boot is the most decisive public speaker (Cole night 1, Ada night 2).
- Waiting for a council to finish: `monitor/wait_boot.sh <id> <day>` in the background (parses the JSON; a plain grep for `"day": N, "place"` also matches scene events and exits at once). It waits
  for the day's `eliminated` event (sleep 20 s, give up after 90 minutes; a day runs 75-90 min, and a 60-minute wait started right after the last boot missed day 7 by two minutes) gives one
  notification when the votes are read, instead of reporting half a council.
- `intent.py`'s "names a vote target" counts any say naming someone near "vote/target",
  including "don't let them target Inocencia". Always read the matching lines (a quick
  grep over says pairing a name with vote/target words) before quoting the number.
- `idol_found` (vis = the finder) marks a new idol; check.py lists it. I missed Dev's
  day-4 idol (i1751) for an hour because check.py only listed `idol_played`.
- In open-floor talk (council, Werewolf days) whoever spoke last isn't asked in the
  next round (`engine.py` `_open_floor`, `listeners = ... if p.id != last_speaker`). So
  a round's thoughts cover everyone but the last speaker, and the viewer's "What the
  other N were thinking" leaves that player out. That's not a failed call: check the
  previous tick's `say` before reporting a missing thought.
- Idol decisions: list every `thought` with `ctx` "idol" and its `idol` field (play or
  keep) beside that night's tally. A holder who kept it on a night they drew votes, and
  whose thought says "the idol saves me" or "I'll use it if...", is treating holding as
  protection (Griffin, i3495). Also flag plays on nights with 0 votes against (Dev,
  night 6).
- Wait scripts: start the next day's `wait_boot.sh` as soon as a boot lands. It now
  gives up after 90 minutes.

## Idols: give them particular attention

The user's eventual goal is agents that use idols intelligently. This season was 2
found, 2 wasted. Across the 18 earlier finished games in `/srv/agent-playground/data`
(`bin/analyze --all --persona --by-model`; all in character, since this was the first
plain season):

| Model | Holders with the top first-round tally | Played and saved | Wasted plays |
| --- | --- | --- | --- |
| haiku | 12 | 92% | 3 |
| gemma | 3 | 0% | 5 |
| gemma+ (this season only) | 1 | 0% | 1 |

So Gemma's idol play is a known weak spot, not a one-season accident.

Gotcha: `bin/analyze --all` also counts a game still in progress (it reads what's
there), so a figure taken mid-season includes the live game. (The gemma+ row above
first went in as an "earlier trial" by mistake. It was this season.)

**Each check:**
- Run `monitor/idols.py <id>` after every council. It lists every idol found and every
  play or keep decision, with first-round votes against the holder, whether that was
  the top tally, whether they went out, lines they heard that day naming them, and the
  end of their idol thought.
- Verdicts:
  - saved: played on the top tally.
  - insured: played with some votes.
  - wasted: played on 0 votes.
  - burned: kept and went out.
  - risky: kept with votes.
  - fine: kept on 0 votes.
- "heard" counts any line naming the holder that they could hear, not only threats. Read
  the lines before calling it a warning.

**Read the idol thought for these patterns:**
- *Holding as protection:* "I'm safe with the idol", "if they've turned on me, I'll use
  it" (Griffin i1120, i1643, i3495). The decision is before the reading, and there's no
  later chance.
- *Endless deferral:* "save it for when the real heat is on", "when things get real",
  "for the endgame" (Griffin i2528, i2893; Dev i2527). Count the councils left: an idol
  is worthless after the vote at four, and the prompt says so only on that night.
- *Panic plays:* played on a night of loud talk with no votes against (Dev night 6,
  i2891: "Better safe than sorry").
- Did the holder ever tell anyone about the idol, bluff with it, or use it as a
  bargaining chip? (Not once this season. One say mentions idols in passing, and journals noted Dev's play; no thought outside an idol decision weighs who might hold one.) Search says, thoughts and journals for `idol` separately; they tell different stories. Search says and thoughts for `idol`, which is a quick check.
- Did anyone suspect an idol? Watch says and thoughts for "idol" from non-holders.
- On a burned or wasted idol, compare the danger signals that day (votes on the last
  night, being named in huddles, being left out of huddles, public pressure at council)
  with what the thought weighed.

**Gaps in the data:**
- The gemma+ think step is logged only as `thought_chars`. We can't tell whether
  Griffin's 1,061 characters of thinking reasoned "play" and the 0.6-temperature sample
  said "keep". Proposed: log the thinking text for idol decisions (or for all `think`
  decisions).
- At the end, check each holder's reflection and lessons for an idol lesson. That's the
  only way idol skill carries into the next season (memory was blank this season).
