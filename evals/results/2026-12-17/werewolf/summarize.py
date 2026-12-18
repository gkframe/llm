#!/usr/bin/env python3
"""Summarize the 2026-12-17 trial Werewolf games: summarize.py SEAT [--full]

Prints the cast and roles, the outcome, call speed (from the calls log), spoken-line
lengths, and with --full every public line, whisper, vote and night action in order."""
import gzip, json, os, statistics, sys

HERE = os.path.dirname(os.path.abspath(__file__))
seat = sys.argv[1]
full = "--full" in sys.argv
events = [json.loads(l) for l in gzip.open(os.path.join(HERE, f"{seat}-events.jsonl.gz"), "rt")]
calls = [json.loads(l) for l in gzip.open(os.path.join(HERE, f"{seat}-calls.jsonl.gz"), "rt")]

start = events[0]
names = {p["id"]: p["name"] for p in start["players"]}
roles = {p["id"]: p["role"] for p in start["players"]}
end = next((e for e in events if e["type"] == "game_end"), {})
print(f"== {seat}: " + ", ".join(f"{names[i]} ({roles[i]})" for i in names))
print("end:", {k: v for k, v in end.items() if k not in ("i", "vis", "type")})
print(f"duration {events[-1]['t'] / 60:.1f} min, {len(calls)} calls, "
      f"{statistics.mean(c['seconds'] for c in calls):.1f} s/call, "
      f"cached {sum(c['tokens_cached'] for c in calls) / max(1, sum(c['tokens_in'] for c in calls)):.0%}, "
      f"tokens out mean {statistics.mean(c['tokens_out'] for c in calls):.0f}, max {max(c['tokens_out'] for c in calls)}")
says = [e for e in events if e["type"] == "say"]
words = [len(e["text"].split()) for e in says]
if words:
    print(f"spoken lines {len(says)}: words median {statistics.median(words)}, max {max(words)}")
deaths = [(names.get(e.get("actor") or e.get("target") or e.get("player"), "?"), e.get("cause") or e.get("how"))
          for e in events if e["type"] == "death"]
print("deaths:", deaths)
for e in events:
    if e["type"] == "vote_result":
        print("vote_result:", {k: v for k, v in e.items() if k not in ("i", "vis", "type", "t")})
if full:
    for e in events:
        who = names.get(e.get("actor"), "")
        tag = f"{who} ({roles.get(e.get('actor'), '')})" if who else ""
        if e["type"] in ("say", "whisper"):
            to = f" -> {names.get(e.get('to'), e.get('to'))}" if e["type"] == "whisper" else ""
            print(f"[{e['type']}] {tag}{to}: {e['text']}")
        elif e["type"] in ("vote", "night_action", "phase", "narration", "death"):
            rest = {k: v for k, v in e.items() if k not in ("i", "t", "vis", "type", "actor", "tick")}
            print(f"[{e['type']}] {tag} {json.dumps(rest, ensure_ascii=False)[:300]}")
