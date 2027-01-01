---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]", "[[raw/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]"]
related: ["[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Local Inference]]", "[[Small Language Models]]", "[[Liquid AI]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[LiteRT-LM]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Gemma]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[GPU Kernels]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Speculative Decoding]]", "[[Baseten]]", "[[Philip Kiely]]", "[[Prompt Caching]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Long Context]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[KV Cache]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[Hugging Face]]", "[[Ollama]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]", "[[Inference Engines]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, quantization, retrieval]
aliases: [Model Quantization, QAT, GGUF, FP4, NVFP4, FP8, "Dynamic Quantization", "PTQ", "Post-Training Quantization", "1-bit Quantization", QAD, Quantization-Aware Distillation, KL Divergence]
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

- Origin story ([[Ahmad Osman]], July 2026): "quantizations came to be" from homelabbers squeezing the most out of fixed hardware; enterprises face the same constraint at larger scale ([[2026-07-11 State of the Union Why Local Why Now]]).
- [[EXO Labs]] quantized models "to be fit for local" as part of its about-10x speedup on the [[NVIDIA]] DGX Spark (self-reported; precisions not named) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Onboarding: ODS hides quantization choices from new users by downloading a model that fits the device; "don't make them sit down and have to think about all these quantizations" ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Local Inference#Adoption gap]].
- **Quantize to free KV cache** (workshop, June 2026): Mistral 7B is 14.5 GB in FP16, 7.2 GB in INT8 and 3.6 GB in INT4/NF4, and "every gigabyte freed becomes KV cache — more room, more users", with "minor quality loss at INT4 on reasoning" (slide); gpt-oss-120B goes from about 240 GB (BF16) to 120 GB (FP8) to about 65 GB (MXFP4), which fits one H100 80 GB. Quality should be checked on an external benchmark, not assumed; the speakers saw lower throughput for INT8 in benchmarks they read ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[KV Cache#Shrinking the cache]].
- **Too low a bit width loses to a smaller model** ([[Alex Cheema]], April 2026): "If you like quantize a model to one bit, then you're better off just using a smaller model and not quantizing it"; viral "Kimi on a MacBook" claims often hide 1-bit weights or pruning from eight active experts to two. EXO plans public benchmarks that pair speed with quality per quantization ([[2026-05-26 Run Frontier AI at Home]]).
- Vector quantization in search (Elastic, 2026): Elasticsearch quantizes float32 vectors to int8 in memory by default (full vectors stay on disk), BBQ compresses to about one bit per dimension while keeping recall high (as stated), and DiskBBQ removes most of the memory overhead ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).

### Dynamic quantization

Unsloth, July 2026, vendor-reported.

- Method: quantize most layers to very low precision (down to 1 bit) but keep important layers at 8 or 16 bit; uniform 1-bit gives about 0% accuracy ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Results on Aider Polyglot (thinking): DeepSeek-V3.1 full 76.1%, 3-bit dynamic 75.6% (above Claude-4-Opus at 72.0%), 2-bit 66.7%, 1-bit 57.8%; the 1-bit GGUF is 192 GB instead of 671 GB (−75%). A 1-bit GLM 5.2 is 86% smaller than its 1.5 TB original and still one-shot Han's demo prompt ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-29-02.jpg]]

- Which layers to protect: the linear-attention layers of Qwen 3.5-style hybrids (quantizing them hurts long context), and vision and audio layers (a quantized vision tower calls a train a beach). Find "filler" layers with a calibration dataset by measuring how much each layer changes its input, and push those to 1 bit ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- PTQ vs pruning: dynamic quantization is post-training quantization and needs no training; deleting layers needs QAT or further fine-tuning afterwards ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Quantization as a suspect for provider accuracy loss: Han lists "dumb quantization" (non-dynamic) among theories for why hosted models degrade, and shows GLM 5.2's τ²-Bench Airline score ranging from 76.4% to 62.4% across OpenRouter providers ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Self-Hosted Inference]].
- **Test the job, not the label** (Unsloth's figures on [[Ahmad Osman]]'s slide, November 2026, vendor): DeepSeek V3.1 (thinking) on Aider Polyglot pass-2 went from 76.1% unquantized to 75.6% at "3-bit", 66.7% at "2-bit" and 57.8% at "1-bit" (a 24% loss); GLM-5.3's top-1 next-token agreement with the full model was 94.3% at "4-bit" (467 GB) down to 72.6% at "1-bit" (217 GB), which is "not task accuracy". The bit labels name Unsloth Dynamic recipes, not uniform bits ([[2026-11-21 What Runs Where Local AI in Production]]).
- Four recipes produce the same 4-bit file: PTQ (plain or calibrated), QAT, QAT plus LoRA and QAD (distillation toward the bf16 teacher); "calibration reads the model; training changes it; distillation changes it toward the teacher" ([[2026-11-21 What Runs Where Local AI in Production]]).

- **Why mixed precision works** (Han, panel, August 2026): first and last layers matter most and middle layers least; a model trained on about 30 trillion tokens does not saturate its weights, so many sit near zero. Choosing layers is a combinatorial search (pairs and triples of layers, then within tensors), and the super weights paper shows that quantizing one single weight can cost about 20% ([[2026-08-07 Compression at the Edge]]).
- **Hybrid architectures break the heuristics**: quantized linear-attention layers look fine until long-context use, where output "becomes gibberish"; MoE layers tolerate 1 bit (Han) ([[2026-08-07 Compression at the Edge]]). Matches his July list of layers to protect above. See [[Long Context]].

### Number formats and hardware

- Hardware speed-ups come mostly from lower precision: FP32 → FP4 gives 32x in NVIDIA's breakdown, more than the bit ratio, because multiplier area scales with exponent + mantissa² (FP32 537, BF16 57, FP8 E4M3 13, FP4 3 "transistor" units). Han argues FP4 is the end of that road ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[GPU Kernels]].

![[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/01-42-18.jpg]]

- Baseten's data-center practice (July 2026): "traditional NVFP4 quantization" of the weights, not the KV cache, with care to find "rough edges in the quantized weights" and not flatten probability distributions; NVFP4 also for image and video models. [[Philip Kiely]]'s advice for H2 2026: "get really good at NVFP4" through QAT, calibration and techniques borrowed from local inference, because NVFP4 performance on Rubin "is going to be fantastic" ([[2026-09-19 What's New in Inference Engineering]]).
- Formats by hardware generation (Baseten slide): Ampere native FP16, Hopper FP8 across modalities, Blackwell NVFP4 for frontier 1T-parameter LLMs ([[2026-09-19 What's New in Inference Engineering]]).

- [[CoreWeave]] (July 2026) also names quantization to NVFP4 as one of its two biggest performance levers, next to custom speculators ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).
- **Where the speed lands** (measurements cited by Osman): fewer bytes per weight speed up decode, only through a kernel that reads the format, while prefill "does the same math and pays to unpack". Phi-4-mini on an iPhone 15 Pro: 14 to 18 tok/s from PTQ to QAT, 18 to 27 tok/s from 4-bit to 2-bit (TorchAO); Gemma 3 27B on a B200 from BF16 to NVFP4: a quarter of the HBM, 1.35x; llama.cpp Llama 3.1 8B from F16 to Q4_K_M: decode 29 to 72 tok/s, prefill 923 to 822 tok/s ([[2026-11-21 What Runs Where Local AI in Production]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic/00-21-06.jpg]]

- **NVFP4 defined** (Asma Beevi, NVIDIA Model Optimizer, August 2026): a 4-bit float with micro-block scaling, one FP8 scale shared by every group of 16 values; Beevi credits the block-scaling idea to bitsandbytes. NVIDIA targets less than 1% accuracy loss at FP4 on the benchmarks it runs (vendor target) and picks per-layer formats with a gradient-based sensitivity analysis and a solver (AutoQuantize) ([[2026-08-07 Compression at the Edge]]).
- **PTQ above 20B, QAD below**: post-training quantization of a trillion-parameter BF16 model to FP4 takes a couple of hours on Blackwell nodes and works out of the box above about 20 to 30B parameters; smaller models need quantization-aware distillation, which is getting harder because reasoning models are trained in many RL stages with several expert teachers, and QAD on the wrong data "most commonly breaks the model" (Beevi) ([[2026-08-07 Compression at the Edge]]). Compare the four recipes on [[Ahmad Osman]]'s slide above.
- **Near the limit for weights** (Beevi): weights may go to 1 to 3 bits, but quantization alone is near Pareto-optimal; next are KV cache compression and sparsity (Rubin's dynamic activation sparsity) ([[2026-08-07 Compression at the Edge]]). See [[KV Cache#Shrinking the cache]].
- **NVFP4 on a DGX Spark** (Mozhgan Kabiri Chimeh, [[NVIDIA]], April 2026, self-reported): a 14B model went from 8.40 tok/s unquantized to 20.19 tok/s in NVFP4, and TTFT p50 from 0.24 s to 0.07 s (3.4x); "on Blackwell hardware, the choice of quantization format is just as important as the hardware itself". No quality numbers were shown for the quantized model ([[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]).
- **Quantized rollouts in RL** ([[Modal]], October 2026): an H200 pool sampling in FP8 next to one in BF16 still trained stably with B200 trainers, because the off-policy correction absorbs the precision mismatch; per-GPU quantization was named as a further cost lever (self-reported) ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).

### KV cache quantization (TurboQuant)

- TurboQuant (Google Research, popularized March 2026) quantizes the KV cache to 4 bits using polar coordinates; it went viral (about 20 million views) and briefly moved memory stocks ([[2026-09-19 What's New in Inference Engineering]]).
- Baseten's verdict: 4-bit instead of 8-bit KV cache halves its size and effectively doubles bandwidth when moving it, but the extra decode computation "cuts TPS by >50%", an "unacceptable tradeoff for production inference on Blackwell"; it "can be good for local inference if you need to fit more tokens in KV cache space", where memory is the number one bottleneck ([[2026-09-19 What's New in Inference Engineering]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]
- KV quantization in vLLM (workshop's own 7B run on one H100): on top of prefix caching it lowered KV usage with throughput about unchanged (1,010 vs 1,034 tok/s) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]); precision not stated. Compare Baseten's verdict above.

### Combining with other checkpoint rewrites

- FlashNorm's weight folding (fold the RMSNorm gain into the next projection, W* = diag(g) W) produces an ordinary new checkpoint, so it works with torch.compile and with quantized models, per its co-author ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[GPU Kernels#FlashNorm and RMSNorm]]. Inference: fold before quantizing, since the folded W* is the matrix whose ranges calibration has to cover; the talk does not say in which order it was tested.

### How to judge a quant

- Benchmarks cover verifiable tasks, not behaviour: [[Ollama]] tests each default quant in real harnesses, and Sareen still finds quants that do not "feel just right" in Claude Code; arenas are gameable (Noyan citing a Cohere paper) ([[2026-08-07 Compression at the Edge]]). See [[Agent Benchmarks]].
- KL divergence instead of accuracy ([[Daniel Han]]): run calibration data through the BF16 and the quantized model, compare output logits, and minimize the distance at the smallest size; accuracy benchmarks need many sampled trials to be stable. He points to the paper "Accuracy Is Not All You Need" ([[2026-08-07 Compression at the Edge]]). Compare GLM-5.3's top-1 token agreement on Osman's slide, also a distance-to-full-model metric ([[2026-11-21 What Runs Where Local AI in Production]]).
- Small models quantize poorly: Ollama leaves very small models at higher precision by default ([[2026-08-07 Compression at the Edge]]).
- Bigger and quantized versus small and native: Han cites an unnamed paper where a 120B model at 4 bit beats a 35B model at BF16 of the same size ([[2026-08-07 Compression at the Edge]]); [[Alex Cheema]] warns that at 1 bit a smaller unquantized model wins ([[2026-05-26 Run Frontier AI at Home]]). See [[Small Language Models]].

## Related Ideas

- [[Self-Hosted Inference]]: quantization is one of the tuning parameters, next to tensor parallelism and context length.
- [[Open-Weight Models]]: only models with published weights can be quantized by the user.
- [[Speculative Decoding]] and caching ([[Prompt Caching]]): the other two of the "big three" inference techniques ([[2026-09-19 What's New in Inference Engineering]]).
- See also: [[Long Context]].
- See also: [[Inference Engines]].

## Open Questions

- Which precision LiteRT-Torch uses for tiny models, and at what quality cost, is not covered ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]; [[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]); file sizes hint at 8-bit for the Gallery's models.
- "Zero loss" at FP4 is asserted, not measured in the talk; no source yet gives quality numbers per precision for coding work.
  - Partly answered (2027-01-01): Unsloth's dynamic-GGUF figures give quality per precision on one coding benchmark: DeepSeek-V3.1 on Aider Polyglot scores 76.1% full, 75.6% at 3-bit, 66.7% at 2-bit and 57.8% at 1-bit (vendor-reported) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]; [[2026-11-21 What Runs Where Local AI in Production]]). No source gives FP4 or NVFP4 quality numbers for coding work, so Revolut's "zero loss" is still unmeasured.
- The speaker said "from FP4 to FP8"; the direction of the 40% saving is presumably FP8 to FP4 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Revolut claims "zero loss" from FP8 to FP4 on Blackwell ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Unsloth's own figures show measurable loss below 3 bits (75.6% at 3-bit, 57.8% at 1-bit vs 76.1%) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Different precisions and methods, so not a direct conflict; both are self-reported.
- Revolut's "zero loss" at FP4 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]) versus Kiely's view that NVFP4 still needs QAT, calibration and hunting "rough edges" ([[2026-09-19 What's New in Inference Engineering]]): different framing, no eval in either talk.
- TurboQuant's ">50%" TPS cost is Baseten's analysis without a stated model, batch size or kernel; whether optimized kernels change the trade-off is open ([[2026-09-19 What's New in Inference Engineering]]).
- Spoken versus slide: Osman says GLM 5.3 at 4-bit recalls about 94% of its accuracy where DeepSeek V3.1 managed 76.1 a year earlier; his slide shows 76.1% is DeepSeek's unquantized baseline and 94.3% is token agreement, not accuracy ([[2026-11-21 What Runs Where Local AI in Production]]). The wiki uses the slide.

- Where does "bigger quantized beats smaller native" flip? Han's paper compares 4-bit with BF16 ([[2026-08-07 Compression at the Edge]]); Cheema's warning is about 1 bit ([[2026-05-26 Run Frontier AI at Home]]). No source places the crossover.
- Nobody compares the many community quants of a model comprehensively (panel, [[2026-08-07 Compression at the Edge]]).
