---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-00-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-15-38.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-20-from-46-to-90-fine-tuning-tiny-llms-for-on-device-agents-cor]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-18-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-03-tlms-tiny-llms-and-agents-on-edge-devices-with-litert-lm-cor/00-13-16.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]"]
related: ["[[2026-04-27 Gemma 4 Deep Dive]]", "[[Kaggle]]", "[[Cassidy Hardin]]", "[[Open-Weight Models]]", "[[FunctionGemma]]", "[[LiteRT-LM]]", "[[Google AI Edge Gallery]]", "[[Gemini]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Pretraining]]", "[[Fine-Tuning]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[Liquid AI]]", "[[Cormac Brick]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[2026-04-29 Training Frontier Small Models]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Quantization]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Unsloth]]", "[[Daniel Han]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[GPU Kernels]]", "[[Long Context]]", "[[Ollama]]", "[[Hugging Face]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, llm-models, google, gpu-kernels]
aliases: [Gemma 4, Gemma 3, Gemma 3n, Gemma 4 E2B, Gemma 4 E4B, Gemma 4 26B, Gemma 4 26B A4B, Gemma 4 31B, Gemma 3 270M, Gemma 3 1B, Gemma 3 1B IT, Gemma 3 27B, Google Gemma, Gemma models, EmbeddingGemma, Embedding Gemma]
---

Google DeepMind's family of open-weight models, the open sibling of [[Gemini]]. Gemma 4 (launched early April 2026) has four models, E2B and E4B for on-device use, a 26B A4B mixture of experts and a 31B dense model, all natively multimodal and released under Apache 2.0 ([[2026-04-27 Gemma 4 Deep Dive]]). Gemma 4 E2B and E4B are also the base models of Gemini Nano on Android ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

## Details

### Versions

- **Gemma 3**: introduced vision across all sizes; handled odd image shapes with pan and scan (split into padded squares) ([[2026-04-27 Gemma 4 Deep Dive]]). Smallest members Gemma 3 270M and Gemma 3 1B IT; Gemma 3 270M interleaves sliding-window attention and GQA (5:1, 18 layers) ([[2026-04-29 Training Frontier Small Models]]).
- **Gemma 3n**: the first open Gemma with audio, vision and text ([[2026-04-27 Gemma 4 Deep Dive]]).
- **Gemma 4** (four sizes, early April 2026; "last week" in a talk posted 27 April, Arena scores dated 4/2/26) ([[2026-04-27 Gemma 4 Deep Dive]]):

| Feature | E2B | E4B | 26B A4B | 31B |
|---|---|---|---|---|
| Architecture | Dense, 35 layers | Dense, 42 layers | MoE, 128 experts, 8 active, ~4B active | Dense, 60 layers |
| Context window | 128K | 128K | 256K | 256K |
| Input modalities | Text, vision, audio | Text, vision, audio | Text, vision | Text, vision |
| Target hardware | Pixel & Qualcomm | Pixel & Qualcomm | MacBook / Cloud | V100 32GB |

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-00-52.jpg]]

- Derived Google models: [[FunctionGemma]] (270M, function calling, December 2025, Gemma 3 technology) and the ASR and text-polishing engines of Google AI Edge Eloquent (a few hundred million parameters each, Gemma 3 technology) ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).

### Architecture (Gemma 4)

- Interleaved attention: 5:1 local (sliding window) to global layers, 4:1 in E2B; windows of 512 tokens (small models) and 1,024 (large); the last layer is always global ([[2026-04-27 Gemma 4 Deep Dive]]).
- Grouped-query attention: 2 queries per KV head in local layers (head length 256), 8 per KV head in global layers with KV heads doubled to length 512 to compensate ([[2026-04-27 Gemma 4 Deep Dive]]).
- MoE (26B): one shared expert, three times the size of the others and always on, plus 128 small FFN experts with 8 routed per token ([[2026-04-27 Gemma 4 Deep Dive]]).
- **Per-layer embeddings (PLE)** in E2B and E4B: besides the standard embedding table (vocabulary 262,144; width 1,536 or 2,560), every layer has its own 256-dim embedding table, projected up to model width at the end of each decoder block. The tables live in flash, not VRAM, so E2B runs on an effective 2.3B parameters out of 5.1B total ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-32.jpg]]

- Vision: 550M ViT (31B, 26B) or 150M ViT (E2B, E4B); 16×16 patches pooled 3×3 into soft tokens; variable aspect ratio and resolution with a developer-chosen budget of 70, 140, 280, 560 or 1120 soft tokens per image (higher for OCR and object detection) ([[2026-04-27 Gemma 4 Deep Dive]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-15-38.jpg]]

- Audio (E2B, E4B): mel-spectrogram tokenizer with two 2D convolution downsampling layers (N/4 soft tokens) and a 305M, 12-layer conformer encoder, for speech recognition and translation ([[2026-04-27 Gemma 4 Deep Dive]]).
- Normalization: the dense decoder block is token embedding → RMSNorm → attention → RMSNorm → FFN → RMSNorm → LM head ([[2026-04-27 Gemma 4 Deep Dive]]). Per the FlashNorm co-author, Gemma 4's QKV-normalization follows an RMSNorm → linear → RMSNorm pattern, so the first norm is redundant and can be removed, "saving one full norm per block"; Gemma 3's QK-norm skips V, so there the pre-norm survives ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[GPU Kernels#FlashNorm and RMSNorm]].
- Capabilities: native thinking mode, function calling and structured JSON output ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Structured Outputs]].

### Benchmarks (vendor-reported)

- Gemma 4 31B and 26B A4B score 1452 and 1441 on Arena AI (text, 2 April 2026), against 1365 for Gemma 3 27B, and both rank in the top six open models ([[2026-04-27 Gemma 4 Deep Dive]]).
- Selected rows (31B / 26B A4B / E4B / E2B / Gemma 3 27B): AIME 2026 89.2 / 88.3 / 42.5 / 37.5 / 20.8%; LiveCodeBench v6 80.0 / 77.1 / 52.0 / 44.0 / 29.1%; GPQA Diamond 84.3 / 82.3 / 58.6 / 43.4 / 42.4%; τ2-bench 86.4 / 85.5 / 57.5 / 29.4 / 6.6%. Full table on the source page ([[2026-04-27 Gemma 4 Deep Dive#Benchmarks and ranking (vendor-reported)]]). See [[Agent Benchmarks]].

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-52.jpg]]

- Small-model comparisons by a competitor: [[Liquid AI]] reports LFM2.5-350M ahead of Gemma 3 1B IT on several benchmarks and on CPU and GPU throughput (vendor claims about a competitor) ([[2026-04-29 Training Frontier Small Models]]).

### Licensing

- Gemma 4 is Apache 2.0, chosen to make the models easier to adopt from testing to deployment ([[2026-04-27 Gemma 4 Deep Dive]]). Earlier Gemma generations' terms are not covered by an ingested source.

### Deployment

- Self-host any size: Hugging Face (pre-trained and instruction-tuned checkpoints), [[Kaggle]], Ollama (day-zero support, local inference and high-concurrency serving) ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Self-Hosted Inference]].
- Hosted: AI Studio and Vertex AI (Model Garden) for 31B and 26B only ([[2026-04-27 Gemma 4 Deep Dive]]).
- On device: [[LiteRT-LM]] runs Gemma 4 on Android, iOS, Chrome and desktop; [[Google AI Edge Gallery]] runs agent skills on Gemma 4 on a phone; Android's AICore exposes Gemini Nano built on Gemma 4 E2B/E4B ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Quantized variants: no source names the precisions Google ships; memory needs at 8 bits below. See [[Quantization]].
- Memory at 8 bits (partly legible slide, May 2026): E2B about 2B parameters in VRAM, 4.6 GB; E4B 4B, 7.5 GB; 26B A4B 26 GB; 31B 31 GB. LiteRT-LM memory-maps the per-layer embeddings and reads one row per decoded token, so the full PLE table is never loaded ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Speed: Gemma 4 E4B on LiteRT-LM (vendor, 2026-04-08), for example 1,293 / 22.1 tok/s prefill/decode on an S26 Ultra GPU, 1,189 / 25.1 on an iPhone 17 Pro GPU, 51 / 3.2 on a Raspberry Pi 5 CPU; table on [[Local Inference#Hardware and measured speeds]] ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- Checkpoints: PT (right after pre-training, for full fine-tuning on a large corpus) and IT (instruction-tuned); Google publishes both for larger models ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).
- EmbeddingGemma: a 300M text-embedding model for RAG, published September 2025 ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]).

- Launch bugs fixed by [[Unsloth]] (self-reported): wrong activation function and wrong precision in Gemma 1, 2 and 3, infinite activations in Gemma 3n and [[FunctionGemma]] ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Han names Gemma 26B (Inference: Gemma 4 26B A4B) among the most popular consumer-GPU models, and a diffusion Gemma model reaching about 2,000 tok/s as an architectural (software) speed-up ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Relationships

- Open-weight sibling of [[Gemini]]; base of Gemini Nano ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Parent family of [[FunctionGemma]] ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Presented by [[Cassidy Hardin]] (Gemma 4 architecture) and used by [[Cormac Brick]] (on-device) ([[2026-04-27 Gemma 4 Deep Dive]]; [[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Landscape and comparisons with other open families on [[Open-Weight Models]]; size classes on [[Small Language Models]].
- See also: [[Long Context]].

## Open Questions

- Gemma 3 270M as a base model: Liquid AI says 63% of its parameters are embeddings (effective size about 100M), a distillation artifact that wastes memory ([[2026-04-29 Training Frontier Small Models]]); Google fine-tunes the Gemma 3-based 270M FunctionGemma to over 90% on eight of ten app-intent functions ([[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]). The Gemma 4 talk does not discuss Gemma 3 270M, but it shows Google's design stance: Gemma 4 E2B/E4B keep a 262K vocabulary and add per-layer embedding tables, accepting a large share of non-compute parameters (5.1B total vs 2.3B effective) and moving them to flash instead of shrinking them ([[2026-04-27 Gemma 4 Deep Dive]]). Inference: both sides agree embedding parameters are not "working" parameters (Liquid's "effective size", Google's "effective" models); they disagree on whether to cut them or offload them. No source benchmarks the two approaches on the same task or device.
- MoE active parameters: 3.8B or 3.9B (speaker) versus "4B active" (slides) ([[2026-04-27 Gemma 4 Deep Dive]]).
- Context window: the deep dive's slide gives 128K for E2B/E4B and 256K for 26B A4B and 31B ([[2026-04-27 Gemma 4 Deep Dive]]); in Cormac Brick's workshop Q&A an audience member says 32K for E2B/E4B and 128K for the medium models, and Brick agrees while deferring to the Gemma team; Gallery defaults to about 8K-12K for speed ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). The researcher's slide is likely authoritative; 32K may reflect a runtime limit.
- Gemma 4 E4B throughput and 8-bit memory figures now exist, but only as a vendor snapshot without quantization or context settings ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]); no figures for 26B A4B or 31B throughput.
