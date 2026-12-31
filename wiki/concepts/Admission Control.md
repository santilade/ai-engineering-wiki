---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-22-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-37-30.jpg]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]"]
related: ["[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[Harshul Jain]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Modal]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[Inference Control Plane]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, admission-control, coding-agents]
aliases: [Load Shedding, LLM Admission Control, Admission Policy, Goodput Under Admission, AdmitPerf, Saying No]
---

Admission control is the decision, made before a request takes any GPU memory, to admit it now, defer it with a wait time, or reject it with a reason. For a self-hosted LLM it sits at the ingress, in front of the [[Inference Engines|inference engine]], because every admitted request commits [[KV Cache]] memory until it finishes and the engine only learns there is no room after it has said yes ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Hub: [[Self-Hosted Inference]].

## Explanation

- **Why it is a separate layer**: the agent decides retries, the gateway rate-limits per API key, the router picks a healthy replica, and the engine orders, evicts and preempts; none asks whether there is room, and "none of the nine serving engines we audited decides at the front door" (Jain and Khatri). The policy needs the request's view (input length, tenant, agent session, deadline) and the engine's (KV use, queue age, cache hit rate, load per pool) at once, and only a layer between them has both ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- **Why it matters more with agents**: a coding agent fixing one test sends 40-50 calls in seconds, with retries; when memory fills the engine can only evict, swap or preempt, each throwing away or delaying work already done ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Compare [[Self-Hosted Inference#Agentic workloads]].
- **Where**: at ingress (needs only a proxy or gateway, stock engine), at the queue boundary inside the scheduler, or during decode by preemption; the later two see more but require a maintained engine fork ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- **Count is not cost**: gateway rate limits keep tenants fair but do not move with GPU load, and a fixed in-flight cap treats a quick call and a long planning call alike; a cost-aware policy estimates each request's KV and token cost from live engine state ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

### The three answers

| Outcome | HTTP | What the agent should do |
|---|---|---|
| Admit | 200, stream starts; KV committed until finish or disconnect | start the timeout at the first token; on giving up, close the connection so the KV is freed |
| Defer | 503 with Retry-After, the wait picked from engine state | sleep Retry-After plus jitter; without it retries arrive together and "40 calls turns into 80" |
| Reject | 429 (this caller over its share) or 529 (every pool saturated) | 429: cap own in-flight calls; 529: wait longer, switch provider or park the task; always a retry budget with exponential backoff |

Source for the table: ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

### Building a policy

Four choices, each limiting the next ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]):

1. **Unit**: request, agent session or tenant. Per-request admission of two 20-call agent tasks with room for half lets half of each in and finishes neither; per-session admission finishes one and gives the other a clear "later". Most published policies admit single requests.
2. **Signal**: KV pressure, KV use with cache hit rate, queue depth or age, deadline slack, predicted output length. It must move in seconds when the system gets busy, and each fails in a known case (KV pressure when the cache never fills, deadline slack when requests carry no deadline).
3. **Rule**: threshold (tens of µs), dual gate (two signals agree, under 100 µs), optimizer (a linear program, about 5 s, too slow for a 2-second burst) or formal bound (worst-case response-time test, µs).
4. **Action**: admit, defer or reject, as above.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-22-06.jpg]]

- Decision tree: requests with deadlines get a formal bound on deadline slack; otherwise, if KV fills at peak, a KV threshold or a dual gate with prefix-cache reuse; if it does not, a queue threshold ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Published policies (paper-reported lifts, each on its own model, engine and workload): Fluid-WAIT (KV threshold, 10–20%), CONCUR (dual gate per agent session, 4.09x over SGLang, offline only), QLM (optimizer, 40–90%), Chronos (TTFT bound, deadline misses 99% → 0%). None fits a self-hosted coding agent, which needs per-session admission, online operation and no engine fork; ThunderAgent is the nearest miss, SAGA covers it partially ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-37-30.jpg]]

### Measuring it

- **Goodput under admission** = requests meeting the SLO ÷ all requests offered, rejected ones included; otherwise refusing 95% and serving 5% perfectly scores 100% ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Measure capacity without admission first, replay real agent traces (fan-out, retries, sessions) from 0.5x to 2x capacity, run with and without the policy, and push past capacity, since "a benchmark that never goes past capacity never actually tests the policy" ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Check signal liveness: log the signal against its threshold per replica at every scheduler step. A policy whose signal is missing reads zero and silently becomes the no-admission baseline, so policies should declare the signals they need and fail at startup ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- AdmitPerf (github.com/harshuljain13/AdmitPerf, the speakers' open-source tool): the same `policy.decide(request, state)` runs as a library in front of vLLM or SGLang and in a benchmark harness against a real engine, with provisioning separate from benchmarking so every policy faces the same deployment, and a fake engine for laptop tests ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

## Examples

- Speakers' run (Qwen2.5 0.5B, one A10, engine capped at 4 sequences): a queue policy allowing at most 2 waiting admitted 63% of requests and cut P95 TTFT from about 2.5 s to about 1 s; KV usage peaked at 0.5% while the queue hit 24, so a KV-pressure policy would never have fired ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).
- Public outages cited as motivation: OpenAI (8 November 2023, follow-up "graceful load shedding") and Anthropic (21 January 2026, follow-up "detect capacity limits earlier") ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]).

- Meta's view (Gupta and Ahuja, July 2026): admission is the "delay" quadrant of inference optimization and one of the loop breakers against cascading failure, together with circuit breakers, load shedding on queue depth rather than CPU or memory, and retry budgets; admission "rejects rather than just queuing" and should know the workflow step (step three of five has sunk cost) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]). See [[Inference Control Plane]].

## Related Ideas

- [[KV Cache]]: the memory an admission commits, and one candidate signal.
- [[Inference Engines]]: schedule, evict and preempt after admission; stock engines do not decide at the front door.
- [[Prompt Caching]]: a cached prompt is cheap to serve, so cache hit rate is an admit-first signal.
- [[Self-Hosted Inference#Agentic workloads]]: [[FriendliAI]] optimizes agent traffic inside its own engine (agent-aware scheduling, preemption and eviction) ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Inference: that is the queue-boundary and decode-time placement, open to a provider that owns its engine; admission at the ingress is the option for a team running stock vLLM or SGLang.

## Open Questions
- Elastic capacity vs refusal: Charles Frye ([[Modal]]) treats queueing and KV thrashing as signs of a mis-deployed engine and relieves congestion by autoscaling replicas ([[2026-10-06 What Is an Inference Engine Anyway]]); the case for admission rests on fixed self-hosted GPUs ([[2026-11-09 Your Self-Hosted LLM Needs to Say No]]). Inference: the two fit different capacity models; no source compares cost of scaling out against cost of refusing.

- Only one source, by the tool's authors; the strategy figures are each paper's own, on incomparable setups, and the speakers' benchmark is a 0.5B model on one GPU.
- No published policy admits whole agent sessions online without an engine fork; which design works for coding agents is open.
