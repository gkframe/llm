#!/usr/bin/env python3
"""idols.py <game id> [--data DIR]: every idol decision in an Outlast game, read only.

For each council where someone held an idol: the holder, play or keep, first-round
votes against them (and whether that was the top tally), whether they went out, the
danger signals they could see that day (lines they heard that named them, huddles they
were left out of is not knowable to them, so only heard lines), and the end of their
idol thought. Then a verdict per decision:

  saved     played, and had the most first-round votes (the idol changed the boot)
  insured   played, drew votes but not the most
  wasted    played with 0 votes against
  burned    kept, had the most votes, and went out holding it
  risky     kept, drew votes but survived
  fine      kept with 0 votes against

Also lists idols found (day, finder) and idols that left the game unplayed.
"""
import json, re, sys
from collections import defaultdict

args = [a for a in sys.argv[1:]]
data = "/srv/agent-playground/data"
if "--data" in args:
    k = args.index("--data"); data = args[k + 1]; del args[k:k + 2]
gid = args[0]
ev = [json.loads(l) for l in open(f"{data}/games/{gid}.jsonl")]
names = {}
for e in ev:
    if e["type"] == "game_start":
        for p in e.get("players", []):
            names[p["id"]] = p["name"]
nm = lambda pid: names.get(pid, pid.split("-")[0].title())

day = 0
found, decisions = [], []
heard = defaultdict(lambda: defaultdict(int))       # day -> pid -> lines heard naming them
r1 = {}                                             # day -> {target: votes}
boot = {}
idol_thought = {}                                   # (day, pid) -> event
for e in ev:
    t = e["type"]
    if t == "phase":
        day = e.get("day", day)
    elif t == "idol_found":
        found.append((day, e.get("actor"), e["i"]))
    elif t == "say" and isinstance(e.get("vis"), (list, str)):
        aud = names.keys() if e["vis"] == "public" else e["vis"]
        for pid in aud:
            if pid != e.get("actor") and re.search(rf"\b{re.escape(nm(pid))}\b", e.get("text", "")):
                heard[day][pid] += 1
    elif t == "vote" and e.get("round", 1) == 1:
        r1.setdefault(day, defaultdict(int))[e["target"]] += 1
    elif t == "thought" and e.get("ctx") == "idol":
        idol_thought[(day, e["actor"])] = e
    elif t == "eliminated":
        boot[e.get("day", day)] = e.get("actor")

print(f"idols found: {len(found)}")
for d, pid, i in found:
    print(f"  day {d}: {nm(pid)} (i{i})")
print()
print(f"{'day':>3} {'holder':10} {'choice':6} {'votes':>5} {'top':>4} {'out':>4} {'heard':>5}  verdict   thought (end)")
tally = defaultdict(int)
for (d, pid), e in sorted(idol_thought.items()):
    votes = r1.get(d, {})
    v = votes.get(pid, 0)
    top = v > 0 and v == max(votes.values())
    out = boot.get(d) == pid
    choice = e.get("idol")
    if choice == "play":
        verdict = "saved" if top else ("insured" if v else "wasted")
    else:
        verdict = "burned" if out else ("risky" if v else "fine")
    tally[verdict] += 1
    print(f"{d:>3} {nm(pid):10} {choice:6} {v:>5} {('yes' if top else ''):>4} {('yes' if out else ''):>4} "
          f"{heard[d][pid]:>5}  {verdict:8}  i{e['i']} …{e['text'][-110:]}")
print()
print("verdicts:", dict(tally))
left = [nm(pid) for (d, pid), e in idol_thought.items() if boot.get(d) == pid and e.get("idol") != "play"]
if left:
    print("left the game holding an idol:", ", ".join(left))
