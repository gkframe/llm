"""Play one game directly (no server) for measuring: bench.py DATA GAME_ID GAME PRESET N MODEL
DATA is an absolute data folder; it is seeded from seed/ if empty. Pacing is off."""
import os, random, sys
data, game_id, kind, preset, n, model = sys.argv[1:7]
os.environ["PLAYGROUND_DATA"] = data
os.environ["PLAYGROUND_PACE"] = "0"
ROOT = os.environ.get("BENCH_ROOT", os.path.expanduser("~/src/agent-playground"))
sys.path.insert(0, ROOT)
from playground import cast as castlib
from playground.table import Table
castlib.seed_if_empty(ROOT)
random.seed(7)
cast = castlib.load_cast(ROOT, kind)
cast["characters"] = sorted(cast["characters"], key=lambda c: c["id"])[:int(n)]
for c in cast["characters"]:
    c["model"] = model
games = os.path.join(castlib.data_dir(ROOT), "games")
os.makedirs(games, exist_ok=True)
table = Table(game_id, os.path.join(games, game_id + ".jsonl"))
if kind == "outlast":
    from playground.games.outlast import Outlast as G
    game = G(table, ROOT, cast, {"preset": preset})
else:
    from playground.games.werewolf import Werewolf as G
    game = G(table, ROOT, cast, {})
game.run()
print("done", game_id, game._usage())
