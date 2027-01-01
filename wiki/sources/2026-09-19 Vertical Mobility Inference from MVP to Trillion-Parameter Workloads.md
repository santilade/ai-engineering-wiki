---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-03-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-05-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-11-04.jpg]]"]
related: ["[[CoreWeave]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[Prefill-Decode Disaggregation]]", "[[Speculative Decoding]]", "[[Quantization]]", "[[Inference Economics]]", "[[Weights & Biases]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, kv-cache, companies]
aliases: [Vertical Mobility, Vertical Mobility Inference, CoreWeave Inference Platform Talk]
---

A 15-minute talk in the Inference track of the AI Engineer World's Fair (2 July 2026, posted 19 September 2026) by Sitanshu Gupta, Director of Inference Services at [[CoreWeave]], four months into the job (previously AWS Annapurna Labs, SambaNova and Oracle, per his bio slide). He describes one inference platform that serves serverless (per-token) and dedicated (per-GPU-hour) customers across four workload shapes, and argues that the platform's design follows from one fact about agent traffic: 80 to 90% of each request's input repeats the previous one, so KV-cache-aware routing and KV offload decide cost ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). Video: https://www.youtube.com/watch?v=cQQbJqvZkpo

It is a provider's view of its own platform; the performance results it cites (leaderboard screenshots) are vendor-reported and were not captured in the frames.

## Key Points

### Consumption models

- **Serverless** (01:22): pay per token through an API or UI, no hardware, cluster or orchestration to manage; what matters is the breadth of the model catalog ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- **Provisioned throughput** (02:29): shared serverless models have a noisy-neighbor problem ("if everyone is banging on the exact same model then you might be timing out"), so a customer who shares its traffic profile gets capacity carved out behind the scenes, still billed per token, with SLAs on throughput and no view of the hardware ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- **Dedicated** (01:57, 08:41): reserved GPUs behind a private, single-tenant gateway, billed per GPU per hour; the customer owns the deployment and its performance, chooses the engine (vLLM, SGLang or TensorRT-LLM), whether to disaggregate prefill and decode, and whether to run one deployment across the cluster or many models ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- One platform for all of them, so new needs become enhancements instead of a new platform (00:44, 14:36) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).

### Four workload shapes, played as Tetris

Slide "inference == many workload profiles: the shape of the workload decides the whole stack" (03:20) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]):

| Workload | Latency | KV reuse | Output | Traffic | Model size |
|---|---|---|---|---|---|
| agentic | TTFT + loop | high | tool/JSON | bursty | any to large |
| chat | TTFT | high | free-form | bursty | small to large |
| batch | throughput | low | bulk | offline | any |
| realtime/voice | ultra-low | low | streaming | steady | small/medium |

![[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-03-20.jpg]]

- Agentic and chat look alike (long inputs, short outputs); the difference is that agentic turns follow each other with no human reading in between, so multi-turn latency is "super low", and that difference "ultimately converts into something related to the KV cache management" (03:20–03:55) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Batch SLAs run to minutes or hours; some customers hand over "10 to 12 hours of workload" to be processed whenever capacity allows (04:26) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- The four shapes have to be fitted together over time "to utilize the underlying infrastructure the most" (04:59); agentic is the largest and growing share ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).

### The stack and the request flow

![[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-05-12.jpg]]

- Slide "the full stack" (05:12): clients (apps, notebooks, agents; HTTPS with an `X-Gateway-Model-Name` header) → gateway (auth, rate limit, usage, weighted traffic splits) → serverless (pay-per-token, multi-tenant or provisioned) or dedicated (reserved GPU, single-tenant, private gateway) → router (KV-cache locality, least-loaded fallback) → prefill (compute-bound, chunked prefill) and decode (memory-bound, streaming, speculative decoding), with KV transfer over NIXL and RDMA ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Platform side of the same slide: control plane on Kubernetes with per-model autoscaling driven by queue depth, rolling deploys, canary and rollback; observability of TTFT, TPOT, queue depth, GPU utilization, KV hit rate and $/token; engines vLLM, SGLang and TRT-LLM; hardware GB300 NVL72, B300, GB200 NVL72, B200, H200, H100 and A100 in NVLink domains on an RDMA fabric, a CAIOS S3-compatible model store, multiple regions and zones ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Usage is metered, not content: serverless tracks token counts but not tokens, under zero data retention (ZDR) policies (06:09) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Provisioned-throughput customers get explicit deployments; multi-tenant customers share separate ones (07:10) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).

### Why the router is KV-cache aware

- Agentic requests are heavy on input, and "80 to 90% of it is the same for various different requests", depending on the company and customer; prefill is compute-bound and the most expensive step, so every cache hit saves it. "That's why ... there's a specific price for input tokens and there's a way cheaper price for the cached input tokens" (07:17–07:51) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[Prompt Caching]], [[Inference Economics]].
- Load balancing across heterogeneous GPUs in different zones and regions is "quite a bit of a hard problem"; the priority order is KV-cache locality first, then least-loaded fallback (09:47) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Prefill-decode disaggregation is offered as an option, not a default, "because prefill decode disaggregation is not cheap for every type of use case" (07:51) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[Prefill-Decode Disaggregation]].

### Batch in idle capacity

- A dedicated customer can run real-time traffic during US daytime and batch overnight on the same GPUs: the API lets the customer schedule scale-down, which opens the capacity for batch processing through the night (10:21–10:46) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).

### KV offload between turns

![[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-11-04.jpg]]

- Slide "deep dive: KV cache optimizations & scaling" (11:04): cache-aware routing sends a request where its context already lives; reuse the KV cache across turns, sessions and tenants; route follow-ups back to the replica holding the state; a hit skips prefill, "the costly recompute"; tier and offload KV so context can grow without exhausting GPU memory. Metric: cache hit rate; it powers chat, agentic and long-context work ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- Chat has long human gaps between turns; evicting the conversation's cache makes the next answer slower, so CoreWeave offloads KV to high-bandwidth storage and loads it back into GPU HBM when the follow-up arrives instead of redoing prefill. It uses its own system; LMCache and Mooncake are the external ones he names (11:37–12:31) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[KV Cache#Moving the cache]].

### Performance levers

- Beyond PD disaggregation and choosing parallelism degrees and strategies carefully, the two biggest recent levers are NVFP4 quantization and speculative decoding (12:36) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[Quantization]].
- **Customer-trained speculators**: a customer with a dataset can have speculators trained on it for longer acceptance lengths and so higher output throughput; data collection, training and deployment into the customer's deployment all happen asynchronously (13:01) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[Speculative Decoding#Continuous speculator retraining]].
- **Results** (vendor-reported, 13:28): after about a month of work the team reached the top of Artificial Analysis's speed leaderboard for Kimi K2.6 and K2.7, and on OpenRouter, which he prefers because it reflects "actual user traffic" rather than Artificial Analysis's specific benchmark workloads, its GLM deployment (listed under the Weights & Biases brand) is "pretty close" to Fireworks' fast tier. The goal is price-performance for the customer ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]).
- He states that CoreWeave "bought Weights and Biases about a year back" (13:28) ([[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]). See [[Weights & Biases]].

## Entities

- [[CoreWeave]]: the speaker's company; GPU cloud with serverless and dedicated inference.
- [[Weights & Biases]]: acquired by CoreWeave; the brand its OpenRouter listing uses.
- Sitanshu Gupta: speaker; no page (one talk).
- LMCache, Mooncake, NIXL, Artificial Analysis, OpenRouter, Fireworks: named in passing.

## Concepts

- [[Self-Hosted Inference]]: hub; the serverless, provisioned and dedicated tiers are a provider's version of the deployment models there.
- [[KV Cache]], [[Prompt Caching]]: cache-aware routing and offload between turns.
- [[Prefill-Decode Disaggregation]]: an option the customer chooses, not a default.
- [[Inference Engines]]: vLLM, SGLang and TensorRT-LLM side by side on one platform.
- [[Speculative Decoding]], [[Quantization]]: the two biggest levers named.
- [[Inference Economics]]: per-token vs per-GPU-hour billing, cached-input pricing, batch in idle capacity.

## Notable Quotes

- "The shape of the workload decides the whole stack." (slide, 03:20)
- "There's a specific price for input tokens and there's a way cheaper price for the [cached] input tokens, so caching becomes like really important." (07:51)
- "[Prefill-decode disaggregation] is not cheap for every type of use case." (08:20)

## Transcript Corrections

- 00:14 "Satan Shu from Kov" → "Sitanshu [Gupta] from CoreWeave" (title, description)
- 00:20 "Corv", "core" → "CoreWeave" (title, VOCABULARY.md)
- 00:44 "AWS Anapuna labs" → "AWS Annapurna Labs" (bio slide)
- 00:44 "SANOVA" → "SambaNova" (bio slide, VOCABULARY.md)
- 02:29, 03:10, 08:41 "noisy neighbor problems", "noise enabled problem", "noisy enable problem" → "noisy-neighbor problem" (context, description)
- 03:55 "study streaming" → "steady streaming" (slide: traffic "steady")
- 05:15, 09:06 "VLMs SG langs and tensorl", "VLM or S lang or tenslm" → "vLLM, SGLang and TensorRT-LLM" (slide, VOCABULARY.md)
- 06:09 "paper token" → "pay-per-token" (slide)
- 06:09 "multi depending on the multi-tenency" → "multi-tenant" (slide, VOCABULARY.md)
- 07:51, 09:06 "pre-filled decode disagregation", "prefilled decode disagregation" → "prefill-decode disaggregation" (slide, description)
- 11:37 "offloading AV cache" → "offloading KV cache" (slide, context)
- 11:37 "LM cache and moon cakes" → "LMCache and Mooncake" (context; Inference: these are the open KV-offload projects that fit)
- 12:31 "HPM" → "HBM" (context; Inference: GPU high-bandwidth memory)
- 12:36 "performance liver", "biggest livers" → "performance levers" (context)
- 12:36 "PD disagulative decoding" → "PD disaggregation, speculative decoding" (context; Inference)
- 12:36 "spec" → "speculative decoding" (context)
- 13:01 "acceptance lens" → "acceptance lengths" (context)
- 13:28 "Kimmy 2.6 2.7" → "Kimi K2.6, K2.7" (VOCABULARY.md; Inference: K2 line)
- 13:28 "k we bought weights and biases" → "[CoreWeave] bought Weights & Biases" (context; Inference)

## Open Questions

- The leaderboard screenshots (Artificial Analysis for Kimi, OpenRouter for GLM) were not captured in the frames, so the speed figures behind "top of the leaderboard" and "pretty close to Fireworks" cannot be checked here. Speed is also not accuracy: [[Daniel Han]] found providers of one open model differ by up to about 14 points ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Gupta calls PD disaggregation "not cheap for every type of use case" without saying which ones; [[Philip Kiely]] reports "really excellent early gains" (vendor view) ([[2026-09-19 What's New in Inference Engineering]]). Neither gives a measured break-even. See [[Prefill-Decode Disaggregation#Open Questions]].
- The 80 to 90% repeated input is stated as a range across customers, not measured on a named workload.
