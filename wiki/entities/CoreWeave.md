---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]"]
related: ["[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[Weights & Biases]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prefill-Decode Disaggregation]]", "[[Speculative Decoding]]", "[[Inference Economics]]", "[[Baseten]]", "[[FriendliAI]]", "[[Together AI]]", "[[Modal]]", "[[NVIDIA]]", "[[Runpod]]", "[[SemiAnalysis]]", "[[2026-10-20 Same GPU 50 Percent More Output]]", "[[Prompt Caching]]", "[[Quantization]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, companies]
aliases: [CoreWeave Inference, CoreWeave Inference Services]
---

GPU cloud that also runs an inference platform with serverless (per-token) and dedicated (per-GPU-hour) tiers, and that owns [[Weights & Biases]]. Sitanshu Gupta, its Director of Inference Services, described the platform at the AI Engineer World's Fair in July 2026 ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

## Details

- **Consumption models**: serverless pay-per-token with a model catalog; provisioned throughput, still per token but on capacity carved out for one customer's traffic profile to avoid noisy neighbors; dedicated reserved GPUs behind a private single-tenant gateway, billed per GPU hour, where the customer picks the engine (vLLM, SGLang, TensorRT-LLM) and whether to disaggregate prefill and decode ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).
- **Router**: KV-cache locality first, least-loaded fallback, across heterogeneous NVIDIA GPUs (GB300 NVL72 down to A100) in several zones and regions; KV is offloaded to high-bandwidth storage between chat turns rather than evicted, with an in-house system ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]). See [[KV Cache#Moving the cache]].
- **Batch in idle hours**: a dedicated customer can schedule scale-down so its daytime real-time capacity drains a batch queue overnight ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).
- **Levers**: NVFP4 quantization and speculators trained asynchronously on a customer's own data; the team claims the top of Artificial Analysis's speed leaderboard for Kimi K2.6/K2.7 and GLM speed on OpenRouter close to Fireworks (vendor-reported) ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).
- Serverless usage metering tracks token counts only, under zero data retention ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

## Relationships

- Owns [[Weights & Biases]]: Gupta says CoreWeave "bought Weights and Biases about a year back", and its OpenRouter listing carries the W&B brand ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]); W&B's 2026 slides carry CoreWeave branding and call its agent "CoreWeave ARIA", which ran on CoreWeave H200s ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- Competes with the inference providers in the wiki: [[Baseten]], [[FriendliAI]], [[Together AI]] and [[Modal]] (Inference: all sell per-token and dedicated serving of open models; no source compares them).
- See also: [[Prompt Caching]], [[Quantization]].
