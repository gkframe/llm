"""The eval suite: task files are complete, hidden tests pass their reference solutions,
code extraction and blinding work. No network, no model calls."""
import json
import os
import shutil
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True   # keep evals/ free of __pycache__
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "evals"))

import blind  # noqa: E402
import capture_playground  # noqa: E402
import replay  # noqa: E402
import run  # noqa: E402
import score  # noqa: E402
import serverutil  # noqa: E402


class Tasks(unittest.TestCase):
    def setUp(self):
        self.tasks = run.load_tasks()

    def test_counts_and_ids(self):
        cats = {}
        for t in self.tasks:
            cats.setdefault(t["category"], []).append(t["id"])
        self.assertEqual({c: len(v) for c, v in cats.items()},
                         {"coding": 12, "creative": 6, "playground": 6, "chat": 12})
        ids = [t["id"] for t in self.tasks]
        self.assertEqual(len(ids), len(set(ids)))

    def test_coding_levels(self):
        levels = sorted(t["level"] for t in self.tasks if t["category"] == "coding")
        self.assertEqual(levels, ["easy"] * 4 + ["hard"] * 4 + ["medium"] * 4)

    def test_fields(self):
        for t in self.tasks:
            if t["category"] == "playground":
                for key in ("system", "prompt", "schema", "check"):
                    self.assertTrue(t.get(key), (t["id"], key))
                self.assertIn("== Now ==", t["prompt"])
            elif t["category"] in ("creative", "chat"):
                self.assertTrue(t.get("prompt") or t.get("messages"), t["id"])
                self.assertTrue(t.get("check"), t["id"])
            else:
                for f in ("test.py", "reference.py"):
                    self.assertTrue(os.path.exists(os.path.join(t["dir"], f)), (t["id"], f))

    def test_request_bodies(self):
        for t in self.tasks:
            body = run.request_body(t, "m")
            self.assertEqual(body["model"], "m")
            if t["category"] == "playground":
                self.assertEqual(body["chat_template_kwargs"], {"enable_thinking": False})
                self.assertEqual(body["thinking_budget_tokens"], 0)
                self.assertEqual(body["response_format"]["json_schema"]["schema"], t["schema"])
            else:
                self.assertNotIn("chat_template_kwargs", body)
                self.assertEqual(body["max_tokens"], 16384)


class HiddenTests(unittest.TestCase):
    def test_references_pass(self):
        for t in run.load_tasks():
            if t["category"] != "coding":
                continue
            with open(os.path.join(t["dir"], "reference.py"), encoding="utf-8") as fh:
                result = score.run_tests(t["dir"], fh.read())
            self.assertTrue(result["passed"], (t["id"], result))
            self.assertGreater(result["ran"], 0)

    def test_wrong_answer_fails(self):
        t = next(t for t in run.load_tasks() if t["id"] == "e_roman")
        result = score.run_tests(t["dir"], "def int_to_roman(n):\n    return 'I' * n\n")
        self.assertFalse(result["passed"])
        self.assertGreater(result["failed"], 0)

    def test_syntax_error_fails(self):
        t = next(t for t in run.load_tasks() if t["id"] == "e_roman")
        self.assertFalse(score.run_tests(t["dir"], "def int_to_roman(n)\n")["passed"])


class Extraction(unittest.TestCase):
    def test_last_python_block(self):
        text = "x\n```python\nold = 1\n```\nbetter:\n```python\nnew = 2\n```\n"
        self.assertEqual(score.extract_code(text), "new = 2\n")

    def test_other_fences(self):
        self.assertEqual(score.extract_code("```\na = 1\n```"), "a = 1\n")
        self.assertEqual(score.extract_code("```py\nb = 2\n```\n```text\nout\n```"), "b = 2\n")
        self.assertEqual(score.extract_code("plain = 3"), "plain = 3")

    def test_auto_checks(self):
        tasks = {t["id"]: t for t in run.load_tasks()}
        good = json.dumps([{"tip": "a", "why": "b"}] * 5)
        self.assertTrue(score.auto_checks(tasks["format_json_tips"], good)["json_only_5"])
        self.assertFalse(score.auto_checks(tasks["format_json_tips"],
                                           "```json\n" + good + "\n```")["json_only_5"])
        pg = tasks["ww_vote"]
        ok = json.dumps({k: "x" for k in pg["schema"]["required"]})
        self.assertTrue(score.auto_checks(pg, ok)["valid_json"])
        self.assertFalse(score.auto_checks(pg, "{}")["valid_json"])


class Blinding(unittest.TestCase):
    def test_round_trip(self):
        tmp = tempfile.mkdtemp()
        try:
            for model in ("m1", "m2"):
                with open(os.path.join(tmp, f"{model}.jsonl"), "w") as fh:
                    for s in (0, 1):
                        fh.write(json.dumps({"task": "fact_canberra", "category": "chat",
                                             "sample": s, "model": model,
                                             "content": f"{model} answer {s}"}) + "\n")
            blind.export(tmp, seed=1)
            packet = open(os.path.join(tmp, "blind", "fact_canberra.md")).read()
            key = json.load(open(os.path.join(tmp, "blind", "key.json")))["fact_canberra"]
            self.assertEqual(sorted(key), ["A", "B", "C", "D"])
            # score m1's answers 5 and m2's 1, by label
            judg = {"fact_canberra": {lab: {"correct": 5 if w["model"] == "m1" else 1}
                                      for lab, w in key.items()}}
            with open(os.path.join(tmp, "judgments.json"), "w") as fh:
                json.dump(judg, fh)
            blind.unblind(tmp)
            summary = json.load(open(os.path.join(tmp, "summary.json")))["by_model"]
            self.assertEqual(summary["m1"]["chat"], 5)
            self.assertEqual(summary["m2"]["all"], 1)
            # the packet shows the answers but never the model names
            self.assertNotIn('"model"', packet)
            for lab in key:
                self.assertIn(f"### {lab}", packet)
        finally:
            shutil.rmtree(tmp)


class Replay(unittest.TestCase):
    def test_waves(self):
        # a batch of three sent at once, then a chain of two, then a pair
        recs = [{"n": 1, "start": 0.0, "end": 0.2}, {"n": 2, "start": 0.01, "end": 0.21},
                {"n": 3, "start": 0.02, "end": 0.22}, {"n": 4, "start": 0.23, "end": 0.43},
                {"n": 5, "start": 0.44, "end": 0.64}, {"n": 6, "start": 0.65, "end": 0.85},
                {"n": 7, "start": 0.65, "end": 0.86}]
        got = [[r["n"] for r in w] for w in replay.waves(reversed(recs))]
        self.assertEqual(got, [[1, 2, 3], [4], [5], [6, 7]])

    def test_body_matches_the_playground(self):
        b = replay.body({"system": "S", "prompt": "P"}, 160)
        self.assertEqual([m["role"] for m in b["messages"]], ["system", "user"])
        self.assertEqual(b["chat_template_kwargs"], {"enable_thinking": False})
        self.assertEqual(b["thinking_budget_tokens"], 0)
        self.assertTrue(b["ignore_eos"])
        self.assertEqual(b["max_tokens"], 160)
        self.assertNotIn("response_format", b)

    def test_summarise(self):
        rows = [{"wave": 0, "wide": True, "prompt_n": 300, "cache_n": 100, "read_s": 1.0,
                 "predicted_n": 160, "write_s": 8.0, "seconds": 9.0},
                {"wave": 1, "wide": False, "prompt_n": 100, "cache_n": 500, "read_s": 0.5,
                 "predicted_n": 160, "write_s": 10.0, "seconds": 10.5}]
        s = replay.summarise(rows)
        self.assertEqual(s["cached_share"], 0.6)
        self.assertEqual(s["cached_share_wide"], 0.25)
        self.assertEqual(s["write_tok_s_mean"], 18.0)

    def test_serve_starts_from_the_live_settings(self):
        args = replay.server_args(["--ctx-checkpoints", "32"])
        live = serverutil.options(replay.MODEL)
        self.assertEqual(args[:len(live)], live)
        self.assertEqual(args[len(live):], ["--ctx-checkpoints", "32"])   # last one wins


class ServerUtil(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)

    def write(self, name, text):
        path = os.path.join(self.tmp, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        return path

    def test_options_merge_the_global_and_model_sections(self):
        ini = self.write("models.ini", "; presets\nversion = 1\n\n[*]\nthreads = 4\n"
                         "ctx-checkpoints = 2 ; a comment\n\n[m]\nmodel = /models/m.gguf\n"
                         "threads = 2\n\n[other]\ntop-k = 9\n")
        self.assertEqual(serverutil.options("m", ini),
                         ["--threads", "2", "--ctx-checkpoints", "2", "--model", "/models/m.gguf"])
        with self.assertRaises(SystemExit):
            serverutil.options("missing", ini)

    def test_image_is_the_dockerfiles_from_line(self):
        path = self.write("Dockerfile", "# a comment\nFROM example/llama:b1\nCOPY a /a\n")
        self.assertEqual(serverutil.image(path), "example/llama:b1")

    def test_the_live_presets_parse(self):
        args = serverutil.options("gemma-4-26b-a4b")
        self.assertIn("--model", args)
        self.assertIn("--ctx-checkpoints", args)
        self.assertTrue(serverutil.image().startswith("ghcr.io/ggml-org/llama.cpp:"))


class Capture(unittest.TestCase):
    def test_long_fake_fills_schema(self):
        schema = {"type": "object", "properties": {
            "private": {"type": "string"},
            "vote": {"type": "string", "enum": ["Ada", "Bo"]},
            "trust": {"type": "object", "properties": {"Ada": {"type": "integer",
                                                               "minimum": 1, "maximum": 5}}},
            "journal": {"type": "string"},
            "lessons": {"type": "array", "items": {"type": "string"}}}}
        out = capture_playground.long_fake(schema)
        self.assertIn(out["vote"], ["Ada", "Bo"])
        self.assertTrue(1 <= out["trust"]["Ada"] <= 5)
        self.assertEqual(len(out["lessons"]), 3)
        # a journal is several times as long as a private thought
        self.assertGreater(len(out["journal"].split()), 2 * len(out["private"].split()))


if __name__ == "__main__":
    unittest.main()
