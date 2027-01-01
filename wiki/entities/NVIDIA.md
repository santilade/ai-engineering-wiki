---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-49-20.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]"]
related: ["[[2026-07-11 State of the Union Why Local Why Now]]", "[[EXO Labs]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Hermes Agent]]", "[[Revolut]]", "[[OpenClaw]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-04-17 State of the Claw]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[GPU Kernels]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Baseten]]", "[[Philip Kiely]]", "[[Speculative Decoding]]", "[[Fine-Tuning]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Inference Engines]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Prefill-Decode Disaggregation]]", "[[CoreWeave]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Alex Cheema]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[Guardrail Classifiers]]", "[[Hugging Face]]", "[[Z.ai]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, software-factories, gpu, hardware, company]
aliases: [Nvidia, DGX Spark, DGX Station, Nemotron, Nemotron 3 Ultra, Brev, NVIDIA Brev, NeMo RL, NeMo Gym, NVIDIA Model Optimizer, Model Optimizer, NemoGuard]
---

GPU maker whose hardware runs most self-hosted inference in the wiki, from B200s in data centers to the DGX Spark and DGX Station on a desk. It also publishes the Nemotron open models and runs Brev, a service for getting a GPU. NVIDIA hosted the Local AI Summit at AI Engineer in July 2026 ([[2026-07-11 State of the Union Why Local Why Now]]).

## Details

### Desk hardware

- **DGX Spark**: same Grace Blackwell architecture as NVIDIA's data-center systems, so data-center kernels already run well on it; the tuning and configuration defaults target the data center, though, and must be adjusted for the Spark ([[2026-07-11 State of the Union Why Local Why Now]]).
  - [[EXO Labs]] got about 10x over NVIDIA's existing Spark playbook (which used [[Hermes Agent]]) in about three weeks in an NVIDIA conference room, using vLLM and quantized models; "we didn't solve any new computer science" (self-reported, no benchmark numbers given) ([[2026-07-11 State of the Union Why Local Why Now]]).
  - Four Sparks run Nemotron 3 Ultra (550B parameters) at 30 tokens/s (summit demo) ([[2026-07-11 State of the Union Why Local Why Now]]).
  - A Mac Studio or a Spark can run DeepSeek V3-class sparse models "at decent performance" ([[Alex Cheema]]) ([[2026-07-11 State of the Union Why Local Why Now]]).
  - Sold mostly through OEMs (NVIDIA made an exception with a Founders Edition); EXO's is an ASUS build at about $4,000. With 273 GB/s and about four times a MacBook's compute, EXO uses it for prefill next to a Mac for decode ([[2026-05-26 Run Frontier AI at Home]]). See [[Prefill-Decode Disaggregation]].
- **DGX Station**: a desk-side machine that ran GLM 5.2 at the summit; [[Ahmad Osman]] pictures one serving a mid-sized business centrally ([[2026-07-11 State of the Union Why Local Why Now]]).
- Data-center scale in the wiki: [[Revolut]] serves GLM 5.3 on 56 B200 GPUs ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Ahmad Osman mentions DGX B300 clusters ([[2026-07-11 State of the Union Why Local Why Now]]).
- **RTX Spark and RTX PRO 6000** ([[Ahmad Osman]], November 2026): Osmantic co-launched an inference engine for the RTX Spark with NVIDIA; Qwen3.8-Flash-Next ran on an RTX Spark laptop at 60-72 tok/s decode (self-reported). In his runs the RTX PRO 6000 (96 GB, about 1,792 GB/s) leads every desk-side machine, and he recommends NVIDIA and CUDA unless you have time to optimize other hardware; the RTX PRO 6000's Blackwell differs from the B200/B300's ([[2026-11-21 What Runs Where Local AI in Production]]).
- DGX Spark specs (NVIDIA slide, April 2026): GB10 Grace Blackwell superchip, FP4 "up to 1 petaFLOP", 20-core Arm CPU, NVLink C2C at about 5x PCIe, 128 GB coherent LPDDR5x unified memory; NVIDIA DevRel benchmarked 1.5B to 14B models on it with vLLM and pitches it for steady-state, privacy-sensitive and prototyping work, scaling to cloud later ([[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]).

### Nemotron

- NVIDIA's open model family, released with data, weights and training recipes all open, "so that it is a model that ... you can safely use and customize"; the moderator gives this as NVIDIA's answer to why fine-tuning as a service has not taken off ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Open-Weight Models]] and [[Fine-Tuning]].

- Chris Alexiuk (senior product research engineer on Nemotron, July 2026): AI "should be open, open as in weights, data, training methodology, training frameworks"; NVIDIA releases datasets and RL environments with the models; the mantra "faster models are smarter models" drives design choices toward speed, so models run well on hardware outside data centers ([[2026-08-07 Local Models Trust Control Optimization]]).
- Designed to work as well as possible across many harnesses, which Alexiuk argues leaves capability for teams to recover by post-training on their own; NeMo RL and NeMo Gym are NVIDIA's training and environment tools ([[2026-08-07 Local Models Trust Control Optimization]]).
- Nemotron (like [[Arcee AI]]'s Trinity) adopted the OpenMDW license, which explicitly permits training on outputs; NVIDIA helped Arcee pretrain and leads a Nemotron coalition that [[Prime Intellect]] supports ([[2026-08-07 Local Models Trust Control Optimization]]).

- Nemotron releases ship an NVFP4 checkpoint each time; NVIDIA Model Optimizer publishes quantized checkpoints on the Hugging Face Hub, targeting under 1% accuracy loss at FP4 (vendor target), with PTQ for models above about 20B and quantization-aware distillation below (Asma Beevi; moderator Chris Alexiuk works on Nemotron) ([[2026-08-07 Compression at the Edge]]). See [[Quantization#Number formats and hardware]].

### Brev

- Makes it "really easy to get a GPU"; it now treats agents as "a first class audience" because agents increasingly grab GPUs directly ([[2026-07-11 State of the Union Why Local Why Now]]).

### Swarming

- Jensen Huang's term for the whole company mobilizing around one problem; for the Spark work, experts from the Nemotron, data-center and vLLM teams (including "a vLLM for Spark team") rotated through EXO's room all day ([[2026-07-11 State of the Union Why Local Why Now]]).

### Positions

- "It's going to be a multimodel world" (Nader Khalil, moderator, NVIDIA) ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Model Routing]].
- Other mentions: NemoClaw, NVIDIA's sandboxing plugin for [[OpenClaw]] ([[2026-04-17 State of the Claw]]).

- Where GPU speed came from (slide in [[Daniel Han]]'s July 2026 seminar): single-chip inference speed-up of about 1000x in 10 years splits into number representation FP32 → FP4 32x, tensor cores (HMMA) 12.5x, 28 nm → 4 nm 3x, 2:4 sparsity 2x, die size 2x; an inference chip prototype at 96 TOPS/W vs 20 for B200 (int4, 5 nm) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Han concludes hardware gains are nearly exhausted. See [[GPU Kernels]].
- Dynamo (as shown on the slide): heterogeneous serving with GPUs for prefill and attention and LPUs or ASICs for decode and MLP/MoE; Han says NVIDIA "acquired Groq or something", unconfirmed in the wiki ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

- Carter Abdallah (NVIDIA) moderated the Local AI Summit's open-models panel; predictions there include a capable daily-work model on a MacBook within a year and computers sold with "agent operating systems", like a DGX Spark preloaded with Hermes (Alexiuk) ([[2026-08-07 Local Models Trust Control Optimization]]).

### Data-center serving (Baseten view)

- [[Baseten]] (July 2026) uses NCCL and Dynamo for KV sharing and offloading, runs weights in NVFP4 on Blackwell (B200), and expects Rubin's NVFP4 performance to be "fantastic"; [[Philip Kiely]]'s three hardware cycles: Ampere (FP16), Hopper (FP8, 70B to 671B models), Blackwell (NVFP4, 1T-parameter LLMs) ([[2026-09-19 What's New in Inference Engineering]]).
- TensorRT-LLM is NVIDIA's inference engine, optimized down to the hardware; Clarifai's gpt-oss-120B benchmark (as shown in a June 2026 workshop) gives it the highest raw throughput and lowest TTFT on NVIDIA GPUs "at the cost of a long build, NVIDIA-only"; Dynamo is listed among newer engines for agentic session routing ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[Inference Engines]].

- NemoGuard: `nvidia/llama-3.1-nemoguard-8b-content-safety` serves as a self-hosted input guardrail in deepset's sovereign agent example (May 2026) ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).

## Relationships

- Works with [[EXO Labs]] on local inference on the DGX Spark.
- Hardware under [[Self-Hosted Inference]] and [[Local Inference]].
- See also: [[Hugging Face]], [[Z.ai]].

## Open Questions

- All Spark numbers are vendor and partner claims from NVIDIA's own summit, with no published benchmark.
