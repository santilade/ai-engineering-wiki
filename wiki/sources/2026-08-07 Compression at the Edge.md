---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama/00-00-38.jpg]]"]
related: ["[[Quantization]]", "[[Local Inference]]", "[[Small Language Models]]", "[[Open-Weight Models]]", "[[Model Routing]]", "[[KV Cache]]", "[[Fine-Tuning]]", "[[Agent Benchmarks]]", "[[Self-Hosted Inference]]", "[[Unsloth]]", "[[Daniel Han]]", "[[NVIDIA]]", "[[Hugging Face]]", "[[Ollama]]", "[[OpenClaw]]", "[[Hermes Agent]]", "[[Fable]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[Alex Cheema]]", "[[Long Context]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, quantization, local-inference, open-weight-models, evals]
aliases: [Compression at the Edge]
---

A 46-minute panel at the AI Engineer World's Fair (posted 7 August 2026) on model compression for local and edge use, moderated by Chris Alexiuk ([[NVIDIA]], Nemotron), with [[Daniel Han]] ([[Unsloth]]), Asma Beevi (NVIDIA Model Optimizer), Merve Noyan ([[Hugging Face]]) and Parth Sareen ([[Ollama]]). The shared view: layers are very unequal, so mixed-precision quantization of a large model keeps far more than its size suggests; NVFP4 is NVIDIA's format; new architectures (linear attention) break old heuristics; and benchmarks are a weak check, so test the quant in a real harness or by KL divergence against BF16. Video: https://www.youtube.com/watch?v=J4_jCrTxMkk

No slides were shown; the one kept frame shows the panel ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).

![[raw/assets/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama/00-00-38.jpg]]

## Key Points

### What compression buys

- "No free lunch": compression always costs something, latency or quality (Sareen, 01:47). Beevi frames it as "same cost, more intelligence": training started in FP32 and now targets FP4, 8x less memory for almost the same quality (02:38) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- GLM 5.2 is 1.5 TB and Unsloth's dynamic quant shrinks it to 250 GB, 86% smaller but not "86% dumber": keep a few important layers at 16 bit and most at 1 or 2 bit (Han, 03:05–03:31; vendor claim). He says this recovers "76% of all accuracy" ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Quantization#Dynamic quantization]].
- Han's turning point was DeepSeek R1: a strong open reasoning model too large to run locally, where a 1.58-bit quant with some layers at higher precision "randomly worked" (04:58–05:25) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).

### Why layers differ (Han)

- Random rounding of 86% of the weights would make the model "100% dumber"; compression must use the architecture. First and last layers matter a lot, middle layers much less (12:35–12:46) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Reason he gives: a trillion-parameter model trained on about 30 trillion tokens does not saturate its weights, and backpropagation leaves many weights near zero that "you can literally just set ... to zero". Maybe at 300 trillion tokens compression stops working (12:46) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Choosing what to quantize is a combinatorial search, layer by layer, then pairs and triples of layers ("32 choose two"), and within tensors (13:46) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- The super weights paper: quantizing one single number makes the model about 20% worse, so that number has to be found and left alone (14:19–14:26) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).

### NVIDIA's practice (Beevi)

- NVIDIA Model Optimizer publishes quantized checkpoints on the Hugging Face Hub and targets less than 1% accuracy loss at FP4 across the benchmark suite it runs (Inference: "AA benchmarks" is Artificial Analysis's suite) (14:51; vendor target) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Layer sensitivity is uneven: linear-attention projection and QKV layers are sensitive, and some layers go to FP8 or BF16. A gradient-based sensitivity analysis with a solver (linear programming; "AutoQuantize" with a knapsack solver) picks per-layer formats (15:17–16:08, 30:39) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- **NVFP4**: a 4-bit float with micro-block scaling: every group of 16 values shares one FP8 scale factor. Beevi credits the block-scaling idea to bitsandbytes (Tim Dettmers); NVIDIA adopted "a similar but different design" (16:44–17:13) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- **PTQ vs QAD**: post-training quantization of a BF16 release to FP4 takes "a couple of hours" on Blackwell nodes even for trillion-parameter models; "our pain starts there", in evaluating the result against the model card. PTQ "works out of the box" above about 20 to 30B dense parameters, with heuristics such as quantizing sparse MoE layers aggressively. Below about 20B, quantization-aware distillation (QAD) is needed, which is getting harder: reasoning models are trained in many stages with RL and several expert teachers, and QAD on the wrong data "most commonly breaks the model" (29:38–32:02) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Quantization]].
- Next: weight compression may go to 1 to 3 bits but quantization alone is "close to the Pareto optimality"; the next gains are KV cache compression (8-bit is common; 4-bit holds for large models, small ones drop), compaction plus quantization for long-horizon reasoning, and sparsity. Hardware sparsity has existed on NVIDIA GPUs but is little used because it costs more accuracy; Rubin adds dynamic activation sparsity. Attention variants since DeepSeek's MLA (sparse, indexed attention) make each release harder (39:45–41:07) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[KV Cache#Shrinking the cache]].

### Big and compressed, or small and native

- Why compress GLM when Nemotron 3 Nano or small Gemma and Qwen models exist? Han cites a paper (unnamed) where a 120B model at 4 bit beats a 35B model at BF16 of the same disk size, so labs will keep training bigger models and compression becomes required: at 15 TB not even enterprises could serve them (22:13–22:51) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Small Language Models]].
- But small models are much faster: a large compressed model gives 5 to 10 tokens per second without enough GPU, a small one 200. Route: big model for planning, small model for execution (23:42–24:09) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Model Routing]].
- Noyan: when the Qwen team asked which single Qwen 3.6 checkpoint to release, the community chose the mid-size one, to quantize it rather than ask for small models; "the quants become smaller than the bigger models of yesterday" (27:42–28:09) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Open-Weight Models]].
- Beyond quantization, companies distill mid-size models into very small ones for jobs such as reranking that need no LLM output, "cutting like millions of costs" (Noyan, 20:43; anecdotal) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Fine-Tuning#Distillation]].

### Tooling and community

- QLoRA made fine-tuning possible "on a toaster", the free Colab T4; Hugging Face's TRL and bitsandbytes allow even GRPO with very little VRAM (Noyan, 08:19) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Fine-Tuning#Methods (SFT, LoRA, QLoRA)]].
- Hugging Face hired the llama.cpp team (Inference: the captions are garbled), and Noyan moved to that work; her second "wow" was running [[OpenClaw]] and [[Hermes Agent]] on long-horizon tasks with Qwen 3.6 quants, a model that "can fix its own harness" (09:00–09:27) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Hugging Face trained small VLMs when none existed: 256M was not good, 500M "somewhat good" and ran on an iPhone (27:02) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- [[Ollama]]'s side: it works with labs before release on model implementations (sometimes five variants of one model), picks a default quantization per model, tests it in harnesses, and leaves very small models at higher precision by default because they quantize poorly (33:36–34:41) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). Labs also ship their own formats: QAT checkpoints, MXFP4 for gpt-oss (25:02–25:36).
- Labs are starting to do QAT themselves; Sareen expects a mix of lab and community work (38:14) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).

### Architectures break heuristics (Han)

- The "Transformer++" era (dense, RMSNorm, a few tricks) has given way to hybrids: linear attention, sliding-window versus global layers, changed activations, even different layer-norm epsilons (35:17) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Quantizing the linear-attention layers looks fine on short tests, but on long-context benchmarks and in production "it becomes gibberish"; other layers (Inference: the MoE layers) go to 1 bit without breaking, and some can be deleted (36:15–36:48) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). Han welcomes the variety anyway. See [[Long Context]].

### How to know a quant is good

- Benchmarks point in the right direction but miss behaviour: Sareen runs a quant in Claude Code and sometimes "it doesn't feel just right" (18:34–19:01) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]).
- Benchmarks cover verifiable tasks rather than the vibe; a "quant arena" would be nice, but a paper by Singh and others at Cohere showed arenas are "very much hacked" (Inference: the Leaderboard Illusion paper) (Noyan, 19:44–19:56). Most jobs do not need a [[Fable]]-level model (20:43) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Agent Benchmarks]].
- Nobody compares the many community quants of a model comprehensively (44:14). Han prefers KL divergence over accuracy benchmarks, which need many sampled trials: pass calibration data through the BF16 and the quantized model, compare the output logits, and aim for zero distance at the smallest size; he points to the paper "Accuracy Is Not All You Need" (44:42–45:18) ([[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]). See [[Quantization#How to judge a quant]].

## Entities

- [[Unsloth]], [[Daniel Han]], [[NVIDIA]] (Model Optimizer, Nemotron, NVFP4), [[Hugging Face]], [[Ollama]], [[OpenClaw]], [[Hermes Agent]], [[Fable]].
- Chris Alexiuk, Asma Beevi, Merve Noyan and Parth Sareen are named in plain text (one appearance each in the wiki).

## Concepts

- [[Quantization]], [[Local Inference]], [[Small Language Models]], [[Open-Weight Models]], [[Model Routing]], [[KV Cache]], [[Fine-Tuning]], [[Agent Benchmarks]], [[Long Context]], [[Self-Hosted Inference]].

## Notable Quotes

- "There's absolutely zero free lunch." (Sareen, 01:47)
- "If you compress it by 86% it doesn't become ... useless." (Han, 03:05)
- "Our pain starts there because now we have to evaluate these models [to] match the model card." (Beevi, 30:06)

## Transcript Corrections

- 00:12 "Chris Alex" → "Chris Alexiuk" (description)
- 00:12 "Neotron", 05:25 "Neimatron" → "Nemotron" (wiki page NVIDIA alias)
- 00:12 "Enslaf", 26:39 "onslaught", 38:14 "on" → "Unsloth" (description)
- 00:38 "Volama", 09:46 "a Lama", 33:20 "Olaf's" → "Ollama" (description)
- 00:38 "Marv", 10:12 "Murvey", 25:02 "Murva" → "Merve" (description)
- 00:38 "I'm build NVIDIA model optimizer" → Asma, NVIDIA Model Optimizer (description, context)
- 02:08 "Kuwant", "QN 3.6", 05:25 "Quen", 09:00 "Q1 3.6", 10:12 "Quentin 3.6" → "Qwen 3.6" (VOCABULARY.md, context)
- 05:25 "GMA 4", 05:52 "jama" → "Gemma 4" (wiki page Gemma)
- 06:26 "sadity", 41:07 "sparity" → "sparsity" (context)
- 08:19 "Q Laura", 26:13 "Qura" → "QLoRA" (chapter title)
- 08:19 "bits and bites", 26:13 "bits and bittes" → "bitsandbytes"; 26:13 "Tim Demer's" → "Tim Dettmers" (context)
- 09:00 "acquired Lama CPPA kind of AUI hired llama CPP" → Hugging Face hired the llama.cpp team (Inference: context)
- 09:00 "open claw" → "OpenClaw" (wiki page)
- 14:51 "AA benchmarks" → Artificial Analysis benchmarks (Inference: context)
- 15:17 "QKB" → "QKV" (context)
- 17:13 "microlock" → "micro-block" (context)
- 19:01 "cloud code" → "Claude Code" (VOCABULARY.md)
- 19:44 "the Vive" → "the vibe" (context)
- 19:56 "singal ... cohhere" → Singh, Cohere (Inference: Leaderboard Illusion authors)
- 21:49 "reap quant" → REAP-compressed GLM (Inference: context; REAP is expert pruning)
- 22:13 "Bflow 16", 44:42 "Bflat 16" → "BF16" (description)
- 25:02 "Q8 at" → "QAT" (Inference: context)
- 25:36 "GPOSS" → "gpt-oss" (VOCABULARY.md)
- 27:02 "lava" → "LLaVA" (context)
- 30:39 "sparse MOS" → "sparse MoEs"; "napsack" → "knapsack" (context)
- 35:17 "transformer plus plus" → "Transformer++" (context)
- 36:15 "thee layers" → "the MoE layers" (Inference: context)
- 40:42 "comb action" → "compaction" (Inference: context)
- 44:42 "KI divergence", "KOD" → "KL divergence", "KLD" (description)
- 45:18 "collaboration data" → "calibration data" (context)

## Open Questions

- Han's "recover 76% of all accuracy" (03:31) is unclear: it may echo Unsloth's DeepSeek-V3.1 3-bit score of 75.6% against 76.1% ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]) rather than a 76% retention ratio. The wiki does not use it as a retention figure.
- Han's "a bigger model at 4 bit beats a smaller one at BF16" versus [[Alex Cheema]]'s "quantize to one bit and you're better off with a smaller model" ([[2026-05-26 Run Frontier AI at Home]]): compatible if the crossover sits between 4 and 1 bit; no source places it.
- Which layers NVIDIA keeps in FP4 and which at FP8 or BF16 is garbled at 15:17 ("we by default keep them in FP4 [?]").
- The paper comparing 120B at 4 bit with 35B at BF16 is not named.
