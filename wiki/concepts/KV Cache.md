---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-16-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-01-42.jpg]]", "[[raw/self-hosting/ai-engineer/2026-10-31-when-running-your-own-ai-models-beats-paying-for-apis-steven]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]", "[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-11-04.jpg]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-11-04.jpg]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]"]
related: ["[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[Harshul Jain]]", "[[Inference Engines]]", "[[Prompt Caching]]", "[[Self-Hosted Inference]]", "[[Quantization]]", "[[Long Context]]", "[[Inference Economics]]", "[[GPU Kernels]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[Context Compaction]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Admission Control]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Prefill-Decode Disaggregation]]", "[[2026-09-19 Two Bugs That Hid in Plain Sight]]", "[[AI21 Labs]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Modal]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[Inference Control Plane]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, kv-cache, attention]
aliases: [KV-Cache, Key-Value Cache, KV Memory, PagedAttention, Paged Attention, KV Cache Capacity, KV Cache Engineering]
---

The KV cache holds the key and value vectors of every token a model has already processed, so each decode step computes attention only for the new token instead of recomputing all previous ones. On a GPU it is the variable part of memory (weights and overhead are fixed), so its size per token, times context length, times concurrent users, decides how many users and how much context one GPU can serve. Reuse of the cache across requests is on [[Prompt Caching]]; the hub is [[Self-Hosted Inference]].

## Explanation

- **Why it exists**: without it, every decode step recomputes K and V for all previous tokens, O(n²) work; the cache trades memory for that compute ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- **GPU memory = weights + KV memory + overhead**: weights and overhead are paid once and do not move with traffic; the KV cache gets whatever is left and grows with every user and every token ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/00-16-12.jpg]]

### Sizing the cache

- KV bytes per token = 2 (K and V) × head dimension × layers × KV heads × bytes per value. For Mistral 7B: 2 × 128 × 32 × 8 × 2 ≈ 131 KB; 4K context ≈ 0.5 GB per user, 16K ≈ 2.1 GB; 80 users at 4K ≈ 42 GB ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- Capacity equation: max_users = (GPU − weights − overhead) ÷ (KV per token × context). Mistral 7B at 4K on an A100-80: (80 − 14.5 − 8) GB ÷ (0.131 MB × 4096) ≈ 107 users, before any optimization and accepting rising latency ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- With GPU and model fixed, context length and concurrent users trade against each other; latency SLOs then cap users below the memory limit ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- At frontier scale the same limit bites harder: imec fit only about 4 long-horizon coding users on Kimi K3 (8x B300) and 8 on GLM-5.2 (8x B200) ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). Revolut picks TP8 over TP4 for GLM because it leaves enough KV cache for its workload, and caps context at 256k because 1M "costs KV cache, little gain" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Long Context]].

### Shrinking the cache

- **Attention architecture** sets KV per token: MHA about 524 KB/token on the workshop's 7B example, GQA with 8 KV heads about 131 KB (4x smaller; Mistral, Llama 3, Gemma), MLA (DeepSeek-V2/V3) about 14x smaller than MHA (the notebook first showed 56x, corrected live) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). Gemma 4 uses GQA with sliding-window layers for the same reason ([[2026-04-27 Gemma 4 Deep Dive]]).
- **Weight quantization frees room for KV**: Mistral 7B from 14.5 GB (FP16) to 7.2 GB (INT8) or 3.6 GB (INT4/NF4); "every gigabyte freed becomes KV cache" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[Quantization]].
- **KV quantization**: storing K and V at lower precision cuts KV usage with about the same throughput in the workshop's vLLM run ([[2026-09-08 Deep Dive on LLM Inference at Scale]]); Baseten rejects 4-bit KV (TurboQuant) in production because it "cuts TPS by >50%" on Blackwell, though it can help local inference ([[2026-09-19 What's New in Inference Engineering]]). See [[Quantization#KV cache quantization (TurboQuant)]].
- **Learned compaction**: Baseten's STILL compresses the KV cache with a trained process ([[2026-09-19 What's New in Inference Engineering]]). See [[Context Compaction]].
- **Architecture keeps shrinking it**: DeepSeek's global KV cache at 32K tokens per user went from 12.8 GB (V1, November 2023) to 1.6 GB (V3.2), 115 MB (V4 Flash, April 2026) and 29 MB (V4.1 Flash, September 2026), 437x, against 4.3 GB for a plain GQA example (DeepSeek's figures on [[Ahmad Osman]]'s slide). "Recompute the full memory budget for each architecture" ([[2026-11-21 What Runs Where Local AI in Production]]).

- NVIDIA's view (Asma Beevi, August 2026): KV caches mostly run at 8 bit; 4 bit holds quality for large models but small ones drop; the next step is compaction plus quantization of the cache for long-horizon reasoning ([[2026-08-07 Compression at the Edge]]).

- fp8 KV cache for long context: Runpod serves Kimi K3 with `kv-cache-dtype: fp8` at 524,288 tokens on one 8xB300 pod, for "more concurrent long-context sessions per GPU" (slide, October 2026) ([[2026-10-28 Stop Guessing Your vLLM Config]]).

### PagedAttention

- Without paging, each request reserves one contiguous fixed-size block (2,048 slots on the slide) whatever it needs, so "~80% [is] wasted to fragmentation". PagedAttention, borrowed from OS virtual memory, allocates small blocks on demand through a logical-to-physical map: KV-cache utilization "~20% → 95%+" and "~4x concurrent users" on the same budget (slide figures) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). It is on by default in vLLM ([[Inference Engines]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan/01-01-42.jpg]]

- **Paging moved into kernels** (Charles Frye, [[Modal]], October 2026): paged or radix KV caches used to be "a defining feature of the engine"; attention kernels such as FlashAttention 4 now reconstruct tensors from page-size-one, radix-style caches themselves, so what stays the engine's job is KV capacity management and layout. Storing elsewhere is often slower than recomputing, so the cache wants GPU memory ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Thrashing as a failure state**: when the cache overflows, the scheduler favours requests that already hold KV and evicts to CPU memory and disk; Frye compares that to OS swap, useful so the engine does not "go hard down" but a sign the engine is deployed improperly ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[Admission Control]].

### Moving the cache

- Data-center serving moves KV around instead of only shrinking it: KV-aware routing, offloading to CPU memory and KV sharing over NCCL and NVIDIA Dynamo ([[2026-09-19 What's New in Inference Engineering]]); hierarchical GPU, host and disk tiers distributed across replicas, with cache-aware routing ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Details on [[Prompt Caching#Serving-side KV cache for agents]].
- Jain expects "a separate KV cache engineering domain": eviction strategies, cache compression and hybrid memory ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

- In disaggregated serving the KV is built on a prefill worker and transferred to a decode worker; the slide's caveat is "KV transfer has a cost. Measure the tradeoff" ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Prefill-Decode Disaggregation]].
- Forking many agents from one checkpoint pays the shared-prefix prefill once instead of N times, but only with an identical cached prefix, compatible inference settings and routing to the KV blocks: "retained history alone does not guarantee a cache hit" ([[2026-12-13 Keep the Harness Own Your Inference]]).

- **Offload between chat turns** ([[CoreWeave]], July 2026): chat has long human gaps between turns, and evicting the conversation's KV makes the next answer pay prefill again, so the cache is offloaded to high-bandwidth storage and loaded back into HBM when the follow-up arrives; CoreWeave uses its own system and names LMCache and Mooncake as external ones. Its router puts KV-cache locality first and least-loaded second across heterogeneous GPUs and zones, and KV moves between prefill and decode over NIXL and RDMA (slide) ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w/00-11-04.jpg]]
- **Streaming KV between local devices** ([[EXO Labs]], April 2026): with prefill on one machine and decode on another, the KV exists only where prefill ran and decode reads it every step, so it is streamed over 10 Gb Ethernet overlapped with compute; over Wi-Fi the transfer became the bottleneck ([[2026-05-26 Run Frontier AI at Home]]). Gemma 4's KV cache works "very different[ly] to like any other model", which made porting it to MLX hard ([[2026-05-26 Run Frontier AI at Home]]).

- KV state makes failover slow: a cold pool has to warm its cache before it can absorb traffic, so after a GPU failure the hot pool carries the load and retries can cascade (Gupta and Ahuja, Meta, July 2026) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). The KV cache is "very expensive to build and even more expensive to throw away".

### KV as an admission signal

- Every admitted request commits KV memory until it finishes or the client disconnects, which is why [[Admission Control]] decides before the 200; an agent that times out but leaves the connection open still holds the cache ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- KV pressure is not always the live signal: in Jain and Khatri's run (Qwen2.5 0.5B on an A10, 4 concurrent sequences) KV usage peaked at 0.5% while the queue reached 24, so a KV-threshold policy would never have fired ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Inference: the small model and the sequence cap make the queue the bottleneck; a large model at high concurrency fills KV first ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

### State caches in hybrid models

- Hybrid attention/Mamba models such as AI21's Jamba keep, next to the KV cache, a per-request Mamba (SSM) state cache, and the two fail differently when the engine hands a request the wrong slot: attention writes a token's K/V before it reads ("masking is a safety boundary, almost by accident"), while a Mamba layer reads the whole state vector first, so a request misclassified as decode computes over the previous request's state and is "corrupted from token zero" ([[2026-09-19 Two Bugs That Hid in Plain Sight]]).
- Both vLLM bugs in that talk lived in the Mamba state cache and both were exposed only by changing how much GPU memory the engine reserved for caches (`gpu_memory_utilization`) ([[2026-09-19 Two Bugs That Hid in Plain Sight]]). See [[Inference Engines#Debugging engine correctness]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-two-bugs-that-hid-in-plain-sight-a-vllm-debugging-detective/00-11-04.jpg]]
- **FlashStates** (Together AI, UIUC and UT Austin, vLLM v0.33 fork, November 2026, as summarized by Osman): vLLM checkpoints a hybrid model's recurrent state only at block boundaries, so the tokens between the last saved state and the turn's end are prefilled again next turn; FlashStates saves the state at the request's exact end with the KV blocks it depends on (evicted together) and keeps only checkpoints whose saved prefill seconds per block of memory pay. Osman reports about 1.5x to 3.14x gains from a paper he had skimmed ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Inference Engines]].

## Related Ideas

- [[Prompt Caching]]: reusing the KV of a shared prefix across turns and requests.
- [[Inference Engines]]: PagedAttention, continuous batching and prefix caching as engine defaults.
- [[Long Context]]: KV cost is why served context length is a cost decision.
- [[Inference Economics]]: concurrency per GPU is the denominator of cost per token.
- [[GPU Kernels]]: FlashAttention reduces HBM traffic for attention without changing KV size ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).
- [[Admission Control]]: decides whether a request may take KV memory at all.

## Open Questions

- KV quantization's throughput cost: neutral in the workshop's 7B vLLM run (precision not stated) ([[2026-09-08 Deep Dive on LLM Inference at Scale]]) vs more than 50% TPS loss for 4-bit TurboQuant on Blackwell (vendor view) ([[2026-09-19 What's New in Inference Engineering]]). Inference: 8-bit vs 4-bit and kernel support likely explain the gap; no source measures both.
