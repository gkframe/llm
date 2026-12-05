import json, sys, time, collections
G = sys.argv[1]; since = int(sys.argv[2]) if len(sys.argv) > 2 else 0
D = "/srv/agent-playground/data/games/"
ev = [json.loads(l) for l in open(D + G + ".jsonl")]
calls = [json.loads(l) for l in open(D + "calls/" + G + ".jsonl")]
start = ev[0]; players = {p["id"]: p for p in start["players"]}
name = lambda i: f'{players[i]["name"]}({players[i]["model"]})' if i in players else i
phases = [e for e in ev if e["type"] == "phase"]
last = ev[-1]
print("events", len(ev), "last i", last["i"], "type", last["type"], "phase", phases[-1].get("phase"), "day", phases[-1].get("day"))
import os
print("log age min %.1f" % ((time.time() - os.path.getmtime(D + G + ".jsonl")) / 60))
out = [e for e in ev if e["type"] in ("eliminated", "vote_result")]
for e in ev:
    if e["type"] == "eliminated": print(" out:", e["i"], name(e.get("actor") or e.get("player") or ""), e.get("text", "")[:120])
    if e["type"] in ("challenge",) and e["i"] >= since: print(" chal:", e["i"], e.get("text", "")[:160])
    if e["type"] in ("error", "note", "idol_found", "idol_played", "game_end") and e["i"] >= since:
        print(" !", e["i"], e["type"], name(e.get("actor", "")), e.get("text", "")[:200])
n = len(calls); sec = sum(c["seconds"] for c in calls)
print("calls", n, "sec/call %.1f" % (sec / n), "errors", sum(1 for c in calls if c.get("error")))
for c in calls:
    if c.get("error"): print("  callerr", c["step"], c.get("day"), c["actor"], c["kind"], c["error"])
dec = [c for c in calls if c.get("decision")]
print("decision calls", len(dec), collections.Counter(c["decision"] for c in dec))
# empty thoughts/says
for e in ev[since:]:
    if e["type"] in ("thought", "say") and not e.get("text", "").strip(): print("  empty", e["i"], e["type"], name(e["actor"]))
