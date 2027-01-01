---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-09-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-21-24.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]", "[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-07-08.jpg]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-33-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-40-42.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]", "[[raw/self-hosting/ai-engineer/2026-10-20-same-gpu-50-more-output-why-the-operator-matters-oliver-kenn]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]", "[[raw/self-hosting/ai-engineer/2026-04-10-running-llms-locally-practical-llm-performance-on-dgx-spark]]", "[[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]"]
related: ["[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Harshul Jain]]", "[[KV Cache]]", "[[Self-Hosted Inference]]", "[[Prompt Caching]]", "[[Speculative Decoding]]", "[[Quantization]]", "[[NVIDIA]]", "[[Local Inference]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Admission Control]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Prefill-Decode Disaggregation]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[AI21 Labs]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Modal]]", "[[GPU Kernels]]", "[[Agent Observability]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[Ollama]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[Runpod]]", "[[2026-10-20 Same GPU 50 Percent More Output]]", "[[SemiAnalysis]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[Inference Control Plane]]", "[[2026-06-02 What Lies Beneath the API]]", "[[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-09-19 Are LLM Performance Benchmarks Reliable]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, debugging, evals]
aliases: [Inference Engine, Serving Engines, LLM Serving Engines, vLLM, SGLang, TensorRT-LLM, Continuous Batching, RadixAttention, Inference Server, Engine Scheduler, CUDA Graphs, mini-sglang, nano-vllm]
---

An inference engine is the server software that runs a model's forward passes for many concurrent requests: it schedules and batches requests, manages the [[KV Cache]], and exposes an API. The common open engines in the wiki's sources are vLLM, SGLang and TensorRT-LLM for data-center GPUs and llama.cpp (with Ollama) for local machines. Hub: [[Self-Hosted Inference]].

## Anatomy of an engine

[[Modal]]'s Charles Frye (World's Fair, posted October 2026) describes an engine as a set of communicating processes, with SGLang's architecture as the reference ([[2026-10-06 What Is an Inference Engine Anyway]]):

- **Server vs engine**: the inference server wraps HTTP or gRPC I/O around the engine; vLLM is both. HTTP serving is not the bottleneck, since a replica handles tens to thousands of requests ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Processes**: server I/O, tokenizer processes (several, since input tokens arrive much faster than output tokens), a scheduler, model runner processes and one detokenizer. Separate processes give each its own thread of control and avoid Python's global interpreter lock ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Life of a request**: tokenize, then the scheduler's core loop starts a batch, the model runners return tokens and logits, and the detokenizer streams the response back ([[2026-10-06 What Is an Inference Engine Anyway]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal/00-33-02.jpg]]

- **The scheduler is the bottleneck**: it is single-threaded, does little computation, and is still "the sort of gatekeeper to the GPU", where most performance care has to go besides the GPU code. It is the natural target for a Rust rewrite because it is host-side and does not need PyTorch; pressure on it rises as GPUs get faster and models smaller ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Stateful in practice**: serving is "stateless if you don't care about performance", but the KV cache of earlier requests makes it stateful; sessions are defined by a layer outside the engine such as NVIDIA Dynamo or llm-d ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[KV Cache]].

| Layer (inside out) | Role | Who implements it |
|---|---|---|
| Kernels | run the model's operations | mostly backend libraries (FlashAttention, FlashInfer, CUTLASS, Triton, DeepGEMM, DeepEP, Marlin) |
| Model forward pass | control flow, kernel selection | each engine, per model ("labor-intensive") |
| Batch construction | queueing, mixing prefill and decode | each engine: "one source of special sauce" |
| De/tokenization | outside format ↔ tokens | "mostly boring" except multimodal |

Source for the table: slide at 40:42 ([[2026-10-06 What Is an Inference Engine Anyway]]).

- Because engines share kernel libraries, they differ little on raw GPU performance: "it's mostly about how good are you at getting out of the way of the GPU". Host overhead is removed with CUDA graph capture, which turns a forward pass's kernel launches into one graph launch ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[GPU Kernels]].
- Configuration style: SGLang puts kernel backends "up in your face" as start-up configuration with smart defaults; vLLM leans on smart defaults changed through environment variables ([[2026-10-06 What Is an Inference Engine Anyway]]).
- Workloads differ by prefix reuse, decode length and latency tolerance: chatbot+ (high reuse, short decodes, sub-second), background agents (high reuse, long decodes, minutes to hours), data processors (low reuse, short decodes, throughput) ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[Self-Hosted Inference#Agentic workloads]].
- To learn the code: mini-sglang and nano-vllm are small reference implementations by the two teams, small enough to fit in a coding agent's context ([[2026-10-06 What Is an Inference Engine Anyway]]).

## Serving optimizations

What separates an engine from a naive model server (Hugging Face `generate` in a loop) is a set of serving-side levers, all built on the KV cache ([[2026-09-08 Deep Dive on LLM Inference at Scale]]):

| Lever | Problem it fixes | Effect (workshop slides) |
|---|---|---|
| PagedAttention | contiguous per-request KV blocks waste ~80% to fragmentation | KV utilization ~20% → 95%+, ~4x concurrent users |
| Continuous batching | static batches leave the GPU idle until the slowest request finishes | new requests join as slots free up |
| Prefix caching | shared prefixes recomputed for every turn and user | "up to 15x faster time-to-first-token" for 100 users sharing a system prompt |
| KV quantization | KV memory limits context and users | lower KV usage, about the same speed |

- vLLM turns on PagedAttention, continuous batching and KV caching by default. On one H100 with Mistral 7B (workshop's own run) default vLLM gave 736 tok/s against 51 for a Hugging Face baseline (14.6x); adding prefix caching gave 1,034 tok/s (20.5x) and cut TTFT from 336 to 125 ms ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[Prompt Caching]].

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-09-56.jpg]]

- Beyond the defaults: speculative decoding, KV-aware routing, PD (prefill/decode) disaggregation and parallelism are what data-center teams add after "day zero, get the build of vLLM up" ([[2026-09-19 What's New in Inference Engineering]]). See [[Speculative Decoding]].
- **What engines do not decide**: engines order requests, evict and preempt once memory is full, but "none of the nine serving engines we audited decides at the front door"; deciding at the queue boundary or during decode means keeping a fork of vLLM or SGLang, so Jain and Khatri put [[Admission Control]] at the ingress, in front of the stock engine ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

## Choosing an engine

- **Standard chat/API traffic**: in the workshop's own H100 test (Qwen2.5-7B, vLLM 0.14.1 vs SGLang 0.5.13.post1, 20 concurrent users, 1,000 ShareGPT requests), 29.79 vs 29.03 req/s and TTFT 0.511 vs 0.519 s, "no statistical difference" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- **Agentic shared-prefix branching**: the same test's branching workload took 4.80 s on vLLM with prefix caching and 1.07 s on SGLang, which the speakers attribute to SGLang's radix-tree prefix matching (RadixAttention); "keep vLLM as a default but if you have agentic workloads probably try to move towards SGLang" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- Clarifai's gpt-oss-120B benchmark, as summarized on the workshop slide: vLLM "the safe default" (most consistent TTFT under load, broadest support, simplest to operate); SGLang "wins on shared prefixes"; TensorRT-LLM "peak once compiled" (highest raw throughput and lowest TTFT on NVIDIA, long build, NVIDIA-only). "No universal winner — match the engine to the workload" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-21-24.jpg]]

- **Correctness for new models**: [[Daniel Han]] calls llama.cpp and llama-server "probably the most bugfree system" for a newly released open model ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Local Inference]].
- **Defaults are not tuned**: vLLM, SGLang and TEI need per-model, per-GPU flags (batched tokens, GPU memory utilization, KV dtype, max model length, tensor parallel size) ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]); Revolut: with default settings "you're going to get terrible performance" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference#Tuning parameters]].
- Baseten's one cross-engine data point: vLLM's DFlash at 596 TPS vs Baseten's at 654 (vendor-reported) ([[2026-09-19 What's New in Inference Engineering]]).
- Newer engines: NVIDIA Dynamo (agentic session routing, disaggregated serving across GPUs and LPUs) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]; [[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[NVIDIA]].

- **An agentic layer in front of the engine** (Francisco Javier Arceo, Baseten, November 2026; he maintains the project): vLLM Agentic API accepts both `/v1/responses` and `/v1/messages` and serves through vLLM, SGLang, llm-d or Dynamo; the slide disclaims "blanket API parity". It is working with the vLLM core community on a Rust front end that speaks the Responses primitives, so a request takes one gateway hop, and Arceo credits vLLM's community for the "super super difficult" token and function-call parsing ([[2026-12-13 Keep the Harness Own Your Inference]]). llm-d is a Kubernetes-native project (Google, IBM, Red Hat) whose proxy and endpoint picker route requests to vLLM prefill and decode pods ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Prefill-Decode Disaggregation]], [[Responses API]].

- **Several engines on one platform**: [[CoreWeave]] runs vLLM, SGLang and TensorRT-LLM side by side, and dedicated customers choose which one to deploy ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]). Inference: at provider scale the engine is a per-deployment choice, consistent with "no universal winner" above.
- **One engine per model per chip** ([[Ahmad Osman]], Osmantic, November 2026): general engines like llama.cpp support many platforms (NPUs, Raspberry Pis) and so cannot optimize for one; Osmantic's ODS picks the best engine per model and platform. His nine questions before picking: hardware, fit in fast memory, prefill or decode bound, context and concurrency, dense/MoE/multimodal, local or fleet, which quant has fast kernels on the engine, interconnect, and latency/throughput/cost/privacy ([[2026-11-21 What Runs Where Local AI in Production]]).
- **Batching is the gap on local stacks**: in Osmantic's 50-stream run of Qwen3.6-27B, vLLM on an RTX PRO 6000 reached 1,291 tok/s aggregate while llama.cpp on a DGX Spark, Strix Halo and M5 MacBook Pro stayed at 32 tok/s, running requests one after another; "this is a software problem" (self-reported) ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Local Inference#Choosing the box (Osman, November 2026)]].
- **Agents tuning engines**: Together's compiler agents hot-reload engine candidates instead of restarting, cutting setup from 467 s to 9 s per try for 252x more experiments (vendor report, as cited by Osman) ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Together AI]].
- **Optimize the whole pipeline**: a tokenizer 100x faster made a full request only 1.1% faster ([[2026-11-21 What Runs Where Local AI in Production]]).

- **Benchmark configs, not recipes** (Chris Vela, [[Runpod]], October 2026, vendor): the stock vLLM recipe "is proven, but it's not production ready"; new models need the right vLLM version (Kimi K3 fails on 0.27) and CUDA version (13.0, not 12.8). On one 8xB300 pod, raising `max-num-batched-tokens` from 16,384 to 32,768 cut p99 inter-token latency at 64 users from 195 to 78 ms but raised median TTFT from 1,966 to 2,348 ms, with throughput +1.7% ([[2026-10-28 Stop Guessing Your vLLM Config]]). Compare the hot-reload point above: BenchPod also applies configs without a full redeploy.

- **Engine plus settings, measured** ([[SemiAnalysis]] InferenceX, data through September 2026): DeepSeek-R1-0528 FP4 on B200 at 100 tok/s per user, TensorRT-LLM without MTP 199 and SGLang with MTP 298 output tok/s per GPU (about 50% more), with 8 versus 12 concurrent requests; the comparison bundles engine, speculation and concurrency ([[2026-10-20 Same GPU 50 Percent More Output]]).

## Debugging engine correctness

Engine bugs often return fluent, confident wrong output instead of crashing. [[AI21 Labs]]' two vLLM bugs with Jamba, a hybrid attention/Mamba model (World's Fair, July 2026), give a method ([[2026-09-19 Two Bugs That Hid in Plain Sight]]):

- **Compare against a plain reference**: generate with the engine and keep its logprobs, re-score the same full sequence with Hugging Face transformers in one prefill pass, and assert the per-token divergence stays below floating-point noise. Build the script "before you need it".
- **Reproduce under pressure**: lowering `gpu_memory_utilization` from 0.9 to 0.2 at temperature 0 turned a one-in-1,000, late-onset gibberish answer into a deterministic one (request 8,854); raising RL rollouts per prompt from 8 to 128 moved a logprob spike from every ~12 steps to step 1.
- **Turn knobs that move the failure's shape** (timing, spacing, location), not ones that only make it louder; the same memory knob that exposed one bug hid the other.
- **Thread identity through**: inside the forward pass a request is "just tensors", so they propagated the request ID into vLLM's forward context and set a conditional breakpoint on the failing request.
- What they found: the scheduler classified a fresh request as decode (`is_decode = num_scheduled_tokens == 1`), so it decoded over stale Mamba state; and a `uint32_t` index in the Mamba kernels wrapped past about 4.29 billion (fixed with `size_t`). See [[KV Cache#State caches in hybrid models]], [[GPU Kernels#Examples]].
- Inference: an engine that is "the safe default" for transformer models can still be the only place a newer architecture breaks; the bug showed only in vLLM, while "the same checkpoint runs clean in transformers" ([[2026-09-19 Two Bugs That Hid in Plain Sight]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-07-08.jpg]]

- **Observability for correctness** (Frye): tokenizer and chat-template bugs are "very common still" after a model release and are beaten down within a couple of weeks; run evals against the actual deployment, "log the token IDs", and "log more metrics than you think you need"; performance bugs include regressions on long-running replicas and cross-replica differences (one turned out to be NUMA awareness) ([[2026-10-06 What Is an Inference Engine Anyway]]). Compare Han's advice to start new models on llama.cpp for correctness ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).

## Above the engine

- The engine is one layer of a coupled stack (gateway, router, cache, admission, scheduler, runtime, fleet); Gupta and Ahuja (Meta) argue the next value sits in an [[Inference Control Plane]] that schedules across engines on seven axes, the way Kubernetes sat above VMs ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).
- Engine benchmark numbers depend on the harness (Google, July 2026): a published "20% better throughput" used temperature 0, which forces greedy decoding (21% faster on identical hardware in their test), and two tools sampled and truncated the same ShareGPT set into a 50% difference in input tokens; engine-bundled Python benchmark scripts are developer tools, not production-scale load generators ([[2026-09-19 Are LLM Performance Benchmarks Reliable]]).

## Related Ideas

- [[KV Cache]]: the resource every serving optimization manages.
- [[Prompt Caching]]: prefix caching and radix trees from the client's side.
- [[Self-Hosted Inference]]: deployment models and tuning.
- [[Local Inference]]: batch-size-1 engines (llama.cpp, Ollama, LiteRT-LM).
- [[Admission Control]]: the decision engines leave to a layer in front of them.

- [[Prefill-Decode Disaggregation]]: the serving pattern llm-d and Dynamo add on top of the engine.
- [[Agent Observability]]: Frye's logging advice for engines (token IDs, traces, more metrics than you think you need).
- [[2026-04-10 Running LLMs Locally Practical LLM Performance on DGX Spark]]: vLLM as the serving layer of a reproducible single-box benchmark harness on a DGX Spark.

## Open Questions

- How often do engines silently corrupt output for architectures beyond plain transformers? [[AI21 Labs]]' two vLLM bugs with Jamba appeared only under load and changed memory pressure ([[2026-09-19 Two Bugs That Hid in Plain Sight]]); no source measures how common such bugs are.

- The 3-4x (talk) or 4.5x (table) SGLang advantage comes from one 7B model at 20 users on one agentic workload designed by the speakers ([[2026-09-08 Deep Dive on LLM Inference at Scale]]); no source tests large MoE agent traffic on both engines with prefix caching tuned.
