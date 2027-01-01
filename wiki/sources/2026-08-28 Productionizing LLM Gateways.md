---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]"]
related: ["[[Model Gateway]]", "[[Guardrail Classifiers]]", "[[Model Routing]]", "[[AI Product Engineering]]", "[[Structured Outputs]]"]
supersedes: []
superseded_by: []
tags: [product, tools, agent-infrastructure, reliability, guardrails, enterprise]
aliases: [Productionizing LLM Gateways Architecture Tradeoffs and Hard Lessons, Kanish Manuja Talk, LLM Gateway Hard Lessons]
---

A 16-minute AI Engineer World's Fair talk (Leadership track, "AI-Native Enterprises", 30 June 2026; posted 28 August) by Kanish Manuja, principal engineer at Twilio, on running an LLM gateway in production. His frame: at the heart of a gateway is a fight between availability, latency, guardrails and cost, and under degradation you cannot maximize all four, so callers need levers to choose. The lessons: per-request fallback instead of retries and circuit breakers, fallback providers with more headroom than the primary, latency tracked and timed out per model and route, guardrails treated as unreliable services with a fail-open or fail-closed default, and centralized governance without a central gateway ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

Video: https://www.youtube.com/watch?v=zrZ1amZBSPw

The talk gives no production numbers beyond "P99 suddenly popped to 60 seconds"; the latency chart is labeled illustrative.

## Key Points

### What a gateway is and the four-way trade-off

- An LLM gateway is "one entry point between your apps and the model providers behind them": routing, auth and keys, fallback, rate limits and cost, guardrails and observability in one place (slide) (00:50–01:08) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Availability, latency, guardrails and cost fight each other; in a degradation you pick. Gateway users should make that trade-off per use case; gateway designers should expose the levers to callers (01:08–01:46) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-00-50.jpg]]

### Availability: fallback done right

- With one provider, "their ceiling is your ceiling. Their outage is your outage" (01:46) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- The standard playbook (retry with exponential backoff and jitter, then a circuit breaker) was built for fast, cheap, stateless calls. For LLMs, retrying the same provider during an outage burns the latency budget; a tripped breaker fails the request although a second provider was available; and calls are slow and expensive, so blind retries multiply cost and tail latency (slide) (02:02–02:58) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Better: per-request fallback, provider A then B in sequence; firing both in parallel only if you are "highly highly obsessed with latencies", since it doubles cost. Breaker patterns still apply: take a failing primary out of the request path, cool it down, reintroduce it after minutes (03:00–03:51) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Where failure counts live: in memory per instance or shared across the fleet. Fleet-wide state fails over faster; local counters change meaning whenever the deployment size changes (03:51–04:34) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-02-02.jpg]]

### What the clean diagram does not show

- Fallback is not transparent: despite convergence on the OpenAI-compatible format, providers differ in tool-calling schemas, token limits and stop reasons, so test fallbacks and keep a normalization layer in the gateway for cross-provider fallback (04:35–05:16) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Streaming trades away your levers: once the first token is sent you cannot fall back, retry or rewrite mid-stream, so a mid-stream failure is the one the user sees. "Something went wrong, please try again" is "by design", not laziness (05:16–05:55) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Teams provision and test the primary well and neglect the fallback; the fallback provider should have even more capacity and headroom, because it is the last line of defense (05:55–06:24) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-04-34.jpg]]

### Latency: the quiet failure

- Availability failures page you; high latency is quiet and deserves more attention (06:24–06:54) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Mixed workloads make blended latency a lie: the illustrative slide shows p99 of 0.3 s for embeddings, 0.6 s classify, 3 s chat and 38 s reasoning, blended to about 9 s. Track p99 per model and route; set timeouts per model class per route. A missing timeout is "the number one root cause of your silent outage": the gateway thinks the request is being served while it is not. "A reasoning model's normal is a chat model's outage" (06:54–08:16) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-06-52.jpg]]

- Reasoning and router models make latency unpredictable: reasoning models think for a non-deterministic number of tokens (the same prompt takes 2 s or 60 s; Twilio saw p99 jump to 60 s "for no good reason" in production), and router models hide which model ran. Fixes: a static reasoning level per route, so latency expectations are measured ahead of time, and hedging the tail: fire a backup request once the primary has used, say, p90 of its budget, take the first to return, and cap the hedge rate to control cost (08:17–09:50) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]). See [[Model Routing]].

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-08-16.jpg]]

### Guardrails that fail open or closed

- Guardrails (prompt injection, PII filters, toxicity filters) are necessary "and they are a new dependency that can take you down" (slide). Each needs a decided default: fail open (serve the request with the guardrail down) or fail closed (block it), a trade between availability and security with no universal answer; a toxicity filter can fail open. "The default choice should be the worst case that you can live with" (09:50–11:02) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Make guardrails safe to depend on: a time budget (a hard deadline per guardrail, so the LLM, not the check, is the rate-determining step); fallback (a secondary provider or check, or a cached decision); placement. Pre-hook on the input is safest but adds serial latency; in parallel with the model, gating the response, is his preferred default but does not combine well with streaming, so do not stream structured output and run its guardrails concurrently; post-hook for output monitoring and auditing (11:03–12:58) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]). See [[Guardrail Classifiers]], [[Structured Outputs]].

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-11-02.jpg]]

### The gateway as a new dependency

- Shared limits are a trap: one noisy tenant starves the rest, so segregate API keys per route and use case, as granular as possible, which is also the simplest path to cost attribution and blast-radius control (slide) (12:58–13:40) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).
- Load shedding: you cannot scale out of a retry storm, so make sure the gateway sheds load early with bounded internal queues (fast 429 past the limit), add traffic prioritization so the most important use cases are served under load, and cover it in runbooks and game days (13:40–14:34) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

![[raw/assets/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard/00-12-58.jpg]]

### Centralized governance without a central gateway

- A central company-wide gateway is a single point of failure. Most teams asking for one "want centralized governance", not a central gateway: keep traffic decentralized and centralize governance (cost tracking, rate-limit management) through plugins or custom code; one team may own it, but not as a single deployment for the whole company, "even though it's distributed" (14:34–15:43) ([[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]).

## Entities

- Twilio (speaker's employer; no page, one talk). Kanish Manuja (no page, first source featuring him). Microsoft appears as the track's presenting sponsor on slides.

## Concepts

- [[Model Gateway]] (production lessons), [[Guardrail Classifiers]] (fail-open or fail-closed defaults, time budgets, placement), [[Model Routing]] (router models hide latency; static reasoning level per route), [[Structured Outputs]] (do not stream structured output when guardrails run in parallel), [[AI Product Engineering]] (the product line's infrastructure side).

## Notable Quotes

- "In case of a degradation, you cannot maximize all four. You need to pick what you want." (01:16)
- "A reasoning model's normal is actually a chat model's outage." (08:04)
- "The default choice should be the worst case that you can live with." (10:55)
- "In most scenarios, it's not the central gateway that they want. They want centralized governance." (14:52)

## Transcript Corrections

- 00:01 "Kanesh Manuja" → "Kanish Manuja" (title, description)
- 00:50 "LM gateway" → "LLM gateway" (slide, VOCABULARY.md)
- 03:28, 09:54 "LMS" → "LLMs" (VOCABULARY.md, context)
- 08:17 "given me the most scarse" → "given me the most scars" (context)
- 15:00 "centralize government governance" → "centralize governance" (context)

## Open Questions

- Central or decentralized: Manuja advises against one company-wide gateway deployment and for centralized governance over decentralized traffic, while [[Uber]] runs one model gateway for 100M+ requests a day ([[2026-08-21 Building Blocks for Uber's Software Factory]]) and Anthropic's Karan Sampath argues for one gateway as the root of trust ([[2026-04-27 Gateways Are All You Need]]). See [[Model Gateway#Open Questions]].
- Guardrail placement: Manuja prefers parallel guardrails; Uber runs its chain in series under a 100 ms budget. Neither gives failure rates per placement.
- Hedging cost: the talk says to cap the hedge rate but gives no rate or measured p99 gain.
