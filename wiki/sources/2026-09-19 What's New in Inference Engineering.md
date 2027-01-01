---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-02-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-04-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-10-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-12-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-13-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-17-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-18-24.jpg]]"]
related: ["[[Philip Kiely]]", "[[Baseten]]", "[[Self-Hosted Inference]]", "[[Speculative Decoding]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Local Inference]]", "[[NVIDIA]]", "[[Continual Learning]]", "[[Data Flywheel]]", "[[Post-Training]]", "[[GPU Kernels]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[Together AI]]", "[[Long Context]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Prefill-Decode Disaggregation]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Inference Engines]]", "[[KV Cache]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, speculative-decoding, quantization, kv-cache, baseten]
aliases: [What's New in Inference Engineering, Philip Kiely Baseten Talk, Inference Engineering Addendum]
---

A 19-minute talk by [[Philip Kiely]] ([[Baseten]]) at the AI Engineer World's Fair, Track 9 "Inference", on 2 July 2026 (posted 19 September 2026). Billed as "the first public addendum" to his book *Inference Engineering* (published 23 February 2026), it reviews what changed in data-center inference since February across the "big three" techniques: TurboQuant's 4-bit KV cache is rejected for production (cuts TPS by more than half) but suits local inference; KV compaction is moving to learned, trained caches (Baseten's STILL); and speculative decoding moved from EAGLE-3 to DFlash, a diffusion drafter that Baseten runs in production at 3.0x over no speculation, with continuous speculator retraining adding 20% to 2x acceptance. The running theme is "training for inference" ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). Video: https://www.youtube.com/watch?v=75ckHC2LU_0

The performance numbers are Baseten's own (vendor-reported) and come from a talk that is also a book and booth promotion.

## Key Points

### Two kinds of inference engineering

Slide "Types of inference engineering" (02:38) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):

| | Local (batch size 1) | Data center (batch size N) |
|---|---|---|
| Order of work | get it working, then make it less dumb | get it working, then make it less slow |
| Techniques | quantization, distillation, pruning, heterogeneous hardware parallelism | KV-aware routing, speculation, disaggregation, homogeneous hardware parallelism |

- Local: squish the model onto whatever hardware you have ("splitting it across whatever GPUs you happen to have in your house"), then undo the "catastrophic issues" compression created to get back to baseline intelligence. Data center: "day zero, get the build of [vLLM] up, get it working and then make it less slow" ([03:05](https://www.youtube.com/watch?v=75ckHC2LU_0&t=185s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). The two worlds have "a lot to learn from each other"; the talk covers the data-center side. See [[Local Inference]], [[Self-Hosted Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-02-38.jpg]]

### Training for inference

- The book assumes "the weights are a finished product", and the training-to-inference handoff is still a useful boundary; but "many optimizations for inference come from a dedicated training process", so the line is blurring (03:52–04:10) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Cycle slide "Training for inference" (04:24): faster inference → more data → post-train model → faster inference, "until you're super rich" ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). See [[Data Flywheel]], [[Post-Training]].

### The big three techniques

Slide (04:42): "when it comes to the practical day-to-day of how do I make X model faster", these are what people reach for ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):

| Technique | What it improves | How |
|---|---|---|
| Quantization | TTFT and TPS | reducing numerical precision of weights and calculations |
| Caching | TTFT and system throughput | skipping prefill for shared prefixes |
| Speculation | user-facing TPS | generating and validating low-cost draft tokens |

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-04-42.jpg]]

### What happened to TurboQuant

- Quantization review (05:20): a smaller, less precise number format saves bandwidth and compute, improves TTFT and TPS, is usually hardware-specific and gives cost savings, "but potentially degrades model quality a little bit" ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- TurboQuant (Google Research, popularized March 2026): uses polar coordinates for quantization and lets the KV cache go down to four bits. About 20 million people saw it, and it "made the memory stock macro dip for a minute" because people assumed memory demand would fall, "which was wrong" ([06:06](https://www.youtube.com/watch?v=75ckHC2LU_0&t=366s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Baseten's analysis (Ali, model performance team, X post "I spent 31 hours on the math behind TurboQuant"; slide "Pros and Cons", 06:44) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):
  - Benefit: KV cache in 4 bits instead of the ordinary 8, so half the room and effectively double the bandwidth when moving KV cache around.
  - Drawbacks: additional computation in the forward pass during decode; "cuts TPS by >50%"; "unacceptable tradeoff for production inference on Blackwell, but can be good for local inference if you need to fit more tokens in KV cache space" ([07:11](https://www.youtube.com/watch?v=75ckHC2LU_0&t=431s)).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-06-44.jpg]]

### Where four-bit quantization actually lands

- Baseten does not use TurboQuant for real workloads; it stays on "traditional NVFP4 quantization", with the focus on quantizing the weights rather than the KV cache, finding "rough edges in the quantized weights" and not "flattening out" probability distributions ([07:37](https://www.youtube.com/watch?v=75ckHC2LU_0&t=457s), 08:27) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). See [[Quantization]].
- For local inference TurboQuant "actually is a great technique": on GPUs in your basement memory is "the number one bottleneck", so freeing KV cache for longer sequences matters more than the extra compute ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Instead of compressing the KV cache, Baseten manages it: KV-aware routing, KV offloading, KV sharing using NCCL and [[NVIDIA]] Dynamo to move the cache around the system and offload to CPU and ordinary memory (08:27) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Also: quantization across modalities, applying NVFP4 to image and video models, not only language models (09:01) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

### KV compaction and a learned cache

- KV cache review (slide, 09:30): reuse prefill for the same prefix; "Re-using the KV cache (memory) from prior requests to improve TTFT by skipping prefill on the first `#n` tokens and reading in the existing KV cache instead". Workloads that benefit: complex system prompts (agents, customer-facing chatbots, RAG scaffolds, tool calls), code completion (the same thousands of lines passed repeatedly), documents and retrieval, and multi-turn conversations ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). See [[Prompt Caching]].
- The KV cache is "lossless memory" that scales linearly with input, which gets substantial at million-token sequences; harness context compression, RAG and writing to files scale sublinearly but lose information. The question: "what if there was a middle road", much compression with near-lossless retention ([09:58](https://www.youtube.com/watch?v=75ckHC2LU_0&t=598s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Slide "How to decide what to keep in the cache" (10:38) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):

| Selection | Synthesis |
|---|---|
| keep a subset of information | keep a learned representation of information |
| example: agent harness context compaction | examples: Cartridges paper (done at inference time); STILL by the Baseten research team (amortized via training) |

- Recent compaction methods (attention matching, Cartridges) replace the cache with a much shorter one at high compression ratios, but run at inference time. STILL moves the work into training: "a [Perceiver-style] bottleneck that takes a fixed set of [learned] query vectors, [cross-attends] it against the full KV cache and produces a set of compact keys and values in a single forward pass", giving "a fast differentiable compressed memory that the LLM can attend to as if it was real context" ([11:22](https://www.youtube.com/watch?v=75ckHC2LU_0&t=682s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). Explained in a chalk talk by Charlie and "Mudith" [?] of Baseten's post-training team. See [[Context Compaction]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-10-38.jpg]]

### Speculation: from small models to trained drafters

- Review (slide, 12:24): draft tokens are verified during the forward pass, so each pass yields more than one token; it raises TPS and is "a fully lossless optimization". Slide: "Highly customized per deployment: training a speculator model" ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). See [[Speculative Decoding]].
- History (12:49): Spec Dec with a small model from the same family ("small models are like not great draft token generators. They're great small models"); Medusa (extra decoder heads); EAGLE-3, which trains a roughly one-billion-parameter drafter on the target model's hidden states and was "the best method in speculation" as of February 2026 ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-12-24.jpg]]

### DFlash: diffusion for drafting

- DFlash's drafter is a diffusion language model: it produces a block of draft tokens and iterates over it instead of generating autoregressively. A DFlash pass "might be two or four times slower", but predicts 8 or 16 tokens at once, so "a single DFlash forward pass is faster than the entire EAGLE draft phase and predicts more tokens"; tokens cross-attend to each other, giving higher acceptance, and "in speculation acceptance rate is everything" ([13:32](https://www.youtube.com/watch?v=75ckHC2LU_0&t=812s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Architecture slide (13:30): the target model's fused context features feed the drafter's KV cache; mask tokens pass through the target embedding and draft layers with bidirectional attention, then the target LM head ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-13-30.jpg]]

- "DFlash performance in the wild" (14:42; measured on a single B200 with Qwen3 8B, per the speech) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):

| Configuration | Mean TPS | Speedup |
|---|---|---|
| Baseline (no spec dec) | 215 | 1.0x |
| Baseten EAGLE | 457 | 2.1x |
| Baseten DFlash | 654 | 3.0x |
| vLLM DFlash | 596 | 2.8x |

- Inference: DFlash is about 1.4x Baseten's own EAGLE (654 vs 457 TPS), and Baseten's DFlash about 10% faster than vLLM's on this setup. The speaker's "more than 3x improvement" matches the baseline comparison, not EAGLE.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-14-42.jpg]]

- Training (slide "DFlash training", 15:16): an attention mask for bidirectional drafting. The target model provides context (pink) to condition the draft model; input is clean prompts and responses; within each block a subset of clean tokens is randomly sampled as anchors; the mask enforces causal consistency and prevents inter-block information leakage while allowing bidirectional attention inside the block ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

### DSpark and continuous speculator retraining

- DSpark ("Confidence-Scheduled Speculative Decoding with Semi-Autoregressive Generation", DeepSeek-AI and Peking University; slide 16:02): generates a block of tokens like DFlash but pairs the parallel backbone with a sequential module, aiming to improve acceptance through intra-block dependency. DFlash is in Baseten production; DSpark is "new research", with no production results yet ([15:17](https://www.youtube.com/watch?v=75ckHC2LU_0&t=917s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-02.jpg]]

- Continuous speculator retraining (in production, on DFlash): speculation depends on the actual prompts and responses in your system, so retraining the speculator continuously on live traffic gives "a 20% to even 2x improvement in your token acceptance rates" ([16:03](https://www.youtube.com/watch?v=75ckHC2LU_0&t=963s)) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Architecture slide (16:32): frontend with KV-aware routing → inference nodes, where the inference process hands iteration data over CUDA-IPC (double buffered) to an offloading process → raw iteration data streamed to training nodes (aggregator, mmap into pageable memory, training process), scaled data-parallel and context-parallel ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).
- Costs: "really hard to do": lots of storage, permission to use the data, "a ton of compute", moving data around, and a new speculator whenever the underlying model changes. Still, for "very very large scale systems" he expects it to be worthwhile (16:33) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]). See [[Continual Learning]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-16-32.jpg]]

### What comes next (personal opinion)

- Hardware cycles (slide, 17:36): Ampere (from predictive to early generative models such as Whisper, SDXL, Llama and BERT in native FP16), Hopper (70B to 671B models, FP8 across modalities), Blackwell (frontier 1T-parameter LLM inference with NVFP4, real-time video generation). Each time it takes a while from chips shipping to the software stack exploiting them ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-17-36.jpg]]

- Slide "Where to focus: setup for success in H2 2026 and beyond" (18:24) ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]):
  1. **Get really good at NVFP4**: QAT, calibration, borrowing techniques from local inference, confidence running models in this format; NVFP4 performance on Rubin "is going to be fantastic".
  2. **Disaggregation and communication**: "really excellent early gains from PD disaggregation", and moving KV cache data around the system.
  3. **Training for inference**: KV compaction, continuous speculation and more need models trained with awareness of inference system capabilities.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-18-24.jpg]]

### The book

- *Inference Engineering* (published 23 February 2026): more than 11,300 paper copies, about 29,000 digital copies and "24M+ global impressions" (slide, 00:58). Kiely's case for a book on a fast-moving field: many principles "have been pretty solidified" and repeat across model generations. Free PDF via QR code and copies at the Baseten booth ([[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten/00-00-44.jpg]]

## Entities

- [[Philip Kiely]]: speaker, author of *Inference Engineering*.
- [[Baseten]]: his employer; runs DFlash and continuous speculator retraining in production; research team behind STILL.
- [[NVIDIA]]: Dynamo, NCCL, NVFP4, Blackwell (B200), Rubin, Ampere and Hopper hardware cycles.
- Plain text (no page): Google Research (TurboQuant), DeepSeek and Peking University (DSpark), vLLM (DFlash comparison; "day zero" build), Qwen3 8B (benchmark target), Cartridges and attention-matching papers, Medusa, EAGLE-3, AI Engineer Miami (his quantization talk).

## Concepts

- [[Speculative Decoding]] (Spec Dec, Medusa, EAGLE-3, DFlash, DSpark, continuous speculator retraining)
- [[Quantization]] (TurboQuant, NVFP4, KV cache vs weights)
- [[Prompt Caching]] (KV cache reuse, KV-aware routing, offloading, sharing) and [[Context Compaction]] (selection vs synthesis, STILL)
- [[Self-Hosted Inference]], [[Local Inference]], [[Data Flywheel]], [[Continual Learning]], [[Post-Training]] (training for inference)

## Notable Quotes

- "First you get it working and then you make it less dumb." (03:05, local inference)
- "Many optimizations for inference come from a dedicated training process." (04:10)
- "Small models are like not great draft token generators. They're great small models." (12:49)
- "In speculation acceptance rate is everything." (14:07)

## Transcript Corrections

- 02:10, 02:30, 05:10 "influence" → "inference" (context)
- 03:05 "the build of VLM" → "the build of [vLLM]" (VOCABULARY.md; context: serving engine on day zero)
- 03:05 "KVAware routing", "disagregation" → "KV-aware routing", "disaggregation" (slide)
- 06:06, 06:44, 07:11 "Toboquant", "turboquant", "toocquant" → "TurboQuant" (slide)
- 06:44 "Waterlue" → "Waterloo" (Inference: context, the University of Waterloo)
- 08:27 "nickel" → "NCCL" (Inference: context, GPU communication library next to Dynamo)
- 10:26 "middle load" → "middle road" (slide "What if there was a middle road?")
- 11:04 "still", "loaned representation", "amotized" → "STILL", "learned representation", "amortized" (slide)
- 11:22 "perceivable bottleneck" → "[Perceiver-style] bottleneck" (Inference: context, learned query vectors cross-attending a larger input is the Perceiver design)
- 11:22 "loan query vectors crossends it" → "[learned] query vectors [cross-attends]" (description: "cross attends fixed query vectors")
- 12:49 "spec" → "Spec Dec" (slide); "Eagle 3" → "EAGLE-3" (slide)
- 13:30–14:42 "Dlash", "D flash", "deflash", "deep flash" → "DFlash" (slide)
- 14:07 "eagle draft phrase" → "EAGLE draft phase" (context)
- 14:23 "quen 38B" → "Qwen3 8B" (Inference: VOCABULARY.md "Qwen", context)
- 15:17 "acceptance weights" → "acceptance rates" (slide "acceptance rates")
- 17:04 "Ampio" → "Ampere" (slide)
- 17:36 "Reuben", "Ruben" → "Rubin" (VOCABULARY.md)
- 18:24 "base 10" → "Baseten" (VOCABULARY.md)

## Open Questions

- The YouTube description says DFlash "more than tripled acceptance over the previous best"; the slide shows 3.0x TPS over no speculation and about 1.4x over Baseten's EAGLE, and the speech speaks of acceptance rate and TPS together. The slide reading is used here.
- No acceptance rates, batch sizes or concurrency are shown for the DFlash chart; at high batch sizes speculative decoding gains usually shrink (Inference: general background). How DFlash behaves under load is not said; DSpark's abstract targets exactly this ("load-aware verification").
- Unclear names: the chalk-talk presenters "Charlie and Mudith" [?] and the venue "Kosa compile" [?] (the dropped frame at 12:14 showed "COMPILE 26"); "Ali" of the model performance team is named only by first name.
- TurboQuant "cuts TPS by >50%" is Baseten's analysis on Blackwell; no kernel, batch size or model is given, and an optimized kernel might change the trade-off.
- Revolut calls FP8 to FP4 "zero loss" on Blackwell ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]), while Kiely says the industry still needs to "get really good at NVFP4" with QAT and calibration and to find "rough edges in the quantized weights". Not a direct conflict, but Kiely treats NVFP4 quality as work in progress.
- Possible new line: none; the talk stays on inference.
