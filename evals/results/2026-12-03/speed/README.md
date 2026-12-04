# Gemma server tuning, 2026-12-03 23:40

`run.sh`, run with the live model unloaded and nobody on the game servers, in the
`ghcr.io/ggml-org/llama.cpp:full-vulkan` image against the live Gemma Q4_0 file.

- `batched.txt`: `llama-batched-bench` with 1, 2 and 4 sequences, 128 or 1,024 new prompt
  tokens and 160 written, as a playground call. Writing, all sequences together: 27.1 tok/s
  at 1, 41.1 at 2, 54.1 at 4 (128-token prompts); 25.2, 36.5 and 46.9 (1,024-token prompts).
  So a batch of four calls finishes about 16% sooner on 4 slots than on 2, before the
  cache effects the replay measured (`../../2026-12-04/replay/`), which left `parallel` at 2.
- `ubatch.txt`: `llama-bench` prompt reading at 2,048 tokens: 466 tok/s at ubatch 256, 554
  at 512 (the default), 616 at 1,024. 1,024 was not adopted: it moves the useful context
  checkpoint further from the end of the prompt (see the README's Prompt cache tuning).
