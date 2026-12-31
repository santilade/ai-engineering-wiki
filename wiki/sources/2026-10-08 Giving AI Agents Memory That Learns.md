---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]"]
related: ["[[Memory Engineering]]", "[[Self-Improvement Loop]]", "[[Agent Observability]]", "[[Offline Memory Consolidation]]", "[[Continual Learning]]", "[[Prompt Caching]]", "[[Human-in-the-Loop]]", "[[Progressive Disclosure]]", "[[LangSmith]]", "[[LangChain]]", "[[Hermes Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, memory, agent-observability, self-improvement, vendor]
---

A 16-minute talk by Jake Broekhuizen, who leads LangChain Labs, on the Expo Stage at AI Engineer World's Fair 2026 (2 July 2026; posted 8 October 2026; slide title "The Next Run Should Be Better"). Teams observe agents well but rarely turn traces into lessons: a trace is evidence, and becomes memory only when a lesson is written into durable context the agent reads next run. He uses the semantic, episodic and procedural taxonomy, separates working from long-term memory, and frames memory as a read-write cycle (read, run, filter evidence for signal, write), implemented with [[LangSmith]] observability, LangSmith Engine and Context Hub ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). Video: https://www.youtube.com/watch?v=KGFyOtl5ktI. Vendor talk.

## Key Points

### Observing is not learning

- Example: a financial-services agent for spending, budgeting and non-investment advice must keep a regulated tone; it slipped from advisory ("users in your situation would generally set a cap") to directive ("you need to cancel some subscriptions and move some money into savings"). Fixing it by hand means reading traces, editing the context and checking for regressions, which does not scale (01:02–02:38) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-01-14.jpg]]

- "Agents are observable, but most are not adaptive": traces show tools, reasoning and artifacts, but if the context the agent reads never changes, today's mistake from a misguided skill or instruction persists. Goal: traces as memory ("every run improves the next"), not traces as logs ("memory never updates") (02:42–04:16) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[Agent Observability]].

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-04-16.jpg]]

### What memory is

- "Memory is durable context that future runs can use"; a trace, transcript or log is evidence, and becomes memory only when the lesson is converted into durable context. Six kinds in three buckets from cognitive science: semantic (facts, preferences: what the agent knows), episodic (patterns, previous examples: what it has experienced), procedural (skills, instructions: how it should behave) (04:22–05:42) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-06-10.jpg]]

- "Procedural memory is where actually most of the visible gains come from": the tone fix was a rule to follow, not a new fact or a banned word (05:42–06:10) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).
- Working (short-term) memory is the current run's scratch pads, tool results and retrieved files; long-term memory lives in a store, injected by harnesses in different ways (into the prompt, by retrieval tools, from a store, as files, or by changing runtime state). A trace records how working memory changed; some should stay history, some become durable context (06:22–08:00) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).

### The read-write cycle

- Slide "Memory Is A Read / Write Cycle": read (consume context from long-term memory, e.g. skills loaded by [[Progressive Disclosure]]), run, produce a trace (evidence), filter ("keep what matters"), write useful signal back to long-term memory. Sleep-time compute and dreaming name the updates that happen during or between runs. Turning all evidence into memory "would make the agent struggle"; the filter is the interesting step (08:12–10:10) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[Offline Memory Consolidation]] and [[Self-Improvement Loop]].

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-07-58.jpg]]

- Simpler: capture what happened, analyze what might matter, update the context. LangChain's version: LangSmith Observability (capture), LangSmith Engine (analyze: background extraction of signal from traces), LangSmith Context Hub (update: a remote store of AGENTS.md and SKILL.md files the agent pulls at the start of each run) (10:22–11:58) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[LangSmith]].

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-10-42.jpg]]

- The finance agent fixed: context loaded from Context Hub; the trace flags errors, mismatches and corrections (here, tone drift); the Engine detects, diagnoses, fixes and evaluates, "turns trace signal into committed memory, automatically", editing the skill files; the next run's tone changes (12:02–12:59) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-12-56.jpg]]

### Three lessons

- Most traces stay history: of the agent's "exhaust", some becomes datasets for offline evals and only a small subset should change memory (13:17–13:42) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).
- Caching and the hot path: for long-running background agents, a memory update made early may never reach later work because of runtime state or caching; know what you can cache so updates become visible (13:42–14:47) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[Prompt Caching]].
- Human review for key rules: self-updating agents ([[Hermes Agent]] and others) raise the question of what may self-update; procedural memory (instructions, policies, tone guidelines) "probably going to drive about 75% of the behavior of my agent", so surface those changes for human review before they enter the hot-reload path (14:47–15:27) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]). See [[Human-in-the-Loop]].
- Close: experience to signal to memory to better behavior; memory "is how experience becomes context" (15:27–15:58) ([[raw/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha]]).

![[raw/assets/software-factories/ai-engineer/2026-10-08-giving-ai-agents-memory-that-learns-jake-broekhuizen-langcha/00-15-58.jpg]]

## Entities

- [[LangSmith]], [[LangChain]], [[Hermes Agent]]. Jake Broekhuizen, LangChain Labs, Context Hub: no pages.

## Concepts

- [[Memory Engineering]], [[Self-Improvement Loop]], [[Agent Observability]], [[Offline Memory Consolidation]], [[Continual Learning]], [[Prompt Caching]], [[Human-in-the-Loop]], [[Progressive Disclosure]].

## Notable Quotes

- "A trace ... only becomes memory when that lesson is converted into durable context the agent can reference on future runs" (04:22).
- "Procedural memory is where actually most of the visible gains come from" (05:42).

## Transcript Corrections

- 10:52, 11:32 "context hub", "LangChain's context hub" → LangSmith Context Hub (slide)
- 12:34 "Engine then looks for patterns" → LangSmith Engine (slide)
- 14:16 "open core" → OpenCode (context; Inference)
- 11:32 "signal can be in track extracted" → "signal can be extracted" (context)

## Open Questions

- "About 75% of the behavior" from procedural memory is his estimate, not a measurement.
- Name collision: "Context Hub" here is LangSmith's remote context store; [[2026-05-03 Context Is the New Code]] uses "Context Hub" for Andrew Ng's library-docs repo. Different things.
- Automatic commits vs human review: the slide sells "committed memory, automatically", while his third lesson asks for human review of procedural changes; where LangSmith draws that line is not shown.
