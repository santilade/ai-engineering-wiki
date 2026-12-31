---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-04-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-10-16.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-06-06.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-02-38.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]"]
related: ["[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[David Abitbol]]", "[[Together AI]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Model Routing]]", "[[Model Gateway]]", "[[Token Efficiency]]", "[[Factory Metrics]]", "[[Agent Sandboxing]]", "[[Human-in-the-Loop]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Liquid AI]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Continual Learning]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Prime Intellect]]", "[[prime-rl]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[GPU Kernels]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[Baseten]]", "[[Philip Kiely]]", "[[Context Compaction]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[Byung-Gon Chun]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[Long Context]]", "[[MiniMax]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Superlinked]]", "[[Filip Makraduli]]", "[[GPU Kernels]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[Responses API]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, cost, gpu, evals]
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

- **Cost you can forecast** (Lucas Atkins, [[Arcee AI]], July 2026): "make your CFO trust you by knowing exactly how much something's going to cost all the time"; companies with huge token bills are cutting Opus use after burning budgets "in a couple months", because per-token prices fell (GPT-4 to GPT-5.5) while tokens per session grew "exponentially"; owning the model also removes exposure to pricier successors and deprecations ([[2026-08-07 Local Models Trust Control Optimization]]).
- **Guaranteed access**: after Anthropic restricted [[Fable]], many enterprises moved to open models they could always run ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Open-Weight Models#Open versus frontier]].
- **Owning the traces**: with your own model you can keep and train on every trace, which closed providers' terms of service forbid for their outputs ([[2026-08-07 Local Models Trust Control Optimization]]). See [[Data Flywheel]].
- **Where it runs** (panel view): open and owned models as "the Linux layer" already running enterprises through hyperscalers, neoclouds and providers like Fireworks, [[Together AI]] and [[Baseten]], with ChatGPT-style subscriptions as the Mac for individual everyday tasks ([[2026-08-07 Local Models Trust Control Optimization]]).
- **Control over kernels and weights** ([[Filip Makraduli]], [[Superlinked]], July 2026): a research change such as FlashNorm needs its own kernels and a modified checkpoint, and "a rented endpoint never lets you swap them"; "it's much more difficult to do this at a rented endpoint where you don't own the inference" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[GPU Kernels#FlashNorm and RMSNorm]]. His slide backs cost, control and portability with second-hand figures: Intercom cutting about $250K a month by replacing GPT with a fine-tuned 14B Qwen for one Fin AI pipeline task (Fergal Reid, 2026), the Italian DPA's block of DeepSeek on 30 January 2025, and 73% of enterprises running hybrid cloud across providers (Flexera 2026, N=753) ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

- Token costs to hardware costs ([[Vivek Trivedy]], [[LangChain]], July 2026): after fine-tuning, "for like very high inference workloads, we find it to be way cheaper just to like run a cluster": unlimited inference, no per-token budgeting, and the cluster can be spun down when not needed (vendor view; LangChain sells fine-tuning of open models) ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).

## Deployment models

- **Dedicated GPUs at an inference provider**: Revolut's "self-hosting" is 56 B200 GPUs on [[Together AI]]'s Dedicated Model Inference, with Together's analytics API as the metrics source ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- **Mixed fleets behind a gateway**: Uber's [[Model Gateway]] serves frontier and open-source models "hosted by Uber or vendors" ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Serving stacks (vLLM, SGLang, TensorRT-LLM, llama.cpp, Ollama): no ingested source compares them across workloads yet; the one data point is Baseten's chart with vLLM's DFlash at 596 TPS vs Baseten's at 654 (vendor-reported) ([[2026-09-19 What's New in Inference Engineering]]); one recommends llama.cpp for correctness ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). [[Liquid AI]] benchmarks its small models on SGLang (GPU) and llama.cpp (CPU) ([[2026-04-29 Training Frontier Small Models]]).
- **On the user's device instead of a server**: see [[Local Inference]].
- **Desk-side and homelab**: Ahmad Osman counts a DGX Station serving a mid-sized business, homelab GPUs and DGX B300 clusters as one continuum with one problem: extract the most value from fixed hardware under budget ([[2026-07-11 State of the Union Why Local Why Now]]). See [[NVIDIA]] and [[Local Inference#Desk-side hardware]].
- vLLM is the inference back end [[EXO Labs]] used for its 10x DGX Spark speedup ([[2026-07-11 State of the Union Why Local Why Now]]).

- llama.cpp and llama-server are "probably the most bugfree system" for a new open model, downloaded from Hugging Face (or Unsloth Studio), per [[Daniel Han]] (July 2026) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Inference: his criterion is correctness, not throughput at scale.
- Day-one adoption: enterprises typically wait about a week after a model release for launch bugs to be fixed; Han argues against waiting because bugs only surface at scale ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Open-Weight Models#Evaluating open models]].

- **Same stack, three ways** ([[FriendliAI]], July 2026): a serverless model API, dedicated endpoints with guaranteed SLAs, and BYOG ("bring your own GPU"), which runs the provider's inference stack on your own infrastructure ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Inference: BYOG is a middle path between renting dedicated GPUs (Revolut on Together) and building a serving stack yourself.
- **Open-source cluster for many small models** ([[Superlinked]]'s SIE, vendor pitch, July 2026): one Apache-2.0 cluster serving 85+ bundled models (embedding, reranking, OCR, safety, small LLMs) plus any Hugging Face checkpoint, behind a gateway and a NATS JetStream queue; PyTorch and SGLang workers each with a sidecar batcher that pulls from a shared pool; Helm and Terraform for EKS/GKE/AWS/GCP/Azure and weight snapshots for air-gapped installs ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- **The flag hunt**: vLLM, SGLang and TEI need per-model, per-GPU flags (`--max-num-batched-tokens`, `--gpu-memory-utilization`, `--kv-cache-dtype`, `--attn-implementation`, `--max-model-len`, `--tensor-parallel-size`); SIE ships a tuned YAML per model instead. Its slide cites vLLM issue #27479, where Qwen3-Embedding reserves about 80% of GPU memory while GPU utilization stays below 40% during embedding ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). Compare Revolut's "you're going to get terrible performance" with default settings ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-14-48.jpg]]

## Hardware and sizing

- Revolut: GLM 5.3 (about 800B parameters) for 2,000 engineers on 56 NVIDIA B200 GPUs, unchanged from April to August 2026 while demand grew ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Inference: that is about 36 engineers per B200; no source yet gives a sizing formula.

- Serving-cost architecture in open models (Google, Gemma 4): grouped-query attention with 8 queries per KV head on the full-context global layers (2 on sliding-window local layers, 5:1 local to global) to cut memory at 256K context, and a 26B MoE with about 4B active parameters (128 experts, 8 routed plus a shared expert). Target hardware on the slide: 31B on a V100 32GB, 26B on a MacBook or cloud; Ollama has day-zero support for local and high-concurrency serving (vendor; no memory or throughput figures given) ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- Small models on GPU (vendor-reported, GPU type not stated, [[Liquid AI]], SGLang, 1,024 input / 256 output tokens): LFM2.5-350M reaches about 40K output tokens/s at 4,096 concurrent requests, against about 17K for Qwen3.5-0.8B and 22K for Gemma 3 1B IT ([[2026-04-29 Training Frontier Small Models]]). Inference: for narrow, high-volume tasks a small model would need far fewer GPUs than an 800B model; no source compares them on the same workload. See [[Small Language Models]].

- Heterogeneous serving: NVIDIA Dynamo with GPUs for prefill and attention and LPUs (Groq) for decode and MLP/MoE layers, pipelined; Han sees this as the opposite approach to megakernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].
- **Packing many models on few GPUs** (illustrative, vendor slide): one model per GPU gives five always-on GPUs at 21% average utilization for five bursty models; an LRU residency scheduler packs them onto two GPUs (three slots each) with a 75% warm-start hit rate. A shared queue instead of per-worker routing fills batches, 89% vs 51% GPU efficiency, "1.8x the throughput per GPU at the same latency" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[Small Language Models]]. Inference: utilization, not raw TPS, is the cost lever for fleets of small models with uneven traffic; the figures are not measurements.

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
| Context length | "long context is a scam": serve 256k, not 1M; long context costs KV cache for little gain (contested by MiniMax; see [[Long Context]]) |
| Quantization | on Blackwell, nothing above FP4; NVFP4 best; ~40% smaller GPU footprint than FP8 with "zero loss" (claimed). See [[Quantization]] |
| Tensor parallelism | GLM fits on TP4, but TP8 leaves enough KV cache for a large workload |
| Cache hit rate | above 90% for coding tasks; sticky sessions help. See [[Prompt Caching]] |
| Advanced | speculative decoding, prefill/decode (PD) disaggregation |

Source for the table: [[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]].

- Speculative decoding is moving fast (see [[Speculative Decoding]]): Alex Cheema counted about three breakthroughs in one week of July 2026, from DeepSeek and from Modal with the SGLang team (DFlash draft models for Qwen models, name inferred from captions) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Data-center defaults do not transfer: on the DGX Spark the kernels were fine but the configuration was tuned for the data center; re-tuning it, plus quantization, gave about 10x (self-reported) ([[2026-07-11 State of the Union Why Local Why Now]]).

- The same knobs serve RL: Prime Intellect's RL inference uses wide expert parallelism across nodes for big MoEs, disaggregated prefill, FP8 and KV offloading; "you can throw all the inference bells and whistles that people would do for normal serving into your RL stack" ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training#Asynchronous RL]].
- Multi-tenant LoRA serving: one copy of the base weights and one KV pool serve many hot-swapped LoRA adapters, which is how per-token pricing works without reserving GPUs per customer ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Fine-Tuning]].

- Speculative decoding keeps improving in software: DeepSeek's DSpark (confidence-scheduled speculative decoding with semi-autoregressive generation) reports +51% to +400% throughput over MTP on V4 Flash and Pro and "works on other OSS models"; its table also compares Eagle3 and DFlash drafters on Qwen3 and Gemma4 targets (vendor-reported slide) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-39-50.jpg]]

- Throughput is not accuracy: on OpenRouter, providers of the same open model differ by up to about 14 points (GLM 5.2 τ²-Bench Airline 76.4% vs 62.4%) while competing on 20-120 tok/s; "most inference providers are throughput maxing but they are accuracy minimizing". Run your own accuracy check when choosing a provider or serving config ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-54-38.jpg]]

## Inference engineering techniques

[[Philip Kiely]] ([[Baseten]], July 2026) groups what teams reach for to "make X model faster" into a big three, and splits the field by batch size ([[2026-09-19 What's New in Inference Engineering]]):

| Technique | Improves | How |
|---|---|---|
| [[Quantization]] | TTFT and TPS | lower numerical precision of weights and calculations |
| Caching ([[Prompt Caching]]) | TTFT and system throughput | skip prefill for shared prefixes |
| [[Speculative Decoding]] | user-facing TPS | generate and validate low-cost draft tokens |

- **Local vs data center**: local (batch size 1) is "get it working, then make it less dumb" with quantization, distillation, pruning and heterogeneous GPU parallelism; data center (batch size N) is "day zero, get the build of [vLLM] up", then "make it less slow" with KV-aware routing, speculation, disaggregation and homogeneous parallelism ([[2026-09-19 What's New in Inference Engineering]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-02-38.jpg]]

- **Weights quantized, KV cache managed**: Baseten keeps NVFP4 weights and rejects TurboQuant's 4-bit KV cache for production (it "cuts TPS by >50%" on Blackwell); instead it moves the cache around with KV-aware routing, offloading to CPU memory and KV sharing over NCCL and NVIDIA Dynamo ([[2026-09-19 What's New in Inference Engineering]]). See [[Quantization#KV cache quantization (TurboQuant)]].
- **Speculation in production**: DFlash (a diffusion drafter) at 654 mean TPS vs 457 for EAGLE and 215 without speculation on one B200 with Qwen3 8B (vendor-reported), plus continuous speculator retraining on live traffic for 20% to 2x higher acceptance ([[2026-09-19 What's New in Inference Engineering]]). See [[Speculative Decoding]].
- **Training for inference**: "many optimizations for inference come from a dedicated training process" (trained speculators, learned KV compaction such as Baseten's STILL), so the training-to-inference handoff blurs; faster inference gives more data, which trains a better model ([[2026-09-19 What's New in Inference Engineering]]). See [[Context Compaction]], [[Data Flywheel]]. Inference: a team that only downloads weights and serves them leaves these gains to its provider.
- **Where to focus in H2 2026** (Kiely's opinion): get really good at NVFP4 (QAT, calibration, techniques borrowed from local inference) ahead of Rubin; PD disaggregation ("really excellent early gains") and moving KV data across the system; models trained with awareness of the inference system ([[2026-09-19 What's New in Inference Engineering]]).
- Hardware cycles take time to exploit: Ampere (FP16, Whisper/SDXL/Llama/BERT), Hopper (70B to 671B models, FP8), Blackwell (1T-parameter LLMs with NVFP4); each time the software stack lags the chips ([[2026-09-19 What's New in Inference Engineering]]). See [[NVIDIA]].

## Agentic workloads

[[Byung-Gon Chun]] ([[FriendliAI]], July 2026) argues that agent traffic is a different serving problem from chat. "The user does not really care about the latency of one individual request. The user cares about when the whole task is completed" ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

| Property of agent traffic | What it means for serving |
|---|---|
| Context accumulates and grows | consecutive steps share a huge prefix; recomputing it wastes compute |
| Non-model work is interleaved | tool execution leaves gaps between LLM calls; sub-agents fan out in parallel |
| Number of calls is input-dependent | "you can't really plan around a fixed request rate" |
| Real metric is end-to-end task latency | optimize the task, not the single request |

Source for the table: ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-02.jpg]]

- Workload shape (FriendliAI's internal coding-agent runs with GLM-5.2): prompts peak around 50k to 100k tokens with a tail past 600k, while completions are almost all under about 2k (read from the slide) ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Inference: agent serving is prefill-heavy, which is why caching, KV capacity and routing dominate the pillars below.
- One deep-research-style task (Claude Code with GLM-5.2) ran "tens-hundreds" of inferences over "minutes-hours" of wall-clock time with a growing context ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Long-Running Agents]].
- FriendliAI's four pillars are prefix caching, KV cache management (hierarchical GPU, host and disk tiers, distributed across replicas), cache-aware routing and agent-aware optimization (scheduling, preemption, speculative prefill and eviction informed by the agent program) ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Prompt Caching#Serving-side KV cache for agents]].
- Fits Revolut's metrics: Revolut targets TTFT under 3 s but accepts 200 TPS because engineers "run tasks in parallel and check in when the task is done" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Inference: that is the same task-level view. TTFT still counts because each step's prefill sits on the task's critical path.
- Open model on a provider versus a frontier API (vendor-reported, one run): a coding agent built the same tower-defense game with GLM-5.2 on FriendliAI for $0.269 (259,332 tokens) and with Opus 4.8 for $1.523 (407,296 tokens), 5.6x cheaper ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Open-Weight Models#Open versus frontier]].
- Provider choice for the same model matters: a GLM-5.2 [[Kilo Code]] task took 1m 47s on FriendliAI while an unnamed provider was still running. Kilo's own split test of GLM-5 found FriendliAI "consistently seven times faster with a significantly lower error rate" than other providers and direct Z.ai usage. Both are vendor-reported ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Compare Han's finding that providers of one open model differ in accuracy ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Context length

- The served context length is a cost decision as well as a quality one. Revolut caps GLM at 256k because 1M "costs KV cache, little gain" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). [[MiniMax]] built M3 (about 400B total, 20B active parameters, June 2026) around a "functional" 1M context, arguing that agents' tool responses and multi-round work overflow short windows ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- MiniMax Sparse Attention: an index branch selects the context blocks that matter, and a sparse branch computes attention only over them. Thomas Wolf credits it, with the small active size, for M3's low cost; no memory or throughput figures are given ([[2026-09-04 Why AI Agents Need Million-Token Context]]). See [[Long Context#Architectures for long context]].
- Inference: for a self-hosting team, whether 1M is worth serving depends on the attention architecture of the model and on how much KV cache each long session holds. Neither source measures it.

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
- Conflict on long context: MiniMax argues agents need a working 1M-token context and built M3's sparse attention for it ([[2026-09-04 Why AI Agents Need Million-Token Context]]), the opposite of Revolut's "long context is a scam" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). The claims may concern different things (a sparse-attention model's capability vs serving a dense model's KV cache); neither shows evals. See [[Long Context#Open Questions]].
- Quantization quality at FP4: Revolut claims "zero loss" from FP8 to FP4 on Blackwell ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Kiely treats NVFP4 as something teams still need to "get really good at" with QAT and calibration ([[2026-09-19 What's New in Inference Engineering]]). Not a direct conflict; neither shows evals.
- Agent-aware serving is so far one vendor's claim. No source measures how much prefix caching, cache-aware routing or agent-aware scheduling each contributes to end-to-end task latency, or compares FriendliAI's routing with Baseten's KV-aware routing ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Han's provider-accuracy chart covers shared OpenRouter endpoints, not dedicated deployments like Revolut's; whether dedicated deployments drift the same way is not measured.
- Multi-model serving: SIE's GPU-efficiency and utilization figures (51% vs 89%, 21% vs 75%) are labelled illustrative, and no ingested source benchmarks a shared-queue engine against vLLM, SGLang or TEI on the same workload ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
