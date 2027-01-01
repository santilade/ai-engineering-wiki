---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[2026-10-20 Same GPU 50 Percent More Output]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Inference Economics]]", "[[Inference Engines]]", "[[Self-Hosted Inference]]", "[[CoreWeave]]", "[[Runpod]]", "[[2026-07-23 Notion's Token Town]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, inference-economics, product]
aliases: [Semi Analysis, ClusterMAX, InferenceX]
---

SemiAnalysis is a semiconductor and AI-infrastructure research firm. Its analyst Oliver Kennon presented its view of compute as a commodity market at AI Engineer New York in October 2026 ([[2026-10-20 Same GPU 50 Percent More Output]]).

## Details

- **InferenceX**: a public inference calculator. Its B200 example (data through 16 September 2026): DeepSeek-R1-0528 at FP4, 8K/1K tokens, 100 tok/s per user, 199 output tok/s per GPU on TensorRT-LLM without MTP versus 298 on SGLang with MTP ([[2026-10-20 Same GPU 50 Percent More Output]]). See [[Inference Engines]].
- **ClusterMAX** (version 3.0 in October 2026): ratings of operating capability on a couple of hundred managed GPU clusters (provisioning, reliability, monitoring, security), relative to peers; not for bare metal ([[2026-10-20 Same GPU 50 Percent More Output]]).
- Security research: "Most Neoclouds Suck At Security" (30 August 2026) found cross-tenant exposure of monitoring logs and metrics at an unnamed provider ([[2026-10-20 Same GPU 50 Percent More Output]]).
- Positions: count cost per successfully completed task (tokens as today's proxy, GPU-hours as input only); cost position is relative to competitors; operator ratings are a building block for compute grades and futures ([[2026-10-20 Same GPU 50 Percent More Output]]). See [[Inference Economics]].
- Cited by Harshul Jain for the estimate that serving Google search with LLMs would be a $36B profit drain ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

- Subscription plans versus API pricing (post cited by Sarah Sachs, July 2026): SemiAnalysis bought one of each Anthropic and OpenAI plan and ran long-horizon coding tasks until the weekly limit, estimating maximum spend at API prices from $400 (Claude Pro, $20) to $8,000 (Claude Max 20x, $200) and from $700 (ChatGPT Plus) to $14,000 (ChatGPT Pro 20x) a month ([[2026-07-23 Notion's Token Town]]).

## Relationships

- Rates GPU operators such as [[CoreWeave]] and [[Runpod]] (Inference: the talk names no provider's rating).
