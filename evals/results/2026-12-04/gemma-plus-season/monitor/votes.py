"""Per council: each ballot with the end of its thought (cut flag), tallies, idol plays,
the boot, and cohesion of named groups. Usage: votes.py <id> [day] [group=A,B,C ...]"""
import json, sys, collections
G = sys.argv[1]; only = int(sys.argv[2]) if len(sys.argv) > 2 and sys.argv[2].isdigit() else None
groups = [a.split("=", 1) for a in sys.argv[2:] if "=" in a]
ev = [json.loads(l) for l in open("/srv/agent-playground/data/games/" + G + ".jsonl")]
P = {p["id"]: p for p in ev[0]["players"]}; N = lambda i: P[i]["name"] if i in P else str(i)
day = 0; last = {}; ballots = collections.defaultdict(dict)
for e in ev:
    if e["type"] == "phase": day = e.get("day", day)
    if only and day != only: continue
    if e["type"] == "thought" and e.get("ctx") in ("vote", "idol"): last[e["actor"]] = e
    if e["type"] == "vote":
        th = last.get(e["actor"], {}); t = th.get("text", "")
        ballots[(day, e["round"])][N(e["actor"])] = N(e["target"])
        print(f'd{day} r{e["round"]} i{e["i"]} {N(e["actor"])}({P[e["actor"]]["model"]}) -> {N(e["target"])}'
              f'{"  [CUT]" if t.endswith("…") else ""} | ...{t[-170:]}')
    if e["type"] in ("vote_result", "idol_played", "eliminated"): print(f'  i{e["i"]} {e["type"]}: {e.get("text","")[:200]}')
    if e["type"] == "thought" and e.get("ctx") == "idol": print(f'  i{e["i"]} idol thought {N(e["actor"])}: {e["text"][:200]}')
for (d, r), b in sorted(ballots.items()):
    top = collections.Counter(b.values()).most_common(1)[0]
    line = f"d{d} r{r}: {len(b)} voters, top {top[0]} {top[1]} ({100*top[1]/len(b):.0f}%)"
    for name, members in groups:
        ms = [m for m in members.split(",") if m in b]
        if ms:
            c = collections.Counter(b[m] for m in ms).most_common(1)[0]
            line += f" | {name}: {c[1]}/{len(ms)} on {c[0]}"
    print(line)
