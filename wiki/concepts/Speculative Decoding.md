---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-12-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]"]
related: ["[[Self-Hosted Inference]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Philip Kiely]]", "[[Baseten]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[GPU Kernels]]", "[[Quantization]]", "[[Continual Learning]]", "[[Post-Training]]", "[[NVIDIA]]", "[[Daniel Han]]", "[[EXO Labs]]", "[[Local Inference]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[Prompt Caching]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Inference Engines]]", "[[Prefill-Decode Disaggregation]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Modal]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[Alex Cheema]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-10-20 Same GPU 50 Percent More Output]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, speculative-decoding, retrieval]
aliases: [Speculation, Spec Dec, Spec Decoding, Draft Models, Speculator, EAGLE-3, EAGLE3, DFlash, DSpark, Medusa, MTP, Multi-Token Prediction, Continuous Speculator Retraining]
---

A serving technique that has a cheap drafter propose several tokens, which the target model verifies in one forward pass, so each pass yields more than one token. It raises user-facing tokens per second and is lossless: output quality is unchanged ([[2026-09-19 What's New in Inference Engineering]]). In 2026 it is the fastest-moving of the "big three" inference techniques (with [[Quantization]] and caching, see [[Prompt Caching]]).

## Explanation

- Mechanism: draft tokens, verification (accept, reject, discard) and final tokens; "each forward pass generates and validates multiple tokens to increase observed TPS per user" (Baseten slide). "In speculation acceptance rate is everything" ([[2026-09-19 What's New in Inference Engineering]]).
- It is "highly customized per deployment": the speculator is a model you train for your target model and traffic ([[2026-09-19 What's New in Inference Engineering]]).
- In the self-hosting tuning list it sits under the "more esoteric" knobs, next to prefill/decode disaggregation ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference#Tuning parameters]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-12-24.jpg]]

- Why it pays (Charles Frye, [[Modal]], October 2026): decode reloads all (active) parameters for every token, which at a token every few milliseconds means petabyte-per-second bandwidth; speculation "turn[s] your decodes into tiny prefills", and with rejection sampling the output matches sequential decoding. Most engine optimizations are "a game of inches" of 1% to 10%, while a better-trained speculator gives "basically a linear speed up" (2x, 4x, 8x) by throwing data and compute at it; it is how NVIDIA GPUs reach about 1,000 tokens per second on fairly large models without LPUs or Cerebras (speaker's estimate) ([[2026-10-06 What Is an Inference Engine Anyway]]).
- SGLang ships tree attention kernels for tree-based speculators ([[2026-10-06 What Is an Inference Engine Anyway]]).

## Drafter generations

As told by [[Philip Kiely]] ([[Baseten]], July 2026) unless noted ([[2026-09-19 What's New in Inference Engineering]]):

| Method | Drafter | Notes |
|---|---|---|
| Spec Dec (classic) | small model from the same family | "small models are like not great draft token generators. They're great small models" |
| Medusa | extra decoder heads on the target | |
| MTP (multi-token prediction) | built into the model | DeepSeek's baseline for DSpark ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]) |
| EAGLE-3 | ~1B-parameter model trained on the target's hidden states | best method as of February 2026 |
| DFlash | diffusion language model drafting a block of 8 or 16 tokens | a pass is 2-4x slower than an EAGLE step but faster than EAGLE's whole draft phase; tokens cross-attend, so acceptance is higher |
| DSpark (DeepSeek-AI, Peking University) | parallel (diffusion-style) backbone plus a lightweight sequential module | semi-autoregressive; intra-block dependency for acceptance; confidence-scheduled, load-aware verification |

- DFlash training uses an attention mask for bidirectional drafting: the target model's context conditions the drafter, a random subset of clean tokens in each block serves as anchors, and the mask keeps causal consistency across blocks while allowing bidirectional attention inside one ([[2026-09-19 What's New in Inference Engineering]]).

## Measured results

- Baseten "DFlash performance in the wild" (vendor-reported; single B200, Qwen3 8B per the speech): no speculation 215 TPS; Baseten EAGLE 457 (2.1x); Baseten DFlash 654 (3.0x); vLLM DFlash 596 (2.8x). DFlash runs in Baseten production ([[2026-09-19 What's New in Inference Engineering]]). Inference: about 1.4x over EAGLE on the same stack.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]

- DSpark (DeepSeek slide shown by [[Daniel Han]]): +51% to +400% throughput over MTP on DeepSeek V4 Flash and Pro, "works on other OSS models", with a table comparing EAGLE-3 and DFlash drafters on Qwen3 and Gemma 4 targets (vendor-reported) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Han's summary range for speculative decoding methods: 2-6x. Baseten had no production results for DSpark as of July 2026 ([[2026-09-19 What's New in Inference Engineering]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]

- Pace: [[Alex Cheema]] ([[EXO Labs]]) counted about three speculative-decoding breakthroughs in one week of July 2026, from DeepSeek and from [[Modal]] with the SGLang team (DFlash draft models for Qwen models) ([[2026-07-11 State of the Union Why Local Why Now]]).
- A skeptic's view (Tanmay Sah, June 2026 workshop): "based on personal testing, I didn't find this speculative decoding useful at all", blaming draft–target alignment; he rates EAGLE above plain draft models, self-speculative heads and Medusa. In the same workshop's vLLM run (Mistral 7B, H100) n-gram speculation on top of prefix caching gave the lowest TTFT (75 ms) but slightly lower throughput (991 vs 1,034 tok/s) and higher ITL (8.2 vs 6.8 ms) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- Cited by [[Ahmad Osman]] (November 2026): DSpark +60-85% speed per user (vendor); many llama.cpp forks added DFlash support over the summer of 2026 ([[2026-11-21 What Runs Where Local AI in Production]]).
- MTP in a whole-stack comparison: SGLang with multi-token prediction served DeepSeek-R1-0528 at 298 output tok/s per B200 against 199 for TensorRT-LLM without MTP at the same per-user speed; engine and concurrency also differed, so the share due to MTP is not isolated ([[2026-10-20 Same GPU 50 Percent More Output]]).

- Trade-off framing (Naman Ahuja, Meta): speculative decoding improves latency but spends extra compute, raising cost per token; one corner of the latency, cost and throughput triangle ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).

## Continuous speculator retraining

- Acceptance depends on the actual prompts and responses in your system, so retraining the speculator continuously on live traffic lifts token acceptance by "20% to even 2x" (Baseten, in production on DFlash) ([[2026-09-19 What's New in Inference Engineering]]).
- System: KV-aware routing frontend → inference nodes that pass iteration data over CUDA-IPC to an offloading process → raw iteration data streamed to data- and context-parallel training nodes ([[2026-09-19 What's New in Inference Engineering]]).
- Costs: storage, compute, data movement, permission to train on customer data, and a new speculator whenever the target model changes; worthwhile "for very very large scale systems" ([[2026-09-19 What's New in Inference Engineering]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]

- [[CoreWeave]] (July 2026) trains speculators on a customer's own dataset for longer acceptance lengths and higher output throughput, with data collection, training and deployment all asynchronous to serving; Gupta names speculation and NVFP4 as the two biggest recent levers (no figures) ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

## Related Ideas

- [[Self-Hosted Inference]]: one of the serving knobs; only a self-hosted or dedicated deployment can train its own speculator.
- [[Continual Learning]] and [[Post-Training]]: continuous speculator retraining is "training for inference", a small model trained nightly-or-faster on production traffic without touching the target's weights (Inference).
- [[GPU Kernels]]: Han lists speculative decoding among the algorithmic gains that matter now that FP4 is the end of precision scaling ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- [[Local Inference]]: diffusion LLMs (diffusion Gemma at about 2,000 tok/s) are a related direction ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Beyond inference speed: [[Reducto]] borrows the idea of token-level edits (as in Cursor's fast apply) for "agentic OCR", correcting single characters of an OCR draft instead of letting a VLM regenerate the page and drift from the document ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).

## Open Questions

- Batch size: no source gives acceptance rates or speed-ups at high concurrency, where verification competes for batch capacity (the problem DSpark's abstract names). Revolut's coding workload runs at several requests per second on 56 B200s ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); how much speculation would add there is not measured.
- The YouTube description of Kiely's talk says DFlash "more than tripled acceptance over the previous best"; the slide shows 3.0x TPS over no speculation, about 1.4x over EAGLE ([[2026-09-19 What's New in Inference Engineering]]).
- Who built DFlash: Cheema credits Modal with the SGLang team (name inferred from captions) ([[2026-07-11 State of the Union Why Local Why Now]]); Kiely's slides confirm the DFlash name but not its authors.
- Does speculation pay off outside tuned vendor deployments? Baseten reports 2.1x to 3.0x TPS (vendor-reported) ([[2026-09-19 What's New in Inference Engineering]]); Sah found it not useful in personal testing and the workshop's n-gram run gained no throughput ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). Drafter type (trained EAGLE/DFlash vs n-gram) and batch size likely explain much of the gap (Inference). Frye's 2x to 8x for better speculators sides with Baseten, without numbers from a measured deployment ([[2026-10-06 What Is an Inference Engine Anyway]]).
