#!/usr/bin/env python3
"""Summaries of thinkswitch.py results.

    analyse.py cache cache-old.json cache-new.json
    analyse.py speech speech.json
"""
import difflib
import gzip
import json
import statistics
import sys


def share(rows):
    c = sum(r["cache_n"] for r in rows)
    t = c + sum(r["prompt_n"] for r in rows)
    return f"{c / t:.0%}" if t else "-"


def cache(paths):
    for p in paths:
        d = json.load((gzip.open if p.endswith(".gz") else open)(p, "rt"))
        rows = d["calls"]
        print(f"== {d['mode']}: {len(rows)} calls, wall {d['wall_s'] / 60:.1f} min, "
              f"cached {share(rows)}, errors {sum(r['kind'] != 'ok' for r in rows)}")
        by_actor = {}
        for r in rows:
            by_actor.setdefault(r["actor"], []).append(r)
        trans = {}
        for seq in by_actor.values():
            for prev, cur in zip(seq, seq[1:]):
                a = "think" if prev["decision"] == "think" else "other"
                b = "think" if cur["decision"] == "think" else "other"
                trans.setdefault(f"{a}->{b}", []).append(cur)
        for k, rs in sorted(trans.items()):
            cold = sum(1 for r in rs if r["cache_n"] < 0.5 * (r["cache_n"] + r["prompt_n"]))
            print(f"  {k:13} {len(rs):3} calls  cached {share(rs):>4}  "
                  f"under half cached {cold:3}  read {statistics.mean(r['read_s'] for r in rs):5.1f} s"
                  f"  call {statistics.mean(r['seconds'] for r in rs):5.1f} s")
        think = [r for r in rows if r["decision"] == "think"]
        other = [r for r in rows if r["decision"] != "think"]
        print(f"  think calls: {len(think)}, reasoning chars mean "
              f"{statistics.mean(len(r['reasoning'] or '') for r in think):.0f}; "
              f"non-think calls with any reasoning: {sum(1 for r in other if r['reasoning'])}"
              f"/{len(other)}")
        print(f"  reading total {sum(r['read_s'] for r in rows):.0f} s, "
              f"calls total {sum(r['seconds'] for r in rows):.0f} s")


def text_fields(out):
    return {k: v for k, v in (out or {}).items() if isinstance(v, str) and len(v) > 12}


def words(r):
    return sum(len(v.split()) for v in text_fields(r["out"]).values())


def sim(a, b):
    ta, tb = text_fields(a["out"]), text_fields(b["out"])
    ks = set(ta) & set(tb)
    if not ks:
        return None
    return statistics.mean(difflib.SequenceMatcher(None, ta[k], tb[k]).ratio() for k in ks)


def speech(path):
    d = json.load((gzip.open if path.endswith(".gz") else open)(path, "rt"))
    rows = d["calls"]
    errs = [r for r in rows if r["kind"] != "ok"]
    print(f"{len(rows)} calls on {d['records']} records, wall {d.get('wall_s', 0) / 60:.0f} min, "
          f"errors {len(errs)}:", [(r["mode"], r["step"], r["error"]) for r in errs][:5])
    for m in ("old", "new"):
        rs = [r for r in rows if r["mode"] == m]
        hidden = [r["completion_tokens"] - r["content_tokens"] for r in rs
                  if r.get("content_tokens") is not None and r["completion_tokens"]]
        print(f"{m}: reasoning present {sum(1 for r in rs if r['reasoning'])}/{len(rs)}; "
              f"reply tokens beyond the content's own: mean {statistics.mean(hidden):.1f}, "
              f"min {min(hidden)}, max {max(hidden)}; content not starting with '{{': "
              f"{sum(1 for r in rs if (r['content'] or '').lstrip()[:1] != '{')}; "
              f"finish {sorted(set(str(r['finish']) for r in rs))}")
    pairs = {}
    for r in rows:
        pairs.setdefault((r["n"], r["label"]), {})[r["mode"]] = r
    both = {k: p for k, p in pairs.items() if "old" in p and "new" in p}
    for label in sorted({k[1] for k in both}):
        ps = [p for k, p in both.items() if k[1] == label]
        o = [words(p["old"]) for p in ps]
        n = [words(p["new"]) for p in ps]
        print(f"{label:7} words per reply: old {statistics.mean(o):6.1f}  new {statistics.mean(n):6.1f}"
              f"  (n={len(o)}; paired diff mean {statistics.mean(b - a for a, b in zip(o, n)):+.1f},"
              f" sd {statistics.pstdev(b - a for a, b in zip(o, n)):.1f})")
    g = [p for k, p in both.items() if k[1] == "greedy"]
    sims = [s for s in (sim(p["old"], p["new"]) for p in g) if s is not None]
    same = sum(1 for p in g if p["old"]["out"] == p["new"]["out"])
    print(f"greedy, old vs new: identical replies {same}/{len(g)}, text similarity mean "
          f"{statistics.mean(sims):.2f}, median {statistics.median(sims):.2f}")
    ns = {k[0] for k in pairs}
    base = [s for m in ("old", "new") for n in ns
            for a, b in [(pairs.get((n, "seed0"), {}).get(m), pairs.get((n, "seed1"), {}).get(m))]
            if a and b for s in [sim(a, b)] if s is not None]
    cross = [s for k, p in both.items() if k[1].startswith("seed")
             for s in [sim(p["old"], p["new"])] if s is not None]
    print(f"sampled text similarity: same code, seed0 vs seed1 {statistics.mean(base):.2f}; "
          f"old vs new code, same seed {statistics.mean(cross):.2f}")
    same_seed = sum(1 for k, p in both.items() if k[1].startswith("seed")
                    and p["old"]["out"] == p["new"]["out"])
    print(f"same seed, identical replies old vs new: {same_seed}/"
          f"{sum(1 for k in both if k[1].startswith('seed'))}")
    # Picks: did the choice change?
    picks = [(k, p) for k, p in both.items() if p["old"]["decision"] == "pick"]
    if picks:
        def choice(r):
            return {k: v for k, v in (r["out"] or {}).items() if k not in ("private", "reason")}
        print(f"picks: same choice old vs new {sum(1 for _, p in picks if choice(p['old']) == choice(p['new']))}"
              f"/{len(picks)} (greedy {sum(1 for k, p in picks if k[1] == 'greedy' and choice(p['old']) == choice(p['new']))}"
              f"/{sum(1 for k, _ in picks if k[1] == 'greedy')})")
    steps = {}
    for k, p in both.items():
        steps.setdefault(p["old"]["step"], []).append((words(p["old"]), words(p["new"])))
    print("words per reply by step (all labels):")
    for s, v in sorted(steps.items()):
        print(f"  {s:28} old {statistics.mean(a for a, _ in v):6.1f}  new "
              f"{statistics.mean(b for _, b in v):6.1f}  n={len(v)}")


if __name__ == "__main__":
    if sys.argv[1] == "cache":
        cache(sys.argv[2:])
    else:
        speech(sys.argv[2])
