"""Crude intentionality measures per day and model: platitude rate in says,
thoughts that name a specific vote target, says that propose something concrete."""
import json, re, sys, collections
G = sys.argv[1]
ev = [json.loads(l) for l in open("/srv/agent-playground/data/games/" + G + ".jsonl")]
P = {p["id"]: p for p in ev[0]["players"]}
names = [p["name"] for p in P.values()]
PLAT = re.compile(r"chaos|stabil|low[- ]key|low profile|under the radar|drama|foundation|\bcore\b|solid|same page|heads down|\bcalm\b|\bquiet\b|peaceful|footing|keep (our|my) eyes open|stay connected|stick together|see how (things|it|tomorrow)", re.I)
TARGET = re.compile(r"\b(vote|target|out|blindside|split|eliminate|send home|get rid)\b", re.I)
CONCRETE = re.compile(r"\b(vote|votes|voting)\b.*\b(" + "|".join(names) + r")\b|\b(" + "|".join(names) + r")\b.*\b(vote|votes|voting|go home|goes home|out tonight)\b", re.I)
day = 0; phase = ""; st = collections.defaultdict(lambda: collections.Counter())
for e in ev:
    if e["type"] == "phase": day = e.get("day", day); phase = e.get("phase", "")
    if e["type"] not in ("say", "thought") or e.get("actor") not in P: continue
    m = P[e["actor"]]["model"]; k = (day, m); t = e["text"]
    others = [n for n in names if n != P[e["actor"]]["name"] and re.search(r"\b%s\b" % n, t)]
    if e["type"] == "say":
        st[k]["say"] += 1
        st[k]["plat"] += bool(PLAT.search(t))
        st[k]["concrete"] += bool(CONCRETE.search(t))
        if phase not in ("council", "vote"): st[k]["pre"] += 1; st[k]["preconc"] += bool(CONCRETE.search(t) or (others and TARGET.search(t)))
    elif e.get("ctx") not in ("challenge", "reward", "vote", "ballot", "jury", "idol", "journal", "reflection"):
        st[k]["thought"] += 1
        st[k]["tgt"] += bool(others and TARGET.search(t))
print("day model   says plat%  concrete%  thoughts named-target%  pre-council-says names+target-word%")
for (d, m), c in sorted(st.items()):
    s, th = c["say"] or 1, c["thought"] or 1
    print(f"{d:>3} {m:<7} {c['say']:>5} {100*c['plat']/s:5.0f} {100*c['concrete']/s:9.0f} {c['thought']:>9} {100*c['tgt']/th:9.0f} {100*c['preconc']/(c['pre'] or 1):12.0f} (of {c['pre']})")
