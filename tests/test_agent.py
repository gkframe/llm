"""The local agent: agent/opencode.json and .lock, bin/local-agent's sandbox, bin/install-agent."""
import hashlib
import io
import json
import subprocess
import tarfile
import tempfile
import unittest
from importlib.machinery import SourceFileLoader
from importlib.util import module_from_spec, spec_from_loader
from pathlib import Path

from test_models import presets

ROOT = Path(__file__).resolve().parent.parent
CONFIG = json.loads((ROOT / "agent/opencode.json").read_text())


def load_wrapper():
    loader = SourceFileLoader("local_agent", str(ROOT / "bin/local-agent"))
    mod = module_from_spec(spec_from_loader("local_agent", loader))
    loader.exec_module(mod)
    return mod


la = load_wrapper()


class OpencodeConfig(unittest.TestCase):
    def test_models_match_models_ini(self):
        live = {name for name in presets(ROOT / "models.ini") if name != "*"}
        self.assertEqual(set(CONFIG["providers"]["minerva"]["models"]), live)

    def test_default_model_is_offered(self):
        self.assertIn(la.DEFAULT_MODEL, CONFIG["providers"]["minerva"]["models"])
        self.assertEqual(CONFIG["model"], f"minerva/{la.DEFAULT_MODEL}")

    def test_only_the_local_server(self):
        minerva = CONFIG["providers"]["minerva"]
        self.assertEqual(minerva["settings"]["baseURL"], "http://127.0.0.1:8741/v1")
        self.assertEqual(list(CONFIG["providers"]), ["minerva"])
        self.assertEqual(CONFIG["policies"][0], {"action": "provider.use", "resource": "*", "effect": "deny"})
        self.assertEqual(CONFIG["policies"][-1], {"action": "provider.use", "resource": "minerva", "effect": "allow"})
        self.assertEqual(CONFIG["share"], "disabled")
        self.assertEqual(CONFIG["update"], "disable")
        self.assertIs(CONFIG["websearch"], False)

    def test_web_tools_denied(self):
        denied = {r["action"] for r in CONFIG["permissions"] if r["effect"] == "deny"}
        self.assertLessEqual({"webfetch", "websearch", "browser"}, denied)

    def test_every_model_has_a_nothink_variant(self):
        # bin/local-agent points the title agent at <model>#nothink
        for name, model in CONFIG["providers"]["minerva"]["models"].items():
            with self.subTest(model=name):
                self.assertIn("nothink", [v["id"] for v in model.get("variants", [])])
                self.assertLessEqual(model["limit"]["context"], 32768, "a slot holds 32k tokens")

    def test_session_config(self):
        cfg = la.config("flint-40b-a2.5b#nothink")
        self.assertEqual(cfg["model"], "minerva/flint-40b-a2.5b#nothink")
        self.assertEqual(cfg["agents"]["title"]["model"], "minerva/flint-40b-a2.5b#nothink")
        self.assertEqual(cfg["instructions"], [str(ROOT / "agent/AGENTS.md")])
        self.assertTrue((ROOT / "agent/AGENTS.md").is_file())
        with self.assertRaises(SystemExit):
            la.config("gpt-5")

    def test_lock_is_well_formed(self):
        rows = [l.split() for l in (ROOT / "agent/opencode.lock").read_text().splitlines()
                if l.strip() and not l.startswith("#")]
        self.assertEqual(len(rows), 1)
        version, size, digest, url = rows[0]
        self.assertRegex(version, r"^\d+\.\d+\.\d+$")
        self.assertRegex(size, r"^[1-9]\d*$")
        self.assertRegex(digest, r"^[0-9a-f]{64}$")
        self.assertTrue(url.startswith("https://github.com/"), url)
        self.assertIn(f"/download/v{version}/", url)
        self.assertTrue(url.endswith("-linux-x64.tar.gz"), url)


class Sandbox(unittest.TestCase):
    home = Path("/home/u")

    def argv(self, finance=False, present=None):
        present = set(present if present is not None else
                      ["/srv", "/run", "/var/log", "/home/u/.ssh", "/home/u/.claude", "/home/u/.claude.json",
                       "/home/u/.config/local-agent", "/home/u/.local/share/local-agent"])
        hidden = [str(p).replace("~", str(self.home), 1) for p in la.HIDDEN]
        return la.sandbox_argv(
            workdir="/home/u/src/x", writable=[("/home/u/src/x", "/home/u/src/x"), ("/run/user/1/la", la.RUN_IN)],
            command=["opencode"], env={"HOME": "/home/u"}, finance=finance, home=self.home,
            hidden=hidden, exists=lambda p: p in present, isdir=lambda p: not p.endswith(".json"))

    @staticmethod
    def pairs(argv, flag):
        return [argv[i + 1] for i, a in enumerate(argv) if a == flag]

    def test_isolation_flags(self):
        a = self.argv()
        for flag in ("--unshare-net", "--unshare-pid", "--die-with-parent", "--clearenv"):
            self.assertIn(flag, a)
        self.assertNotIn("--share-net", a)
        self.assertEqual(a[a.index("--ro-bind"):a.index("--ro-bind") + 3], ["--ro-bind", "/", "/"])
        self.assertEqual(a[-2:], ["--", "opencode"])

    def test_hides_secrets_and_services(self):
        a = self.argv()
        tmpfs = self.pairs(a, "--tmpfs")
        for p in ("/srv", "/run", "/var/log", "/home/u/.ssh", "/home/u/.claude",
                  "/home/u/.config/local-agent", "/home/u/.local/share/local-agent"):
            self.assertIn(p, tmpfs)
        i = a.index("/home/u/.claude.json")
        self.assertEqual(a[i - 2:i], ["--ro-bind", "/dev/null"])

    def test_skips_missing_paths(self):
        a = self.argv(present=[])
        self.assertNotIn("/srv", self.pairs(a, "--tmpfs"))

    def test_writes_only_where_told(self):
        a = self.argv()
        binds = [(a[i + 1], a[i + 2]) for i, x in enumerate(a) if x == "--bind"]
        self.assertEqual(binds, [("/home/u/src/x", "/home/u/src/x"), ("/run/user/1/la", la.RUN_IN)])
        # writable binds come after the hiding, so /run/local-agent sits on the empty /run
        self.assertGreater(a.index("--bind"), a.index("/run"))

    def test_finance_keeps_its_own_folder(self):
        self.assertIn("/home/u/.local/share/local-agent", self.pairs(self.argv(), "--tmpfs"))
        a = self.argv(finance=True)
        self.assertNotIn("/home/u/.local/share/local-agent", self.pairs(a, "--tmpfs"))
        self.assertIn("/home/u/.config/local-agent", self.pairs(a, "--tmpfs"))

    def test_env_is_built_not_inherited(self):
        env = la.session_env(la.config(la.DEFAULT_MODEL), finance=False)
        self.assertNotIn("SSH_AUTH_SOCK", env)
        self.assertNotIn("GH_TOKEN", env)
        self.assertEqual(env["XDG_RUNTIME_DIR"], la.RUN_IN)
        self.assertEqual(env["OPENCODE_DISABLE_CLAUDE_CODE"], "1")
        self.assertNotIn("XDG_DATA_HOME", env)
        fin = la.session_env(la.config(la.DEFAULT_MODEL, finance=True), finance=True)
        self.assertTrue(fin["XDG_DATA_HOME"].startswith(str(la.FINANCE_HOME)))
        self.assertEqual(fin["FF_GATE_SOCKET"], f"{la.RUN_IN}/ff.sock")


class InstallAgent(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        exe = b"#!/bin/sh\necho 'opencode v9.9.9'\n"
        buf = io.BytesIO()
        with tarfile.open(fileobj=buf, mode="w:gz") as t:
            info = tarfile.TarInfo("opencode")
            info.size, info.mode = len(exe), 0o755
            t.addfile(info, io.BytesIO(exe))
        self.data = buf.getvalue()
        (self.tmp / "release.tar.gz").write_bytes(self.data)

    def tearDown(self):
        subprocess.run(["rm", "-rf", str(self.tmp)], check=True)

    def install(self, digest=None):
        lock = self.tmp / "opencode.lock"
        lock.write_text("# comment\n9.9.9 %d %s %s\n" % (
            len(self.data), digest or hashlib.sha256(self.data).hexdigest(), (self.tmp / "release.tar.gz").as_uri()))
        return subprocess.run([str(ROOT / "bin/install-agent"), "--lock", str(lock), "--prefix", str(self.tmp / "p")],
                              capture_output=True, text=True)

    def test_installs_and_links(self):
        r = self.install()
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
        p = self.tmp / "p"
        self.assertTrue((p / "opt/opencode-9.9.9/opencode").is_file())
        self.assertEqual((p / "bin/opencode").resolve(), (p / "opt/opencode-9.9.9/opencode").resolve())
        self.assertEqual((p / "bin/local-agent").resolve(), (ROOT / "bin/local-agent").resolve())
        again = self.install()
        self.assertIn("already unpacked", again.stdout)

    def test_wrong_checksum_installs_nothing(self):
        r = self.install(digest="0" * 64)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("wrong checksum", r.stdout + r.stderr)
        self.assertFalse((self.tmp / "p/opt/opencode-9.9.9").exists())
        self.assertFalse((self.tmp / "p/bin/opencode").exists())


if __name__ == "__main__":
    unittest.main()
