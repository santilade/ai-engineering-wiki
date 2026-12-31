---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]"]
related: ["[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Baseten]]", "[[FriendliAI]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[Prefill-Decode Disaggregation]]", "[[CoreWeave]]", "[[2026-11-21 What Runs Where Local AI in Production]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, company]
aliases: [Together, together.ai, Together AI Dedicated Model Inference]
---

Inference provider (together.ai) whose "Dedicated Model Inference" runs [[Revolut]]'s 56 B200 GPUs serving GLM 5.3; its logo is on the talk's slides ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Details

- Revolut's TTFT and RPS chart comes from Together's analytics API ("Together AI GET /v1/analytics/metrics, pulled 28 Aug 2026") ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Prefill/decode (PD) disaggregation is listed as "new" on Together's dedicated inference in August 2026 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

- Named with Fireworks and Baseten as the providers through which open models already run enterprises, "the Linux layer" (July 2026 panel) ([[2026-08-07 Local Models Trust Control Optimization]]).
- Inference research cited by [[Ahmad Osman]] (November 2026): FlashStates, a vLLM v0.33 fork with UIUC and UT Austin that checkpoints hybrid models' recurrent state at each turn's end ([[KV Cache#State caches in hybrid models]]); and the Together Compiler, whose agents hot-reload engine candidates (setup 467 s to 9 s, 252x more experiments, up to 2.6x inference TPS; vendor report) ([[2026-11-21 What Runs Where Local AI in Production]]).

## Relationships

- Hosting provider for [[Revolut]]'s [[Self-Hosted Inference]] of [[Open-Weight Models]] ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Peer provider [[Baseten]] published its own serving numbers in July 2026 (DFlash speculative decoding) ([[2026-09-19 What's New in Inference Engineering]]).
- [[FriendliAI]] is another open-model inference provider with dedicated endpoints and a BYOG option (Inference: a competitor) ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

## Open Questions

- The talk does not say which serving engine Together runs or which tuning Together did versus Revolut.
