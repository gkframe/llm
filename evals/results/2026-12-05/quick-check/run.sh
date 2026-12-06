#!/bin/sh
# Quick real check of agent-playground ad5a32f (phase A: thinking kept in the game log,
# the think switch kept on), 2026-12-05: a whole 6-contestant `full` Outlast season with
# every seat on gemma+, no pacing, same seed as the 2026-12-03 runs, against the live llm
# server (52702b4). Holds the nightly reboot while it runs.
set -e
cd "$(dirname "$0")"
~/src/agent-playground/bin/idle-check
exec reboot-hold run --max 3h --reason "quick 6-player gemma+ check (agent-playground phase A)" -- \
    python3 ../../2026-12-03/playground-seasons/bench.py "$PWD/data" quick-gplus outlast full 6 gemma+ \
    > quick-gplus.log 2>&1
