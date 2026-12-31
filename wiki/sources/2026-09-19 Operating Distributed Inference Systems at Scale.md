---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-02-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-04-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-06-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-08-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-16-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-17-02.jpg]]"]
related: ["[[Inference Control Plane]]", "[[Admission Control]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prefill-Decode Disaggregation]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Speculative Decoding]]", "[[Agent Observability]]", "[[Inference Economics]]", "[[Self-Hosted Inference]]", "[[Agents as Distributed Systems]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, observability, agents]
aliases: [Operating Distributed Inference Systems at Scale]
---

A 20-minute talk in the inference track of the AI Engineer World's Fair (2 July 2026, posted 19 September) by Nishant Gupta and Naman Ahuja, who build training and inference efficiency infrastructure at Meta. Their claim: the layers of an inference stack are old, but they are now tightly coupled, so a request behaves like a distributed transaction and the value moves to an orchestration layer, an [[Inference Control Plane|inference control plane]], the way cloud value moved from VMs to Kubernetes. They give a seven-axis scheduler, a four-quadrant optimization frame (avoid, share, move, delay) and cost per successful task as the metric. Video: https://www.youtube.com/watch?v=7c9FSUVcXR0

## Key Points

### Every era creates an orchestrator

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-02-04.jpg]]

- Cloud went physical servers → VMs → containers → Kubernetes → cloud control plane; AI goes GPUs → models → inference → agents → inference control plane, compressed into a few years. Serving frameworks (vLLM, Triton) are being followed by an orchestration layer for routing, KV cache management, prefill/decode disaggregation and multi-model multiplexing (00:54–01:51) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).
- At Meta, inference traffic already outpaces the largest microservices and is the fastest-growing workload it has seen (00:18; self-reported, no numbers) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).
- Agentic demand: web capacity scaled about linearly with users; agent capacity scales with users × calls per user × tokens per call. A chatbot makes one model call per turn, copilots 10 to 20, research agents 50, autonomous workflows thousands; so capacity planning needs elasticity, workload-aware scheduling and admission control rather than a spreadsheet (02:06–02:54) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). See [[Admission Control]].

### Why traditional serving breaks

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-04-56.jpg]]

| Dimension | Traditional serving | Modern inference |
|---|---|---|
| Request shape | stateless, ms-scale | streaming, seconds to minutes (50 to 100,000 tokens) |
| Compute unit | CPU cores | GPU + HBM + KV cache |
| Batching | per request (at the load balancer, if at all) | continuous, in-flight; without it throughput "collapses by an order of magnitude" |
| State | cache-friendly, small | KV cache and model weights, huge; expensive to build, more expensive to throw away |
| Scaling unit | pods (fast) | GPUs: about 100x more expensive, 10x slower to acquire |
| Failure blast radius | one request | the entire batch mid-generation |

Source for the table: slide 04:56 and narration 03:13–04:50 ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). "The bottleneck is no longer the model. The bottleneck is orchestration."

- Hidden decisions behind a prompt (slide 05:48): authenticate, choose model, select region, admission control, cache lookup, GPU reservation, batch, generate, safety, logging, billing, response. Only "generate" is ML; "the economics, the reliability and the user experience are all in the infrastructure", which is why platform teams now move product quality (04:58–05:26) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).

### Old layers, new coupling

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-06-52.jpg]]

- The stack (slide 06:52): application, agent runtime, inference gateway, routing layer, caching layer, admission control, scheduler, serving runtime (vLLM, TensorRT-LLM, SGLang), GPU fleet. None of the layers is new; the coupling is: a routing decision changes the cache hit rate, which changes batch composition, which changes GPU utilization, which changes the autoscaler's next move. Regressions have to be traced top to bottom to find the layer to invest in (06:09–06:37) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).
- A request is a distributed transaction: gateway, router, cache lookup, scheduler (picks cluster and hardware: NVIDIA, AMD or in-house silicon), serving runtime, streamed response under TTFT and inter-token SLOs. Every hop can retry, time out, fall back or fail, and partial-failure semantics are harder than for an RPC: if a GPU host is preempted after 200 tokens have streamed, "we cannot just retry". So reliability "has to be a property of the control plane", the only layer that sees the whole workflow (06:54–08:31) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). Compare [[Agents as Distributed Systems]] at the harness level.

### Seven axes a scheduler has to see

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-08-30.jpg]]

- Microservice schedulers bin-pack on two to four dimensions (CPU, memory, zones). An inference scheduler must see GPU type (H100, H200, B200 and network topologies), HBM headroom, KV cache state, whether weights are warm or need a cold start, tenant priority and SLO, latency budget, and workflow context (08:31–09:39) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).
- Workflow-aware example: a request at step three of five, where steps one and two already spent money; if step three fails, the workflow dies and that compute is wasted, which should change admission, priority and retries. "Place work where the whole workflow will finish fastest and cheapest, not where one GPU is free" (slide) (09:39–10:19) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).

### Avoid, share, move or delay the work

- Every optimization fits one quadrant, whatever the engine (10:22–11:47) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]):
  - **Avoid** (skip it): prefix caching, response caching, semantic caching. See [[Prompt Caching]].
  - **Share** (batch it): continuous batching, prefill/decode handling, chunked prefill, speculative decoding. See [[Speculative Decoding]], [[Prefill-Decode Disaggregation]].
  - **Move** (route it): to a smaller or cheaper model, a cheaper region, closer to the user. See [[Model Routing]].
  - **Delay** (queue it): admission control, priority classes, deadline-aware scheduling. See [[Admission Control]].
- Cost includes GPU, memory, network, retries, failures and storage plus operations; optimize cost per successful task, not per token or request (slide 12:34: cost/token, cost/request, cost/reasoning chain, cost/successful task) (11:47–12:17) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). See [[Inference Economics]].

### Cascading failure with a KV cache twist

- A GPU degrades, latency rises, clients retry, queues grow, healthy GPUs saturate, more retries, regional failure. With KV caches you cannot just reroute: a cold pool must warm up while the hot pool absorbs the traffic. Loop breakers must be designed on purpose: circuit breakers at the routing layer, admission control that rejects rather than queues, load shedding tied to queue depth (not CPU or memory), and retry budgets (12:36–13:43) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). See [[Admission Control]].

### Observability as the control loop's input (Ahuja)

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-16-18.jpg]]

- Telemetry → analysis → decision → scheduling → measurement, repeated; signals on the slide: TTFT, TPOT, batch fill rate, KV cache hit rate, GPU HBM utilization, queue depth per tenant, success per dollar, end-to-end trace latency (14:56–16:10) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). See [[Agent Observability]].
- Latency, cost and throughput form a triangle "pretty analogous to [the] CAP theorem": bigger batches raise throughput and cost efficiency but hurt tail latency; speculative decoding cuts latency at extra compute; a smaller model cuts latency and cost but lowers quality and brings retries back (16:19–16:48) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).

### Inference needs its own control plane

![[raw/assets/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup/00-17-02.jpg]]

- Routing, scheduling, autoscaling, cost optimization, observability, policy, reliability, admission control and multi-tenancy converge into one logical layer over the GPU fleet, models and applications: "models become resources; the control plane decides how they are used". Build it, adopt open source or buy, but "assume [the] layer will exist" (17:03–17:50) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]). See [[Inference Control Plane]].
- Lessons (slide 17:50): infrastructure bottlenecks appear before model bottlenecks; elasticity beats overprovisioning (more GPUs only hide the problem); scheduling decisions dominate efficiency; visibility precedes optimization; control loops outperform manual operations. Past: better models; present: better serving; future: better orchestration (17:50–19:17) ([[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]).

## Entities

- Meta (speakers' employer) is named in plain text; Nishant Gupta and Naman Ahuja have no other appearance in the wiki.

## Concepts

- [[Inference Control Plane]], [[Admission Control]], [[Inference Engines]], [[KV Cache]], [[Prefill-Decode Disaggregation]], [[Model Routing]], [[Prompt Caching]], [[Speculative Decoding]], [[Agent Observability]], [[Inference Economics]], [[Self-Hosted Inference]], [[Agents as Distributed Systems]].

## Notable Quotes

- "The intelligence might lie in the model, but the economics, the reliability and the user experience are all in the infrastructure." (05:26)
- "We cannot build reliability at the edge. It has to be a property of the control plane." (08:06)
- "Do not optimize for tokens. Optimize for successful task." (18:44)

## Transcript Corrections

- 00:12 "infants talk", 00:18 "infence" → "inference" (context)
- 00:18 "Nishan Gupta", "Naman Auja" → "Nishant Gupta", "Naman Ahuja" (title)
- 00:54 "bog, kubernetes, msos" → "Borg, Kubernetes, Mesos" (context)
- 01:24 "VLM to serve Triton" → "vLLM to Triton" (Inference: context)
- 01:24 "prefield decode disagregation" → "prefill/decode disaggregation" (context)
- 07:36, 11:14 "SD lang", "SDG lang", "tensor RT" → "SGLang", "TensorRT-LLM" (slide)
- 08:31 "access" → "axes" (description)
- 09:09 "H00 versus E00", "HPM headroom" → H100 versus H200 (Inference: context), "HBM headroom" (description)
- 10:48 "continuous patching", "specular decoding" → "continuous batching", "speculative decoding" (context)
- 13:03 "QEP" → "queue depth" (context)
- 15:27 "HVM", "course per successful task" → "HBM", "cost per successful task" (context)

## Open Questions

- The talk gives no Meta numbers (traffic, GPU counts, gains); the growth claim is qualitative.
- Where admission belongs: the speakers put it inside a workflow-aware control plane, while Jain and Khatri put it at ingress in front of a stock engine ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Both treat agent sessions or workflows, not single requests, as the unit.
