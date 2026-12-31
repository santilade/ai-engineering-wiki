---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-04-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-05-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-06-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-13-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-14-08.jpg]]"]
related: ["[[Runpod]]", "[[Inference Engines]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[KV Cache]]", "[[Long Context]]", "[[Inference Economics]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, benchmarks]
aliases: [Stop Guessing Your vLLM Config, BenchPod]
---

A 16-minute expo session at AI Engineer New York (13 October 2026, posted 28 October) by Chris Vela, forward-deployed engineer at [[Runpod]]. His point: teams start a new open model with the stock vLLM recipe and guess; instead, pick the use case and concurrency first, then compare configs on the same pod with the same workload. He demos BenchPod, an unreleased Runpod template that wraps vLLM with a dashboard, live config changes and a benchmark ladder, on Kimi K3 on one 8xB300 pod. Vendor session; all numbers are Runpod's own runs. Video: https://www.youtube.com/watch?v=P_0_Th_ZzIg

## Key Points

### Why people guess

- Common mistakes: the wrong vLLM version (not the nightly), a context window sized wrong, and no thought about how many users will share the KV cache; teams chase the smallest, cheapest GPU when concurrency is what matters (01:32–02:25) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). See [[Inference Engines#Choosing an engine]].
- Ask the use case first: a coding agent or basic summaries? A million-token context "is not always necessary" (01:57) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).
- Version and CUDA gotchas: Kimi K3 does not run on vLLM 0.27, and needs CUDA 13.0 rather than 12.8; keeping up turns into a CI/CD job. A model released yesterday is "not ready" for production, with "a lot of probably hallucinations" (02:53–03:43, 07:10) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).
- The vLLM recipe "is proven, but it's not production ready" (13:38) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).

### BenchPod

![[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-05-08.jpg]]

- Architecture (slide, 05:08): one Runpod pod with 8 GPUs at tensor parallel 8; a shim image on the stock `vllm-openai` base; a boot payload that installs packages; a watchdog that relaunches `vllm serve` on crash or config change; a dashboard (TTFT, tok/s, KV%, per-GPU) and an nginx OpenAI-compatible endpoint; a persistent volume caching Hugging Face weights, the vLLM compile cache and benchmark state ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).
- The point is to change configs without redeploying: normally a config change means a restart, a cold start and about 30 minutes for Kimi K3 to download and load; with cached weights the reload is about 9 minutes (04:10, 09:44). Everything is exposed as FastAPI calls so an agent can run experiments (09:10) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).
- Self-healing: when a GPU failed one weekend, the watchdog restarted Kimi and none of about 50 internal users on four nodes noticed (05:38, 12:30; self-reported) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).

### Kimi K3 on one 8xB300 pod

![[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-06-32.jpg]]

- Config on the slide (06:32): `moonshotai/Kimi-K3`, tensor parallel 8, prefix caching on, auto tool choice with the `kimi_k3` tool-call and reasoning parsers, `kv-cache-dtype: fp8`, `max-model-len: 524288`, `max-num-batched-tokens: 16384`; weights 1.45 TiB. The model is designed for 1M tokens, but one B300 pod serves half of that; "long context is where knobs bite hardest", and fp8 KV cache buys more concurrent long-context sessions per GPU ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). See [[Long Context]], [[KV Cache]].
- Runpod's team uses it for coding agents: half the context is enough for long tasks, and TTFT is "very very quick" thanks to KV cache reuse (06:10–06:32) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).

### One config change, measured

![[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-13-10.jpg]]

- The demo changed only `max-num-batched-tokens` from 16,384 to 32,768 and ran a workload ladder of 1, 8, 64 and 192 concurrent users with a fixed seed, three repeats and cache reset, with provenance hashed (slide 05:08; 10:01–10:34) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).
- Results (slide "One pod. Two configs. Proof.", 13:10):

| Metric | Baseline (16,384) | Longer batch tokens (32,768) | Delta |
|---|---|---|---|
| Median TTFT at c1 (ms) | 216.59 | 211.83 | -2.2% |
| Median TPOT at c8 (ms) | 13.44 | 13.94 | +3.7% |
| Median TTFT at c64 (ms) | 1,966 | 2,348 | +19.4% |
| Output tok/s at c64 | 2,004 | 2,048 | +1.7% |
| ITL p99 at c64 (ms) | 195 | 78 | -60% ("smoother") |

- Vela's reading: TTFT barely moves and inter-token latency drops a lot, so long jobs finish faster than with the recipe config (10:48–11:22). The slide is more mixed: at 64 users TTFT got 19% worse and the gain is in the p99 tail of inter-token latency, not the median ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). Inference: a bigger token budget per step packs more prefill into each batch, which smooths decode stalls but makes queued requests wait longer for their first token.

### The pattern

![[raw/assets/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c/00-14-08.jpg]]

- Slide (14:08): (1) bench on a pod: pick the model and vLLM tag, serve a config, measure TTFT, TPOT and throughput; (2) compare configs on the same workload side by side, recording command line, vLLM version and config; (3) ship the winner to serverless with Runpod's vLLM template, "measure on one GPU, serve on fleet and scale"; (4) repeat for every new model and vLLM version, "thirty minutes, one pod, no CI". Optimize for whichever metric the use case needs, ITL, TTFT or TPOT (13:54) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). See [[Self-Hosted Inference#Tuning parameters]].
- On serverless, teams make the same mistake with the base config and then wait on worker start-up (11:49) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).

### Do you need the frontier model?

- A B300 node costs about $40K a month on Runpod (Inference: "beta 100" in the captions is the B300 node) (14:23). Vela runs DeepSeek on four H200s and "it does a really good job"; Kimi K3 is for long, detailed tasks (15:14) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). See [[Inference Economics]].
- Internally Runpod also hosts GLM, DeepSeek and Qwen 3.8, and is looking at smart routers so it does not depend on others; about 50 internal users moved off a hosted model to the self-hosted one (Inference: "getting off cloud" is "off Claude") (12:30) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]). See [[Model Routing]].
- Next for Runpod: context (wikis) and AI governance for self-hosted models (15:14) ([[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]).

## Entities

- [[Runpod]] (speaker's company; GPU cloud with pods and serverless). Chris Vela is named in plain text.

## Concepts

- [[Inference Engines]] (vLLM), [[Self-Hosted Inference]], [[KV Cache]], [[Long Context]], [[Open-Weight Models]] (Kimi K3, DeepSeek, GLM, Qwen), [[Inference Economics]], [[Model Routing]].

## Notable Quotes

- "The [vLLM] recipe is proven, but it's not production ready." (13:38)
- "Just because it's the frontier model, maybe it doesn't make sense." (14:49)

## Transcript Corrections

- 00:12 "Chris Bella" → "Chris Vela" (slide, description)
- 00:12 "VLM", 13:38 "VLN", 11:22 "VM recipe" → "vLLM" (VOCABULARY.md, description)
- 00:29 "the old cloud" → "the AI cloud" (Inference: context)
- 01:57 "Kim K 3", 04:10 "Kim 83", 06:10 "Kim and K3", 14:23 "Kimmy" → "Kimi K3" (slide)
- 02:25 "KB cache" → "KV cache" (VOCABULARY.md)
- 05:08 "v l m open API" → "vllm-openai" image (slide)
- 06:32 "time to first second" → "time to first token" (context)
- 06:58 "12 8 CUDA" → "CUDA 12.8" (context)
- 10:48 "the match the number of batch tokens" → "max number of batched tokens" (slide: max-num-batched-tokens)
- 10:56 "inner token latency" → "inter-token latency" (slide: ITL)
- 12:15 "Kenny writing" → "Kimi writing" (Inference: context)
- 12:30 "quant 3.8" → "Qwen 3.8" (VOCABULARY.md)
- 12:30 "getting off cloud" → "getting off Claude" (Inference: context)
- 13:54 "TTF" → "TTFT"; 14:08 "go to service" → "go to serverless" (slide)
- 14:23 "a beta 100" → a B300 (Inference: context)
- 15:14 "deep six on a 4 H 200s" → "DeepSeek on four H200s" (context)

## Open Questions

- The speaker says TTFT "doesn't really change that much"; his own slide shows +19.4% median TTFT at 64 users. The wiki follows the slide.
- "it has a whole air scan" (08:38) is unclear [?]; possibly a run history or scan of the pod.
- Which DeepSeek version runs on four H200s, and at what precision, is not stated.
- BenchPod was announced as a template "at the end of the month"; its release is not covered by any source.
