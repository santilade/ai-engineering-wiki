---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-00-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-00-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-01-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-02-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-04-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-05-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-06-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-07-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-07-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-09-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-11-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-12-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-12-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-13-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-15-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-17-24.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-18-04.jpg]]"]
related: ["[[Cassidy Hardin]]", "[[Gemma]]", "[[Open-Weight Models]]", "[[Small Language Models]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Pretraining]]", "[[Structured Outputs]]", "[[Agent Benchmarks]]", "[[Gemini]]", "[[Liquid AI]]", "[[2026-04-29 Training Frontier Small Models]]", "[[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]", "[[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]", "[[Long Context]]", "[[Ollama]]", "[[Hugging Face]]", "[[KV Cache]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, llm-models, model-architecture, on-device, google]
aliases: [Gemma 4 Deep Dive, Cassidy Hardin Gemma 4 Talk]
---

A 19-minute talk by [[Cassidy Hardin]] (researcher, Google DeepMind) at AI Engineer Europe (posted 27 April 2026), about a week after the Gemma 4 launch. It walks through the four [[Gemma]] 4 models (E2B, E4B, 26B A4B MoE, 31B dense), the move to Apache 2.0, the architecture changes (5:1 local/global attention with sliding windows, grouped-query attention with wider global KV heads, the first Gemma mixture of experts, per-layer embeddings stored in flash for the on-device models), variable-resolution vision with selectable token budgets, a conformer audio encoder, and where to download or host the models ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]). Video: https://www.youtube.com/watch?v=_A367W_qvc8

All benchmark and ranking numbers are Google's own (vendor-reported).

## Key Points

### The four models

- Gemma 4 comes in four sizes (00:52): two "effective" models (E2B, E4B) for on-device use on phones, iPads and laptops; a 26B mixture-of-experts model, "the first ever Gemma MoE"; and a 31B dense model ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- Slide "Gemma 4 Models" (00:52) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]):

| Feature | E2B | E4B | 26B A4B | 31B |
|---|---|---|---|---|
| Architecture | Dense | Dense | MoE (4B active) | Dense |
| Context window | 128K | 128K | 256K | 256K |
| Modalities (input) | Text, vision, audio | Text, vision, audio | Text, vision | Text, vision |
| Target hardware | Pixel & Qualcomm | Pixel & Qualcomm | MacBook / Cloud | V100 32GB |

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-00-52.jpg]]

- All models output text only; the effective models take vision, text and audio input (03:30) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- **31B dense** (02:26, slide): "wide dense model with 60 layers", purpose-built for advanced reasoning; 256K context with a 1,024-token sliding window and a 5:1 local/global layer ratio; native support for thinking mode, function calling and structured JSON output for autonomous workflows. Ranked #3 on the global Arena AI leaderboard, "rivaling models 20x its size" ([02:26](https://www.youtube.com/watch?v=_A367W_qvc8&t=146s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]). See [[Structured Outputs]].

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-02-58.jpg]]

- **26B MoE** (02:59): 128 experts, 8 active per token, about 3.8-3.9B active parameters per forward pass (she says both; the slide says "4B active") ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- **E2B** (03:48, slide "High-Efficiency Reasoning"): per-layer embeddings, 128K context with a 512-token sliding window, 4:1 local/global ratio, audio + vision + text input ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-48.jpg]]

### Benchmarks and ranking (vendor-reported)

- Both large models rank in the top six open models on Arena AI (01:42). The "Model Performance vs Size" chart plots Arena Elo against total parameters (log scale): gemma-4-31B-thinking about 1452 and gemma-4-26B-A4B-thinking about 1441, next to much larger open models such as glm-5 (about 1457), kimi-k2.5-thinking (about 1455), qwen3.5-397b-a17b (about 1450), deepseek-v3.2-exp-thinking (about 1425), qwen3.5-122b-a10b and mistral-large-3 (about 1416), qwen3.5-27b (about 1404) and gpt-oss-120b (about 1354) (values read from the chart) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-01-42.jpg]]

- Benchmark table (03:52; Gemma 4 instruction-tuned models in thinking mode against Gemma 3 27B IT) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]):

| Benchmark | Gemma 4 31B IT | Gemma 4 26B A4B IT | Gemma 4 E4B IT | Gemma 4 E2B IT | Gemma 3 27B IT |
|---|---|---|---|---|---|
| Arena AI (text), as of 4/2/26 | 1452 | 1441 | – | – | 1365 |
| MMMLU (multilingual Q&A, no tools) | 85.2% | 82.6% | 69.4% | 60.0% | 67.6% |
| MMMU Pro (multimodal reasoning) | 76.9% | 73.8% | 52.6% | 44.2% | 49.7% |
| AIME 2026 (math, no tools) | 89.2% | 88.3% | 42.5% | 37.5% | 20.8% |
| LiveCodeBench v6 (competitive coding) | 80.0% | 77.1% | 52.0% | 44.0% | 29.1% |
| GPQA Diamond (science, no tools) | 84.3% | 82.3% | 58.6% | 43.4% | 42.4% |
| τ2-bench (agentic tool use) | 86.4% | 85.5% | 57.5% | 29.4% | 6.6% |

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-03-52.jpg]]

- Inference: the biggest generational jump is agentic tool use (τ2-bench 6.6% for Gemma 3 27B to 86.4% for Gemma 4 31B), and the 26B MoE stays within about 1-3 points of the 31B dense on every row while activating about 4B parameters. See [[Agent Benchmarks]].

### Licensing

- Gemma 4 moves to an **Apache 2.0** license, "deliberately done in order to make our models more accessible for the everyday developer", from testing through deployment (01:54) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

### Attention: interleaved local/global layers and GQA

- Dense decoder block (04:24): token embedding → RMSNorm → (local or global attention) → RMSNorm → FFN → RMSNorm → LM head, with residual adds ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- **5:1 local to global layers** (4:1 for E2B). Local layers attend over a sliding window, 512 tokens in the small models and 1,024 in the large ones; global layers attend to all preceding tokens, and the last layer is always global (04:24–05:37) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-04-48.jpg]]

- Global layers stay "quite memory intensive and expensive to run", so Gemma 4 uses **grouped-query attention** with different groupings per layer type: local layers group 2 queries per shared key/value head (head length 256); global layers group 8 queries per KV head, and to offset the quality loss from fewer KV heads the global key/value heads are doubled to length 512 ([05:52](https://www.youtube.com/watch?v=_A367W_qvc8&t=352s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- She credits GQA with "significant performance improvements without massive memory cost" in serving; the attention changes apply to all models (06:24) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]). Inference: fewer KV heads on the global (full-context) layers is what shrinks the KV cache at long context, which matters for self-hosted serving memory. See [[Self-Hosted Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-05-52.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-06-24.jpg]]

### Mixture of experts (26B A4B)

- The FFN of the dense block is replaced by an MoE layer (30 decoder blocks on the slide): one constant shared expert, activated on every pass and three times the size of a regular expert, plus 128 small feed-forward experts of which the router picks 8 per pass ([06:51](https://www.youtube.com/watch?v=_A367W_qvc8&t=411s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-07-18.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-07-40.jpg]]

### Effective models and per-layer embeddings (PLE)

- "Effective" means the parameters needed to run the model versus the total representational parameters: E2B runs on an effective 2.3B parameters with a representational depth of 5.1B ([07:44](https://www.youtube.com/watch?v=_A367W_qvc8&t=464s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- The standard token embedding table stays: vocabulary 262,144, embedding size 1,536 (E2B) or 2,560 (E4B) (08:36, slide) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-09-12.jpg]]

- **Per-layer embeddings**: each layer also has its own embedding table over the full vocabulary, with dimension only 256; 35 layers in E2B and 42 in E4B. At the end of each decoder block the model looks up the token's 256-dim per-layer embedding and projects it up to the model width (1,536 or 2,560) (09:13–10:32) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- The key deployment trick: the PLE tables are stored **in flash memory instead of VRAM**. "VRAM is one of the largest constraints on on-device. It's where you quickly run out of memory in phones and laptops", so moving the extra tables to flash gives inference gains "without having an expensive cost of this additional storage and memory" ([09:13](https://www.youtube.com/watch?v=_A367W_qvc8&t=553s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-10.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-10-32.jpg]]

- Inference: 262,144 × 256 × 35 is about 2.3B parameters of per-layer tables for E2B, which roughly matches the gap between its 5.1B total and 2.3B effective parameters; the talk does not state this breakdown.

### Vision: variable aspect ratio and resolution

- Gemma 3 introduced vision across all sizes; Gemma 3n was the first open audio + vision + text Gemma; Gemma 4 is natively multimodal from the start of training (11:06) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- Encoders: a 550M-parameter ViT for 31B and 26B, a 150M ViT for E2B and E4B (11:36, slide) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-11-36.jpg]]

- Pipeline (12:20): image → 16×16-pixel patches → flattened and linearly projected to patch embeddings → transformer encoder with positional embeddings. With variable aspect ratios the same patch index sits in a different place (a 4×2 image versus a 3×3 one), so spatial position encoding must be passed to the model (12:46) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-12-20.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-12-46.jpg]]

- **Selectable soft-token budget** (12:02, 13:28): developers choose how many tokens each image gets, from five budgets (70, 140, 280, 560, 1120) available on all models. Use a high budget for OCR, object detection and spatial recognition; a low one when the app is mostly text. This replaces Gemma 3's pan and scan, which split an image into padded squares processed as two to four separate images ([14:22](https://www.youtube.com/watch?v=_A367W_qvc8&t=862s)) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-13-28.jpg]]

- Each 3×3 grid of patches is pooled into one soft token (N patches → N/9 soft tokens → linear projection → model); a budget of 280 equates to 2,520 patches; leftover areas are padded (15:00, 16:11) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- Slide "Vision Encoder: Variable Resolution Budgets" for square images (15:39) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]):

| Soft tokens (budget) | Max res (square) | Patches (square) | Pooled embeddings |
|---|---|---|---|
| 70 | 384 × 384 | 24 × 24 = 576 | 8 × 8 = 64 |
| 140 | 528 × 528 | 33 × 33 = 1,089 | 11 × 11 = 121 |
| 280 | 768 × 768 | 48 × 48 = 2,304 | 16 × 16 = 256 |
| 560 | 1,104 × 1,104 | 69 × 69 = 4,761 | 23 × 23 = 529 |
| 1120 | 1,584 × 1,584 | 99 × 99 = 9,801 | 33 × 33 = 1,089 |

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-15-38.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-10.jpg]]

### Audio (E2B and E4B only)

- Audio targets speech recognition and translation. A 305M-parameter **conformer** audio encoder processes embeddings rather than tokens; 12 layers with 2D convolution layers (16:31, slide) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).
- Audio tokenizer (16:58): raw audio → mel spectrogram → N mel chunks → two 2D convolution layers that downsample → N/4 soft tokens, which feed the conformer and then a linear projection into the model. The conformer block resembles the dense/MoE blocks (FFN, local attention, FFN, RMSNorm) with an added convolution layer (17:25) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-30.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-16-58.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-17-24.jpg]]

### Getting the models

- Slide "Get Started with Gemma 4" (18:04) ([[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]):
  - **Download and self-host (all sizes)**: Hugging Face (pre-trained and instruction-tuned checkpoints for E2B, E4B, 26B, 31B); Kaggle (weights, plus a "Gemma 4 Good" challenge); Ollama ("day-zero support for local inference and high-concurrency serving").
  - **Cloud hosted (31B and 26B only)**: AI Studio for prototyping without infrastructure and testing function calling and structured JSON output in the browser; Vertex AI for "commercial-grade security" and Vertex Model Garden integration.

![[raw/assets/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind/00-18-04.jpg]]

## Entities

- [[Cassidy Hardin]]: speaker, researcher at Google DeepMind.
- [[Gemma]]: the model family; this talk is the main source for Gemma 4's architecture.
- [[Gemini]]: Google DeepMind's proprietary sibling (not discussed here; Gemma 4 E2B/E4B are Gemini Nano's base models per [[2026-05-20 Fine-Tuning Tiny LLMs for On-Device Agents]]).
- Mentioned in plain text: Hugging Face, Kaggle, Ollama, AI Studio, Vertex AI, Arena AI leaderboard, Gemma 3n, models on the Elo chart (GLM-5, Kimi K2.5, Qwen3.5, DeepSeek V3.2, Mistral Large 3, gpt-oss-120b).

## Concepts

- [[Open-Weight Models]]: Gemma 4 ranks among the top open models; Apache 2.0 licensing.
- [[Small Language Models]] and [[Local Inference]]: effective models, per-layer embeddings in flash, Pixel and Qualcomm targets.
- [[Self-Hosted Inference]]: GQA for KV-cache cost, MoE with about 4B active, V100 32GB target, Ollama serving.
- [[Pretraining]]: architecture choices (attention pattern, vocabulary and embedding design, native multimodality).
- [[Structured Outputs]]: native JSON output and function calling.
- [[Agent Benchmarks]]: τ2-bench and LiveCodeBench results.
- Quantization: not discussed; the talk gives no quantized sizes or memory figures for any model.

## Notable Quotes

- "VRAM is one of the largest constraints on on-device. It's where you quickly run out of memory in phones and laptops." (09:33)
- On Apache 2.0: "This was deliberately done in order to make our models more accessible for the everyday developer." (01:54)
- On the 31B: "This is outperforming models over 20 times its size." (02:36)

## Transcript Corrections

- 01:42 "the LM the LM arena" → "Arena AI leaderboard" (slide "Arena AI (text)"; the speaker means the LMArena leaderboard)
- 02:36 "the global arena for the AI leaderboard" → "the global Arena AI leaderboard" (slide)
- 11:06 "Gemma 3N" → "Gemma 3n" (Google's name for the model)
- 16:11 "pull this together" → "pool this together" (slide "Pooling", "Pooled Embeddings")
- 18:07 "Vertex" → "Vertex AI" (slide)

## Open Questions

- Active parameters of the MoE: the speaker says 3.9B (01:19) and 3.8B (02:59); the slides say "4B active" and "26B A4B".
- Budget 280 is said to equal 2,520 patches (280 × 9) at 15:00, while the table lists 48 × 48 = 2,304 patches for a 280-token square image (16 × 16 = 256 pooled embeddings); the budget seems to be a maximum, with the actual count depending on image shape.
- The "#3 on the global Arena AI leaderboard" claim for the 31B: the chart and the "top six of all open-source models" remark suggest the ranking is among open models; the talk does not say.
- No memory, quantization, throughput or latency figures for any model, and the V100 32GB target for the 31B is not explained (precision unstated).
- Bearing on the [[Liquid AI]] critique of embedding-heavy small models ([[2026-04-29 Training Frontier Small Models]]): Gemma 4's effective models keep a 262K vocabulary and add per-layer embedding tables, accepting a large non-compute parameter share but moving it to flash rather than shrinking it. The talk does not discuss Gemma 3 270M. See [[Gemma#Open Questions]].
- Context window: this talk's slide gives 128K for E2B/E4B and 256K for the larger models; in Cormac Brick's workshop Q&A 32K (E2B/E4B) and 128K (medium) are accepted from the audience ([[2026-05-03 Tiny LLMs and Agents on Edge Devices with LiteRT-LM]]). Inference: this slide is likely authoritative.
