---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]"]
related: ["[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[Inference Economics]]", "[[CoreWeave]]", "[[Modal]]", "[[SemiAnalysis]]", "[[2026-10-20 Same GPU 50 Percent More Output]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, company, gpu-cloud]
aliases: [RunPod, BenchPod]
---

Runpod is a GPU cloud that rents GPUs as dockerized pods (bring your own image) and as serverless workers, from R&D to production; forward-deployed engineer Chris Vela presented it at AI Engineer New York in October 2026 ([[2026-10-28 Stop Guessing Your vLLM Config]]). Self-description; vendor session.

## Details

- Offers B300 machines; one 8xB300 pod fits Kimi K3 (1.45 TiB weights) at 524,288 tokens of context. A B300 node costs about $40K a month (speaker's figure) ([[2026-10-28 Stop Guessing Your vLLM Config]]). See [[Inference Economics]].
- BenchPod (announced, unreleased template): vLLM plus a watchdog, dashboard, persistent weight cache and an OpenAI-compatible endpoint, to compare vLLM configs live on one pod and then ship the winner to Runpod Serverless ([[2026-10-28 Stop Guessing Your vLLM Config]]). See [[Inference Engines#Choosing an engine]].
- Internal use: about 50 employees use a self-hosted Kimi K3 on four nodes for coding agents, with GLM, DeepSeek and Qwen 3.8 also hosted; next on its list are smart routers, context and AI governance ([[2026-10-28 Stop Guessing Your vLLM Config]]).

## Relationships

- Compare the other GPU clouds in the wiki: [[CoreWeave]], [[Modal]].
