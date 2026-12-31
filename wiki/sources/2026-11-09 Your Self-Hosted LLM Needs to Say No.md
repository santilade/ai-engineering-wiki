---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-08-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-12-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-22-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-35-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-37-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-49-02.jpg]]"]
related: ["[[Admission Control]]", "[[Harshul Jain]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[Anthropic]]", "[[OpenAI]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[FriendliAI]]", "[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Inference Control Plane]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, admission-control, inference-engines, kv-cache, coding-agents]
aliases: [Your Self-Hosted LLM Needs to Say No, Saying No, Admission Control When Your Coding Agent Overwhelms Your Own LLM]
---

A 52-minute talk (posted 9 November 2026) by [[Harshul Jain]] (senior software engineer, Audible) and Parv Khatri (senior software developer, SAP) arguing that a self-hosted LLM cluster needs [[Admission Control]]: a layer at the ingress, in front of the [[Inference Engines|inference engine]], that decides admit, defer or reject before a request takes any GPU memory. Coding agents send bursts of 40 or more calls per task, every "yes" commits [[KV Cache]] memory for the request's whole life, and no layer in today's stack (agent, gateway, router, engine) asks whether there is room. They survey published admission policies, find none that fits a self-hosted coding agent, and release AdmitPerf, an open-source library and benchmark harness for admission policies ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]). Video: https://www.youtube.com/watch?v=ntVpbyDTYaQ

The results are the speakers' own small run (Qwen2.5 0.5B on one A10) and paper-reported figures they quote; the talk grew out of Jain's LLM Inference at Scale handbook ([[2026-09-08 Deep Dive on LLM Inference at Scale]]).

## Key Points

### Why the stack needs a front door

- Every deployment has a ceiling set by the quality–latency–throughput triangle ("pick two"): interactive chat keeps quality and latency, async agents keep quality and throughput, high-volume real-time work such as autocomplete keeps latency and throughput with a smaller or quantized model. Whichever corner you give up, there is a maximum load at your SLO; the talk's running example is 8 concurrent requests, hit by 40 requests in 2 seconds (05:26–06:54) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Two public outages, as summarized on the slide (07:15): [[OpenAI]] on 8 November 2023 (heavy completion traffic, routing nodes hit memory limits, replicas added then rolled back, fix was to cut inbound traffic and ramp slowly; follow-up "graceful load shedding") and [[Anthropic]] on 21 January 2026 (the Sonnet 4.5 tier slowed first, errors followed over about 90 minutes, cause "not enough compute for demand"; follow-up "detect capacity limits earlier"). "Neither follow-up says a faster engine. Both ask for a decision earlier, before the engine" ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-08-48.jpg]]

- "A yes is not a moment. It's a commitment that lasts the request['s] whole life": prefill builds the request's KV cache, decode grows it one token at a time, and the memory stays reserved until the request finishes. The model does not know the answer length until it writes the last token, so admitting a short request behind a long one can still miss the SLO (10:12–11:34) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]). See [[KV Cache]].
- When GPU memory fills, the engine has only three cuts, each throwing away or delaying work already done: evict (drop the cache, recompute later), swap (move the cache to CPU or disk) or preempt (cancel the request, return an error). "Saying no at the door avoids all three" (11:34–12:30) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-12-28.jpg]]

- Why it is now the self-hoster's problem: with a hosted API the provider runs the front door; teams that host their own models for privacy, cost predictability and model control own it (12:30–13:08). And traffic changed: a chatting person sent one request at a time with seconds of reading between; a coding agent fixing one failing test reads about 14 files and runs about 10 tests, 40-50 LLM calls with retries, and "a slow call stalls the whole plan" (13:22–14:47) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- With 40 requests and 8 slots there are three options: queue (everyone waits, every request starts later), evict running work, or refuse it with a clear 429 early so the caller can retry later. "Most engines do the first two by default. This talk is about the third" (slide, 15:02) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

### Where the decision lives and what it sees (Parv Khatri)

- Each layer decides something but none decides admission: the agent decides when to retry ("not my job"), the gateway enforces per-key rate limits ("I cannot see it"), the router picks a healthy replica ("not my job"), and the engine orders, evicts and preempts but "only find[s] out when I have already said yes". "None of the nine serving engines we audited decides at the front door" (slide, 17:20) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Three possible moments: at ingress (sees the request and the engine's exposed metrics; needs only a proxy or gateway), at the queue boundary (inside the engine's scheduler as it picks the next batch), or during decode (the scheduler preempts or reclaims KV). The later two see more but mean keeping a modified fork of vLLM or SGLang "forever"; ingress is "the only one that needs no engine fork" (18:12) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- The policy is a function of request features and system state returning one of three outcomes: admit (memory committed now), defer with a time t, or reject with a code; "the request holds nothing until it is admitted" (18:38–19:32). It needs two views at once, which is why admission is its own layer: the gateway has the request side, the engine the other (19:37–20:30) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

| From the request (known at the door) | Rule | From the engine (changes every second) | Rule |
|---|---|---|---|
| Input length | defer if it will not fit the KV headroom | KV cache use | admit while below a high-water mark |
| Client or tenant | reject 429 once over the per-client share | Queue age | defer when the oldest wait passes a target |
| Agent session | defer extra calls past a concurrency cap | Cache hit rate | admit cached (cheap) prompts first |
| Deadline | reject if waiting would miss it | Load per pool | reject 529 when every pool is full |

Source for the table: slide "Eight metrics, each compared to a threshold" (22:06) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-22-06.jpg]]

- Rule of thumb: "Prefer metrics that move in seconds", such as queue age, not a one-minute average; "a coding agent sends 40 calls in 2 seconds. A minute average won't even notice" (21:35) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

### What each answer means for server and agent

- **Admit = 200 and the stream starts**: the engine commits KV for the whole prompt, joins the running batch and holds the memory until the request finishes or the client disconnects, so the decision must come before the 200 (22:06–22:46). Client side: start the timeout clock at the first token, not at send (prefill alone can take seconds under load); if you give up, actually close the connection, because "an agent that times out but leaves the connection open is still holding the GPU memory"; a stream can fail halfway with no status code. "200 [is a] promise to start. It's not a promise to finish" (22:59–23:54) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- **Defer = 503 with Retry-After**: the policy picks the wait from engine state (for example, when the running batch will free enough cache); defer only when capacity is coming back soon (a burst, not a trend), otherwise reject honestly. Agents should sleep for Retry-After plus random jitter; without it every agent picks its own delay, "usually zero", and "that's how 40 calls turns into 80" (23:54–25:38) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- **Reject = 429 or 529**: 429 "too many requests" means this client or session is over its share (per-client load, concurrent calls, quota) and the caller should cap its own in-flight calls; 529 "provider overloaded" (the code Anthropic uses) means every replica is saturated, so retrying harder makes it worse: wait longer, switch provider or park the task. On either, keep a retry budget with exponential backoff and jitter and tell the user after a few tries, because "a reject that gets retried at full speed" is how the postmortems above happen (25:38–27:04) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

### Strategies: count is not cost (Harshul Jain)

- Gateway rate limits keep tenants fair but do nothing for the GPUs, since the allowance does not move with load. A fixed in-flight cap per replica gets closer, but a quick grep call and a long planning call count the same while real capacity changes with every batch, so in practice requests queue and client timeouts do the refusing. A cost-aware policy estimates each request's KV memory and tokens from live engine state and says no before memory is taken: "count is not a cost" (28:20–29:48) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]). Inference: "quick grep" and "cost-aware" are read from garbled captions ("quick crep", "cost of air").
- A policy is four choices, each limiting the next: **unit** (request, agent session or tenant), **signal** (KV pressure, queue depth, deadline slack; it must move when the system gets busy), **rule** (from a microsecond threshold to a seconds-long optimizer) and **action** (admit, defer, reject) (29:55–31:21) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Unit (illustrative): two agent tasks of 20 calls each with room for about half; per-request admission lets half of each in and neither finishes ("used all the capacity and completed nothing"), per-session admission finishes session A and gives B one clear "come back later". "Coding agents send sessions and yet most published policies admit only the single requests" (31:37–32:07) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Signal by goal (slide, 32:36): KV pressure to keep the cache from overflowing (fails when the cache never fills); KV use plus cache hit rate to avoid wasted recompute ("a full cache is fine if it's being reused"; fails if hit rate is not exposed); queue depth or age to keep waits short (lags behind bursts); deadline slack to meet latency targets (fails if requests carry no deadline); predicted output length to plan for long answers (fails without a length predictor) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Rule, from cheap to expensive, with each paper's own reported lift (slide, 35:38; each paper used a different model, engine and workload, so "don't read this as a leaderboard"):

| Rule | Example | Cost per decision | Reported lift |
|---|---|---|---|
| Threshold: one quantity against one limit | Fluid-WAIT on KV use (per request) | tens of µs | 10–20% |
| Dual gate: two signals must agree | CONCUR: KV use and cache hits (per agent session, offline only) | < 100 µs | 4.09x (throughput over SGLang) |
| Optimizer: admission as one variable in a linear program | QLM over all queues | ≈ 5 s | 40–90% |
| Formal bound: worst-case response-time test | Chronos TTFT bound (deadline slack) | µs | deadline misses 99% → 0% |

Source for the table: ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]). The talk says 10–25% for Fluid-WAIT; the slide says 10–20%.

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-35-38.jpg]]

- Against a 40-calls-in-2-seconds burst, "a 5-second decision shows up after the party is over" (35:23) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- "No paper fits a self-hosted coding agent" (slide, 37:30): on axes deadline vs throughput and per request vs per agent session, deadline/per-request holds QLM, Chronos, SOLA, FastServe and SLOs-Serve; throughput/per-request holds Fluid-WAIT, Flow-Ctrl, Ascendra and ProServe; throughput/per-session holds CONCUR, Continuum and ThunderAgent; deadline/per-session (where a coding agent sits) only SAGA, partially. CONCUR needs no fork but was tested offline only, Continuum is online but needs a fork, and ThunderAgent is a near-miss (per agent, at ingress, keeps KV per program). "You pick a near match or build" ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-37-30.jpg]]

- Decision tree (37:31–38:00): do requests carry deadlines? Then use a formal bound on deadline slack (microseconds). If not, does the KV cache fill at peak load? If yes, use a KV threshold or a dual gate that also checks prefix-cache reuse; if no, put a threshold on the queue ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

### Benchmarking a policy (Parv Khatri)

- Four things to run: the **cluster** (measure capacity with no admission control first and express every load as a multiple of it), the **policy** (which signal, which limit, what it does on no), a **trace** (replayed real coding-agent traffic ramping from 0.5x to 2x capacity) and a **score**; run the same trace with and without the policy (39:14–40:23) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Score with **goodput under admission** = requests that met the SLO (TTFT and max time between tokens) ÷ all requests offered, including rejected ones. Refuse 95% and serve 5% perfectly and SLO attainment over admitted requests is 100%, but goodput is 5%: "Shedding looks free if you only count what you admitted. It is not" (40:26–41:19) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Workload: replay agent traces with fan-out, retries and sessions, not uniform random arrivals; set deadlines as multiples of unloaded latency; "a benchmark that never goes past capacity never actually tests the policy" (41:35–42:08). A one-afternoon probe: replay a burst, log the signal next to its threshold at every scheduler step per replica (not a pool average), and read whether the signal never approached, approached but never crossed (a no-op), or crossed (42:28) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Seven things every admission result should disclose: load as a multiple of measured capacity, deadlines relative to unloaded latency, signal liveness ("which no paper report[s]"), number of repeats and variance, where each parameter came from (tuned, borrowed or default), whether rejected requests count in the goodput denominator, and the full configuration (model, engine, version, hardware, workload, SLOs, baseline) (42:29–43:34) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]). Inference: "signal liveness" is read from "signal liveless".
- **AdmitPerf** (github.com/harshuljain13/AdmitPerf): in production a library in front of vLLM or SGLang that decides admit, defer or reject per request; in benchmarks a harness running any policy against a real engine on a real GPU, both calling the same `policy.decide(request, state)`, "so the policy you benchmark is exactly the policy you deploy". Built because "across 16 admission-primary papers, no two share a baseline, engine, workload or SLO" (44:00–44:53) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Provisioning (`admitperf infra up`, `infra smoke`, `infra down`) is separate from benchmarking (`bench run`, `bench compare`) because loading a model takes minutes and every policy must face the same engine: "The deployment is the constant; the policy is the variable" (45:08–46:08). Each policy declares the signal it needs and the run stops at startup if the engine cannot report it, because a missing signal reads as zero and a KV threshold that always sees zero "quietly turn[s] into the no-admit baseline while your results look completely normal"; every decision is logged with the state it saw (manifest, summary, decisions and outcomes files) (46:15–47:34) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Own result (speakers' run, Qwen2.5 0.5B on one A10, engine capped at 4 concurrent sequences, 8 requests at 14 per second, 2 repeats): with no admission control P95 TTFT was about 2.5 s, swinging about 700 ms either way; a queue-depth policy allowing at most 2 waiting admitted 63% of requests ("shedding 37% cut tail latency") and P95 TTFT dropped to about 1 s, about 2.5x better (47:34–48:44) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- "The signal mattered more than the threshold" (slide, 49:02): in the same run KV cache usage peaked at 0.5% while the queue reached 24 deep; on a small model the KV cache is huge relative to four short sequences, so a KV-pressure policy "would read a flat line" and admit everything. "Which signal carries the pressure depends on the regime. That is why policies declare what they need" ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr/00-49-02.jpg]]

- AdmitPerf ships a fake engine that speaks the three endpoints it uses and slows under load, so policies can be tested on a laptop without a GPU; policies in your own package are discovered automatically (49:40) ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).
- Takeaway slide (51:18): "Say no early. Say it clearly. Check that your no ever fires": at the ingress before memory is committed; 429, 503 or 529 with Retry-After; measure the signal's range under real load ([[raw/self-hosting/ai-engineer/2026-11-09-your-self-hosted-llm-needs-to-say-no-harshul-jain-parv-khatr]]).

## Entities

- [[Harshul Jain]]: co-speaker; author of the LLM Inference at Scale handbook and AdmitPerf.
- Parv Khatri: co-speaker, senior software developer at SAP (cloud applications and LLM infrastructure); author of an LLM fine-tuning guide, contributor to AgentShip, building TaskTracker (a local-first task board for you and your agents). No page: one talk.
- [[OpenAI]] and [[Anthropic]]: the two public outages and follow-ups the talk starts from.
- AdmitPerf: the speakers' open-source admission library and benchmark harness; described on [[Admission Control]], no page of its own.
- AgentShip: Jain's open-source framework for shipping agent harnesses, mentioned in the intro only.

## Concepts

- [[Admission Control]]: the talk's subject.
- [[KV Cache]]: the memory each admission commits; KV pressure as an admission signal.
- [[Inference Engines]]: vLLM, SGLang and TensorRT-LLM schedule and evict but do not decide at the front door.
- [[Self-Hosted Inference]]: why the front door becomes your job when you host the model.
- [[Prompt Caching]]: cache hit rate as an admit-first signal.

## Notable Quotes

- "A yes is not a moment. It's a commitment that lasts the request['s] whole life." (10:39)
- "Count is not a cost." (29:48)
- "Shedding looks free if you only count what you admitted. It is not." (slide, 41:19)
- "The deployment is the constant. The policy is the variable." (46:08)
- "Say no early. Say it clearly. Check that your no ever fires." (51:18)

## Transcript Corrections

- 00:05 "Hershel Jan" → "Harshul Jain" (description, slide; VOCABULARY.md)
- 00:10, 00:58, 01:35, 27:33, 38:35 "Pearl", "Perv", "perv", "P", "pop" → "Parv" (Khatri) (description, slide)
- 00:28 "agentship" → "AgentShip" (speaker slide)
- 01:06 "task tracker" → "TaskTracker" (speaker slide)
- 04:29 "VLMs, SGLAN, Tensor RT" → "vLLM, SGLang, TensorRT-LLM" (slide; VOCABULARY.md); also 18:12 "BLLM or SG lang", 44:00 "VLLM or SG lang"
- 07:42 "enthropic the sonnet 4.5 tire gear" → "Anthropic, the Sonnet 4.5 tier" (slide)
- 10:12, 22:06 "W prompt" → "whole prompt" (slide "KV cache for the whole prompt")
- 11:34 "aait" → "evict" (slide)
- 18:12 "engineuler" → "engine's scheduler" (context, slide "inside the engine: the scheduler")
- 21:06 "KB cache" → "KV cache" (VOCABULARY.md)
- 21:35 "QH" → "queue age" (slide)
- 23:54–24:25 "dipper", "differ" → "defer" (slide)
- 26:06 "kota" → "quota" (context)
- 26:06, 07:42 "Enthropic(s)" → "Anthropic" (VOCABULARY.md)
- 28:54 "quick crep" → "quick grep" (context; Inference)
- 29:22 "cost of air policy" → "cost-aware policy" (context; Inference)
- 34:29, 35:38 "clued weight", "fluid weight" → "Fluid-WAIT" (slide)
- 34:29, 35:38, 37:12 "concour", "Conqueror", "Conc" → "CONCUR" (slide)
- 34:55 "a QLM" → "QLM" (slide)
- 34:55, 36:05 "Kronos on", "Kronos" → "Chronos" (slide)
- 35:38 "four to 4x" → "4.09x" (slide)
- 36:05 "plans across the W feed" → "plans across all queues" (slide "QLM over all queues"; Inference)
- 36:46 "VO agent sessions", "bold sessions" → "whole agent sessions" (slide "per agent session"; Inference)
- 37:12 "runs engine you haven't fought" → "runs [on an] engine you haven't forked" (slide "no fork")
- 42:29, 42:56 "Signal liess", "Signal liveless" → "signal liveness" (context; Inference)
- 44:00–49:40 "admin perf", "admitf", "admit puff" → "AdmitPerf" (slide)
- 45:08 "bench computer" → "bench compare" (slide); 45:37 "infraown" → "infra down" (slide)
- 47:34 "shading cut", "shade shading" → "shedding" (context)
- 47:59 "quen 2.5" → "Qwen2.5" (VOCABULARY.md)

## Open Questions

- 19:04 "hold on ... we can call [?] 'toao'": unclear wording for the defer outcome; the slide just says "Defer(t)".
- 46:15 "KV used correction": probably the KV-use fraction metric a KV-threshold policy requires; exact metric name unclear [?].
- 49:02 "2.5 times better with the exact the good same put [?]": the captions do not make clear whether goodput was the same, better or worse with the queue policy; with 63% admitted, goodput under admission cannot exceed 63%. The talk reports no goodput number for its run.
- Scope mismatch: the YouTube description speaks of "a review of 55 systems papers and eight real production incidents" and "five questions", while the talk counts 16 admission-primary papers and shows seven disclosure items; the appendix with the other incidents is not shown.
- The KV-pressure "flat line" result comes from a 0.5B model capped at 4 sequences, a regime that makes the queue, not memory, the bottleneck. Inference: on a large model at high concurrency (Revolut's GLM on TP8, [[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]) KV pressure may well be the live signal; no source tests both.
- Where to put agent-awareness: this talk keeps admission at the ingress to avoid forking the engine, while [[FriendliAI]] builds agent-aware scheduling, preemption and eviction into its own engine ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). Inference: a provider that owns its engine can decide later in the pipeline; a team on stock vLLM or SGLang cannot. No source compares the two.
