---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-14-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-24-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-33-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-40-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-53-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-59-08.jpg]]"]
related: ["[[Inference Engines]]", "[[Modal]]", "[[Self-Hosted Inference]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[Speculative Decoding]]", "[[GPU Kernels]]", "[[Prefill-Decode Disaggregation]]", "[[Admission Control]]", "[[Inference Economics]]", "[[Agent Observability]]", "[[Post-Training]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Inference Control Plane]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[2026-06-02 What Lies Beneath the API]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, kv-cache, gpu-kernels, observability]
aliases: [What Is an Inference Engine Anyway, What Is an Inference Engine]
---

A one-hour workshop at the AI Engineer World's Fair (posted 6 October 2026) by Charles Frye of [[Modal]], who has worked on inference there for about two years. He opens up the software behind an LLM API: an [[Inference Engines|inference engine]] is a set of communicating processes (server I/O, tokenizer, scheduler, model runners, detokenizer), and its performance comes mostly from the scheduler and batch construction "getting out of the way of the GPU", since the kernels themselves come from shared libraries. Reference points are SGLang (whose architecture the diagrams show) and vLLM. Video: https://www.youtube.com/watch?v=woIYJYd_etI

Frye said he had promised not to give a vendor talk; Modal appears only in his examples (a museum-placard art piece served with SGLang on Modal, the endpoint dashboard) and the closing plug ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

## Key Points

### Why inference

- "In the end training is a cost center and inference is a revenue center": selling model weights has not made businesses, but people pay for systems that turn their tokens and context into new tokens. A few "model foundries" train, many inference engineers deploy and customize; post-training also needs inference for sampling; and inference spans the stack "from application architecture through linear algebra down to electrons" (04:52–06:30, slide) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Inference Economics]], [[Post-Training]].
- Writing an engine that takes tokens in and puts tokens out is "not that hard" (an hour or two with PyTorch and Hugging Face transformers); making it fast enough for good tokenomics is what shapes the architecture (01:45) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

### Three workload archetypes

Slide "LLM Application Archetypes: Infra-Brained Edition" (14:18) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]):

| Archetype | Prefix reuse | Decode length | Latency tolerance | Examples (slide) |
|---|---|---|---|---|
| Chatbot+ (a person waiting, plus tool calls) | high | short (tens to hundreds of tokens) | low: a few hundred ms "at the very most" | ChatGPT, Claude Code |
| Background agent | high | long | high: minutes for a PR, maybe hours | Devin, Ramp Inspect, OpenClaw, Hermes |
| Data processor (unstructured to structured, small models) | low | short | throughput demand, not latency | Reducto, Fathom |

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-14-18.jpg]]

- The workload is defined by queries per second per replica, input and output tokens per query (output length is decided by the model, so it has to be benchmarked), how reusable the KV cache is, and the latency SLO as time to first token and inter-token latency, "the primary constraint that you operate under" (10:48–12:42) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- Inside the engine one application workload is two sub-workloads: prefill (high arithmetic intensity, much math per request) and decode (far less math per user per step); they follow different code paths (14:47) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Prefill-Decode Disaggregation]].

### Architecture: processes and the scheduler

- **Server vs engine**: the inference server wraps HTTP or gRPC I/O around the engine; vLLM is both (it runs as a server, and the engine layer is part of it). HTTP serving is not the hard part, since a replica handles tens to thousands of requests (16:14, 18:31) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- **Stateless only if you ignore performance**: the KV cache of earlier requests makes serving stateful, but sessions are defined outside the engine, by a wrapping layer such as NVIDIA Dynamo or llm-d, "and that is where a lot of the trickiness comes in" (19:57) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- **The scheduler is the gatekeeper** (SGLang's architecture, 20:58–23:11): tokenizer processes feed a scheduler process that defines and schedules work on the GPU and handles queuing; model runner processes do the forward passes. The scheduler is "literally single-threaded" in implementations and semantically single-threaded, and "despite the fact that it's not doing much ... it actually becomes your bottleneck". Parallel schedulers are not worth the coordination complexity while the host stays faster than the GPU's tens to hundreds of milliseconds per step (23:38) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-24-54.jpg]]

- **Life of a request** (sequence diagram, 33:02): server I/O creates the request, the tokenizer submits it, the scheduler runs a core loop that starts a batch and receives output tokens and logits from the model runners, and the detokenizer sends tokens back. Batching is like a database grabbing several queries for one sequential scan: loading the weights is the expensive part (25:33) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-33-02.jpg]]

- **Tokenizers rarely matter**: SGLang runs several tokenizer processes and one detokenizer, because input tokens arrive much faster than output tokens are produced. Frye cites Crusoe (Inference: name from captions) that tokenizers do not show up as a bottleneck for models of about 20B total parameters or more, only for small models with very long inputs; decode steps are 1 to 20 ms each, tokenization is milliseconds or less once per request. "Nobody talks about tokenizer caching", though it could be done (30:19–32:54) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- Longer inputs still raise time to first token because prefill time grows roughly linearly with sequence length past a certain size, and chunked prefill can pay queueing delay several times (29:45) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- **Why processes, why Python, why not Rust** (34:09–36:36, slide): separate processes give each component its own thread of control and avoid Python's global interpreter lock; Python stays because of its GPU support and deep C/C++ interop; model workers "just tell the GPU what to do" (CUDA graphs move the work onto the GPU), so the rewrite target is the scheduler, which is host-side, engine-specific and does not need to know about models or PyTorch. "As GPUs get faster and small models getting better", pressure on the scheduler rises ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

### Inside the engine, inside out

Slide "Inference engine software inside-out" (40:42) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]):

| Layer | What it does | Where the work lives |
|---|---|---|
| Kernels | run the model's operations | mostly deferred to backend libraries; a few per engine (tree attention for speculators in SGLang) |
| Model forward pass | control flow and kernel selection | implemented per model in each engine, "labor-intensive" |
| Batch construction | select inputs, queueing, mixing prefill and decode | "one source of special sauce per engine" |
| De/tokenization | map between model format and outside format | "mostly boring", except multimodal inputs and outputs |

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-40-42.jpg]]

- Engines differ little on raw GPU performance because they share kernel libraries; "it's mostly about how good are you at getting out of the way of the GPU" (37:15) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- Kernel backends named (41:47–43:48): for attention, FlashAttention (Tri Dao and others; Inference: name from captions), FlashInfer and CUTLASS from NVIDIA, Triton implementations and TensorRT-LLM's split-out kernels; for dense MLP matmuls DeepSeek's DeepGEMM (SGLang's default) and in vLLM quantization-focused Marlin and bitsandbytes backends; for MoE routing all-to-all kernels such as DeepSeek's DeepEP, or one fused megakernel as in DeepSeek V4. SGLang exposes these as start-up configuration with smart defaults; vLLM leans on smart defaults changed through environment variables ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[GPU Kernels]].
- New model architectures need a forward-pass implementation in each engine; SGLang and vLLM now have a path that runs the Hugging Face transformers implementation with light automatic surgery, but most popular models go through hand-written code (37:51–38:48) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- **Queuing is a failure state**: "in the ideal operation of an inference server there is no queuing"; the engine should flush the queue fast. When the cache overflows, the scheduler favours requests that already hold KV cache and evicts to CPU memory and disk, which Frye compares to swap: useful so you "don't go hard down", but a sign "I've deployed my engine improperly" (39:17, 45:09–45:49) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Admission Control]].

### Key techniques

- **KV caching**: attention is quadratic; caching trades linear storage for linear compute, but GPU memory is the limit, because loading the cache back from elsewhere is often slower than recomputing. Shared prefixes ("thou shalt not ...") form a trie, so paged or radix KV caches let a tens-of-thousands-token agent system prompt be shared across users. Paging "used to be a defining feature of the engine" but now lives in attention kernels such as FlashAttention 4 (page size one, radix-style, which Frye says "our team worked on"); what remains the engine's job is KV capacity management and layout (46:43–49:02) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[KV Cache]], [[Prompt Caching]].
- **Host overhead and CUDA graphs**: the GPU should always be running a kernel, and host-device syncs are easy to write by accident. CUDA graph capture records the forward pass's kernels as one DAG, so the CPU decides once which graph to launch instead of once per kernel (49:10–50:45; slide links modal.com/blog/host-overhead-inference-efficiency) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- **Speculative decoding**: decode is sequential and reloads all (active) parameters per token, so serving 100 GB to 1 TB per token every few milliseconds needs petabyte-per-second bandwidth. A speculator guesses several tokens and the target model checks them in parallel; with rejection sampling the output matches sequential decoding, "you sort of turn your decodes into tiny prefills". Most engine optimizations are "a game of inches" of 1% to 10%, while a better-trained speculator gives "basically a linear speed up" (2x, 4x, 8x) by throwing data and compute at it; it is how NVIDIA hardware reaches about 1,000 tokens per second on fairly large models without LPUs or Cerebras (50:55–52:47; slide links modal.com/spec-is-all-u-need) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Speculative Decoding]].
- **Parallelism** (slide, skipped in talk, 53:26): tensor (split matmuls, good for GEMMs), data (split batch, good for attention), pipeline (split forward-pass steps; "prefill/decode disaggregation, IMO, a special case"), expert (split MoE experts, good for grouped GEMMs) and context parallelism (split sequence, "still new (to OSS)"); the communications around them are "where a lot of the problems come in" ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Prefill-Decode Disaggregation]].

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-53-26.jpg]]

### Correctness and observability

- Three bug classes (54:02, slide): application bugs (models behaving badly, shared with app developers), model-quality bugs that are the engine's problem (did an optimization change model behavior? tokenizer and chat-template bugs are "very common still", beaten down a couple of weeks after a model release), and performance bugs (regressions over time on long-running replicas, differences across replicas in heterogeneous clouds) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- "Can you debug just from logs?" (55:10): run evals against the actual deployment before release (SGLang and vLLM ship benchmark scripts), log traces and user feedback that thread back to requests; for tokenizer bugs "log the token IDs"; for performance "log more metrics than you think you need" because "you never know which cross-correlation" exposes the bug. For deeper work, Nsight Systems or the torch profiler show the whole engine; one slow GPU turned out to be a NUMA-awareness problem (57:46) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]). See [[Agent Observability]].
- Reading a dashboard (56:26, Modal endpoint dashboard, his art piece on three replicas): a traffic spike raises TTFT first (requests queue before prefill), then inter-token latency as decodes contend for the GPU; autoscaling brings new replicas online and the queue drains back to baseline. "In many cases ... we scale up additional resources to solve congestion and queuing" ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-57-10.jpg]]

### Resources and what's next

- To learn engines: mini-sglang and nano-vllm, small implementations by the two teams, "great for humans" and "incredible for agents" because they fit in a context window; Aleksa Gordić's vLLM walkthrough and Modal notebooks; Cognition's DeepWiki over the SGLang and vLLM repos, paired with your own agent (58:16) ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).
- Slide "What's next for inference?" (59:08): "unhinged" lossy optimizations once deployments move from shared providers to single-app deployments where "applications define correctness" (lossy speculative decoding, heavy quantization, layer skipping and pruning); megakernels, first for draft models and specific layers (DeepSeek V4 MegaMoE); and weirder hardware (NVIDIA VR LPX, ASICs, analog, optical or memristive computing for "billion tok/s/user") ([[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-59-08.jpg]]

## Entities

- Charles Frye: inference at [[Modal]] for about two years, previously training at Full Stack Deep Learning and Weights & Biases (slide), PhD at Berkeley. No page (one talk in the wiki).
- [[Modal]]: serverless GPU platform; Modal Endpoints, cold-start work, speculative decoding and host-overhead blog posts.
- vLLM, SGLang, TensorRT-LLM, llm-d: see [[Inference Engines]]. NVIDIA Dynamo: see [[NVIDIA]].
- Plain mentions: swyx (Shawn Wang), Crusoe, Tri Dao, DeepSeek (DeepGEMM, DeepEP, V4), Cognition (DeepWiki), Aleksa Gordić, Reducto, Fathom, Devin, Ramp Inspect, OpenClaw, Hermes, Cerebras.

## Concepts

- [[Inference Engines]]: this talk is the main architecture source.
- [[KV Cache]], [[Prompt Caching]]: paging moved into kernels; capacity and layout remain the engine's job.
- [[Speculative Decoding]]: the linear-speed-up technique.
- [[GPU Kernels]]: backend libraries, CUDA graphs, megakernels.
- [[Prefill-Decode Disaggregation]]: as a special case of pipeline parallelism.
- [[Admission Control]]: queuing as a failure state.
- [[Agent Observability]]: logs, traces, token IDs, metrics.
- [[Inference Economics]], [[Self-Hosted Inference]], [[Post-Training]].

## Notable Quotes

- "In the end training is a cost center and inference is a revenue center." (04:52)
- "Despite the fact that it's not doing much ... it actually becomes your bottleneck. It's the sort of gatekeeper to the GPU." (22:31, on the scheduler)
- "It's mostly about how good are you at getting out of the way of the GPU." (37:15)
- "It is stateless if you don't care about performance. It's stateful once you do care about performance." (19:57)
- "For tokenizer bugs, hot tip, log the token IDs." (56:03)

## Transcript Corrections

- 01:20 "SGA, VLM, Tensor RTLM" → "SGLang, vLLM, TensorRT-LLM" (slide, VOCABULARY.md)
- 02:12 "tokconomics" → "tokenomics" (context)
- 03:55 "Sean Wang" → "Shawn Wang" (swyx) (context, VOCABULARY.md)
- 06:50 "one of the Quenes" → "one of the Qwens" (slide at 07:42, VOCABULARY.md)
- 08:14 "chat gypt", "clawed code" → "ChatGPT", "Claude Code" (slide, VOCABULARY.md)
- 08:40 "Devon", "Herbies" → "Devin", "Hermes" (slide)
- 09:07 "reductto" → "Reducto" (slide, VOCABULARY.md)
- 20:27 "LMD" → "llm-d" (VOCABULARY.md, context)
- 20:58 "auler process", "theuler" → "scheduler process", "the scheduler" (slide)
- 31:14 "Cruso" → "Crusoe" (Inference: context; a GPU cloud)
- 38:23 "suang", 55:36 "SUAN", 58:46 "sing" → "SGLang" (context)
- 42:14 "tree and jaw" → "Tri Dao" (Inference: context, FlashAttention author)
- 42:14 "flash and fur", "cutless", "TRTLM" → "FlashInfer", "CUTLASS", "TRT-LLM" (context)
- 42:48 "deep gem" → "DeepGEMM"; 43:18 "deepseek DP" → "DeepSeek DeepEP" (Inference: context); "bits and bytes" → "bitsandbytes" (context)
- 50:55 "ane architecture" → "an MoE architecture" (context)
- 48:42 "RAD XC", 49:02 "KB cache" → "radix", "KV cache" (context)
- 49:50 "CUDA capture" → "CUDA graph capture" (slide)
- 50:17 "peretto trace" → "Perfetto trace" (Inference: context)
- 51:21 "pabyte" → "petabyte" (context)
- 52:47 "Cabris" → "Cerebras" (context)
- 57:46 "NSI systems" → "Nsight Systems" (context)
- 58:16 "mini SGA and Nano VLM" → "mini-sglang and nano-vllm" (slide, description)
- 58:16 "Alexa Gordic" → "Aleksa Gordić" (slide)
- 58:46 "deep wiki" → "DeepWiki" (slide)
- 59:36 "modal.j jobs" → "modal.jobs" (slide)
- 46:29 "Swix" → "swyx" (VOCABULARY.md)

## Open Questions

- Speculative decoding's payoff: Frye says better speculators give "basically a linear speed up" of 2x to 8x, and Baseten reports 2.1-3.0x (vendor-reported) ([[2026-09-19 What's New in Inference Engineering]]), while Tanmay Sah "didn't find [it] useful at all" in the workshop run ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). Inference: the gap likely depends on batch size and speculator quality; no source measures both on one workload.
- Queuing: Frye treats queueing and KV thrashing as signs of a mis-deployed engine and fixes congestion by adding replicas; Jain and Khatri argue that a self-hosted fleet with fixed GPUs must refuse work at the front door ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Inference: the two fit different capacity models (elastic serverless vs fixed hardware). See [[Admission Control]].
- Which part of FlashAttention 4's paged KV support Modal's team built is not clear from the talk ("something that our team worked on").
- The tokenizer threshold (about 20B parameters) is second-hand, attributed to Crusoe [?] with no link.
