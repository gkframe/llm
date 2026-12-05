#!/usr/bin/env python3
"""season_stats.py <events.jsonl[.gz]> <calls.jsonl[.gz]>: the numbers in README.md.

Read only. Prints, for one finished Outlast season:
  1. reply tokens per kind of call against its budget (gemma and gemma+ apart, since a
     gemma+ "think" call's budget includes 364 tokens of thinking);
  2. gemma+ thinking: calls, characters of thought, seconds against plain gemma on
     the same kinds;
  3. cache share and seconds per step, by model;
  4. gate_wait, wall time, totals;
  5. logged thoughts cut at 90 words, by context and model.
Budgets are llm._reply_budget of the schemas written by agent-playground's
`bin/prompts` (a six-player game); a 12-player journal's trust object adds about 8
tokens per extra player, which the table notes.
"""
import gzip, json, sys
from collections import defaultdict
from statistics import mean, median

def load(path):
    op = gzip.open if path.endswith(".gz") else open
    with op(path, "rt") as f:
        return [json.loads(l) for l in f]

ev, calls = load(sys.argv[1]), load(sys.argv[2])
model = {}
for e in ev:
    if e["type"] == "game_start":
        for p in e["players"]:
            model[p["id"]] = p.get("model")

# Budgets from the six-player schema dump (step, kind) -> (budget, decision).
BUDGET = {
    ("reward", "private,effort"): (363, "think"),
    ("immunity", "private,effort"): (363, "think"),
    ("reward", "private,give_to,say"): (480, None),
    ("reward", "private,pick"): (None, "pick"),
    ("camp", "camp move"): (363, "pick"),
    ("camp", "private talk"): ("696-809", None),
    ("asides", "huddle pick"): (375, "pick"),
    ("asides", "private talk"): ("696-809", None),
    ("council", "open floor"): ("602-715", None),
    ("vote", "private,vote"): (363, "think"),
    ("vote", "private,idol,say"): (None, "think"),
    ("vote", "private,say"): (535, None),
    ("journals", "journal"): ("1217-1430 +8/player", None),
    ("journals", "juror journal"): ("888-1033", None),
    ("finale", "private,say"): (760, None),
    ("finale", "private,to,say"): (637, None),
    ("jury_vote", "private,vote,reason"): (547, "think"),
    ("jury_vote", "diary,lessons,opinions"): (1696, None),
}

print("== 1. Reply tokens per kind against the budget ==")
print(f"{'step: kind':34} {'model':7} {'n':>4} {'mean':>5} {'p95':>5} {'max':>5}  budget")
groups = defaultdict(list)
for c in calls:
    groups[(c["step"], c["kind"], c["model"])].append(c)
for (step, kind, m), cs in sorted(groups.items()):
    outs = sorted(c["tokens_out"] for c in cs)
    b, d = BUDGET.get((step, kind), (None, None))
    if m == "gemma+" and d == "think" and isinstance(b, int):
        b = f"{b}+364={b + 364}"
    p95 = outs[min(len(outs) - 1, int(len(outs) * 0.95))]
    print(f"{step + ': ' + kind:34} {m:7} {len(cs):>4} {mean(outs):>5.0f} {p95:>5} {outs[-1]:>5}  {b}")
errs = [c for c in calls if c.get("error")]
print("failed calls:", len(errs), [c["error"][:80] for c in errs[:5]])

print("\n== 2. gemma+ thinking ==")
think = [c for c in calls if c.get("decision") == "think"]
pick = [c for c in calls if c.get("decision") == "pick"]
print(f"think calls {len(think)}, thought chars mean {mean(c.get('thought_chars') or 0 for c in think):.0f}, "
      f"median {median(c.get('thought_chars') or 0 for c in think):.0f}, max {max(c.get('thought_chars') or 0 for c in think)}")
print(f"pick calls {len(pick)}")
for step, kind in sorted({(c['step'], c['kind']) for c in think}):
    plus = [c for c in think if (c["step"], c["kind"]) == (step, kind)]
    base = [c for c in calls if (c["step"], c["kind"]) == (step, kind) and c["model"] == "gemma"]
    if base:
        print(f"  {step}: {kind:24} gemma+ {len(plus):>3} x {mean(c['seconds'] for c in plus):5.1f}s "
              f"{mean(c['tokens_out'] for c in plus):4.0f} tok | gemma {len(base):>3} x "
              f"{mean(c['seconds'] for c in base):5.1f}s {mean(c['tokens_out'] for c in base):4.0f} tok")
    else:
        print(f"  {step}: {kind:24} gemma+ {len(plus):>3} x {mean(c['seconds'] for c in plus):5.1f}s")
extra = 0.0
for step, kind in {(c['step'], c['kind']) for c in think}:
    plus = [c for c in think if (c["step"], c["kind"]) == (step, kind)]
    base = [c for c in calls if (c["step"], c["kind"]) == (step, kind) and c["model"] == "gemma"]
    if base:
        extra += len(plus) * (mean(c["seconds"] for c in plus) - mean(c["seconds"] for c in base))
print(f"extra model seconds from thinking (vs gemma on the same kinds): {extra:.0f} s = {extra / 3600:.2f} h")

print("\n== 3. Cache share and seconds per step, by model ==")
print(f"{'step':10} {'model':7} {'n':>4} {'sec':>6} {'cached':>7}")
by = defaultdict(list)
for c in calls:
    by[(c["step"], c["model"])].append(c)
for (step, m), cs in sorted(by.items()):
    tin = sum(c["tokens_in"] for c in cs)
    print(f"{step:10} {m:7} {len(cs):>4} {mean(c['seconds'] for c in cs):6.1f} "
          f"{100 * sum(c['tokens_cached'] for c in cs) / max(1, tin):6.0f}%")
for m in ("gemma", "gemma+"):
    cs = [c for c in calls if c["model"] == m]
    tin = sum(c["tokens_in"] for c in cs)
    print(f"all        {m:7} {len(cs):>4} {mean(c['seconds'] for c in cs):6.1f} "
          f"{100 * sum(c['tokens_cached'] for c in cs) / tin:6.0f}%")
# By step and kind, the share of calls that were fully cold (0 cached).
cold = defaultdict(lambda: [0, 0])
for c in calls:
    k = (c["step"], c["kind"], c["model"])
    cold[k][0] += 1
    cold[k][1] += c["tokens_cached"] == 0
print("cold-call share (0 tokens cached) by kind and model:")
for k, (n, z) in sorted(cold.items()):
    if n >= 20:
        print(f"  {k[0] + ': ' + k[1]:34} {k[2]:7} {100 * z / n:5.0f}% of {n}")

print("\n== 4. Gate wait, wall time, totals ==")
gw = [c.get("gate_wait") or 0 for c in calls]
print(f"gate_wait: total {sum(gw) / 3600:.2f} h over {len(calls)} calls, mean {mean(gw):.1f} s, "
      f"calls that waited {sum(1 for g in gw if g > 0.5)}")
busy = sum(c["seconds"] for c in calls)
t0, t1 = ev[0]["t"], ev[-1]["t"]
at = [c["at"] for c in calls if c.get("at")]
wall = (max(at) - min(at)) if at else (t1 - t0)
print(f"model seconds {busy / 3600:.2f} h; wall (first to last call) {wall / 3600:.2f} h; "
      f"two slots busy {100 * busy / (2 * wall):.0f}% of the time")
tin = sum(c["tokens_in"] for c in calls)
print(f"calls {len(calls)}; prompt tokens {tin:,}, cached {100 * sum(c['tokens_cached'] for c in calls) / tin:.0f}%; "
      f"reply tokens {sum(c['tokens_out'] for c in calls):,}; s/call {busy / len(calls):.1f}")
days = defaultdict(list)
for c in calls:
    if c.get("at"):
        days[c["day"]].append(c["at"])
print("minutes per day:", {d: round((max(v) - min(v)) / 60) for d, v in sorted(days.items())})

print("\n== 5. Logged thoughts cut at 90 words ==")
cut = defaultdict(lambda: [0, 0])
for e in ev:
    if e["type"] == "thought":
        k = (e.get("ctx"), model.get(e.get("actor")))
        cut[k][0] += 1
        cut[k][1] += e.get("text", "").endswith("…")
for k, (n, z) in sorted(cut.items(), key=lambda x: str(x)):
    print(f"  {str(k[0]):10} {str(k[1]):7} {z:>4}/{n:<4} {100 * z / n:5.0f}%")
