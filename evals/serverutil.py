"""Helpers for benchmarks against the llm server on Minerva. Standard library only.

    serverutil.py players       exit 1 and list players if anyone is on a game server
    serverutil.py mem           iGPU memory in use (GTT + VRAM), GB
    serverutil.py loaded        models loaded on the live server
    serverutil.py unload        unload every model on the live server
    serverutil.py options MODEL the llama-server options the live server gives MODEL

The live server's settings come from the repo itself: the image from the Dockerfile's
FROM line and the options from models.ini (its [*] section, then the model's own), so a
benchmark's baseline is whatever is deployed.
"""
import configparser
import json
import os
import sys
import time
import urllib.request
from datetime import datetime, timedelta, timezone

URL = "http://127.0.0.1:8741"
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME_SUMMARY = "http://127.0.0.1:8090/api/summary"


def get(path, base=URL):
    with urllib.request.urlopen(base + path, timeout=30) as r:
        return json.load(r)


def post(path, body, timeout=900, base=URL):
    req = urllib.request.Request(base + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def players():
    """Who has been on a game server in the last 24 hours, as "name on game"."""
    with urllib.request.urlopen(GAME_SUMMARY, timeout=15) as r:
        summary = json.load(r)
    now, online = datetime.now(timezone.utc), []
    for server in summary["servers"]:
        for s in server.get("online") or []:
            start = datetime.fromisoformat(s["start"].replace("Z", "+00:00"))
            if start.tzinfo is None:
                start = start.replace(tzinfo=timezone.utc)
            if now - start <= timedelta(hours=24):
                online.append(f"{s.get('name') or s.get('player')} on {server.get('game')}")
    return online


def mem():
    """iGPU memory in use, GB."""
    base = "/sys/class/drm/card0/device/"
    total = sum(int(open(base + f).read()) for f in ("mem_info_gtt_used", "mem_info_vram_used"))
    return round(total / 1e9, 2)


def loaded():
    return [m["id"] for m in get("/models")["data"] if m["status"]["value"] != "unloaded"]


def unload():
    for m in loaded():
        post("/models/unload", {"model": m})
    for _ in range(60):
        if not loaded():
            return
        time.sleep(1)
    raise SystemExit("models did not unload: " + ", ".join(loaded()))


def image(dockerfile=os.path.join(REPO, "Dockerfile")):
    """The pinned llama.cpp image, from the Dockerfile's FROM line."""
    with open(dockerfile, encoding="utf-8") as fh:
        for line in fh:
            if line.split()[:1] == ["FROM"]:
                return line.split()[1]
    raise SystemExit(f"no FROM line in {dockerfile}")


def options(model, presets=os.path.join(REPO, "models.ini")):
    """The llama-server options the live router gives `model`: models.ini's [*] section,
    then the model's own section, as ["--key", "value", ...]. Later options win, so
    extra ones appended after these override them."""
    ini = configparser.ConfigParser(inline_comment_prefixes=(";",))
    with open(presets, encoding="utf-8") as fh:
        ini.read_string("[top]\n" + fh.read())     # the file starts with a bare `version`
    if model not in ini:
        raise SystemExit(f"{model} is not in {presets}")
    merged = {**(dict(ini["*"]) if "*" in ini else {}), **dict(ini[model])}
    return [arg for key, value in merged.items() for arg in (f"--{key}", value)]


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "players":
        online = players()
        print("players online: " + ", ".join(online) if online else "nobody online")
        sys.exit(1 if online else 0)
    elif cmd == "mem":
        print(mem())
    elif cmd == "loaded":
        print("\n".join(loaded()))
    elif cmd == "unload":
        unload()
    elif cmd == "options" and len(sys.argv) == 3:
        print(image(), " ".join(options(sys.argv[2])))
    else:
        sys.exit(__doc__)
