---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[2026-09-19 What's New in Inference Engineering]]", "[[Philip Kiely]]", "[[Self-Hosted Inference]]", "[[Speculative Decoding]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Together AI]]", "[[NVIDIA]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[Continual Learning]]", "[[Data Flywheel]]", "[[Local Inference]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Prefill-Decode Disaggregation]]", "[[CoreWeave]]", "[[2026-07-23 Notion's Token Town]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, company, baseten]
aliases: [Base 10, Baseten Model Performance Team]
---

Inference provider (baseten.co) for open and custom models, employer of [[Philip Kiely]], author of the book *Inference Engineering*. Its July 2026 talk shows what a data-center inference team runs in production: NVFP4 weights, KV cache management, and DFlash speculative decoding with continuous speculator retraining ([[2026-09-19 What's New in Inference Engineering]]).

## Details

- **Quantization**: stays on "traditional NVFP4" for weights, not the KV cache; tested and rejected TurboQuant's 4-bit KV cache for production because it cut TPS by more than half on Blackwell (analysis by Ali of the model performance team); also extends NVFP4 to image and video models ([[2026-09-19 What's New in Inference Engineering]]). See [[Quantization]].
- **KV cache**: KV-aware routing, KV offloading to CPU and ordinary memory, KV sharing with NCCL and [[NVIDIA]] Dynamo ([[2026-09-19 What's New in Inference Engineering]]). See [[Prompt Caching]].
- **STILL** (Baseten research, post-training team): a learned KV-cache compactor, amortized via training, that cross-attends a fixed set of learned queries against the full KV cache and emits compact keys and values in one forward pass ([[2026-09-19 What's New in Inference Engineering]]). See [[Context Compaction]].
- **Speculation**: DFlash in production, 654 mean TPS against 457 for its EAGLE and 215 without speculation (vendor-reported, single B200, Qwen3 8B), and above vLLM's DFlash at 596; continuous speculator retraining on live traffic for 20% to 2x higher acceptance ([[2026-09-19 What's New in Inference Engineering]]). See [[Speculative Decoding]].
- Named with Fireworks and [[Together AI]] as providers through which open models already run enterprises (July 2026 panel) ([[2026-08-07 Local Models Trust Control Optimization]]).

- Francisco Javier Arceo, forward deployed engineer, maintains the open-source vLLM Agentic API, which lets Codex and Claude Code run against self-hosted open models with server-side state, compaction and tools (November 2026) ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Self-Hosted Inference]].

- A Baseten chart by [[Philip Kiely]] on open versus closed model capability over time is reused by Notion's Sarah Sachs (July 2026) ([[2026-07-23 Notion's Token Town]]).

## Relationships

- [[Philip Kiely]] works there and wrote *Inference Engineering*, given away at its booth ([[2026-09-19 What's New in Inference Engineering]]).
- Competes with [[Together AI]] in dedicated inference (Inference: both named as providers in the same panel).
- [[FriendliAI]] gave a talk in the same July 2026 inference track describing the same KV ideas: cache-aware routing, tiered KV across GPU, host and disk, and distributed caching. It frames them around agent tasks rather than requests ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- See also: [[Continual Learning]], [[Data Flywheel]], [[Local Inference]].

## Open Questions

- All performance numbers are self-reported from a conference talk; no acceptance rates, batch sizes or concurrency are given.
- Whether Baseten's stack is built on vLLM, SGLang or its own engine is not said; the chart compares against vLLM's DFlash.
