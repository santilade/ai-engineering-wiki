---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]"]
related: ["[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[LangGraph]]", "[[Microsoft Agent Framework]]", "[[Anthropic]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Multi-Agent Systems]]", "[[Prompt Caching]]", "[[2026-09-14 Agents Without Code]]", "[[Philipp Schmid]]", "[[Harness Engineering]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, agent-workflows, context-engineering, retrieval]
aliases: [ADK, Agent Development Kit, Google Agent Development Kit, ADK 2.0]
---

Google ADK (Agent Development Kit) is Google's open agent framework. Its context design treats the working context as "a compiled view" over sessions, memory and artifacts ([[2026-11-30 Context Engineering Research]]), and version 2.0 (2026) moved it to a graph-based Workflow Runtime ([[2026-11-30 Graph Engineering Research]]).

## Details

### Context and memory

- Hangfei Lin (Google, 2025-12-04): "Context is a compiled view over a richer stateful system." Tiers: working context (per call), session (durable event log), memory (searchable, cross-session) and artifacts (large named files); ordered processors compile them; stable content goes first through a "static instruction" primitive ([[2026-11-30 Context Engineering Research]]; [[2026-11-30 Memory Engineering Research]]).
- Isolation: with agents-as-tools the callee gets a focused prompt with no history; with agent transfer `include_contents` sets how much history passes, and earlier messages are reframed so a new agent does not mistake another agent's actions for its own ([[2026-11-30 Context Engineering Research]]).
- It compacts asynchronously over a sliding window and writes summaries to the session log; large files are named, versioned artifacts loaded with `LoadArtifactsTool` ([[2026-11-30 Context Engineering Research]]).
- It counts compaction summaries as part of the durable session; [[Anthropic]] says compaction is context management, not memory ([[2026-11-30 Memory Engineering Research]]).

### Loops and graphs

- `LoopAgent` stops at `max_iterations` or when a sub-agent sets `escalate = True`, usually through an `exit_loop` tool; with neither, the loop runs forever ([[2026-11-30 Loop Engineering Research]]).
- ADK 2.0 moves "from a hierarchical agent executor to a graph-based execution engine": Python GA 2026-05-19, Go 2026-06-30, TypeScript 2026-08-21. SequentialAgent, ParallelAgent and LoopAgent are deprecated but still work ([[2026-11-30 Graph Engineering Research]]).
- 2.0 offers graph, dynamic (code loops and branches) and collaborative (coordinator plus subagents) workflows ([[2026-11-30 Graph Engineering Research]]; [[2026-11-30 Orchestration Engineering Research]]).
- The team's position: "Developers shouldn't have to choose between flexibility and predictability"; an LLM as router is "slow, costly, and variable"; "the workflow runtime lacks the pathways" to run unauthorized actions ([[2026-11-30 Graph Engineering Research]]).
- Internal demo (gemini-3.5-flash, mock APIs): a workflow used 2,265 tokens per run vs 5,152 for a plain LLM agent, and 5.7 s vs 7.2 s latency; Google calls the numbers illustrative ([[2026-11-30 Graph Engineering Research]]).

### As a framework layer (Schmid)

- In [[Philipp Schmid]]'s three-version demo (July 2026) ADK is version two: an `Agent(model="gemini-3.5-flash", name="pr_reviewer", instruction=..., tools=[read_pr_diff, post_comment])` whose class maps model outputs to Python functions, generates JSON tool schemas from docstrings and handles loops, retries and backoff. The agent file and JSON schemas disappear, but "we still own the Python plumbing": a function per tool, code changes for new rules, and hosting the runtime ([[2026-09-14 Agents Without Code]]).

### In production for RAG

- In The Pocket (2026): the agent behind a payment-rulebook assistant, choosing among four retrieval tools behind FastAPI with SSE streaming ([[2026-10-14 Your Fridge Is a Valid Payment Device]]).

## Relationships

- A developer-written graph runtime of 2026, next to [[LangGraph]] and [[Microsoft Agent Framework]] ([[2026-11-30 Graph Engineering Research]]). See [[Graph Engineering]].
- Its context tiers are a reference design for [[Context Engineering]] and [[Memory Engineering]] ([[2026-11-30 Context Engineering Research]]; [[2026-11-30 Memory Engineering Research]]).
- See also: [[Harness Engineering]].

## Open Questions

- Is compaction memory? ADK writes summaries into the durable session; Anthropic says no ([[2026-11-30 Memory Engineering Research]]).
