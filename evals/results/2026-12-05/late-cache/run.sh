#!/bin/sh
# The late-season replays as run on 2026-12-05: days 5-8 (waves 273 on) of late.jsonl,
# against a throwaway Gemma container with the live options plus --cache-ram 8192, then
# 12288. late.jsonl was made from agent-playground 3a56384 with
#   evals/capture_playground.py outlast-new late.jsonl --players 12 --preset full \
#       --days 8 --fake-long
# Each run refuses to start if a game is running or the live server has a model loaded.
set -e
cd "$(dirname "$0")"
R=../../../replay.py
~/src/agent-playground/bin/idle-check
python3 $R run late.jsonl ram8.json --waves 273: --serve "--cache-ram 8192" \
    --label "days 5-8, cache-ram 8192" 2> ram8.log
~/src/agent-playground/bin/idle-check
python3 $R run late.jsonl ram12.json --waves 273: --serve "--cache-ram 12288" \
    --label "days 5-8, cache-ram 12288" 2> ram12.log
echo all done
