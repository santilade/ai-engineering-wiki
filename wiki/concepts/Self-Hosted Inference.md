---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-06.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]"]
related: ["[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[David Abitbol]]", "[[Together AI]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Model Routing]]", "[[Model Gateway]]", "[[Token Efficiency]]", "[[Factory Metrics]]", "[[Agent Sandboxing]]", "[[Human-in-the-Loop]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Liquid AI]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Continual Learning]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[prime-rl]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[GPU Kernels]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, cost, gpu]
aliases: [Self-Hosting, Self-Hosted Models, On-Prem Inference, Inference Serving, Dedicated Inference, Model Serving]
---

Running a model on GPUs you own or rent exclusively, instead of paying per token on a shared frontier API. This is the main hub for the `self-hosting` line: why teams do it, what hardware and serving setup it takes, the parameters that decide latency and throughput, and how to run it in production and under regulation. First case in the wiki: [[Revolut]] serving GLM to ~2,000 engineers ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Why self-host

- **Cost and predictability**: Revolut's frontier coding tools ran with strict budget limits after engineers spent $1,000 to $10,000 a month "with not so much ROI"; self-hosted GLM gives "unlimited tokens ... guilt-free", flat billing with "no bill shock", a blended $0.30 per million tokens (cache free) and an invoice 1/10 of its Anthropic and OpenAI spend (self-reported) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- **Usage it unlocks**: with no token rationing, engineers use AI for the inbox, Jira and Confluence, not only the hardest coding tasks; Revolut credits this for a larger lead-time than coding-time gain ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Theory of Constraints]].
- **Control and compliance**: weights of a Chinese open model run on US-based infrastructure, so no data goes to the model maker's endpoint ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[#Compliance and governance]].
- **Caching economics**: Factory argues open models can cache when self-hosted, and the cached-token price passed to users "is just a pricing decision" ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- **Sovereignty and version pinning** (July 2026 panel): enterprises "don't want to be told what they can do" by a lab, want to switch models freely, want the exact model version fixed and to opt into updates on their own schedule, and "don't want to get rugpulled" ([[2026-07-11 State of the Union Why Local Why Now]]).
- **Always-on agents**: reasoning and agent workloads generate tokens continuously, so per-token pricing hurts and owned hardware plateaus the cost ([[2026-07-11 State of the Union Why Local Why Now]]).
- **Data for specialization**: owning the stack lets a company collect its employees' agent traces and feedback to train smaller specialized models later, and do continual learning on its own hardware (Ahmad Osman) ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Continual Learning]].
- **Training on the same GPUs**: owning the serving capacity lets a company run nightly training on it while employees are not using agents ("At night, employees are not using them as much, and you can use that capacity for training instead") ([[Will Brown]], [[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Continual Learning]]. Inference: this favours dedicated or owned GPUs over per-token APIs, where idle capacity is not yours to reuse.
- Frontier stays for exceptions: Revolut keeps Claude Code and Codex with frontier models for "some tasks gpt/claude do best" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Model Routing]].

## Deployment models

- **Dedicated GPUs at an inference provider**: Revolut's "self-hosting" is 56 B200 GPUs on [[Together AI]]'s Dedicated Model Inference, with Together's analytics API as the metrics source ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- **Mixed fleets behind a gateway**: Uber's [[Model Gateway]] serves frontier and open-source models "hosted by Uber or vendors" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Serving stacks (vLLM, SGLang, TensorRT-LLM, llama.cpp, Ollama): no ingested source compares them on throughput yet; one recommends llama.cpp for correctness ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). [[Liquid AI]] benchmarks its small models on SGLang (GPU) and llama.cpp (CPU) ([[2026-04-29 Training Frontier Small Models]]).
- **On the user's device instead of a server**: see [[Local Inference]].
- **Desk-side and homelab**: Ahmad Osman counts a DGX Station serving a mid-sized business, homelab GPUs and DGX B300 clusters as one continuum with one problem: extract the most value from fixed hardware under budget ([[2026-07-11 State of the Union Why Local Why Now]]). See [[NVIDIA]] and [[Local Inference#Desk-side hardware]].
- vLLM is the inference back end [[EXO Labs]] used for its 10x DGX Spark speedup ([[2026-07-11 State of the Union Why Local Why Now]]).

- llama.cpp and llama-server are "probably the most bugfree system" for a new open model, downloaded from Hugging Face (or Unsloth Studio), per [[Daniel Han]] (July 2026) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Inference: his criterion is correctness, not throughput at scale.
- Day-one adoption: enterprises typically wait about a week after a model release for launch bugs to be fixed; Han argues against waiting because bugs only surface at scale ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Open-Weight Models#Evaluating open models]].

## Hardware and sizing

- Revolut: GLM 5.3 (about 800B parameters) for 2,000 engineers on 56 NVIDIA B200 GPUs, unchanged from April to August 2026 while demand grew ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Inference: that is about 36 engineers per B200; no source yet gives a sizing formula.

- Serving-cost architecture in open models (Google, Gemma 4): grouped-query attention with 8 queries per KV head on the full-context global layers (2 on sliding-window local layers, 5:1 local to global) to cut memory at 256K context, and a 26B MoE with about 4B active parameters (128 experts, 8 routed plus a shared expert). Target hardware on the slide: 31B on a V100 32GB, 26B on a MacBook or cloud; Ollama has day-zero support for local and high-concurrency serving (vendor; no memory or throughput figures given) ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- Small models on GPU (vendor-reported, GPU type not stated, [[Liquid AI]], SGLang, 1,024 input / 256 output tokens): LFM2.5-350M reaches about 40K output tokens/s at 4,096 concurrent requests, against about 17K for Qwen3.5-0.8B and 22K for Gemma 3 1B IT ([[2026-04-29 Training Frontier Small Models]]). Inference: for narrow, high-volume tasks a small model would need far fewer GPUs than an 800B model; no source compares them on the same workload. See [[Small Language Models]].

- Heterogeneous serving: NVIDIA Dynamo with GPUs for prefill and attention and LPUs (Groq) for decode and MLP/MoE layers, pipelined; Han sees this as the opposite approach to megakernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].

## Latency and throughput targets

Revolut's "metrics that matter for happy engineers" (self-reported, coding agents) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]):

| Metric | Target | Why |
|---|---|---|
| Time to first token | < 3 s | above 5 s, complaints arrive on Slack |
| Tokens per second | > 200 | enough, since engineers run tasks in parallel and do not watch the thinking stream |
| Off-peak TPS | ~800 | after 5 p.m., when GPUs are idle |

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]

- Demand is measured in requests per second; RPS is "the bottleneck for your latency for your GPUs", and TTFT is what Revolut optimizes ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Tuning parameters

"If you just get GPUs and upload weights ... you're going to get terrible performance." Revolut's rule is "resist scaling, tune first": on the same 56 B200s, TTFT went from 14.26 s (TP8 migration) to 1.68 s (TP8 stable) while RPS rose from 3.38 to 5.95 (TP4 baseline before that: 4.21 RPS, 6.99 s) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]

| Parameter | Revolut's guidance |
|---|---|
| Context length | "long context is a scam": serve 256k, not 1M; long context costs KV cache for little gain |
| Quantization | on Blackwell, nothing above FP4; NVFP4 best; ~40% smaller GPU footprint than FP8 with "zero loss" (claimed). See [[Quantization]] |
| Tensor parallelism | GLM fits on TP4, but TP8 leaves enough KV cache for a large workload |
| Cache hit rate | above 90% for coding tasks; sticky sessions help. See [[Prompt Caching]] |
| Advanced | speculative decoding, prefill/decode (PD) disaggregation |

Source for the table: [[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]].

- Speculative decoding is moving fast: Alex Cheema counted about three breakthroughs in one week of July 2026, from DeepSeek and from Modal with the SGLang team (DFlash draft models for Qwen models, name inferred from captions) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Data-center defaults do not transfer: on the DGX Spark the kernels were fine but the configuration was tuned for the data center; re-tuning it, plus quantization, gave about 10x (self-reported) ([[2026-07-11 State of the Union Why Local Why Now]]).

- The same knobs serve RL: Prime Intellect's RL inference uses wide expert parallelism across nodes for big MoEs, disaggregated prefill, FP8 and KV offloading; "you can throw all the inference bells and whistles that people would do for normal serving into your RL stack" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#Asynchronous RL]].
- Multi-tenant LoRA serving: one copy of the base weights and one KV pool serve many hot-swapped LoRA adapters, which is how per-token pricing works without reserving GPUs per customer ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Fine-Tuning]].

- Speculative decoding keeps improving in software: DeepSeek's DSpark (confidence-scheduled speculative decoding with semi-autoregressive generation) reports +51% to +400% throughput over MTP on V4 Flash and Pro and "works on other OSS models"; its table also compares Eagle3 and DFlash drafters on Qwen3 and Gemma4 targets (vendor-reported slide) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]

- Throughput is not accuracy: on OpenRouter, providers of the same open model differ by up to about 14 points (GLM 5.2 τ²-Bench Airline 76.4% vs 62.4%) while competing on 20-120 tok/s; "most inference providers are throughput maxing but they are accuracy minimizing". Run your own accuracy check when choosing a provider or serving config ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]

## Production setup

- Text-only models: route images elsewhere (a local router sending vision to a Gemini Flash model) rather than give up the smarter text model ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Model Routing]].
- Expose endpoints as an OpenAI-compatible API with the [[Responses API]], so existing harnesses ([[OpenCode]], [[Claude Code]], [[Codex]]) can use them ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

## Compliance and governance

Revolut (EU-regulated bank) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]):

- Coding agents count as "productivity use cases with humans in the loop", which need less regulatory audit than autonomous agents; a sandbox with approval rules is what proves the human is in the loop ([[Agent Sandboxing]], [[Human-in-the-Loop]]).
- Data privacy: zero data retention at the provider, processing only in the US, EU, UK or Israel.
- OpenTelemetry logs for investigations and audits.

![[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]

## Related Ideas

- [[Open-Weight Models]]: what gets self-hosted.
- [[Local Inference]]: the on-device end of self-hosting, where the model ships inside the app ([[LiteRT-LM]]) or comes with the OS (Gemini Nano via AICore) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- [[Token Efficiency]]: self-hosting changes the cost question from tokens per task to GPU utilization (Inference).
- [[Model Gateway]]: the layer that puts self-hosted and frontier endpoints behind one API.
- [[Factory Metrics]]: Revolut's lead-time chart is one of the few company-wide before/after numbers.

## Open Questions

- Only one first-hand case so far, all numbers self-reported and presented with the GPU vendor. How Revolut's $0.30 per M tokens is computed is not shown.
- Which serving engine runs under Together's dedicated inference, and which knobs Revolut set itself, is not said ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Context length: Revolut serves 256K ("long context is a scam") ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Han suggests compacting at about 600K at most on 1M-context models ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Both say full windows degrade; they differ on where to cut. See [[Context Rot]].
- Han's provider-accuracy chart covers shared OpenRouter endpoints, not dedicated deployments like Revolut's; whether dedicated deployments drift the same way is not measured.
