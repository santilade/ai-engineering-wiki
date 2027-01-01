---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-28.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]"]
related: ["[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[Self-Hosted Inference]]", "[[Quantization]]", "[[Liquid AI]]", "[[Open-Weight Models]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[FunctionGemma]]", "[[Google AI Edge Gallery]]", "[[Cormac Brick]]", "[[Gemini]]", "[[Fine-Tuning]]", "[[Agent Skills]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Model Routing]]", "[[Continual Learning]]", "[[Harness Engineering]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Philip Kiely]]", "[[Baseten]]", "[[Long Context]]", "[[Speculative Decoding]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Alex Cheema]]", "[[Prefill-Decode Disaggregation]]", "[[Inference Economics]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[Ollama]]", "[[Hugging Face]]", "[[AI Sovereignty]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[Inference Engines]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, on-device, inference]
aliases: [On-Device Inference, Edge Inference, Local Models, On-Device AI, Edge AI]
---

Running a model on the user's own device (phone, laptop, car, workstation) rather than on a server. It trades model size for no network dependency, low latency and data that never leaves the device ([[2026-04-29 Training Frontier Small Models]]). Server-side self-hosting is on [[Self-Hosted Inference]]. A July 2026 panel stretches "local" to any hardware you control end to end, including desk-side machines such as [[NVIDIA]]'s DGX Spark and DGX Station, on-premises servers, colocated or rented clusters ([[2026-07-11 State of the Union Why Local Why Now]]); this page keeps the device and desk end and leaves server fleets to Self-Hosted Inference.

## Why local

- No reliable connection (in-car deployment), latency-sensitive workloads ("small models running locally are always going to be better"), and privacy in regulated settings such as finance or health care ([[2026-04-29 Training Frontier Small Models]]).
- Google's list: latency, privacy, offline use, reliability and savings ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Google's examples: live voice translation on Pixel (cloud latency too high), private assistance in messaging apps, and laptop users moving some agentic-workflow tokens to a small local model to save cost ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Always-on agents (July 2026 panel): reasoning models generate long runs of thinking tokens and agents run continuously, so "suddenly costs matter"; on owned hardware cost plateaus, and personal or enterprise data (health records, home camera footage, company IP) "sits in that room" ([[2026-07-11 State of the Union Why Local Why Now]]).
- Sovereignty: enterprises want to switch models, pin an exact model version and choose when to update, and not be "rugpulled ... because of some safety risk or whatever" or "told what they can do" by a frontier lab ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Self-Hosted Inference#Why self-host]].
- Continual learning: [[Ahmad Osman]] argues per-business weight updates from employees' agent traces "need to happen locally", since frontier labs train on everyone's average feedback ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Continual Learning]].
- Constraint: device memory is fixed, so models stay small and knowledge capacity low ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models]].

- See [[AI Sovereignty]] for the pillars (data, model, infrastructure, operations) and the deployment spectrum from air-gapped to SaaS ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).

## System versus in-app models

- On a phone, an app developer has two options ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]):
  - **System GenAI**: a model preinstalled with the OS, such as Gemini Nano via AICore on Android (base models Gemma 4 E2B and E4B) or Apple Intelligence on iOS; most capable (2B-4B), highly optimized, and the app does not grow. Start here if it covers the use case.
  - **In-app GenAI**: a tiny model (100M-1B) shipped with the app or web page on [[LiteRT-LM]]; full customization and wider device reach, but "definitely more work", usually a fine-tune. See [[Fine-Tuning]].
- Memory layout for phones: Gemma 4 E2B/E4B store their per-layer embedding tables in flash instead of VRAM, since "VRAM is one of the largest constraints on on-device"; E2B thus runs on 2.3B effective of 5.1B total parameters ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- On-device agents: [[Google AI Edge Gallery]] runs agent skills on Gemma 4 with a prompt-only harness (skill descriptions in the prompt, `load skill` on demand, JavaScript UI in the app) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). See [[Agent Skills]].

## Runtimes

- llama.cpp with 4-bit quantization is the CPU benchmark setup Liquid AI uses ([[2026-04-29 Training Frontier Small Models]]). See [[Quantization]].
- [[LiteRT-LM]] (Google, open source): runs a single `.litertlm` file (weights plus tokenizer) on CPU, GPU or NPU across Android, iOS, Chrome and desktop, on top of LiteRT (formerly TensorFlow Lite, built into Android OS); export from Hugging Face with LiteRT-Torch (`litert-torch export_hf`, then `litert-lm run ... --backend gpu`) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- CPU and GPU share one artifact (JIT: XNNPACK kernels, ML Drift shader generation for OpenCL, WebGPU, Metal); NPUs need an ahead-of-time build per vendor (Qualcomm, MediaTek, Samsung/Pixel, OpenVINO), behind the same app API ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-44-32.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-01-36.jpg]]

- vLLM on the DGX Spark: [[EXO Labs]] used vLLM as the inference back end, plus quantized and re-tuned models, to get about 10x over NVIDIA's existing Spark playbook (self-reported, no benchmark numbers) ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[EXO Labs]] (exo) runs big models across several local machines: Llama 405B on two MacBooks, Nemotron 3 Ultra on four DGX Sparks ([[2026-07-11 State of the Union Why Local Why Now]]).
- ODS (Osmantic, open source): sets up a set of open-source tools and agents per hardware, end to end; on first run it downloads a 2B model to play with, then the next model that fits the device ([[2026-07-11 State of the Union Why Local Why Now]]).
- Other runtimes (Ollama, MLX...): not covered yet.
- MLX on Macs: [[EXO Labs]] converts each new model to MLX and runs it tensor-parallel over RDMA ("MLX RDMA") or pipelined ("MLX Ring"); a new architecture such as Gemma 4 takes real porting work ([[2026-05-26 Run Frontier AI at Home]]).

- Big models locally via dynamic GGUFs: [[Unsloth]] quantizes models such as DeepSeek and GLM so they run on local computers (1-bit DeepSeek-V3.1 192 GB instead of 671 GB; 1-bit GLM 5.2 86% smaller than 1.5 TB), and recommends llama.cpp / llama-server for running them (self-reported) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Quantization#Dynamic quantization]].

- [[Ollama]] (August 2026): rose by running large models on small machines through quantization; works with labs on model implementations before release and ships a tested default quant per model ([[2026-08-07 Compression at the Edge]]). This partly fills the "not covered yet" gap above; MLX is covered by EXO's entry.
- [[Hugging Face]] hired the llama.cpp team (Inference: from garbled captions) and is pushing llama.cpp toward phones ([[2026-08-07 Compression at the Edge]]).

## Hardware and measured speeds

Vendor-reported, llama.cpp, 4-bit, 2K-token input ([[2026-04-29 Training Frontier Small Models]]):

| Device | LFM2.5-350M prefill / decode tok/s, memory | Qwen3.5-0.8B | Gemma 3 1B IT |
|---|---|---|---|
| AMD Ryzen AI Max+ 395 | 2,991 / 313, 434 MB | 905 / 109, 726 MB | 1,451 / 113, 881 MB |
| Snapdragon 8 Gen 4 (Galaxy S25 Ultra) | 1,286 / 188, 425 MB | 471 / 74, 999 MB | 506 / 67, 1,409 MB |

![[raw/assets/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l/00-05-28.jpg]]

- Google, vendor-reported, runtime settings not stated: [[FunctionGemma]] (270M) on a Pixel 7 does 1,916 tokens/s prefill and 142 tokens/s decode; Apple FastVLM (500M) runs on a Qualcomm NPU through LiteRT ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor/00-13-36.jpg]]

- Gemma 4 E4B on [[LiteRT-LM]], vendor snapshot of 2026-04-08 (quantization and context not stated) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]):

| Device | Backend | Prefill tok/s | Decode tok/s |
|---|---|---|---|
| Samsung S26 Ultra | CPU / OpenCL | 195 / 1,293 | 17.7 / 22.1 |
| iPhone 17 Pro | CPU / Metal | 159 / 1,189 | 9.7 / 25.1 |
| Linux, RTX 4090 (CPU: Arm) | CPU / WebGPU | 82 / 7,260 | 17.5 / 91.2 |
| MacBook Pro M4 | CPU / WebGPU | 277 / 2,560 | 27.0 / 101.1 |
| Windows, Intel Raptor Lake + UHD 770 | CPU / WebGPU | 95 / 154 | 4.2 / 8.6 |
| Raspberry Pi 5 16GB | CPU | 51 | 3.2 |

![[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]

- Inference from the table: on phones the GPU raises prefill 6-7x but decode only 1.2-2.6x, consistent with decode being memory-bandwidth bound.
- Gemma 4 E2B (spoken): "thousands of tokens per second" on a high-end Android GPU and a MacBook, about 133 tok/s on a Raspberry Pi (probably prefill), faster on a Qualcomm IoT board's NPU ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Context: Gallery defaults to about 8K-12K tokens "just for performance reasons" ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

- Profile on the target device: Liquid chose its operators by measuring them on two target devices; on M4 Max CPU decode, short convolutions are the cheapest operator ([[2026-04-29 Training Frontier Small Models]]).

## Hardware that decides decode

[[Alex Cheema]] ([[EXO Labs]], April 2026) argues local inference is a decode problem: a single user cannot batch, so decode is memory-bound, and prefill matters less when the harness keeps the prompt cached ([[2026-05-26 Run Frontier AI at Home]]). Three numbers decide a device:

| Metric | Unit | What it sets |
|---|---|---|
| Memory capacity | GB | whether the model fits at all (from disk is "super slow") |
| Memory bandwidth | GB/s | decode speed |
| Energy per byte | J/GB | power draw and heat |

Source for the table: ([[2026-05-26 Run Frontier AI at Home]]).

- Phones fail on energy: about 10-15 Wh of battery against about 10-15 W during inference is about an hour, and EXO's test phones got too hot to hold ([[2026-05-26 Run Frontier AI at Home]]).
- Intelligence per joule (Stanford Hazy Research's "intelligence per watt"): task accuracy divided by energy, up 18.0x from April 2024 to August 2025 on state-of-the-art model-hardware pairs, 5.9x from hardware and 3.1x from models (slide) ([[2026-05-26 Run Frontier AI at Home]]).
- Mac versus GPU: a 512 GB Mac Studio has more than 10x an RTX 5090's 32 GB but about half its bandwidth (about 800 GB/s against 1.5-2 TB/s) and about 10x less compute. Macs suit sparse MoEs (high memory per unit of bandwidth); dense models want small, fast memory like an RTX. "You want both" ([[2026-05-26 Run Frontier AI at Home]]). See [[Prefill-Decode Disaggregation]].
- Local versus cloud will bifurcate: each use case hits diminishing returns past a threshold of intelligence (dictation, summarization, to-do lists), so most consumer work can run locally while a few tasks need data-center-scale compute ([[2026-05-26 Run Frontier AI at Home]]). See [[Small Language Models]].
- Batching need not stay a cloud-only advantage: multi-agent fan-out, search-based test-time scaling and per-user weights give a single user batch sizes above one ([[2026-05-26 Run Frontier AI at Home]]). See [[Inference Economics#Explanation]].

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/00-13-58.jpg]]

## Desk-side hardware

- **DGX Spark** ([[NVIDIA]]): the same Grace Blackwell architecture as the data center, so kernels "are already really good"; the tuning and configuration defaults target the data center and must be re-tuned for the Spark. "It is data center level hardware that literally can sit on your desk" (Alex Cheema) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Reported speeds, July 2026 (spoken, not benchmarked) ([[2026-07-11 State of the Union Why Local Why Now]]):

| Setup | Model | Speed |
|---|---|---|
| 2 MacBooks (exo, earlier) | Llama 405B (dense) | ~2 tok/s, "so it wasn't useful" |
| Mac Studio or DGX Spark | DeepSeek V3/R1 (sparse) | "decent performance ... comparable with ... the cloud" |
| 4 DGX Sparks | Nemotron 3 Ultra, 550B | 30 tok/s |
| DGX Station | GLM 5.2 ("Opus level") | not given |
| RTX 3090s (homelab) | Qwen 3.5, Qwen 3.6 27B | "excellent performance" |
| iPhone | Qwen 3.5 4B ("GPT-4o" quality) | not given |
| 4 Mac Studios, 512 GB each (exo, April 2026) | GLM 5.1, ~1T, 4-bit | "something like 20 tokens per second", ~$40,000 of hardware ([[2026-05-26 Run Frontier AI at Home]]) |
| 2 Mac Studios (exo, April 2026) | Qwen3.5-35B-A3B, 4-bit | 80.5 tok/s, 504 ms TTFT on screen ([[2026-05-26 Run Frontier AI at Home]]) |

- Lesson: "we already have the hardware"; the gains come from configuration and compression. Sparse models (DeepSeek V3) made big models usable on local hardware where dense Llama 405B was not ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Quantization]].
- **Measured on one DGX Spark** (NVIDIA DevRel, April 2026, self-reported, vLLM in an NVIDIA container): decode 61.73 tok/s at 1.5B, 20.19 tok/s for a 14B in NVFP4 and 8.40 tok/s for the same 14B unquantized; TTFT p50 0.03 s to 0.24 s, with NVFP4 cutting the 14B's TTFT 3.4x. "Memory capacity is not the same as the memory bandwidth": 128 GB fits large models, bandwidth sets speed ([[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]).

## Choosing the box (Osman, November 2026)

[[Ahmad Osman]] (Osmantic) asks three questions per workload: will it fit, will it be fast, will it serve ([[2026-11-21 What Runs Where Local AI in Production]]).

- **Fit is capacity, speed is bandwidth**: at 4-bit with 20% headroom an RTX 5090 (32 GB, 1,792 GB/s) fits about 45B and caps a 15 GB dense model at about 120 tok/s; DGX Spark and Strix Halo (128 GB, about 260-270 GB/s) fit about 180B at 17-18 tok/s; an M5 Ultra Studio (512 GB, about 1,200 GB/s) fits about 700B at about 80 tok/s. These are ceilings from vendor specs, not measurements ([[2026-11-21 What Runs Where Local AI in Production]]).
- **Offload runs, it does not serve**: DeepSeek R1 (671B) ran on his 14x RTX 3090 box through KTransformers with the experts in system RAM at 8.24 tok/s for one user while 13 GPUs sat idle ([[2026-11-21 What Runs Where Local AI in Production]]).
- **One user versus fifty** (Osmantic's Local AI 201 runs, Qwen3.6-27B on each machine, self-reported): with one user the RTX PRO 6000 (FP8, vLLM) decoded 51 tok/s, the M5 MacBook Pro 23, Strix Halo 12, DGX Spark 11 (the last three on llama.cpp Q4_K_M); with 50 concurrent streams the RTX PRO 6000 reached 1,291 tok/s and finished in 4.1 s while the others stayed at 32 tok/s and took about 2.5 minutes. "'It runs' is a demo. 'It serves' is system design" ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Inference Engines]].
- **Agents change the bottleneck**: most agent time waits on tools, so decode speed matters less than it looks, but agents fan out in parallel, which favours a GPU that batches over a Mac ([[2026-11-21 What Runs Where Local AI in Production]]).
- **Placement by read frequency**: Strata runs Qwen3.8-Flash-Next (125B, 6B active) on a 12-24 GB GPU and 64 GB of RAM by keeping attention, routers, shared experts and hot KV on the GPU, all experts in RAM computed by the CPU, and the n-gram (Engram) table on the SSD ([[2026-11-21 What Runs Where Local AI in Production]]).
- **Plan for next year's model**: capability per parameter keeps rising, so the same box runs a better model each year (his RTX 3090s went from Llama 2 7B in 2023 to Qwen 3.5-class models) ([[2026-11-21 What Runs Where Local AI in Production]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-14-06.jpg]]

## Adoption gap

- Capability is not the blocker: local AI is in "the '90s of the Linux operating system" (Ahmad Osman); Matthew Berman's bar is "as simple as opening Cursor" or installing Codex, and today it is "quite far from that" ([[2026-07-11 State of the Union Why Local Why Now]]).
- Needed: point-and-click setup that picks the model for the device, and guidance on which use case suits which model, harness and hardware, "not just in documentation"; "don't make them sit down and have to think about all these quantizations" ([[2026-07-11 State of the Union Why Local Why Now]]).
- Trade-off that stays: simplicity (hosted works out of the box) against customizability (local is yours to optimize) (Joseph Nelson) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Vision has always been local: it runs with poor connectivity on devices and robots, which pushed it to specialized models early (Joseph Nelson); Roboflow's MBARI pipeline runs a distilled model on a submarine in real time ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Fine-Tuning#Distillation]].

- Reach today and hoped-for (Lucas Atkins, [[Arcee AI]], July 2026): of 1-2 billion AI users "maybe 0.000001%" have run an open model; he hopes 10-15% of people who have used AI will have run a model locally by mid-2027 ([[2026-08-07 Local Models Trust Control Optimization]]).
- Panel predictions (July 2026): a "sufficiently capable" day-to-day model on a MacBook within a year ("already extraordinarily close"), text diffusion and other architecture shifts suited to home hardware, and computers sold with "agent operating systems", like a DGX Spark preloaded with [[Hermes Agent]] (Chris Alexiuk, [[NVIDIA]]); once phones and laptops can run today's frontier-class models at decent speed, "the majority of humanity will probably run local models", more for consumers than heavy enterprise agents (Vincent Weisser); a 4B model on a phone is already "way more useful than GPT-4 was when it came out" ([[2026-08-07 Local Models Trust Control Optimization]]).
- "Faster models are smarter models": NVIDIA designs Nemotron around speed so it runs well on hardware outside data centers ([[2026-08-07 Local Models Trust Control Optimization]]).

## Local versus data-center inference engineering

- [[Philip Kiely]] ([[Baseten]], July 2026): local inference runs at batch size 1 and is "get it working, then make it less dumb": squish the model with quantization, distillation and pruning, split it across whatever GPUs you have, then recover the intelligence lost to compression. Data-center inference is "get it working, then make it less slow"; the two have "a lot to learn from each other" ([[2026-09-19 What's New in Inference Engineering]]). See [[Self-Hosted Inference#Inference engineering techniques]].
- Techniques that fail in the data center can fit local: TurboQuant's 4-bit KV cache cuts TPS by more than half (unacceptable on Blackwell at scale) but frees memory, "the number one bottleneck" on GPUs in your basement, for longer contexts ([[2026-09-19 What's New in Inference Engineering]]). See [[Quantization#KV cache quantization (TurboQuant)]]. In the other direction Kiely wants data centers to borrow local inference's quantization know-how to run NVFP4 with confidence.

## Related Ideas

- [[Small Language Models]], [[Quantization]], [[Self-Hosted Inference]], [[Fine-Tuning]].
- [[Model Routing]]: the panel's pattern of frontier planning with local execution ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[Harness Engineering]]: the 2026 inflection is credited to harnesses as much as to models ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[Pretraining]]: at ~10M parameters a laptop can also train the model: the same PyTorch code picks MPS, CUDA or CPU, MPS is "roughly 2-3x" faster than CPU on a MacBook, and an M3 Pro trains the 10M model in ~45 minutes ([[2026-05-04 Training an LLM From Scratch Locally]]).
- See also: [[Long Context]], [[Speculative Decoding]].

## Open Questions

- Does prefill matter locally? Cheema says it "doesn't actually matter that much" because harnesses get cache hits, yet his heterogeneous demo targets long prefills ([[2026-05-26 Run Frontier AI at Home]]). The wiki's agent-serving sources find agent traffic prefill-heavy ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Inference: the stable prefix is cached, fresh long inputs still pay prefill.
- The $40,000, 20 tok/s GLM 5.1 setup and the "$5,000 for near-frontier within 18 months" forecast are a vendor's own figures and forecast ([[2026-05-26 Run Frontier AI at Home]]).

- Only vendor numbers so far (Liquid AI, Google); no independent device benchmarks. The Gemma 4 E4B table omits quantization and prompt length ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). Google's Pixel 7 FunctionGemma figures and Liquid's llama.cpp 4-bit figures use different devices, runtimes and settings, so they are not comparable ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]; [[2026-04-29 Training Frontier Small Models]]).
- The desk-side speeds (Nemotron 3 Ultra on four Sparks at 30 tok/s, the 10x Spark speedup) are spoken claims from NVIDIA's own summit, without model settings, metrics or baselines ([[2026-07-11 State of the Union Why Local Why Now]]).
- Scope of "local": earlier sources mean the user's own device ([[2026-04-29 Training Frontier Small Models]]; [[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]); Ahmad Osman includes on-premises, colocated and rented clusters as long as you control them end to end ([[2026-07-11 State of the Union Why Local Why Now]]). A definitional difference, not a factual conflict.
- Apple hardware: [[Alex Cheema]] says Macs suit sparse MoEs because of memory capacity per unit of bandwidth ([[2026-05-26 Run Frontier AI at Home]]); Osman advises against Apple for now because the software is lacking, saying two DGX Sparks still beat an M5 Ultra in decode, and his 50-stream run shows the MacBook's stack serving requests sequentially ([[2026-11-21 What Runs Where Local AI in Production]]). Inference: the disagreement is about today's engines more than the hardware; neither gives a controlled comparison on the same engine.
