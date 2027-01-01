---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-32-06.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-19-vertical-mobility-inference-from-mvp-to-trillion-parameter-w]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]", "[[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]"]
related: ["[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[Speculative Decoding]]", "[[GPU Kernels]]", "[[Post-Training]]", "[[Baseten]]", "[[Philip Kiely]]", "[[Together AI]]", "[[NVIDIA]]", "[[prime-rl]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[CoreWeave]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Alex Cheema]]", "[[EXO Labs]]", "[[Local Inference]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[2026-09-19 Are LLM Performance Benchmarks Reliable]]", "[[Inference Control Plane]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, kv-cache, evals]
aliases: [PD Disaggregation, P/D Disaggregation, Disaggregated Serving, Disaggregated Inference, Disaggregated Prefill, Prefill/Decode Disaggregation]
---

Prefill-decode (PD) disaggregation serves one model with two pools of workers: prefill workers process the prompt and build the [[KV Cache]], decode workers take that cache and generate tokens. The two phases load the hardware differently, so separating them lets each be tuned and scaled on its own, at the cost of moving KV between them. In the wiki's sources it is an "advanced" serving knob that data-center teams add after the engine defaults. Hub: [[Self-Hosted Inference]].

## Explanation

- One model, two GPU roles: a router picks a decode worker and, when the uncached prompt warrants it, a prefill worker; prefill computes prompt attention into KV, the KV is transferred, decode turns KV into next tokens. In an agent, each tool result goes back through prefill for the next round ([[2026-12-13 Keep the Harness Own Your Inference]]).
- The slide's rule: "Tune two different workloads. Isolate long prefills from decoding. Scale the GPU roles independently. KV transfer has a cost. Measure the tradeoff." Arceo's demo (llm-d + vLLM, one prefill and one decode worker on a DGX Spark) is labelled "not a recording or a measured speedup" ([[2026-12-13 Keep the Harness Own Your Inference]]).

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-32-06.jpg]]

- The same reasoning extends to CPU work: the agentic server around the model (state rehydration, tool calling) is CPU-bound, so it should run off the GPUs ([[2026-12-13 Keep the Harness Own Your Inference]]).
- Inference: agent traffic is prefill-heavy (long, growing prompts and short completions, see [[Self-Hosted Inference#Agentic workloads]]), which is the case where isolating long prefills from decode matters most.

- Why two workloads (Frye): per user, decode does far less arithmetic per step than prefill, so the two follow different code paths inside one engine; his parallelism slide calls PD disaggregation "IMO, a special case" of pipeline parallelism, next to tensor, data, expert and context parallelism ([[2026-10-06 What Is an Inference Engine Anyway]]).

## Examples

- [[Revolut]] lists PD disaggregation with speculative decoding as the "advanced" tuning after context length, quantization, tensor parallelism and cache hit rate ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); [[Together AI]] listed it as "new" on its dedicated inference in August 2026 (same source).
- [[Philip Kiely]] ([[Baseten]], July 2026) puts disaggregation among the data-center "make it less slow" techniques and calls it a focus for H2 2026, with "really excellent early gains", together with moving KV data across the system (vendor view) ([[2026-09-19 What's New in Inference Engineering]]).
- RL rollouts reuse it: [[prime-rl]]'s inference side uses disaggregated prefill with wide expert parallelism, FP8 and KV offloading ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training]].
- Heterogeneous hardware: NVIDIA Dynamo pipelines GPUs for prefill and attention with Groq LPUs for decode and MLP/MoE layers ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[NVIDIA]], [[GPU Kernels]].
- Open stacks named: llm-d (Kubernetes-native, proxy plus endpoint picker) with vLLM, and Dynamo ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Inference Engines]].
- [[CoreWeave]] (July 2026) offers it as a per-deployment choice, not a default, "because prefill decode disaggregation is not cheap for every type of use case"; its stack slide labels prefill compute-bound with chunked prefill and decode memory-bound with streaming and speculative decoding, with KV transfer over NIXL and RDMA ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]).

- **Across two local machines** ([[EXO Labs]], April 2026 live demo): prefill on a DGX Spark-class box (four times a MacBook's compute, 273 GB/s), decode on a MacBook (546 GB/s), a 12x difference in compute-to-bandwidth ratio. The KV cache streams over 10 Gb Ethernet and must overlap with compute, or prefill and decode run one after the other (over Wi-Fi the transfer became the bottleneck). A paper-summary prompt went from about 7.2 s to 4.8 s to first token; Cheema calls it "around 2x" end to end on a larger prompt, and no gain for short prompts (self-reported) ([[2026-05-26 Run Frontier AI at Home]]). See [[Local Inference]].

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-43-34.jpg]]
- DistServe (paper, cited by [[Ahmad Osman]], November 2026): 7.4x more requests within SLO on the same silicon, one of his examples of "the chip didn't change. The infrastructure did" ([[2026-11-21 What Runs Where Local AI in Production]]).

- Meta's speakers list prefill/decode disaggregation among the problems of the emerging orchestration layer, next to routing, KV cache management and multi-model multiplexing (July 2026) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). See [[Inference Control Plane]].
- Benchmarking disaggregated stacks (llm-d, July 2026): production stacks with prefill/decode disaggregation, inference pools and autoscaling need load sweeps, percentiles and SLO checks (P90 TTFT) from a harness that can sustain the load, such as Inference Perf ([[2026-09-19 Are LLM Performance Benchmarks Reliable]]).

## Related Ideas

- [[KV Cache]]: disaggregation turns KV into data that must be moved between workers, the "moving the cache" side of KV engineering.
- [[Prompt Caching]]: cache-aware routing decides whether a prefill is needed at all.
- [[Speculative Decoding]]: the other "advanced" knob in the same tuning lists.

## Open Questions

- No source in the wiki gives a measured gain or the KV-transfer cost of disaggregation on a named workload; Kiely's "excellent early gains" and Arceo's demo are both unquantified.
  - Partly answered (2026-12-31): EXO's live demo reports about 7.2 s to 4.8 s TTFT on one long prompt across two local machines, without controlled runs (self-reported) ([[2026-05-26 Run Frontier AI at Home]]). Data-center figures are still missing.
  - Partly answered (2027-01-01): a paper-reported data-center figure exists: DistServe serves 7.4x more requests within SLO on the same silicon, relayed on [[Ahmad Osman]]'s slide (49:36) ([[2026-11-21 What Runs Where Local AI in Production]]). The KV-transfer cost on a named workload is still unmeasured.
- Which workloads is it not worth it for? [[CoreWeave]] says it "is not cheap for every type of use case" without naming them ([[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]); Kiely reports "really excellent early gains" (vendor view) ([[2026-09-19 What's New in Inference Engineering]]).
