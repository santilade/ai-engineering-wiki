---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]"]
related: ["[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Local Inference]]", "[[Small Language Models]]", "[[Liquid AI]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Gemma]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[GPU Kernels]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[Baseten]]", "[[Philip Kiely]]", "[[Prompt Caching]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Long Context]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, quantization]
aliases: [Model Quantization, QAT, GGUF, FP4, NVFP4, FP8, "Dynamic Quantization", "PTQ", "Post-Training Quantization", "1-bit Quantization"]
---

Storing and computing a model's weights (and sometimes activations and KV cache) at lower precision, such as FP8, FP4, INT4 or GGUF formats, to cut GPU memory and raise speed at some risk to quality. This page collects the trade-offs reported by sources; from practitioner claims ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]) and [[Unsloth]]'s dynamic GGUFs ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Explanation

- Precision trades memory and speed against quality; the memory freed also leaves room for KV cache, which serves longer contexts and more concurrent requests. Inference: general background, not stated by a source in the wiki.

## Examples

- [[Revolut]] (GLM 5.3 on B200s, 2026): on Blackwell-generation GPUs "you don't want to run anything higher than FP4", and NVFP4 is best; moving between FP8 and FP4 saves about 40% of GPU footprint "for zero loss in precision" (claimed, no eval shown). FP4 quantization is on its list of tuned parameters behind the TTFT gain ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

- [[Liquid AI]] (April 2026) benchmarks its small models on CPUs with llama.cpp at 4-bit quantization: LFM2.5-350M needs 434 MB on an AMD Ryzen AI Max+ 395 and 425 MB on a Galaxy S25 Ultra. The talk gives no quality numbers for the 4-bit versions ([[2026-04-29 Training Frontier Small Models]]). See [[Local Inference]].

- Google's on-device pipeline (May 2026) puts quantization in the LiteRT-Torch export step, between a Hugging Face Transformers checkpoint and a `.litertlm` file for [[LiteRT-LM]]; the talk does not name the precisions used ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Gemma 4 memory "at 8-bits" (partly legible slide): E2B 4.6 GB, E4B 7.5 GB, 26B A4B 26 GB, 31B 31 GB; only about 2B (E2B) or 4B (E4B) parameters need to stay resident, the per-layer embeddings are memory-mapped ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). See [[Gemma]].
- App size: Apple FastVLM (500M) ran unquantized in Google's demo; Cormac Brick estimates 4-bit would add "maybe 250 or 260 megabytes" to an app. The Gallery lists TinyGarden-270M at 289.0 MB and Qwen2.5-1.5B-Instruct at 1.6 GB (Inference: roughly 8 bits per weight) ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- The tiny-model playbook is fine-tune, then quantize, then ship to a wide set of devices ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

- Origin story (Ahmad Osman, July 2026): "quantizations came to be" from homelabbers squeezing the most out of fixed hardware; enterprises face the same constraint at larger scale ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[EXO Labs]] quantized models "to be fit for local" as part of its about-10x speedup on the [[NVIDIA]] DGX Spark (self-reported; precisions not named) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Onboarding: ODS hides quantization choices from new users by downloading a model that fits the device; "don't make them sit down and have to think about all these quantizations" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Local Inference#Adoption gap]].

### Dynamic quantization

Unsloth, July 2026, vendor-reported.

- Method: quantize most layers to very low precision (down to 1 bit) but keep important layers at 8 or 16 bit; uniform 1-bit gives about 0% accuracy ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Results on Aider Polyglot (thinking): DeepSeek-V3.1 full 76.1%, 3-bit dynamic 75.6% (above Claude-4-Opus at 72.0%), 2-bit 66.7%, 1-bit 57.8%; the 1-bit GGUF is 192 GB instead of 671 GB (−75%). A 1-bit GLM 5.2 is 86% smaller than its 1.5 TB original and still one-shot Han's demo prompt ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]

- Which layers to protect: the linear-attention layers of Qwen 3.5-style hybrids (quantizing them hurts long context), and vision and audio layers (a quantized vision tower calls a train a beach). Find "filler" layers with a calibration dataset by measuring how much each layer changes its input, and push those to 1 bit ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- PTQ vs pruning: dynamic quantization is post-training quantization and needs no training; deleting layers needs QAT or further fine-tuning afterwards ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Quantization as a suspect for provider accuracy loss: Han lists "dumb quantization" (non-dynamic) among theories for why hosted models degrade, and shows GLM 5.2's τ²-Bench Airline score ranging from 76.4% to 62.4% across OpenRouter providers ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Self-Hosted Inference]].

### Number formats and hardware

- Hardware speed-ups come mostly from lower precision: FP32 → FP4 gives 32x in NVIDIA's breakdown, more than the bit ratio, because multiplier area scales with exponent + mantissa² (FP32 537, BF16 57, FP8 E4M3 13, FP4 3 "transistor" units). Han argues FP4 is the end of that road ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]

- Baseten's data-center practice (July 2026): "traditional NVFP4 quantization" of the weights, not the KV cache, with care to find "rough edges in the quantized weights" and not flatten probability distributions; NVFP4 also for image and video models. [[Philip Kiely]]'s advice for H2 2026: "get really good at NVFP4" through QAT, calibration and techniques borrowed from local inference, because NVFP4 performance on Rubin "is going to be fantastic" ([[2026-09-19 What's New in Inference Engineering]]).
- Formats by hardware generation (Baseten slide): Ampere native FP16, Hopper FP8 across modalities, Blackwell NVFP4 for frontier 1T-parameter LLMs ([[2026-09-19 What's New in Inference Engineering]]).

### KV cache quantization (TurboQuant)

- TurboQuant (Google Research, popularized March 2026) quantizes the KV cache to 4 bits using polar coordinates; it went viral (about 20 million views) and briefly moved memory stocks ([[2026-09-19 What's New in Inference Engineering]]).
- Baseten's verdict: 4-bit instead of 8-bit KV cache halves its size and effectively doubles bandwidth when moving it, but the extra decode computation "cuts TPS by >50%", an "unacceptable tradeoff for production inference on Blackwell"; it "can be good for local inference if you need to fit more tokens in KV cache space", where memory is the number one bottleneck ([[2026-09-19 What's New in Inference Engineering]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]

### Combining with other checkpoint rewrites

- FlashNorm's weight folding (fold the RMSNorm gain into the next projection, W* = diag(g) W) produces an ordinary new checkpoint, so it works with torch.compile and with quantized models, per its co-author ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[GPU Kernels#FlashNorm and RMSNorm]]. Inference: fold before quantizing, since the folded W* is the matrix whose ranges calibration has to cover; the talk does not say in which order it was tested.

## Related Ideas

- [[Self-Hosted Inference]]: quantization is one of the tuning parameters, next to tensor parallelism and context length.
- [[Open-Weight Models]]: only models with published weights can be quantized by the user.
- [[Speculative Decoding]] and caching ([[Prompt Caching]]): the other two of the "big three" inference techniques ([[2026-09-19 What's New in Inference Engineering]]).
- See also: [[Long Context]].

## Open Questions

- Which precision LiteRT-Torch uses for tiny models, and at what quality cost, is not covered ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]; [[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]); file sizes hint at 8-bit for the Gallery's models.
- "Zero loss" at FP4 is asserted, not measured in the talk; no source yet gives quality numbers per precision for coding work.
- The speaker said "from FP4 to FP8"; the direction of the 40% saving is presumably FP8 to FP4 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Revolut claims "zero loss" from FP8 to FP4 on Blackwell ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Unsloth's own figures show measurable loss below 3 bits (75.6% at 3-bit, 57.8% at 1-bit vs 76.1%) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Different precisions and methods, so not a direct conflict; both are self-reported.
- Revolut's "zero loss" at FP4 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]) versus Kiely's view that NVFP4 still needs QAT, calibration and hunting "rough edges" ([[2026-09-19 What's New in Inference Engineering]]): different framing, no eval in either talk.
- TurboQuant's ">50%" TPS cost is Baseten's analysis without a stated model, batch size or kernel; whether optimized kernels change the trade-off is open ([[2026-09-19 What's New in Inference Engineering]]).
