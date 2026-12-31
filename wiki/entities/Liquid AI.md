---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-00.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]"]
related: ["[[2026-04-29 Training Frontier Small Models]]", "[[Maxime Labonne]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Post-Training]]", "[[Open-Weight Models]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[FunctionGemma]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[OpenClaw]]", "[[Agent Benchmarks]]", "[[Doom Loop]]", "[[Fine-Tuning]]", "[[LLM-as-Judge]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, small-language-models, liquid-ai]
aliases: [Liquid, LFM, LFM2, LFM2.5, LFM2.5-350M, LFM2.5-1.2B-Thinking, Liquid Foundation Models]
---

AI company that builds small open-weight "edge" models for on-device deployment, the LFM family (350M to 24B parameters, text, vision and audio), published on Hugging Face ([[2026-04-29 Training Frontier Small Models]]).

## Details

- Models on the April 2026 slide (total parameters, active where MoE): LFM2.5-350M, LFM2.5-VL-450M, LFM2-700M, LFM2.5-1.2B (and LFM2.5-1.2B-Thinking), LFM2.5-Audio-1.5B, LFM2.5-VL-1.6B, LFM2-2.6B, LFM2-8B-A1B, LFM2-24B-A2B ([[2026-04-29 Training Frontier Small Models]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-01-00.jpg]]

- Architecture: hybrid of gated short convolutions and GQA (3:1), chosen by profiling operators on target devices; small tied embeddings (19% of LFM2.5-350M) ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models#Architecture]].
- Recipe (LFM2.5): pre- and mid-training on 28T tokens, then SFT, on-policy length-normalized DPO and RL; agentic RL over terminal, search, OpenClaw and RLM environments is the next step; LFM3 in progress (April 2026) ([[2026-04-29 Training Frontier Small Models]]). See [[Post-Training]].
- Vendor-reported results: LFM2.5-350M at 313 decode tok/s and 434 MB on an AMD Ryzen AI Max+ 395 (llama.cpp, 4-bit), and a doom-loop ratio for LFM2.5-1.2B-Thinking cut from 15.74% to 0.36% across post-training ([[2026-04-29 Training Frontier Small Models]]).
- Blog post cited on a slide: "LFM2.5-1.2B-Thinking: On-Device Reasoning Under 1GB" (January 2026) ([[2026-04-29 Training Frontier Small Models]]).
- LFM2-2.6B as an RL base (Stefano Fiorucci, April 2026): weak at tic-tac-toe out of the box (27.8% format compliance, 89% losses to an optimal player), it reached 97% draws after SFT plus RL in a [[verifiers]] environment ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).

## Relationships

- [[Maxime Labonne]] works there.
- Competes with the small models of Gemma, Qwen and IBM Granite ([[2026-04-29 Training Frontier Small Models]]). See [[Open-Weight Models]].
- See also: [[OpenClaw]], [[Agent Benchmarks]], [[Doom Loop]], [[Fine-Tuning]], [[LLM-as-Judge]], [[Quantization]], [[Self-Hosted Inference]].

## Open Questions

- Licensing terms of LFM weights are not covered by the source.
- Liquid's claim that distilled small models such as Gemma 3 270M are weak (63% embeddings) stands next to Google's report of a Gemma 3-based 270M model ([[FunctionGemma]]) reaching over 90% after fine-tuning ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]); no source runs the same fine-tune on both. Google's Gemma 4 talk does not discuss Gemma 3 270M; its E2B/E4B models keep a 262K vocabulary and move per-layer embeddings to flash rather than shrinking them ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma#Open Questions]].
