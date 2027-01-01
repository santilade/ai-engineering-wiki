---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]"]
related: ["[[Agent Verification]]", "[[Encode Lessons in Structure]]", "[[Memory Engineering]]", "[[Code Review Agents]]", "[[Progressive Autonomy]]", "[[Human-in-the-Loop]]", "[[Agent Readiness]]", "[[Feedback Loops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, performance-engineering, agent-verification, code-review, memory]
aliases: [AI Agents for Performance, Netflix Performance Agent Talk]
---

A 33-minute AI Engineer World's Fair 2026 talk (posted 28 July 2026) by Rajat Shah, staff software engineer in Netflix's AI platform organization (ML model hosting), on an agent that turns CPU profiles into performance fixes. The agent reads ranked call-stack data (not the flame graph image), matches known anti-patterns, checks out the production commit, drafts a PR, and must pass tests and a canary before an engineer reviews it. Findings go into a shared markdown catalog of patterns and anti-patterns in a git repo, which later feeds review agents and coding agents so waste is caught before production. Numbers are Netflix's own, as shown on slides. Video: https://www.youtube.com/watch?v=CgsWxRUY5Eo

## Key Points

### The problem

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-01-10.jpg]]

- "We ship 10x faster now. Our CPU bills ship 10x faster too" (slide 01:10, "a slight exaggeration"): coding agents are tuned to ship code fast, not fast code, and they do not know a platform's frameworks and internal patterns, so they copy patterns from elsewhere or invent new ones (00:48–02:16) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- The human loop (slide 04:42): trigger a profiler on one production instance, download the profile, squint at the flame graph (about 20 minutes), search cryptic function and frame names in the repos, maybe find a root cause, repeat. It is tedious, has a learning curve, and so is done rarely, usually at 2 a.m. when CPU is "unbearable" (02:24–04:44) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

### Two assumptions, then the experiment

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-05-08.jpg]]

- "Every profiler speaks the same language" (slide 05:08): async-profiler/JFR (JVM), py-spy (Python), pprof (Go) and the PyTorch Profiler all produce call stacks ranked by inclusive and self CPU, which is well structured for an LLM, whatever the runtime (05:08–06:10) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- "AI agent knows the patterns" (slide 07:30): O(N²) loops, loop invariants, allocation in hot paths, lock contention and N+1 patterns are learned from public code, so this is pattern recognition: "Not guessing. Matching known patterns against actual call stacks" (06:10–07:30) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-07-54.jpg]]

- "What the agent reads: ranked method data, not the flame image" (slide 07:54): rows 1 and 3 share a call path, `ImmutableMap.copyOf` nested inside `TensorSet.merge`, so the merge copies all N entries on every step, a quadratic hotspot found from the call stack alone, before reading code (07:37–09:02) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- The agent's steps (slide 10:34): parse profiler output (methods ranked by inclusive and self CPU), check the exact commit running in production (from the build), filter to owned repo code (skip library internals), trace the full call path from entry point to leaf (09:07–10:34) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

### Findings

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-12-28.jpg]]

- Finding 1 (slide 12:28): the O(N²) `ImmutableMap` pattern was 8.8% of all CPU; with instructions as a skill or prompt, the agent checked out the repo, found the code and drafted the PR for engineer review in under 5 minutes; canary-validated on one service: −6.5% EC2 CPU and −3.0% p90 latency (Netflix-reported) (11:01–12:28) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- Finding 2 (slide 13:58): "Same bug. 7 different services. Each team re-derived it." A Spectator metrics counter object created on every hot-path call; cross-repo code search found it in seven services, worth 0.5–4.6% self CPU per service if fixed (Netflix-reported). "No catalog. Each service started from zero" (12:41–13:59) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

### The pattern catalog as fleet-wide memory

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-15-28.jpg]]

- "Stateless LLM + stateful catalog = fleet-wide memory" (slide 15:28): agent memory is compact, so performance knowledge is externalized into one central catalog, not per team or product; generalizable entries (the O(N²) pattern) work across languages and frameworks (14:47–17:06) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]). See [[Memory Engineering]], [[Encode Lessons in Structure]].
- "Not very fancy vector search": "a git repo of markdown files", LLM-injectable and human-reviewable; production findings add entries, so when service 1 finds a pattern, services 2–7 are flagged automatically (slide 18:10) (17:08–18:12) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-19-30.jpg]]

- Bootstrapping (slide 19:30): start empty and let the first finding seed it, or import existing knowledge: Jeff Dean's performance hints (abseil.io/fast/hints.html), TorchFix's PyTorch anti-patterns, team playbooks. An entry holds retrieval hints (symbols), the services where it was confirmed, a confidence level that rises as more services confirm it, and the anti-pattern with the good pattern (18:12–20:52) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- The catalog must be structured and indexed hierarchically so reading it does not flood the agent's context (26:08–26:41) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

### Trust but verify

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-23-40.jpg]]

- Confidence only buys a PR, never a push to production, by intent: optimizing code that runs fine is risky without business context and test coverage (19:40–20:41) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).
- "How we know the PR isn't noise" (slide 23:40): (1) verify logic: unit and integration tests must pass first, an optimization cannot break business logic; (2) canary deploy: old and new code side by side on the same live traffic for about 10 minutes; (3) observability report: standard infra compares CPU, latency and error rate, "no AI interpretation"; a rise in errors is a red signal; (4) engineer decision: only clean canary signals let the PR surface for human review (20:56–23:40) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]). See [[Agent Verification]], [[Human-in-the-Loop]].
- "Profiler gives the estimate, canary gives ground truth", and an engineer makes the decision (23:40–24:01) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

### Reactive to proactive

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-24-00.jpg]]

- Reactive path: profile → analyze → fix → PR, under 5 minutes, on demand or scheduled weekly; "typically too late in the game", but it builds the initial catalog. Proactive path: PR created → catalog lookup (symbol match, the LLM reads the entry) → inline review comment. Furthest left: hook the catalog into the coding agent so it avoids the anti-pattern while writing, at some cost in speed and tokens. Both paths share the catalog; integration points are a profiler trigger API, a deployment metadata API (commit SHA), a code review creation API and a weekly schedule (24:18–26:54) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-27-12.jpg]]

- "Don't use AI for what your infrastructure should own" (slide 27:12): rock-solid test coverage, canary automation as standard infra ("not an AI task"; the agent only triggers it and reads the report), and a pattern catalog that is a git repo by design, where humans approve patterns before commit and can author them when building frameworks. "AI handles the non-deterministic. Deterministic steps belong to your infrastructure" (27:13–28:18) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-28-22.jpg]]

- Minimum viable version (slide 28:22): the irreducible core is a markdown catalog, a profiler emitting ranked stacks, and integration points (profiling trigger, profile ingestion, canary); start with the reactive path on demand and skip the proactive and shift-left layers at first. Portability: swap JFR for py-spy, pprof or the PyTorch Profiler; the catalog format stays (28:18–29:36) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]).

![[raw/assets/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne/00-30-48.jpg]]

- Agentic spectrum (slide 30:48): manual (no LLM, hours per finding, expert required), level 1 assist (LLM reads profiler output, minutes per analysis, still serial, "start here today"), level 2 orchestrate (this talk: a fixed, predefined workflow with tool integrations, canary and tests, catalog, weekly schedule). Level 3, where the agent plans and acts freely, needs much more investment in evaluation, sandboxing and guardrails against prompt injection; "start with level one, try to move to level two" (29:59–33:08) ([[raw/software-factories/ai-engineer/2026-07-28-ai-agents-for-performance-ship-faster-pay-less-rajat-shah-ne]]). See [[Progressive Autonomy]].

## Entities

- Rajat Shah and Netflix have no pages (single talk). async-profiler, JFR, py-spy, pprof, PyTorch Profiler, Spectator, TorchFix, Abseil performance hints (Jeff Dean) and EC2 are plain mentions.

## Concepts

- [[Agent Verification]], [[Encode Lessons in Structure]], [[Memory Engineering]], [[Code Review Agents]], [[Progressive Autonomy]], [[Human-in-the-Loop]], [[Agent Readiness]], [[Feedback Loops]] (canary as ground-truth feedback).

## Notable Quotes

- "Profiler gives the estimate, canary gives ground truth." (23:40)
- "AI handles the non-deterministic. Deterministic steps belong to your infrastructure." (slide 27:12)
- "No catalog. Each service started from zero." (slide 13:58)

## Transcript Corrections

- 01:22 "new wide coding era" → "new vibe coding era" (slide "The vibe coding era")
- 07:54 "immutable map copy of" → `ImmutableMap.copyOf` (slide)
- 12:41 "spectator metrics" → Spectator metrics (Inference: Netflix's metrics library; slide shows `MetricsCounter`)
- 18:40 "torch fix code repo" → TorchFix (slide); Jeff Dean's blog post → abseil.io/fast/hints.html (slide)
- 32:00 "evaluation sandboxing" → "evaluation and sandboxing" (context)
- 33:16 "shaharrajat.com" → shahrajat.com (slide, description)

## Open Questions

- The savings come from one canary-validated service and projected ranges for seven others (Netflix-reported); no false-positive rate for agent-drafted PRs is given.
- How well does catalog lookup by symbol match generalize to patterns with no stable symbol name?
