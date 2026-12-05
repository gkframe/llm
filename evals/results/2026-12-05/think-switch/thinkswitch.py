#!/usr/bin/env python3
"""Check agent-playground's think switch for tuned seats (gemma+) against a throwaway
Gemma container, comparing the request bodies the old and new `_run_local` send.

    thinkswitch.py template <capture> <out.json>
    thinkswitch.py cache    <capture> <out.json> --mode old|new [--actors A,B] [--days 2:3]
    thinkswitch.py speech   <capture> <out.json> [--per-kind 5] [--samples 2]

old: agent-playground 3a56384's llm.py, saved beside this file (thinking off except on
     "think" decisions).
new: the llm.py of the agent-playground checkout in PLAYGROUND_SRC (branch phase-a-5b:
     thinking on for every tuned call, with a zero budget unless "think").
Both are called through their real `_run_local(tuned=True)`. A spy on urlopen records the
body sent and the raw reply, and can override sampling (temperature, seed).

Each subcommand starts its own container (evals/replay.py's serve(): the live image and
Gemma options) and removes it afterwards. The live server must have nothing loaded.
"""
import argparse
import concurrent.futures
import importlib.util
import io
import json
import os
import sys
import threading
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
EVALS = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
PLAYGROUND = os.environ.get("PLAYGROUND_SRC", os.path.expanduser("~/src/agent-playground"))
OLD = os.path.join(HERE, "llm_3a56384.py")
sys.path.insert(0, EVALS)
sys.path.insert(0, PLAYGROUND)
import replay        # noqa: E402
import serverutil    # noqa: E402
from playground import llm as new_llm   # noqa: E402

spec = importlib.util.spec_from_file_location("llm_old", OLD)
old_llm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old_llm)
MODS = {"old": old_llm, "new": new_llm}
MODEL = "gemma-4-26b-a4b"

_real_urlopen = urllib.request.urlopen
_tl = threading.local()


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def _spy(req, timeout=None):
    """Only calls made through call() are recorded; everything else passes through."""
    if not isinstance(req, urllib.request.Request) or "/chat/completions" not in req.full_url \
            or not getattr(_tl, "active", False):
        return _real_urlopen(req, timeout=timeout)
    body = json.loads(req.data)
    body.update(_tl.override or {})
    req = urllib.request.Request(req.full_url, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with _real_urlopen(req, timeout=timeout) as r:
        raw = r.read()
    _tl.seen = (body, json.loads(raw))
    return _Resp(raw)


urllib.request.urlopen = _spy   # both modules call urllib.request.urlopen


def call(mode, rec, override=None):
    _tl.active, _tl.override, _tl.seen = True, override, None
    t = time.time()
    try:
        kind, out, meta = MODS[mode]._run_local(MODEL, rec["system"], rec["prompt"],
                                                rec["schema"], 600, tuned=True)
    finally:
        _tl.active = False
    body, data = _tl.seen or ({}, {})
    choice = (data.get("choices") or [{}])[0]
    msg = choice.get("message") or {}
    tm = data.get("timings") or {}
    return {"n": rec.get("n"), "step": rec.get("step"), "day": rec.get("day"),
            "actor": rec.get("actor"), "mode": mode,
            "decision": new_llm._decision(rec["schema"]),
            "kind": kind, "out": out if kind == "ok" else None,
            "error": out if kind != "ok" else None,
            "seconds": round(time.time() - t, 2),
            "enable_thinking": (body.get("chat_template_kwargs") or {}).get("enable_thinking"),
            "budget": body.get("thinking_budget_tokens"),
            "max_tokens": body.get("max_tokens"), "temperature": body.get("temperature"),
            "seed": body.get("seed"),
            "prompt_n": tm.get("prompt_n", 0), "cache_n": tm.get("cache_n", 0),
            "read_s": round(tm.get("prompt_ms", 0) / 1000, 2),
            "predicted_n": tm.get("predicted_n", 0),
            "completion_tokens": (data.get("usage") or {}).get("completion_tokens"),
            "finish": choice.get("finish_reason"),
            "reasoning": msg.get("reasoning_content"),
            "content": msg.get("content")}


def start():
    if replay.busy():
        raise SystemExit(replay.busy())
    url = replay.serve(replay.server_args([]))
    for m in MODS.values():
        m._LOCAL_URL = url + "/v1"
    serverutil.post("/v1/chat/completions",
                    {"messages": [{"role": "user", "content": "hi"}], "max_tokens": 1}, base=url)
    return url


def stop():
    replay.docker("rm", "-f", replay.CONTAINER, check=False)


def tokens(url, text):
    return len(serverutil.post("/tokenize", {"content": text}, base=url)["tokens"])


def cmd_template(args):
    recs = replay.load(args.capture)
    url = start()
    try:
        rec = next(r for r in recs if r["step"] == "vote")
        out = {}
        for think in (False, True):
            d = serverutil.post("/apply-template", {
                "messages": [{"role": "system", "content": rec["system"]},
                             {"role": "user", "content": rec["prompt"]}],
                "chat_template_kwargs": {"enable_thinking": think}}, base=url)
            out[think] = d["prompt"]
        a, b = out[False], out[True]
        i = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), None)
        res = {"chars_off": len(a), "chars_on": len(b), "first_diff_at": i,
               "off_head": a[:60], "on_head": b[:60], "off_tail": a[-60:], "on_tail": b[-60:],
               "tokens_off": tokens(url, a), "tokens_on": tokens(url, b)}
        # Does a zero budget keep the switch in the prompt the server builds? The same
        # non-think record through old and new bodies: the prompt sizes it reports.
        nonthink = next(r for r in recs if r["step"] == "council")
        sizes = {m: call(m, nonthink) for m in ("old", "new")}
        res["server_prompt_tokens"] = {m: s["prompt_n"] + s["cache_n"] for m, s in sizes.items()}
        res["bodies"] = {m: {k: s[k] for k in ("enable_thinking", "budget", "max_tokens",
                                                "temperature")} for m, s in sizes.items()}
        res["replies"] = {m: {k: s[k] for k in ("reasoning", "completion_tokens", "finish")}
                          for m, s in sizes.items()}
    finally:
        stop()
    json.dump(res, open(args.out, "w"), indent=1)
    print(json.dumps(res, indent=1))


def cmd_cache(args):
    recs = replay.load(args.capture)
    a, b = (int(x) for x in args.days.split(":"))
    actors = args.actors.split(",")
    seqs = {who: [r for r in recs if r["actor"] == who and a <= (r["day"] or 0) <= b]
            for who in actors}
    url = start()
    rows = []
    try:
        def run(who):
            got = []
            for r in seqs[who]:
                got.append(call(args.mode, r))
                g = got[-1]
                print(f"{args.mode} {who} {r['step']:9} {g['decision'] or '-':5} "
                      f"cached {g['cache_n']:5}/{g['cache_n'] + g['prompt_n']:5}"
                      f"  {g['seconds']:5.1f} s", file=sys.stderr, flush=True)
            return got
        t0 = time.time()
        with concurrent.futures.ThreadPoolExecutor(len(actors)) as pool:
            for got in pool.map(run, actors):
                rows += got
        wall = round(time.time() - t0, 1)
    finally:
        stop()
    json.dump({"mode": args.mode, "actors": actors, "days": args.days, "wall_s": wall,
               "calls": rows}, open(args.out, "w"), indent=1)
    print(json.dumps({"mode": args.mode, "wall_s": wall, "calls": len(rows)}))


def cmd_speech(args):
    recs = replay.load(args.capture)
    # Non-think calls of every kind (speech and picks), spread over the season.
    by = {}
    for r in recs:
        if new_llm._decision(r["schema"]) == "think":
            continue
        by.setdefault((r["step"], tuple(sorted(r["schema"]["properties"]))), []).append(r)
    chosen = []
    for key, rs in sorted(by.items()):
        step = max(1, len(rs) // args.per_kind)
        chosen += rs[::step][:args.per_kind]
    tasks = os.path.join(EVALS, "tasks", "playground")
    for name in sorted(os.listdir(tasks)):
        t = json.load(open(os.path.join(tasks, name)))
        if new_llm._decision(t["schema"]) != "think":
            chosen.append({"n": name, "step": "task:" + name, "day": None, "actor": name,
                           "system": t["system"], "prompt": t["prompt"], "schema": t["schema"]})
    jobs = []
    for r in chosen:
        for mode in ("old", "new"):
            jobs.append((mode, r, {"temperature": 0.0, "seed": 0}, "greedy"))
            for s in range(args.samples):
                jobs.append((mode, r, {"seed": 1000 + s}, f"seed{s}"))
    url = start()
    rows = []
    try:
        def go(job):
            mode, r, ov, label = job
            row = call(mode, r, ov)
            row["label"] = label
            if row["content"]:
                row["content_tokens"] = tokens(url, row["content"])
            return row
        t0 = time.time()
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            for i, row in enumerate(pool.map(go, jobs)):
                rows.append(row)
                if i % 50 == 0:
                    print(f"{i}/{len(jobs)} {time.time() - t0:6.0f} s", file=sys.stderr, flush=True)
        wall = round(time.time() - t0, 1)
    finally:
        stop()
    json.dump({"records": len(chosen), "samples": args.samples, "wall_s": wall, "calls": rows},
              open(args.out, "w"), indent=1)
    print(json.dumps({"records": len(chosen), "calls": len(rows)}))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("template", "cache", "speech"):
        p = sub.add_parser(name)
        p.add_argument("capture")
        p.add_argument("out")
        if name == "cache":
            p.add_argument("--mode", choices=["old", "new"], required=True)
            p.add_argument("--actors", required=True)
            p.add_argument("--days", default="2:3")
        if name == "speech":
            p.add_argument("--per-kind", type=int, default=5)
            p.add_argument("--samples", type=int, default=2)
    args = ap.parse_args()
    {"template": cmd_template, "cache": cmd_cache, "speech": cmd_speech}[args.cmd](args)


if __name__ == "__main__":
    main()
