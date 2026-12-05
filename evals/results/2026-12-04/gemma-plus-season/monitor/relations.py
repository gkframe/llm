#!/usr/bin/env python3
"""relations.py <events.jsonl[.gz]> [name ...]: relationship tables for one Outlast game.

Read only. For every pair (or only pairs among the names given):
  - shared camp scenes and shared secret huddles (from `scene` events),
  - trust each way, night by night (journal `trust`, -3..+3),
  - first-round co-votes (both on the same name) out of councils both voted in,
  - reward give-aways.
Prints the pairs with the most shared scenes, the strongest mutual trust, and the most
co-votes, then the full grid for the names given.
"""
import gzip, json, sys
from collections import defaultdict
from itertools import combinations

path = sys.argv[1]
op = gzip.open if path.endswith(".gz") else open
with op(path, "rt") as f:
    ev = [json.loads(l) for l in f]
names = {}
for e in ev:
    if e["type"] == "game_start":
        for p in e["players"]:
            names[p["id"]] = p["name"]
ids = {v: k for k, v in names.items()}
focus = [ids[n] for n in sys.argv[2:]] if len(sys.argv) > 2 else list(names)

camp = defaultdict(int); huddle = defaultdict(int)
trust = defaultdict(dict)          # (a, b) -> {night: a's trust in b}
votes = defaultdict(dict)          # day -> {voter: target} (round 1)
gifts = []
day = 0
key = lambda a, b: tuple(sorted((a, b)))
for e in ev:
    t = e["type"]
    if t == "phase":
        day = e.get("day", day)
    elif t == "scene":
        mem = e.get("members", [])
        kind = e.get("kind") or ("aside" if "aside" in e.get("text", "") else "camp")
        for a, b in combinations(mem, 2):
            (huddle if kind == "aside" else camp)[key(a, b)] += 1
    elif t == "journal" and isinstance(e.get("trust"), dict):
        for other, v in e["trust"].items():
            oid = ids.get(other, other)
            trust[(e["actor"], oid)][e.get("day", day)] = v
    elif t == "vote" and e.get("round", 1) == 1:
        votes[day][e["actor"]] = e["target"]
    elif t == "reward" and isinstance(e.get("to"), str) and e.get("actor") and e["to"] != e["actor"]:
        gifts.append((day, e.get("actor"), e.get("to")))

def covote(a, b):
    both = [d for d, v in votes.items() if a in v and b in v]
    return sum(votes[d][a] == votes[d][b] for d in both), len(both)

rows = []
for a, b in combinations(focus, 2):
    k = key(a, b)
    ta = trust.get((a, b), {}); tb = trust.get((b, a), {})
    nights = sorted(set(ta) & set(tb))
    mutual = [min(ta[n], tb[n]) for n in nights]
    cv, n = covote(a, b)
    rows.append((names[a], names[b], camp[k], huddle[k], mutual, cv, n, ta, tb))

print("Top pairs by shared scenes (camp + huddle):")
for r in sorted(rows, key=lambda r: -(r[2] + r[3]))[:12]:
    print(f"  {r[0]:9}-{r[1]:9} camp {r[2]:>2} huddle {r[3]:>2}  co-votes {r[5]}/{r[6]}")
print("\nTop pairs by mean mutual trust (min of the two ratings, nights both rated):")
for r in sorted([r for r in rows if r[4]], key=lambda r: -sum(r[4]) / len(r[4]))[:12]:
    print(f"  {r[0]:9}-{r[1]:9} mutual {sum(r[4]) / len(r[4]):+.1f} over {len(r[4])} nights  "
          f"camp {r[2]} huddle {r[3]} co-votes {r[5]}/{r[6]}")
print("\nTop pairs by first-round co-votes:")
for r in sorted([r for r in rows if r[6]], key=lambda r: (-r[5], -r[5] / r[6]))[:12]:
    print(f"  {r[0]:9}-{r[1]:9} {r[5]}/{r[6]}  camp {r[2]} huddle {r[3]}")
print("\nReward give-aways:", [(d, names.get(a), names.get(b)) for d, a, b in gifts])
if len(sys.argv) > 2:
    print("\nTrust night by night (a -> b):")
    for r in rows:
        fmt = lambda t: " ".join(f"{t[n]:+d}" for n in sorted(t))
        print(f"  {r[0]}->{r[1]}: {fmt(r[7])}   {r[1]}->{r[0]}: {fmt(r[8])}")
