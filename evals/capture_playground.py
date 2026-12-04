#!/usr/bin/env python3
"""Capture real agent-playground prompts for the eval suite.

Runs the playground's own game code on a scratch copy of its data folder, with the model
call (`playground.llm.ask`) replaced by a recorder. Every call's system prompt, prompt and
JSON schema is written to a JSONL file, so the eval asks local models exactly what a game
would. Nothing is written to the playground's real data.

    capture_playground.py outlast <data dir> <game id> <out.jsonl> [--calls N]
        Resume a copy of an unfinished Outlast game from its saved state.
    capture_playground.py werewolf <data dir> <out.jsonl> [--calls N]
        Start a Werewolf game with the copied cast and memories.
    capture_playground.py outlast-new <out.jsonl> [--players 12] [--preset full] [--days 1]
        Start a new Outlast season with the playground's synthetic seed cast (no live
        data), all seats `gemma`, and stop after the given number of days. For the
        replay benchmark (evals/replay.py), usually with --fake-long.

Answers come from a Claude model (--model, default haiku) through the playground's own
`claude -p` path, so later prompts carry a believable history. That uses the Claude plan,
about one call per record. --fake answers with the playground's canned lines instead:
free, but the canned lines then show up in later prompts. --fake-long answers with random
words at about a real reply's length, so later prompts are about as long as in a real game.

Each record also carries when the call started and ended (seconds from the start of the
capture), the game step, day and actor, and the reply budget the playground would send.

Standard library only. The playground checkout is ~/src/agent-playground, or
PLAYGROUND_SRC.
"""
import argparse
import json
import os
import random
import shutil
import sys
import tempfile
import threading
import time

PLAYGROUND_SRC = os.environ.get("PLAYGROUND_SRC", os.path.expanduser("~/src/agent-playground"))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("game", choices=["outlast", "werewolf", "outlast-new"])
    ap.add_argument("rest", nargs="+",
                    help="outlast: <data> <game id> <out>; werewolf: <data> <out>; "
                         "outlast-new: <out>")
    ap.add_argument("--calls", type=int, help="stop after this many calls "
                    "(default 120; no limit for outlast-new)")
    ap.add_argument("--model", default="haiku", help="Claude model that answers")
    ap.add_argument("--fake", action="store_true", help="answer with canned lines")
    ap.add_argument("--fake-long", action="store_true",
                    help="answer with random words at about a real reply's length")
    ap.add_argument("--players", type=int, default=12, help="outlast-new: seats")
    ap.add_argument("--preset", default="full", help="outlast-new: season size preset")
    ap.add_argument("--days", type=int, default=1, help="outlast-new: days to play")
    ap.add_argument("--seed", type=int, default=7, help="outlast-new: random seed")
    args = ap.parse_args(argv)
    want = {"outlast": 3, "werewolf": 2, "outlast-new": 1}[args.game]
    if len(args.rest) != want:
        ap.error(f"{args.game} needs {want} positional arguments after the game")
    if args.calls is None:
        args.calls = 10 ** 9 if args.game == "outlast-new" else 120
    out_path = os.path.abspath(args.rest[-1])

    scratch = tempfile.mkdtemp(prefix="pg-capture-")
    data = os.path.join(scratch, "data")
    if args.game != "outlast-new":
        shutil.copytree(args.rest[0], data)
    os.environ["PLAYGROUND_DATA"] = data
    os.environ["PLAYGROUND_PACE"] = "0"
    os.environ.pop("PLAYGROUND_FAKE", None)
    sys.path.insert(0, PLAYGROUND_SRC)
    from playground import llm                      # noqa: E402
    from playground.server import Playground        # noqa: E402
    if not hasattr(llm, "CALLER"):
        sys.exit("capture_playground needs agent-playground with llm.CALLER (19f7c71 or later)")

    real_ask = llm.ask
    lock = threading.Lock()
    count = [0]
    done = threading.Event()
    out = open(out_path, "w", encoding="utf-8")
    t0 = time.time()
    threads: dict = {}

    def recorder(model, system, prompt, schema, effort="low", timeout=120):
        caller = llm.CALLER.get()        # set by the game: step, day and actor
        day = caller.get("day")
        with lock:
            if count[0] >= args.calls or (args.game == "outlast-new"
                                           and (day or 0) > args.days):
                done.set()
                raise llm.LLMError("error", "capture finished")
            count[0] += 1
            n = count[0]
            thread = threads.setdefault(threading.get_ident(), len(threads))
        started = time.time() - t0
        if args.fake_long:
            time.sleep(0.2)     # so a batch's calls visibly start together
            answer = long_fake(schema)
        elif args.fake:
            answer = llm._fake(schema)
        else:
            answer = None
        meta = {"model": model, "seconds": 0.0, "cost": 0.0}
        if answer is None:
            answer, meta = real_ask(args.model, system, prompt, schema, effort=effort,
                                    timeout=timeout)
        record = {"n": n, "game": args.game, "seat": model,
                  "start": round(started, 3), "end": round(time.time() - t0, 3),
                  "thread": thread, "step": caller.get("step"), "day": day,
                  "actor": caller.get("actor"),
                  "max_tokens": llm._reply_budget(schema),
                  "system": system, "prompt": prompt, "schema": schema}
        with lock:
            out.write(json.dumps(record) + "\n")
            out.flush()
        return answer, meta

    llm.ask = recorder
    if args.game == "outlast-new":
        game = new_outlast(args)
        runner = threading.Thread(target=game.run, daemon=True)
        runner.start()
        while not done.is_set() and runner.is_alive():
            time.sleep(0.5)
    else:
        pg = Playground(PLAYGROUND_SRC)
        if args.game == "outlast":
            pg.resume_game(args.rest[1])
        else:
            pg.start_game("werewolf")
        while not done.is_set() and pg.active():
            time.sleep(1)
    out.close()
    shutil.rmtree(scratch, ignore_errors=True)
    print(f"{count[0]} calls recorded to {out_path}", flush=True)
    os._exit(0)   # the game thread is a daemon; don't wait for it


def new_outlast(args):
    """A new Outlast season with the seed cast, the first N seats by id, all `gemma`."""
    from playground import cast as castlib          # noqa: E402
    from playground.table import Table              # noqa: E402
    from playground.games.outlast import Outlast    # noqa: E402
    castlib.seed_if_empty(PLAYGROUND_SRC)
    random.seed(args.seed)
    cast = castlib.load_cast(PLAYGROUND_SRC, "outlast")
    cast["characters"] = sorted(cast["characters"], key=lambda c: c["id"])[:args.players]
    for c in cast["characters"]:
        c["model"] = "gemma"
    games = os.path.join(castlib.data_dir(PLAYGROUND_SRC), "games")
    os.makedirs(games, exist_ok=True)
    table = Table("capture", os.path.join(games, "capture.jsonl"))
    return Outlast(table, PLAYGROUND_SRC, cast, {"preset": args.preset})


# Words per text field in a --fake-long answer, near what Gemma writes in a real season
# (about 157 reply tokens per call on average); other fields get FAKE_WORDS_DEFAULT.
FAKE_WORDS = {"private": 30, "impression": 25, "say": 45, "journal": 120, "game": 50,
              "reason": 20, "diary": 110, "lessons": 15, "opinions": 20}
FAKE_WORDS_DEFAULT = 30
_VOCAB = ("the a to and of I you we they it is was not but if so that this with for on "
          "at by trust vote alliance camp fire water shelter challenge idol council jury "
          "tonight tomorrow plan safe numbers threat strong weak loyal friend move keep "
          "play think know feel need want maybe really just still never always first "
          "last next tribe beach rope puzzle swim win lose blindside pair side group "
          "talk quiet honest careful early late split target name told heard watch "
          "game day night rain wood fish rice shells sand tide wind tired hungry").split()


_RNG = random.Random(1)   # apart from the game's own random draws


def long_fake(schema, field=None):
    """A reply matching `schema` with random words in the text fields."""
    kind = schema.get("type")
    if "enum" in schema:
        return _RNG.choice(schema["enum"])
    if kind == "object":
        props = schema.get("properties", {})
        return {k: long_fake(v, k if field is None or k in FAKE_WORDS else field)
                for k, v in props.items()}
    if kind == "array":
        return [long_fake(schema.get("items", {"type": "string"}), field) for _ in range(3)]
    if kind in ("integer", "number"):
        lo, hi = schema.get("minimum", 0), schema.get("maximum", 10)
        return _RNG.randint(int(lo), int(hi))
    if kind == "boolean":
        return _RNG.random() < 0.5
    n = FAKE_WORDS.get(field, FAKE_WORDS_DEFAULT)
    words = _RNG.choices(_VOCAB, k=max(3, int(_RNG.gauss(n, n / 5))))
    return " ".join(words).capitalize() + "."


if __name__ == "__main__":
    main()
