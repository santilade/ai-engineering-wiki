---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]", "[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-17-02.jpg]]"]
related: ["[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[Inference Engines]]", "[[Admission Control]]", "[[KV Cache]]", "[[Prefill-Decode Disaggregation]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Agent Observability]]", "[[Inference Economics]]", "[[Self-Hosted Inference]]", "[[Agents as Distributed Systems]]", "[[FriendliAI]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[Modal]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, agents]
aliases: [Inference Orchestration, Inference Orchestration Layer, Workflow-Aware Scheduling, Agent-Aware Scheduling, Avoid Share Move Delay]
---

The orchestration layer above the [[Inference Engines|inference engines]] that decides, for a whole fleet, how requests are routed, scheduled, batched, cached, admitted, retried and scaled. Gupta and Ahuja (Meta, July 2026) argue it is where the value and complexity of inference are moving, as cloud value moved from VMs to Kubernetes ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).

## Explanation

- **Why a separate layer**: the layers (gateway, router, cache, admission, scheduler, runtime, GPU fleet) are old, but coupled: routing changes cache hit rate, which changes batch composition, GPU utilization and the autoscaler's next move. A streamed request is a distributed transaction whose partial failure (a GPU preempted after 200 tokens) cannot simply be retried, so reliability must live where the whole workflow is visible ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).
- **Responsibilities** (slide): routing, scheduling, autoscaling, cost optimization, observability, policy, reliability, admission control and multi-tenancy, over the GPU fleet, the models and the applications; "models become resources" ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-17-02.jpg]]

- **Seven scheduling axes**: GPU generation and topology, HBM headroom, KV cache state, warm or cold weights, tenant priority, latency budget and workflow context (how much earlier steps of the workflow already spent) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).
- **Four quadrants for any optimization**: avoid the work (prefix, response, semantic caching), share it (continuous batching, chunked prefill, speculative decoding), move it (routing to a cheaper model or region), delay it (admission control, deadline-aware queueing) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). See [[Prompt Caching]], [[Model Routing]], [[Admission Control]].
- **Control loop**: telemetry, analysis, decision, scheduling, measurement; signals include TTFT, TPOT, batch fill rate, KV hit rate, HBM utilization, queue depth per tenant, success per dollar and end-to-end trace latency ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). See [[Agent Observability]].
- **Metric**: cost per successful task, not per token or request ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). See [[Inference Economics]].

## Examples

- Sessions live outside the engine: Charles Frye ([[Modal]]) notes the KV cache makes serving stateful, but sessions are defined by a wrapping layer such as NVIDIA Dynamo or llm-d, "and that is where a lot of the trickiness comes in" ([[2026-10-06 What Is an Inference Engine Anyway]]).
- Ingress admission as one control-plane function: Jain and Khatri put admission at the front door in front of a stock engine, deciding per agent session from live engine signals ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). See [[Admission Control]].
- An agentic layer in front of engines: Francisco Javier Arceo's vLLM Agentic API keeps conversation state and tool orchestration on CPU in front of vLLM, SGLang, llm-d or Dynamo, with llm-d running prefill and decode as separate pod pools ([[2026-12-13 Keep the Harness Own Your Inference]]). See [[Prefill-Decode Disaggregation]].
- In-engine alternative: [[FriendliAI]] puts agent-aware scheduling, preemption and eviction inside its own engine ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- Cascading failure breakers: circuit breakers at routing, admission that rejects instead of queuing, load shedding on queue depth, retry budgets; a cold KV pool must warm up before it absorbs traffic ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).

## Related Ideas

- [[Agents as Distributed Systems]]: the same distributed-systems view one level up, in the harness.
- [[KV Cache]], [[Prefill-Decode Disaggregation]], [[Self-Hosted Inference]].

## Open Questions

- Build, adopt or buy: the Meta speakers say only that the layer will exist; no source compares Dynamo, llm-d and in-house control planes.
- Where admission and agent awareness should sit (ingress, control plane or engine) is argued three ways in the wiki (Jain and Khatri; Gupta and Ahuja; FriendliAI), with no shared benchmark.
