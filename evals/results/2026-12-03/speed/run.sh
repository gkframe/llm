#!/bin/bash
# Server tuning benchmark for Gemma: batched writing at 1, 2 and 4 slots, and a ubatch sweep.
# Run only with the live model unloaded and nobody on the game servers.
set -u
out=$(dirname "$0")
img=ghcr.io/ggml-org/llama.cpp:full-vulkan
run() { docker run --rm --device /dev/dri --group-add 993 -v /srv/llm/data/models:/models:ro --entrypoint "$1" $img "${@:2}"; }
m=/models/gemma-4-26B_q4_0-it.gguf
date
# What a playground call looks like now: ~1k new prompt tokens, ~160 written; and a mostly-cached one.
run /app/llama-batched-bench -m $m -ngl 99 -fa on -t 4 -c 16384 -kvu -npp 128,1024 -ntg 160 -npl 1,2,4 2>&1 | grep -E "^\|" > "$out/batched.txt"
date
run /app/llama-bench -m $m -ngl 99 -fa 1 -t 4 -p 2048 -n 0 -ub 256,512,1024 2>&1 | grep -E "^\|" > "$out/ubatch.txt"
date
