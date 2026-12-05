#!/bin/sh
# wait_boot.sh <game id> <day>: exit when that day's eliminated event (or game_end) is in the log, or after 90 min.
F=/srv/agent-playground/data/games/$1.jsonl
for n in $(seq 1 270); do
  python3 -c "
import json,sys
for l in open('$F'):
    e=json.loads(l)
    if (e['type']=='eliminated' and e.get('day')==$2) or e['type'] in ('game_end','error'): print(e['type'], e.get('text','')[:200]); sys.exit(0)
sys.exit(1)" && exit 0
  sleep 20
done
echo "timed out"; exit 1
