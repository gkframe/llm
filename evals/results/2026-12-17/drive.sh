#!/usr/bin/env bash
# 2026-12-17 trial: for each model, llama-bench, the server measurements, the 6 playground
# eval tasks (2 samples) and one 6-player Werewolf game with that model in every seat;
# then a Gemma Werewolf game on the same playground code as the baseline.
#   drive.sh AP_COPY DATA_DIR      AP_COPY: agent-playground HEAD with the trial seats added
set -u
cd /home/gavin/src/llm
R=evals/results/2026-12-17
AP=$1; DATA=$2
B="python3 -I $R/speed/bench.py"
CTL=127.0.0.1:8701/api/games
game() { curl -s 127.0.0.1:8701/api/state | python3 -c "import json,sys; print(json.load(sys.stdin).get('active') or '')"; }
control() { g=$(game); [ -n "$g" ] && curl -s -X POST $CTL/$g/control -H 'Content-Type: application/json' -d "{\"action\":\"$1\"}"; echo; }
nobody() { until $B players; do echo "$(date +%T) waiting for players to leave"; sleep 600; done; }
werewolf() {  # seat model-id
  rm -rf "$DATA/$1"; mkdir -p "$DATA/$1"
  echo "$(date +%T) werewolf $1"
  BENCH_ROOT=$AP python3 -I evals/results/2026-12-03/playground-seasons/bench.py "$DATA/$1" "ww-$1" werewolf - 6 "$1" \
    > $R/werewolf/$1.log 2>&1
  gzip -c "$DATA/$1/games/ww-$1.jsonl" > $R/werewolf/$1-events.jsonl.gz
  cat "$DATA/$1/games/calls/"* | gzip > $R/werewolf/$1-calls.jsonl.gz
  tail -1 $R/werewolf/$1.log
}
control pause
for pair in glm:glm-4.7-flash:GLM-4.7-Flash-Q4_K_M.gguf \
            gptoss:gpt-oss-20b:gpt-oss-20b-MXFP4.gguf \
            nemotron:nemotron-3.5-lightning:NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Q4_K_S.gguf; do
  IFS=: read seat model file <<< "$pair"
  nobody; $B unload
  echo "$(date +%T) llama-bench $model"
  { echo "== $file"; docker run --rm --device /dev/dri --group-add 993 -v /srv/llm/data/models:/models:ro \
      --entrypoint /app/llama-bench ghcr.io/ggml-org/llama.cpp:full-vulkan \
      -m /models/$file -ngl 99 -fa 1 -t 4 -p 512 -n 128 -d 0,16384 2>&1 | grep '^|'; } >> $R/speed/llama-bench.txt
  echo "$(date +%T) server $model"
  $B server $model > $R/speed/server-$model.json
  echo "$(date +%T) playground tasks $model"
  python3 -I evals/run.py --model $model --samples 2 --out $R \
    --only ol_council,ol_huddle,ol_journal,ww_day_talk_wolf,ww_vote,ww_wolf_kill
  werewolf $seat
done
werewolf gemma
control resume
echo "$(date +%T) all done"
