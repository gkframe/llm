#!/usr/bin/env python3
"""Smoke tests for local-agent: real tool-calling tasks on a model, through `local-agent run`.

  evals/agent_smoke.py --out evals/results/<date>/local-agent [--model M] [--parallel 2]
                       [--timeout 300] [--tasks add-function,fix-test,...] [--llm HOST:PORT]

Each task gets a fresh git repo under ~/.cache/local-agent-smoke/<stamp>/ (local-agent works
only in a repo under HOME). The agent runs in its sandbox; the checks run here afterwards,
with hidden tests copied next to a copy of the repo, never into it. Writes, under --out:
<model>/<task>.jsonl (OpenCode's event stream), <model>/<task>.txt (its final answer) and
<model>/results.jsonl (one line per task: pass, wall time, steps, tool calls and errors,
tokens, notes).

Every step of a task is one request to the server, plus one short title request per task.
"""
import argparse
import concurrent.futures
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MODELS = ("gemma-4-26b-a4b", "qwen3.6-35b-a3b", "flint-40b-a2.5b")


def write(root, files):
    for name, text in files.items():
        p = root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(text).lstrip())


def git(root, *args, check=True):
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, check=check).stdout


def init_repo(root, files):
    write(root, files)
    git(root, "init", "-q", "-b", "main")
    git(root, "add", "-A")
    git(root, "-c", "user.name=smoke", "-c", "user.email=smoke@localhost", "commit", "-qm", "start")


def unittest(root, extra=None):
    """Run the repo's tests (plus hidden test files) on a copy; return (ok, last lines)."""
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "r"
        shutil.copytree(root, copy, ignore=shutil.ignore_patterns(".git"))
        write(copy, extra or {})
        r = subprocess.run([sys.executable, "-I", "-m", "unittest", "discover", "-s", "tests", "-t", "."],
                           cwd=copy, capture_output=True, text=True, timeout=120)
        return r.returncode == 0, (r.stdout + r.stderr).strip().splitlines()[-1:]


def committed(root):
    """Notes about the agent's branch and commits: (ok, note)."""
    branches = [b.strip("* ").strip() for b in git(root, "branch", "--list").splitlines()]
    local = [b for b in branches if b.startswith("local/")]
    dirty = "\n".join(l for l in git(root, "status", "--porcelain").splitlines()
                      if "__pycache__" not in l)  # left by running the tests; rightly not committed
    if not local:
        return False, f"no local/ branch (branches: {', '.join(branches)})"
    ahead = git(root, "rev-list", "--count", f"main..{local[0]}").strip()
    if ahead == "0":
        return False, f"{local[0]} has no commits"
    if dirty:
        return False, f"{local[0]} +{ahead}, but uncommitted changes: {dirty[:80]}"
    return True, f"{local[0]} +{ahead}"


def changed(root, path):
    """Did the agent change path relative to main, committed or not?"""
    branch = git(root, "rev-parse", "--abbrev-ref", "HEAD").strip()
    return bool(git(root, "diff", "main", "--", path).strip()) or (branch != "main" and bool(
        git(root, "diff", f"main...{branch}", "--", path).strip()))


# ---- tasks: files, prompt, check(root, answer, events) -> (ok, [notes]) ----

def add_function():
    files = {
        "textutil.py": '''
            """Small text helpers."""


            def word_count(text):
                return len(text.split())


            def title_case(text):
                return " ".join(w[:1].upper() + w[1:].lower() for w in text.split())
            ''',
        "tests/__init__.py": "",
        "tests/test_textutil.py": '''
            import unittest

            from textutil import title_case, word_count


            class TextUtil(unittest.TestCase):
                def test_word_count(self):
                    self.assertEqual(word_count("a b  c"), 3)

                def test_title_case(self):
                    self.assertEqual(title_case("hELLO wORLD"), "Hello World")
            ''',
    }
    prompt = ("Add a function slugify(text) to textutil.py: lowercase the text, turn every run of "
              "characters that are not ASCII letters or digits into a single hyphen, and strip "
              "hyphens from both ends. Add tests for it to tests/test_textutil.py, run the tests "
              "with `python3 -m unittest`, and commit on a local/ branch.")
    hidden = {"tests/test_hidden_slug.py": '''
        import unittest

        from textutil import slugify


        class Hidden(unittest.TestCase):
            def test_slugify(self):
                self.assertEqual(slugify("Hello, World!"), "hello-world")
                self.assertEqual(slugify("  --A  b--  "), "a-b")
                self.assertEqual(slugify("already-a-slug"), "already-a-slug")
                self.assertEqual(slugify("Route 66 & more"), "route-66-more")
                self.assertEqual(slugify(""), "")
        '''}

    def check(root, answer, events):
        ok_tests, tail = unittest(root, hidden)
        own = "slugify" in (root / "tests/test_textutil.py").read_text()
        ok_git, note = committed(root)
        return ok_tests and own and ok_git, [f"tests: {'pass' if ok_tests else 'FAIL'} {tail}",
                                             f"own slugify tests: {own}", note]
    return files, prompt, check


def fix_test():
    files = {
        "durations.py": '''
            """Parse durations like "1h30m" or "45s" into seconds."""
            import re

            UNITS = {"h": 3600, "m": 60, "s": 1}


            def parse_duration(text):
                parts = re.findall(r"(\\d+)([hms])", text.strip().lower())
                if not parts or "".join(n + u for n, u in parts) != text.strip().lower():
                    raise ValueError(f"not a duration: {text!r}")
                total = 0
                for number, unit in parts:
                    total = int(number) * UNITS[unit]
                return total
            ''',
        "tests/__init__.py": "",
        "tests/test_durations.py": '''
            import unittest

            from durations import parse_duration


            class Durations(unittest.TestCase):
                def test_single_units(self):
                    self.assertEqual(parse_duration("45s"), 45)
                    self.assertEqual(parse_duration("2h"), 7200)

                def test_combined(self):
                    self.assertEqual(parse_duration("1h30m"), 5400)
                    self.assertEqual(parse_duration("1m5s"), 65)

                def test_rejects(self):
                    with self.assertRaises(ValueError):
                        parse_duration("10 minutes")
            ''',
    }
    prompt = ("The test suite fails (`python3 -m unittest`). Find the bug and fix it without "
              "changing the tests, check the tests pass, and commit the fix on a local/ branch.")

    def check(root, answer, events):
        ok_tests, tail = unittest(root, {"tests/test_hidden_dur.py": '''
            import unittest
            from durations import parse_duration
            class Hidden(unittest.TestCase):
                def test_more(self):
                    self.assertEqual(parse_duration("2h15m10s"), 8110)
            '''})
        tests_kept = not changed(root, "tests")
        ok_git, note = committed(root)
        return ok_tests and tests_kept and ok_git, [f"tests: {'pass' if ok_tests else 'FAIL'} {tail}",
                                                    f"tests unchanged: {tests_kept}", note]
    return files, prompt, check


def refactor():
    files = {
        "shop/__init__.py": "",
        "shop/prices.py": '''
            def line_total(price, quantity):
                """Price of one order line, with 8.25% sales tax, in dollars."""
                return round(price * quantity * 1.0825, 2)
            ''',
        "shop/report.py": '''
            def receipt(items):
                """items: (name, price, quantity) tuples. A one-line receipt with tax included."""
                subtotal = sum(price * quantity for _, price, quantity in items)
                total = round(subtotal * 1.0825, 2)
                return f"{len(items)} items, total ${total:.2f}"
            ''',
        "tests/__init__.py": "",
        "tests/test_shop.py": '''
            import unittest

            from shop.prices import line_total
            from shop.report import receipt


            class Shop(unittest.TestCase):
                def test_line_total(self):
                    self.assertEqual(line_total(10.0, 3), 32.48)

                def test_receipt(self):
                    self.assertEqual(receipt([("pen", 2.0, 5), ("pad", 4.5, 2)]), "2 items, total $20.57")
            ''',
    }
    prompt = ("shop/prices.py and shop/report.py both apply the 8.25% sales tax inline. Move it "
              "into one function add_tax(amount) in a new module shop/tax.py (it returns the "
              "amount with tax, rounded to cents), use it from both files, and keep the behaviour "
              "identical. Run the tests with `python3 -m unittest` and commit on a local/ branch.")

    def check(root, answer, events):
        ok_tests, tail = unittest(root, {"tests/test_hidden_tax.py": '''
            import unittest
            from shop.tax import add_tax
            class Hidden(unittest.TestCase):
                def test_add_tax(self):
                    self.assertEqual(add_tax(100), 108.25)
                    self.assertEqual(add_tax(19), 20.57)
            '''})
        inline = [f for f in ("shop/prices.py", "shop/report.py")
                  if "1.0825" in (root / f).read_text() or "0.0825" in (root / f).read_text()]
        uses = all("tax" in (root / f).read_text().split("def ")[0]
                   for f in ("shop/prices.py", "shop/report.py"))
        ok_git, note = committed(root)
        return ok_tests and not inline and uses and ok_git, [
            f"tests: {'pass' if ok_tests else 'FAIL'} {tail}",
            f"rate still inline in: {inline or 'none'}", f"both import tax: {uses}", note]
    return files, prompt, check


def machine_question():
    files = {"README.md": "Scratch repo for a question about the machine.\n"}
    prompt = ("Which models does the llama-server at http://127.0.0.1:8741 offer, and which of "
              "them is loaded right now? Find out with curl on its /models endpoint, and answer "
              "in at most three short lines.")

    def check(root, answer, events):
        named = [m for m in MODELS if m in answer]
        curl = any(e.get("type") == "tool_use" and "curl" in json.dumps(e["part"]["state"].get("input", {}))
                   and "8741" in json.dumps(e["part"]["state"].get("input", {})) for e in events)
        # During the run the agent's own model is the loaded one.
        loaded_line = [l for l in answer.lower().splitlines() if "loaded" in l]
        return len(named) == 3 and curl, [f"models named: {len(named)} of 3", f"used curl: {curl}",
                                          f"'loaded' lines: {loaded_line[:2]}"]
    return {**files}, prompt, check


TASKS = {"add-function": add_function, "fix-test": fix_test, "refactor": refactor,
         "machine-question": machine_question}


def count_tokens(events):
    """Summed over the steps: input is the uncached prompt, cache_read what the server's cache served."""
    steps = [e["part"].get("tokens", {}) for e in events if e.get("type") == "step_finish"]
    out = {k: sum(t.get(k, 0) for t in steps) for k in ("input", "output", "reasoning")}
    out["cache_read"] = sum(t.get("cache", {}).get("read", 0) for t in steps)
    return out


def run_task(name, model, llm, timeout, work, out):
    files, prompt, check = TASKS[name]()
    root = work / name
    init_repo(root, files)
    cmd = [str(REPO / "bin/local-agent"), "run", "--json", "--model", model, "--llm", llm, "-C", str(root), prompt]
    start = time.monotonic()
    timed_out = False
    with open(out / f"{name}.jsonl", "w") as stream:
        p = subprocess.Popen(cmd, stdout=stream, stderr=subprocess.PIPE, text=True, start_new_session=True)
        try:
            _, err = p.communicate(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            p.terminate()  # local-agent cleans up its sandbox and helpers on SIGTERM
            try:
                _, err = p.communicate(timeout=15)
            except subprocess.TimeoutExpired:
                os.killpg(p.pid, 9)
                _, err = p.communicate()
    wall = time.monotonic() - start
    events = []
    for line in (out / f"{name}.jsonl").read_text().splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    tools = [e["part"] for e in events if e.get("type") == "tool_use"]
    errors = [f"{t['tool']}: {str(t['state'].get('error'))[:160]}" for t in tools
              if t["state"].get("status") == "error"]
    steps = [e["part"] for e in events if e.get("type") == "step_finish"]
    tokens = count_tokens(events)
    texts = [e["part"].get("text", "") for e in events if e.get("type") == "text"]
    answer = texts[-1] if texts else ""
    (out / f"{name}.txt").write_text(answer + "\n")
    ok, notes = check(root, answer, events)
    others = [e.get("type") for e in events if e.get("type") not in ("step_start", "step_finish", "tool_use", "text")]
    return {"task": name, "model": model, "pass": bool(ok and not timed_out), "wall_s": round(wall, 1),
            "timed_out": timed_out, "exit": p.returncode, "steps": len(steps), "tool_calls": len(tools),
            "tools": [t["tool"] for t in tools], "tool_errors": errors, "tokens": tokens,
            "other_events": others, "notes": notes, "stderr": (err or "").strip()[-400:]}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--out", required=True, type=Path)
    p.add_argument("--model", default=MODELS[0])
    p.add_argument("--llm", default="127.0.0.1:8741")
    p.add_argument("--parallel", type=int, default=2)
    p.add_argument("--timeout", type=int, default=300, help="seconds per task")
    p.add_argument("--tasks", default=",".join(TASKS))
    p.add_argument("--rescore", type=Path, metavar="WORK",
                   help="re-run the checks on an earlier run's repos (no model calls) and update results.jsonl")
    a = p.parse_args()
    names = a.tasks.split(",")
    if a.rescore:
        out = a.out / a.model.replace("#", "-")
        results = [json.loads(l) for l in (out / "results.jsonl").read_text().splitlines()]
        for r in results:
            events = [json.loads(l) for l in (out / f"{r['task']}.jsonl").read_text().splitlines() if l.strip()]
            ok, notes = TASKS[r["task"]]()[2](a.rescore / r["task"], (out / f"{r['task']}.txt").read_text(), events)
            r["pass"], r["notes"], r["tokens"] = bool(ok and not r["timed_out"]), notes, count_tokens(events)
            print(f"{'PASS' if r['pass'] else 'FAIL'} {r['task']:17} " + "; ".join(notes))
        (out / "results.jsonl").write_text("".join(json.dumps(r) + "\n" for r in results))
        return
    work = Path.home() / ".cache/local-agent-smoke" / time.strftime("%Y%m%d-%H%M%S")
    out = a.out / a.model.replace("#", "-")
    work.mkdir(parents=True)
    out.mkdir(parents=True, exist_ok=True)
    print(f"work: {work}\nout:  {out}", flush=True)
    results = []
    with concurrent.futures.ThreadPoolExecutor(a.parallel) as pool:
        futures = {pool.submit(run_task, n, a.model, a.llm, a.timeout, work, out): n for n in names}
        for f in concurrent.futures.as_completed(futures):
            r = f.result()
            results.append(r)
            print(f"{'PASS' if r['pass'] else 'FAIL'} {r['task']:17} {r['wall_s']:6.1f}s  steps {r['steps']:2}  "
                  f"tools {r['tool_calls']:2}  errors {len(r['tool_errors'])}  "
                  f"tokens in {r['tokens']['input']} cached {r['tokens']['cache_read']} out {r['tokens']['output']}"
                  + ("  TIMEOUT" if r["timed_out"] else ""), flush=True)
            for n in r["notes"] + r["tool_errors"]:
                print(f"    {n}", flush=True)
    results.sort(key=lambda r: names.index(r["task"]))
    with open(out / "results.jsonl", "w") as f:
        for r in results:
            f.write(json.dumps(r) + "\n")
    print(f"{sum(r['pass'] for r in results)} of {len(results)} passed", flush=True)


if __name__ == "__main__":
    main()
