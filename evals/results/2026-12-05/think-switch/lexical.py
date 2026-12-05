#!/usr/bin/env python3
"""More of speech.json: pick agreement against its own baseline, words, and field lengths.

    lexical.py speech.json
"""
import collections
import gzip
import json
import re
import statistics
import sys

rows = json.load((gzip.open if sys.argv[1].endswith(".gz") else open)(sys.argv[1], "rt"))["calls"]
P = {}
for r in rows:
    P.setdefault((r["n"], r["label"]), {})[r["mode"]] = r


def choice(r):
    return json.dumps({k: v for k, v in (r["out"] or {}).items()
                       if k not in ("private", "reason") and not (isinstance(v, str) and len(v) > 40)},
                      sort_keys=True)


picks = [n for (n, label), p in P.items() if label == "greedy" and p["old"]["decision"] == "pick"]
for m in ("old", "new"):
    agree = sum(choice(P[(n, "seed0")][m]) == choice(P[(n, "seed1")][m]) for n in picks)
    print(f"{m}: picks, same choice seed0 vs seed1 {agree}/{len(picks)}")
x = sum(choice(P[(n, s)]["old"]) == choice(P[(n, s)]["new"]) for n in picks for s in ("seed0", "seed1"))
print(f"picks, same choice old vs new at the same seed {x}/{2 * len(picks)}")


def text(m):
    return " ".join(v for r in rows if r["mode"] == m
                    for v in (r["out"] or {}).values() if isinstance(v, str)).lower()


counts = {}
for m in ("old", "new"):
    t = text(m)
    w = re.findall(r"[a-z']+", t)
    counts[m] = collections.Counter(w)
    print(f"{m}: words {len(w)}, distinct {len(set(w))}, "
          f"think/thinking/thought {sum(x in ('think', 'thinking', 'thought') for x in w)}, "
          f"'<|' {t.count('<|')}, 'channel' {t.count('channel')}")
co, cn = counts["old"], counts["new"]
top = sorted(set(co) | set(cn), key=lambda k: -abs(co[k] - cn[k]))[:15]
print("largest word-count differences (old, new):", [(k, co[k], cn[k]) for k in top])
f = collections.defaultdict(lambda: {"old": [], "new": []})
for r in rows:
    for k, v in (r["out"] or {}).items():
        if isinstance(v, str) and len(v) > 12:
            f[k][r["mode"]].append(len(v.split()))
print("words per field:")
for k, v in sorted(f.items()):
    print(f"  {k:12} old {statistics.mean(v['old']):6.1f}  new {statistics.mean(v['new']):6.1f}"
          f"  n={len(v['old'])}/{len(v['new'])}")
