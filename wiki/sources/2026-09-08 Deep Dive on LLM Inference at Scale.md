---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-03-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-24-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-30-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-40-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-59-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-01-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-05-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-09-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-20-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-21-24.jpg]]"]
related: ["[[Harshul Jain]]", "[[KV Cache]]", "[[Inference Engines]]", "[[Self-Hosted Inference]]", "[[Inference Economics]]", "[[Quantization]]", "[[Prompt Caching]]", "[[Speculative Decoding]]", "[[Long Context]]", "[[GPU Kernels]]", "[[NVIDIA]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[SemiAnalysis]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[2026-10-20 Same GPU 50 Percent More Output]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, kv-cache, inference-engines, quantization, attention]
aliases: [Deep Dive on LLM Inference at Scale, LLM Inference at Scale Workshop, LLM Inference at Scale With First Principles]
---

A 90-minute beginner-to-intermediate workshop at the AI Engineer World's Fair (June 2026, posted 8 September 2026) by [[Harshul Jain]] (senior software engineer, Audible) and Tanmay Sah (independent AI researcher). It derives LLM serving cost from one memory equation: GPU memory = weights + KV cache + overhead, so the [[KV Cache]] decides how many users and how much context fit on a GPU. It then walks model-side optimizations (quantization, GQA/MLA attention, FlashAttention) and serving-side ones (PagedAttention, continuous batching, prefix caching, KV quantization), benchmarks vLLM against a Hugging Face baseline and against SGLang, and ends on engine choice: no difference on standard traffic, SGLang several times faster on agentic shared-prefix branching ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). Video: https://www.youtube.com/watch?v=y2W4FNAuPEA

All numbers are the speakers' own notebook runs on one small model (Mistral 7B, Qwen2.5-7B for the engine comparison) or slide figures; slides and notebooks are in github.com/harshuljain13/llm-inference-at-scale (runnable on free molab GPUs).

## Key Points

### Why inference cost matters

- Slide "Every interaction with AI is an inference call" (03:14): 52% of new code AI-authored, 1 in 7 PRs involve an agent; inference-as-a-service $23B in 2026 (from $18.6B in 2025) while cost per 1M tokens fell 1,200x and volume grew faster; "$72K per year for a 25-person team on Opus", with one 50-turn coding session about 1M tokens (slide figures, sources not shown) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Inference Economics]].
- Training is a one-time cost (GPT-3 about $4.6M), inference is a recurring operating cost that scales with every user, token and session; the two counters are using fewer tokens or optimizing inference (03:48–04:43). Jain cites [[SemiAnalysis]]: serving Google search with LLMs would be a $36B profit drain and needs queries under 0.5 cents (03:15) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-03-14.jpg]]

### Three pain points, one equation

- A naive server shows three symptoms (08:23–10:41): memory grows with context length, time to first token (TTFT) grows with context length, and throughput collapses because requests are served one after another. A fourth metric, inter-token latency (ITL), appears once decode is explained ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- About 95% of compute is in the transformer layers, and attention is the costly part: every token needs key, query and value vectors, so KV grows with input (12:24–14:27) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- **KV per token** for Mistral 7B: 2 (K and V) × 128 dimensions × 32 layers × 8 KV heads × 2 bytes ≈ 131 KB; 4K context ≈ 0.5 GB per user, 16K ≈ 2.1 GB; 80 users at 4K ≈ 42 GB, already more than a 24 GB card (14:53–16:05). Weights and overhead are fixed; only the leftover memory holds KV (16:12) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[KV Cache#Sizing the cache]].
- **Capacity equation** (slide, 30:08): available = GPU − weights − overhead; max_users = available ÷ (KV/token × context) = (80 − 14.5 − 8) GB ÷ (0.131 MB × 4096) ≈ 107 concurrent users on one A100-80, "without any optimizations and agreeing to increasing latency" ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-30-08.jpg]]

### Prefill, decode and the bandwidth wall

- Prefill builds K and V for all input tokens and computes attention in one compute-bound pass; its duration is TTFT, so longer prompts mean slower TTFT. Decode generates one token per step, computes attention only for the new token, and is memory-bound; each step's time is ITL (20:41–23:25) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- "The bandwidth wall" slide (24:54): HBM 80 GB at 2 TB/s, on-chip shared memory about 20 MB at 19 TB/s; decode reads the 14.5 GB of weights from HBM every step, so 2 TB/s ÷ 14.5 GB ≈ 138 tokens/s ceiling "before any math". "Decode is bottlenecked by how fast weights move, not how fast the GPU computes." On a roofline plot decode has low arithmetic intensity (FLOPs per byte moved), prefill high (25:32) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-24-54.jpg]]

- Decode time still rises slightly with input length (it re-reads all previous K and V) and with batch size, so ITL and TTFT both degrade as concurrency grows (27:44, 30:09) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

### The trade-off triangle and choosing a GPU

- With GPU and model fixed, KV per token is fixed, and context length trades against concurrent users; latency SLOs add a third axis, giving a quality–latency–throughput triangle where you pick two (29:40–31:04). Premium chat: quality and latency, fewer users per GPU. Asynchronous agent workloads: quality and throughput, "as many as concurrent tasks" (31:31) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- GPU choice: fix the dimension you care about most first (latency for premium chat, minimum batch size per GPU for async work), then compare GPUs on cost per million tokens; "a very expensive GPU ... could actually serve you the lowest cost per million tokens", if your max-users estimate is right (32:00, 34:58–36:37). The workshop's capacity calculator lists GPUs by VRAM, bandwidth, FLOPs and hourly cost ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Inference Economics]].

### Model-side optimizations (Tanmay Sah)

- **Weight quantization** (slide, 40:58): Mistral 7B is 14.5 GB in FP16, 7.2 GB in INT8 (2x), 3.6 GB in INT4/NF4 (4x); "every gigabyte freed becomes KV cache — more room, more users. Minor quality loss at INT4 on reasoning." gpt-oss-120B in BF16 is about 240 GB, FP8 about 120 GB, MXFP4 about 65 GB, which fits one H100 80 GB (39:30–40:53). Quality must be checked on an external benchmark rather than assumed; quantization can be post-training or quantization-aware during fine-tuning (41:53). Jain adds that benchmarks they studied showed lower throughput for INT8 (57:21) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Quantization]].

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-40-58.jpg]]

- **Attention variants** (44:13–47:51): multi-head attention (MHA, one KV head per query head), multi-query attention (MQA, one shared KV head, quality suffers), grouped-query attention (GQA, groups of query heads share KV heads; "no measurable quality loss", used by Mistral, Llama 3, Gemma, Qwen; "your baseline, not an optimization"), multi-head latent attention (MLA, compress K and V into a latent vector; needs a separate RoPE key component), and sparse attention such as DeepSeek Sparse Attention. The trade-off triangle slide (51:44) puts quality, memory efficiency and throughput at the corners, with linear attention, Mamba and sliding window as other options; "no single corner beats all the others" ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- Notebook scorecard (59:44): MHA about 524 KB/token, GQA-8 about 131 KB (4x), MLA about 1.2 KB, labeled 56x. Jain corrected this live: the demo forgot to multiply by layers, and MLA is about 14x smaller than MHA (59:44) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[KV Cache#Shrinking the cache]].

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-59-44.jpg]]

- **FlashAttention** (48:04): tiles Q, K and V into small blocks held in on-chip SRAM and tracks running statistics for an online softmax, instead of round-tripping full matrices through HBM; "no accuracy tradeoff ... just turn it on". It is orthogonal to GQA: it cuts HBM reads for the attention kernel (about 6x fewer) without changing KV size ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[GPU Kernels]].

### Serving-side optimizations

- The KV cache itself trades memory for compute: without it, each decode step recomputes K and V for all previous tokens, O(n²) (01:00:36) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- **PagedAttention** (slide, 01:01:42): without paging each request reserves a contiguous fixed block (2,048 slots) whatever it needs, so "~80% wasted to fragmentation"; with paging, small blocks are allocated on demand through a logical-to-physical map borrowed from OS virtual memory: KV-cache utilization "~20% → 95%+", "~4x concurrent users" ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[KV Cache#PagedAttention]].

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-01-42.jpg]]

- **Continuous batching** (01:03:30): static batching makes the GPU wait until every request in a batch finishes before taking the next; continuous batching admits new requests as slots free up, so the GPU is never idle ("No GPU slots to remain idle!") ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Inference Engines#Serving optimizations]].
- **Prefix caching** (01:05:06): "First user pays. Everyone else is free." Each turn reuses the whole prior conversation and computes only the new query; across 100 users sharing a system prompt, "up to 15x faster time-to-first-token" (slide). Jain credits vLLM with introducing it ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Prompt Caching]].
- **KV quantization** (01:05:06): quantize the cached keys and values so more tokens, more context or more users fit; all four levers are already in vLLM, "you don't really need to reinvent that wheel" ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

### vLLM benchmark (own run, H100, Mistral 7B)

Read from the notebook chart (01:09:56); vLLM by default enables PagedAttention, continuous batching and KV caching (01:07:58) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]):

| Configuration | Throughput (tok/s) | TTFT (ms) | ITL (ms) |
|---|---|---|---|
| Hugging Face baseline | 51 | 54 | 19 |
| vLLM default | 736 (14.6x) | 336 | 6.7 |
| + prefix caching | 1,034 (20.5x) | 125 | 6.8 |
| + prefix caching + KV quantization | 1,010 (20.0x) | 134 | 6.9 |
| all + n-gram speculation | 991 (19.6x) | 75 | 8.2 |

- Batching raises TTFT over the single-stream baseline; prefix caching then cuts it; KV quantization leaves speed about the same but lowers KV usage against users and context ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-09-56.jpg]]

### Speculative decoding and radix trees

- Sah (01:11:30): a small model drafts four or five tokens and the large model verifies them in one pass (slide 01:14:26: "verify all at once, replace only the misses", so output quality is identical); variants are self-speculative decoding (an auxiliary head on the target), EAGLE (a small model trained on features from one of the main model's layers, "better compared to these other technologies") and Medusa (parallel heads). His own view: "based on personal testing, I didn't find this speculative decoding useful at all", because of draft–target alignment ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Speculative Decoding]].
- **Radix-tree prefix matching** (SGLang's RadixAttention, 01:14:29–01:16:03): hash-based static prefix caching misses when a prompt changes slightly; a radix tree (a prefix tree that collapses single-child nodes) stores shared prefixes once at the root with branches reused, which suits agents that repeat the same system prompt hundreds of times. Slide: "Best for agents — it detects shared system prompts automatically", about 5x cache hit rate against vLLM (slide figure) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Prompt Caching]].
- TensorRT-LLM is an inference engine like vLLM and SGLang, NVIDIA-specific and optimized down to the hardware (01:16:37) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

### Choosing an engine

- Own benchmark (PDF, 01:20:04; NVIDIA H100 80GB PCIe, Qwen2.5-7B-Instruct fp16, vLLM 0.14.1, SGLang 0.5.13.post1, 20 concurrent users, 1,000 ShareGPT requests): standard API generation 29.79 req/s and 7,453 tok/s on vLLM vs 29.03 req/s and 7,279 tok/s on SGLang; TTFT 0.511 s (P99 3.61 s) vs 0.519 s (P99 3.97 s); "no statistical difference". An agentic branching workload (a proposal prompt, then a review-and-rate turn, repeated, as a tree of thoughts) took 4.80 s on vLLM with prefix caching vs 1.07 s on SGLang's native runtime; Sah calls SGLang "three to four times better", the table shows about 4.5x ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]). See [[Inference Engines#Choosing an engine]].

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-20-04.jpg]]

- Recommendation (01:20:24): vLLM for standard workloads, "the production default anyways"; try SGLang for agentic workloads ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- Clarifai's external benchmark of gpt-oss-120B (MoE) on H100/B200 (slide, 01:21:24): vLLM "the safe default" (most consistent TTFT under concurrent load, broadest support, simplest to operate); SGLang "wins on shared prefixes" (RadixAttention reuse on agent and multi-turn workloads); TensorRT-LLM "peak once compiled" (highest raw throughput and lowest TTFT on NVIDIA, at the cost of a long build, NVIDIA-only). "No universal winner — match the engine to the workload" ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-21-24.jpg]]

- Newer engines to watch (01:22:26): NVIDIA Dynamo (agentic session routing), Hugging Face's simple server, and a multimodal engine from Stanford (name unclear) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).
- The recipe (01:23:08): pick the model, quantize it to fit smaller memory, then get throughput from the serving optimizations of the right engine. What to study next: KV eviction, cache compression and hybrid memory ("world is moving towards having a separate KV cache engineering domain"), and distributed inference (01:24:45) ([[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]).

## Entities

- [[Harshul Jain]]: Audible senior software engineer, author of the open-source LLM inference handbook; ran the foundations and serving parts.
- Tanmay Sah: independent AI researcher (agent verifiers, world models) and senior quantitative modeler; ran the model-optimization and engine parts. No page (one talk).
- [[NVIDIA]]: TensorRT-LLM and Dynamo.
- vLLM, SGLang and TensorRT-LLM are covered on [[Inference Engines]]; Clarifai and molab (marimo's hosted notebooks, free GPUs) are mentioned in plain text.

## Concepts

- [[KV Cache]]: the workshop's central object; sizing, capacity, paging and shrinking.
- [[Inference Engines]]: what vLLM bundles by default and how to choose between engines.
- [[Self-Hosted Inference]]: hub.
- [[Inference Economics]]: cost per million tokens drives GPU choice.
- [[Quantization]], [[Prompt Caching]], [[Speculative Decoding]], [[Long Context]], [[GPU Kernels]].

## Notable Quotes

- "Decode is bottlenecked by how fast weights move, not how fast the GPU computes." (slide, 24:54)
- "First user pays. Everyone else is free." (slide, 01:05:06)
- "No universal winner — match the engine to the workload." (slide, 01:21:24)
- "World is moving towards having a separate KV cache engineering domain." (Jain, 01:24:45)

## Transcript Corrections

- 00:13 "Hershel Jan" → "Harshul Jain" (title, slide)
- 00:13, 00:48, 01:11:30 "Tanisha", "Tanme", "Tesha", "TME", "Tmet" → "Tanmay" (title, slide)
- 00:48 "MLA data platforms" → "ML and data platforms" (context; Inference)
- 06:28 "Moab", "MOLAB" → "molab" (marimo's notebook service; frame shows molab.marimo.io)
- 07:31, 14:27 "ML 7B", "Mistl 7B", "mist 7B", "Mistful 7B" → "Mistral 7B" (slide)
- 14:53 "131 KV" → "131 KB" (slide); "gate KV heads" → "eight KV heads" (slide: GQA-8)
- 21:06 "metricsh heavy", "metric math" → "matrix-heavy", "matrix math" (context)
- 25:32 "flip-flop operations" → "floating-point operations (FLOPs)" (context)
- 35:58 "H18GB", "am I 300x" → "H100 80GB", "AMD MI300X" (context; Inference)
- 39:30 "GPTOSS 120 billion" → "gpt-oss-120B" (slide, VOCABULARY.md); "BF float 16" → "BF16"; "MX FP4" → "MXFP4" (context)
- 52:24 "deep seat models" → "DeepSeek models" (context)
- 01:01:36 "page detention" → "PagedAttention" (slide)
- 01:04:53, 01:21:13 "VLM", "DB LLM" → "vLLM" (VOCABULARY.md)
- 01:07:30 "hugging phase" → "Hugging Face" (context)
- 01:11:30 "eagle" → "EAGLE" (VOCABULARY.md)
- 01:14:59, 01:16:03 "radics tree", "red x tree" → "radix tree" (slide)
- 01:16:03, 01:19:35, 01:20:46 "st lang", "SG lang", "HG lang", "SG link" → "SGLang" (slide, VOCABULARY.md)
- 01:16:37, 01:22:26 "tensor RT LLM", "tensor RTLM", "tenserati" → "TensorRT-LLM" (slide)
- 01:17:27 "shared GPT" → "ShareGPT" (benchmark PDF)
- 01:21:26 "clarify" → "Clarifai" (slide)

## Open Questions

- Tanmay Sah's employer: captions say "XAN cup bank corporation" [?]; the slide only says "Senior Quantitative Modeler".
- The Stanford multimodal engine: "MSAR engine" [?] (01:22:51).
- The YouTube description says 16,000 tokens × 80 users = 42 GB of KV; the talk's math (131 KB × 4K × 80 ≈ 42 GB) shows 42 GB is for 4K context. Inference: the description is wrong.
- Speculative decoding: Sah found it not useful in personal testing; Baseten reports 3.0x TPS with DFlash on one B200 (vendor-reported) ([[2026-09-19 What's New in Inference Engineering]]), and this workshop's own n-gram run gave the lowest TTFT but no throughput gain. Workload and drafter differ; no source reconciles them. See [[Speculative Decoding#Open Questions]].
- INT4 quality: the slide notes "minor quality loss at INT4 on reasoning", while Revolut claims "zero loss" at NVFP4 ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Different formats and models; neither measures coding quality.
- KV quantization: here it kept throughput about the same while cutting KV usage; Baseten rejects TurboQuant's 4-bit KV cache because it "cuts TPS by >50%" on Blackwell ([[2026-09-19 What's New in Inference Engineering]]). The workshop does not say which KV precision vLLM used (Inference: probably FP8).
- The 5x radix cache-hit figure and the 15x TTFT figure are slide claims without a stated setup.
