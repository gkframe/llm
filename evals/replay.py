#!/usr/bin/env python3
"""Replay a captured agent-playground day against a llama-server, to compare settings.

    replay.py waves <capture.jsonl>
        List the capture's waves: calls the game sent together.
    replay.py run <capture.jsonl> <out.json> [--url URL] [--gate N] [--waves A:B]
                  [--measure-from W] [--serve "ARGS"] [--label TEXT]
        Replay the waves in order. Each wave's calls go through a gate of N at a time, as
        the playground's own gate does. --serve starts a throwaway container with Gemma
        first, and removes it after: the live server's image and Gemma options (from the
        Dockerfile and models.ini), with ARGS appended, which override them. So
        --serve "" replays the live settings, and --serve "--ctx-checkpoints 32" the
        setting before 2026-12-04.

The capture comes from `capture_playground.py outlast-new ... --fake-long`. A wave is a
run of calls that started before any of them finished: a batch the game sent at once.
Replies are a fixed length (--n-predict, ignore_eos, no JSON grammar), so runs compare.
The report has the share of prompt tokens served from the cache, reading and writing
seconds per call, wall time, the sizes of prompt-cache entries the server evicted, and
the container's memory and the iGPU memory at the end.

The live server must be idle and the playground paused: a run checks that nothing is
loaded on the live server before each wave and stops if something is. Standard library
only, plus serverutil.py.
"""
import argparse
import concurrent.futures
import gzip
import json
import re
import statistics
import subprocess
import sys
import time
import urllib.request

import serverutil  # noqa: E402  (beside this file)

CONTAINER = "llm-replay"
PORT = 8851
MODEL = "gemma-4-26b-a4b"
MODELS = "/srv/llm/data/models"   # mounted at /models, as in the live container


def load(path):
    opener = gzip.open if path.endswith(".gz") else open
    with opener(path, "rt", encoding="utf-8") as fh:
        return [json.loads(line) for line in fh]


def waves(records):
    """Group calls into waves: a call that started before any call of the current wave
    finished was sent together with them."""
    out, cur, first_end = [], [], None
    for r in sorted(records, key=lambda r: (r["start"], r.get("n", 0))):
        if cur and r["start"] >= first_end:
            out.append(cur)
            cur, first_end = [], None
        cur.append(r)
        first_end = r["end"] if first_end is None else min(first_end, r["end"])
    if cur:
        out.append(cur)
    return out


def body(r, n_predict):
    """The playground's request (llm.py _run_local), with a fixed-length reply."""
    return {"model": MODEL,
            "messages": [{"role": "system", "content": r["system"]},
                         {"role": "user", "content": r["prompt"]}],
            "chat_template_kwargs": {"enable_thinking": False},
            "thinking_budget_tokens": 0,
            "max_tokens": n_predict, "ignore_eos": True, "cache_prompt": True}


def one(url, r, n_predict, wave):
    t = time.time()
    d = serverutil.post("/v1/chat/completions", body(r, n_predict), base=url)
    tm = d.get("timings") or {}
    return {"wave": wave, "step": r.get("step"), "actor": r.get("actor"),
            "seconds": round(time.time() - t, 2),
            "prompt_n": tm.get("prompt_n", 0), "cache_n": tm.get("cache_n", 0),
            "read_s": round(tm.get("prompt_ms", 0) / 1000, 2),
            "predicted_n": tm.get("predicted_n", 0),
            "write_s": round(tm.get("predicted_ms", 0) / 1000, 2)}


def summarise(rows):
    if not rows:
        return {}
    cached = sum(r["cache_n"] for r in rows)
    total = cached + sum(r["prompt_n"] for r in rows)
    wide = [r for r in rows if r["wide"]]
    narrow = [r for r in rows if not r["wide"]]

    def share(rs):
        c = sum(r["cache_n"] for r in rs)
        t = c + sum(r["prompt_n"] for r in rs)
        return round(c / t, 3) if t else None
    return {"calls": len(rows), "prompt_tokens": total, "cached_share": round(cached / total, 3),
            "cached_share_wide": share(wide), "cached_share_narrow": share(narrow),
            "read_s_mean": round(statistics.mean(r["read_s"] for r in rows), 2),
            "write_s_mean": round(statistics.mean(r["write_s"] for r in rows), 2),
            "write_tok_s_mean": round(statistics.mean(
                r["predicted_n"] / r["write_s"] for r in rows if r["write_s"]), 1),
            "call_s_mean": round(statistics.mean(r["seconds"] for r in rows), 2)}


def docker(*args, check=True):
    return subprocess.run(["docker", *args], check=check, capture_output=True, text=True)


def server_args(extra):
    """The live server's options for Gemma, then `extra`, which override them."""
    return serverutil.options(MODEL) + list(extra)


def serve(args, models=MODELS):
    """Start the throwaway Gemma container with these llama-server options and wait
    until it answers."""
    docker("rm", "-f", CONTAINER, check=False)
    docker("run", "-d", "--name", CONTAINER, "--cpus", "4", "--device", "/dev/dri",
           "--group-add", "993", "-v", f"{models}:/models:ro",
           "-p", f"127.0.0.1:{PORT}:8080", serverutil.image(),
           "--host", "0.0.0.0", "--port", "8080", *args)
    url = f"http://127.0.0.1:{PORT}"
    for _ in range(300):
        try:
            with urllib.request.urlopen(url + "/health", timeout=5) as resp:
                if resp.status == 200:
                    return url
        except Exception:
            pass
        if docker("inspect", "-f", "{{.State.Running}}", CONTAINER,
                  check=False).stdout.strip() != "true":
            raise SystemExit("the replay container stopped:\n"
                             + docker("logs", "--tail", "30", CONTAINER, check=False).stderr)
        time.sleep(2)
    raise SystemExit("the replay container did not become healthy")


def container_report():
    logs = docker("logs", CONTAINER, check=False)
    text = logs.stdout + logs.stderr
    evicted = [float(m) for m in re.findall(r"removing oldest entry \(size = ([\d.]+) MiB\)", text)]
    stats = docker("stats", "--no-stream", "--format", "{{.MemUsage}}", CONTAINER,
                   check=False).stdout.strip()
    return {"evicted_entries": len(evicted),
            "evicted_mib_mean": round(statistics.mean(evicted)) if evicted else None,
            "evicted_mib_max": round(max(evicted)) if evicted else None,
            "container_mem": stats}


def busy():
    """Why the iGPU isn't ours alone, or None: a model loaded on the live server, or
    another llama.cpp container (someone else's benchmark)."""
    if serverutil.loaded():
        return "a model is loaded on the live server"
    ps = docker("ps", "--format", "{{.Names}} {{.Image}}", check=False).stdout.split("\n")
    others = [line.split()[0] for line in ps
              if "ggml-org/llama.cpp" in line and line.split()[0] != CONTAINER]
    return f"another llama.cpp container is running: {', '.join(others)}" if others else None


def run(args):
    ws = waves(load(args.capture))
    a, b = (int(x) if x else None for x in args.waves.split(":"))
    chosen = list(enumerate(ws))[a:b]
    if busy():
        raise SystemExit(busy() + ": wait, or unload it first")
    url = args.url
    idle_mem = serverutil.mem()
    launched = server_args(args.serve.split()) if args.serve is not None else None
    if launched is not None:
        url = serve(launched, args.models)
    try:
        serverutil.post("/v1/chat/completions",
                        {"messages": [{"role": "user", "content": "hi"}], "max_tokens": 1},
                        base=url)
        loaded_mem = serverutil.mem()
        rows, t0, stopped = [], time.time(), None
        for i, wave in chosen:
            stopped = busy()
            if stopped:
                print(stopped + ": stopping", file=sys.stderr)
                break
            with concurrent.futures.ThreadPoolExecutor(args.gate) as pool:
                got = list(pool.map(lambda r: one(url, r, args.n_predict, i), wave))
            for g in got:
                g["wide"] = len(wave) >= 6
            rows += got
            done = sum(1 for r in rows)
            print(f"wave {i:3} {wave[0].get('step'):9} {len(wave):2} calls  "
                  f"{time.time() - t0:7.0f} s  {done} done", file=sys.stderr, flush=True)
        wall = round(time.time() - t0, 1)
        report = {"label": args.label, "serve": args.serve, "server_args": launched,
                  "image": serverutil.image() if launched is not None else None,
                  "gate": args.gate,
                  "n_predict": args.n_predict, "waves": args.waves,
                  "measure_from": args.measure_from, "wall_s": wall, "stopped": stopped,
                  "all": summarise(rows),
                  "measured": summarise([r for r in rows if r["wave"] >= args.measure_from]),
                  "by_step": {s: summarise([r for r in rows if r["step"] == s])
                              for s in dict.fromkeys(r["step"] for r in rows)},
                  "igpu_gb_loaded": round(loaded_mem - idle_mem, 2),
                  "igpu_gb_end": round(serverutil.mem() - idle_mem, 2)}
        if args.serve is not None:
            report.update(container_report())
        report["calls"] = rows
    finally:
        if args.serve is not None:
            docker("rm", "-f", CONTAINER, check=False)
    with open(args.out, "w", encoding="utf-8") as fh:
        json.dump(report, fh, indent=1)
    print(json.dumps({k: v for k, v in report.items() if k not in ("calls", "by_step")},
                     indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("waves")
    w.add_argument("capture")
    r = sub.add_parser("run")
    r.add_argument("capture")
    r.add_argument("out")
    r.add_argument("--url", default=f"http://127.0.0.1:{PORT}")
    r.add_argument("--gate", type=int, default=2)
    r.add_argument("--n-predict", type=int, default=160)
    r.add_argument("--waves", default=":", help="python slice of waves, e.g. 20:51")
    r.add_argument("--measure-from", type=int, default=0,
                   help="waves before this one only warm the cache")
    r.add_argument("--serve", help="start a Gemma container with the live options plus "
                   "these, which override them (\"\" for the live options alone)")
    r.add_argument("--label", default="")
    r.add_argument("--models", default=MODELS, help="--serve: host folder of model files")
    args = ap.parse_args(argv)
    if args.cmd == "waves":
        n = 0
        for i, wave in enumerate(waves(load(args.capture))):
            n += len(wave)
            chars = sum(len(r["system"]) + len(r["prompt"]) for r in wave)
            print(f"{i:3} {wave[0].get('step') or '':9} {len(wave):3} calls  "
                  f"~{chars / 3.9 / 1000:5.1f}k tokens  {n} so far")
    else:
        run(args)


if __name__ == "__main__":
    main()
