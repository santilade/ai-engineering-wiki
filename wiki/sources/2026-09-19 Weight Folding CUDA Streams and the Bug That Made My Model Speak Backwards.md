---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]"]
related: ["[[Filip Makraduli]]", "[[Superlinked]]", "[[GPU Kernels]]", "[[Self-Hosted Inference]]", "[[Small Language Models]]", "[[Quantization]]", "[[Gemma]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[Modal]]", "[[2026-06-02 What Lies Beneath the API]]", "[[Guardrail Classifiers]]", "[[Inference Engines]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, gpu-kernels, inference, model-architecture, debugging, superlinked]
aliases: [Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards, FlashNorm Talk, Filip Makraduli FlashNorm Talk]
---

A 17-minute talk by [[Filip Makraduli]] ([[Superlinked]]) in the Inference track of the AI Engineer World's Fair (2 July 2026; posted 19 September 2026) on FlashNorm (arXiv:2407.09577, co-written with Nils Graef): three exact algebraic rewrites of RMSNorm that fold the norm's gain into the next matmul, defer the scalar divide so it runs in parallel with the matmul, and drop a redundant norm. The second rewrite needed hand-written CUDA with two streams, and a missing barrier made the model emit every token one decode step late. The talk ends on why this kind of kernel work needs an inference stack you own, pitching Superlinked's open-source engine SIE ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). Video: https://www.youtube.com/watch?v=c1hGBoWw20A

Speed numbers come from the speaker's own paper; the SIE half of the talk is a product pitch by its maker, and its GPU-efficiency figures are labelled "illustrative model shown" on the slides.

## Key Points

### Why RMSNorm costs so much time

- Slide "RMSNorm does almost none of the math but takes a quarter of the time" (02:16): about 2.5% of the FLOPs but 24.6% of decode time, "10x more time than math"; one decode step runs RMSNorm 33 times, "and each run costs more to launch than to compute. And in every layer, the big matmul has to wait for the norm in front of it." Measured on Llama-3.2-1B-Instruct, bf16, decode on an A100 (FlashNorm Table 5; the FLOP bar is derived from the paper's "an order of magnitude above their FLOP share") ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- "The GPU is not slow at math, it is slow at everything else" (03:06). The slide names three costs ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]):

| Cost | What happens | Fix |
|---|---|---|
| Starting work | every piece of GPU work costs about 10 µs to start; RMSNorm's math takes about 1 µs; 33 starts per token | fuse each norm into the matmul next to it |
| Moving data | one token means reading every weight from memory once; the math finishes instantly, the reading does not | folding means less to read, fusing fewer trips |
| Waiting | the matmul waits for the norm in front of it (slide cut off) | defer the divide |

- Bigger batches share the weight reads across requests, "but the norm still runs for every token" (slide) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- The analogy is FlashAttention: it defers the softmax until after the multiply; FlashNorm defers the RMS divide (01:32, slide "FlashAttention defers the softmax, FlashNorm defers the RMS") ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-02-16.jpg]]

### Three exact rewrites

Slide "FlashNorm: three exact rewrites of RMSNorm → linear" (04:22), with z = RMSNorm(a) W, RMSNorm(a)ᵢ = aᵢ / RMS(a) · gᵢ ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]):

| Proposition | Rewrite | Effect |
|---|---|---|
| 1. Weightless normalization (weight folding) | W* = diag(g) W, so z = a / RMS(a) · W* | gain g deleted from the checkpoint, computed once offline: one less weight load and one less multiply per norm; holds with or without bias |
| 2. Deferred normalization | z = (a W*) · 1/RMS(a) | in a bias-free layer the matmul a W* and the reduction 1/RMS(a) are independent, so they run in parallel and combine with one scalar multiply |
| 3. Cancellation of pre-normalization | RMSNorm(a/RMS(a) · W*) = RMSNorm(a W*) | in RMSNorm → linear → RMSNorm the first norm is redundant (RMS is scale-invariant) and is removed |

- Proposition 3 applies to newer architectures that normalize twice (04:22, 05:48). The slide says it "fires in Gemma 4 QKV-normalization and DeepSeek-V2 MLA latent norm, saving one full norm per block", while Gemma 3's QK-norm skips V, "so there the pre-norm survives" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). See [[Gemma]].
- All three are proven algebraically in the paper (04:48) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-04-22.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-04-58.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-05-48.jpg]]

### Making proposition 2 real: tensor cores and CUDA cores in parallel

- Proposition 1 is easy: the Transformer Tricks repo applies it to any model, through a function the speaker calls "flashify" (06:10, 10:58). Proposition 2 needs kernel work and "you cannot just do this in Python" ([08:24](https://www.youtube.com/watch?v=c1hGBoWw20A&t=504s)) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Tensor cores and CUDA cores are separate silicon (07:18 slide): tensor cores run the matmul ("blazing fast at matmuls and useless at everything else"); CUDA cores run the 1/RMS reduction (elementwise ops, reductions, square roots) and sit idle during the matmul, so deferred normalization fills them ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- What overlap buys (07:58, FlashNorm Fig. 8, n = 512, m = 128): sequentially the matrix unit idles while the vector unit computes RMS and scale, 24 cycles; with FlashNorm the matmul and RMS run at once, 17 cycles, 29% fewer. "Same arithmetic, two schedules: the scalar 1/RMS gates the matmul, and FlashNorm removes the gate" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-07-18.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-07-58.jpg]]

### The bug: a model that spoke backwards

- Symptom (06:36 slide): prompt "The transformer architecture revolutionized NLP because"; expected "it allowed parallel processing of input sequences with self-attention…"; got "because it allowed parallel processing of input sequences with…", a one-step lag. "Every token one decode step late, a stuttering echo that drifts further the longer it runs. Only on long greedy decode, never in the unit tests. The cause was a missing GPU stream barrier; the fix was two lines of CUDA" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Unit tests passed and perplexity looked normal; only long generations showed it ([08:45](https://www.youtube.com/watch?v=c1hGBoWw20A&t=525s)) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- The plan in code (08:32 slide, "The parallel plan is two streams and a join"): `matmul<<<grid, block, 0, stream_A>>>(x, W_star, y_unscaled)` on tensor cores, `rms_recip<<<grid, block, 0, stream_B>>>(x, s)` on CUDA cores, then `post_scale<<<grid, block, 0, post_stream>>>(y_unscaled, s, y)`, annotated "this is where it went wrong". The comment on the slide states the rule: "a stream is an ordered queue of GPU work; separate streams may overlap, and NOTHING orders work across streams unless you say so" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Diagnosis (09:14 slide, "Why it spoke backwards: the join ran early. The algebra was exact"): the join was implicit, so with no barrier the post-scale read y before stream A's matmul had written it and got the previous step's buffer: a race condition reading "the past from the unfinished matrix multiplication" ([09:15](https://www.youtube.com/watch?v=c1hGBoWw20A&t=555s)) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Fix (09:58): mark the end of the matmul, mark the end of the RMS, and make the post-scale wait on the first stream and then the second ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). Inference: in CUDA terms, an event recorded on each stream and a wait on both events in the post-scale stream; the talk does not show the API calls.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-06-36.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-08-32.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-09-14.jpg]]

### The honest result

- Slide "Folding ships today, the stream[s need a] kernel" (10:58, slide cut off): the two-stream trick is "slower, not faster, at decode. Starting two streams and joining them costs more time than the overlap saves. The idea is right; the packaging is wrong. It only pays once everything lives inside one kernel." The speaker does not say this aloud ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Slide "Three measured speedups, and one of them ships today" (11:22) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]):

| Variant | Scope | Hardware | Speedup |
|---|---|---|---|
| Weight folding + one-line swap ("ships today") | whole model, end to end (Llama-3.2-1B) | A100 | +12.77% |
| Deferred normalization | one operation: norm then matmul (big batches) | T4 | +33 to 35% |
| Fused kernel | one operation: norm then matmul, vs stock Hugging Face | H100 | +28 to 82% |

- "Only the top row speeds up the whole model; the other two measure a single operation. The H100 kernel beats stock HuggingFace everywhere, but a hand-tuned baseline still wins 8 of 18 shapes, so what's left is wiring the kernel into real inference stacks; the math is done" (slide) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Works with everyday tools because a folded model is just a new checkpoint: torch.compile and quantized models (11:48); most tests are on Llama models but it applies to other architectures (10:42). FlashNorm models are on Hugging Face (the "open-machine" organization per the closing slide); some of the work is in PRs to vLLM and Hugging Face (16:30) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). See [[Quantization]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-10-58.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-11-22.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-12-42.jpg]]

### Why you cannot do kernel work on a rented endpoint

- "If you want to do kernel manipulation or [FlashNorm] ... it's much more difficult to do this at a rented endpoint where you don't own the inference" ([13:54](https://www.youtube.com/watch?v=c1hGBoWw20A&t=834s)) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). See [[Self-Hosted Inference#Why self-host]].
- Slide "Renting inference costs you margin and control, and chains you to one cloud" (13:52), three reasons with second-hand evidence ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]):
  - **Cost**: token pricing grows with agent and inference workloads. "Intercom cut about $250K/month by replacing GPT with a fine-tuned 14B Qwen model for one Fin AI pipeline task" (attributed on the slide to Fergal Reid, Intercom Chief AI Officer, Chain of Thought podcast, 2026).
  - **Control**: "A research idea like FlashNorm needs its own kernels and weights. A rented endpoint never lets you swap them." Evidence: the Italian DPA blocked DeepSeek from processing Italian users' personal data on 30 January 2025 (Italian Garante decision; Bird & Bird summary).
  - **Portability**: every cloud has its own providers and rules; "73% of enterprises now run hybrid cloud across multiple providers" (Flexera 2026 State of the Cloud Report, N=753).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-13-52.jpg]]

### SIE: Superlinked's open-source inference engine (vendor pitch)

- github.com/superlinked/sie: "self-hosted inference for agents, Apache-2.0, 85+ models bundled. Search, document-to-markdown, structured output, content safety, and the agent loop, served by models you run" (13:12 slide). Speaker: Superlinked used it at hackathons where people brought their own fine-tuned Hugging Face checkpoints and got a deployed version on a cluster without writing glue code ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). See [[Superlinked]].
- "Every agent job routes to the right open model, yours included" (14:30 slide): nine job types with example models, for example plan next step (Llama-3.2-1B-FlashNorm, Qwen3.5-4B, Llama 3.3 70B), embed content (bge-m3, stella, SPLADE, ColBERT), rerank context (bge-reranker v2, JinaReranker), parse documents (Docling, PaddleOCR, Marker, GLiNER), check policy (Llama Guard 3, ShieldGemma, NemoGuard) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Architecture (14:48 slide): clients (Python and TypeScript SDKs, framework adapters, OpenAI-compatible API) → stateless gateway (HTTP, msgpack; accepts a request immediately with 202 even while the GPUs for it are still spinning up) → NATS queue (pool-separated work streams persisted in JetStream; scales worker pods from zero) → worker pool (PyTorch and SGLang workers, TensorRT-LLM "coming soon", on L4 and A100 machine profiles; a server sidecar batcher in each pod; large models route to larger profiles; idle models evict under pressure) ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Pool-then-batch vs route-then-batch (14:58 slide, illustrative): with a router per worker (the slide names vLLM, SGLang, TEI, llm-d and Dynamo) each worker batches only its local slice, 51% GPU efficiency (batch 3-8 of 14); with one shared queue the sidecar pulls from the pool, 89% (batch 12-14 of 14), "1.8x the throughput per GPU at the same latency" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Packing models (15:16 slide, illustrative): one model per GPU (TEI, Modal) gives five always-on GPUs for five models at 21% average utilization; SIE's residency scheduler packs five models onto two GPUs (three slots each) with LRU eviction, 75% warm-start hit rate. Useful for small models "so that you don't have to spend your money on GPU cost" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]). See [[Small Language Models]].
- Pre-tuned config per model (15:42 slide): instead of hunting vLLM/SGLang/TEI flags (`--max-num-batched-tokens`, `--gpu-memory-utilization`, `--dtype`/`--kv-cache-dtype`, `--attn-implementation`, `--max-model-len`, `--tensor-parallel-size`) per model and GPU, each model ships a YAML config (examples: an embedding ColBERT model, PaddleOCR-VL-1.5, Qwen3.6-27B with SGLang, `mem_fraction_static: 0.95`, triton attention backend). The slide quotes vLLM issue #27479: "Qwen3-Embedding immediately reserves ~80% GPU memory, but during embedding GPU-Util stays below 40%" ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).
- Deployment (15:50 slide): the same cluster in your SaaS cloud (many tenants), a customer's cloud or air-gapped; Helm chart for EKS/GKE, Terraform modules for AWS/GCP/Azure, model-weight snapshots for air-gapped environments ([[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-14-48.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-14-58.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-15-16.jpg]]
![[raw/assets/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s/00-15-42.jpg]]

### Other slides kept

| Time | Slide |
|---|---|
| 00:22 | Speaker at the podium |
| 01:06 | The FlashNorm paper (arXiv:2407.09577) |
| 01:32 | FlashAttention defers the softmax, FlashNorm defers the RMS |
| 03:06 | The three costs (starting work, moving data, waiting) |
| 05:26 | Proposition 2 diagram, serial vs parallel (mid-transition) |
| 13:12 | SIE GitHub README |
| 14:30 | Agent job types and example models |
| 15:50 | Deployment targets and operations |
| 16:04 | Closing slide: paper, weights, SIE repo (GitHub 2.1k stars) |

## Entities

- [[Filip Makraduli]]: speaker, FlashNorm co-author, Superlinked.
- [[Superlinked]]: speaker's company, maker of SIE.
- Nils Graef: FlashNorm co-author, "the creator of this" per the speaker (no page).
- [[Gemma]]: Gemma 4's QKV-normalization is where proposition 3 applies.
- Mentioned in passing: Llama-3.2-1B, DeepSeek-V2 (MLA), Hugging Face, vLLM, SGLang, TEI, Intercom, Microsoft (track presenter).

## Concepts

- [[GPU Kernels]]: kernel fusion, CUDA streams, tensor cores vs CUDA cores, launch overhead
- [[Self-Hosted Inference]]: owning the stack for kernel and weight changes; multi-model serving
- [[Small Language Models]]: packing many small models on few GPUs
- [[Quantization]]: folded checkpoints work with quantized models

## Notable Quotes

- "The GPUs are not slow or bad at math, but they're bad at everything else around the actual math." (03:07)
- "You cannot just do this in Python, you have to go a bit lower." (08:24)
- "One of the streams hadn't finished the work, so I got race conditions that kind of read the past from the unfinished matrix multiplication." (09:15)
- "[That] fixed the bug and made ... the model speak forwards instead of backwards." (10:24)
- "It's much more difficult to do this at a rented endpoint where you don't own the inference." (13:54)

## Transcript Corrections

- 01:06 "Niels Graf" → "Nils Graef" (description)
- 01:06 "presented on archive" → "arXiv" (slide "arXiv:2407.09577")
- 01:32 "flash attention kind of weights until there's a multiplication" → "waits" (slide "FlashAttention defers the softmax")
- 07:58 "flash norm" → "FlashNorm" (slide)
- 10:42, 11:22 "llama models" → "Llama models" (slide "Llama-3.2-1B")
- 10:58 "the pre-position one" → "proposition one" (context)
- 10:58 "flash you say flashify" → "flashify" (Inference: a function name in the Transformer Tricks repo; not on a slide)
- 11:22 "what happens if you do only the third normalization" → "deferred normalization" (Inference: slide rows are weight folding, deferred normalization, fused kernel)
- 14:30, 14:48 "site" → "SIE"; 15:51 "Sci" → "SIE"; 16:30 "the Sci repo" → "the SIE repo" (slides "SIE: Superlinked Inference Engine")

## Open Questions

- Conflict with [[Daniel Han]]: Han says "do not learn how to write custom kernels" and shows a recent torch.compile beating handwritten kernels on RMSNorm ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); here deferred normalization "cannot be done in Python" and needs custom CUDA, and the fused H100 kernel beats stock Hugging Face by 28 to 82%. But this talk's own slides say the two-stream version is slower at decode and a hand-tuned baseline still wins 8 of 18 shapes. Inference: the two agree more than they seem; the whole-model gain that "ships today" (+12.77%) comes from folding weights into a new checkpoint, which needs no kernel at all. See [[GPU Kernels#Open Questions]].
- Which baseline is the "hand-tuned baseline" that wins 8 of 18 shapes, and is it torch.compile? Not said.
- The 24.6% time share is for a 1B model at batch 1-style decode on an A100; how large the share is for bigger models, where matmuls dominate, is not shown.
- SIE's 51% vs 89% GPU efficiency and 21% vs 75% figures are labelled "illustrative model shown", not measurements, and compare against vLLM/SGLang/TEI as the maker frames them.
- The Intercom ($250K/month), Italian DPA and Flexera figures are second-hand on a vendor slide; not checked against the original sources.
- Whether the vLLM and Hugging Face PRs mentioned at 16:30 were merged is not said.
