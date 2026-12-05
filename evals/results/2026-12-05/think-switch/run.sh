#!/bin/sh
# The think-switch checks as run on 2026-12-05: template, cache (old, new), speech.
# CAPTURE is the 8-day capture in ../late-cache/; PLAYGROUND_SRC is agent-playground on
# branch phase-a-5b. Each step refuses to start if a game is running or the live server
# has a model loaded.
set -e
cd "$(dirname "$0")"
CAPTURE=${CAPTURE:-../late-cache/late.jsonl}
idle() { ~/src/agent-playground/bin/idle-check; }
idle && python3 thinkswitch.py template "$CAPTURE" template.json > template.log 2>&1
idle && python3 thinkswitch.py cache "$CAPTURE" cache-old.json --mode old \
    --actors faye-c675,priya-447b --days 2:3 2> cache-old.log
idle && python3 thinkswitch.py cache "$CAPTURE" cache-new.json --mode new \
    --actors faye-c675,priya-447b --days 2:3 2> cache-new.log
idle && python3 thinkswitch.py speech "$CAPTURE" speech.json --per-kind 5 --samples 2 \
    2> speech.log
echo all done
