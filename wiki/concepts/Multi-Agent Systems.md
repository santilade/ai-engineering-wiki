---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/yk-sugi/transcript.txt]]", "[[raw/assets/software-factories/yk-sugi/15-visual-qa-six-critics.png]]", "[[raw/assets/software-factories/yk-sugi/16-visual-qa-merged-bug-reports.png]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]"]
related: ["[[Orchestration Engineering]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Graph Engineering]]", "[[Long-Running Agents]]", "[[Ralph Loop]]", "[[Agent Verification]]", "[[Worktree Isolation]]", "[[Anthropic]]", "[[Cognition]]", "[[LangChain]]", "[[LangChain Deep Agents]]", "[[Google ADK]]", "[[OpenAI]]", "[[Claude Code]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Orca Repo]]", "[[Orca]]", "[[Superpowers]]", "[[A2A Protocol]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-12-21 How to Review AI-Generated Code]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Agent Conflict Resolution]]", "[[Concurrent Delivery]]", "[[Merge Queue]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[Agentic Search]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Luke Alvoeiro]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-agents, multi-agent, context-engineering]
aliases: [Multi-Agent Architecture, Multi-Agent, Subagents, Sub-Agents]
---

A multi-agent system is an architecture where a lead agent spawns subagents, each with its own context window, and combines their results ([[2025-06-13 How We Built Our Multi-Agent Research System]]). Sources agree it works for wide, parallel, read-mostly work such as research, and is a poor fit for tightly coupled work such as most coding; they disagree on how far that line has moved since 2025 ([[2025-06-12 Don't Build Multi-Agents]]; [[2026-11-30 Orchestration Engineering Research]]).

## Explanation

### The 2025 debate

- [[Anthropic]]'s Research feature: a Claude Opus 4 lead with Claude Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on an internal research eval, mainly on breadth-first queries ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
  - "Search is compression": subagents explore in their own windows and condense the most important tokens for the lead ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
  - On BrowseComp, token usage alone explained 80% of performance variance; "Multi-agent systems work mainly because they help spend enough tokens to solve the problem" ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
  - Cost: agents use about 4x the tokens of chat, multi-agent systems about 15x ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
  - Poor fit: domains where agents must share the same context or have many dependencies, including most coding tasks ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
  - Delegation: each subagent needs an objective, an output format, guidance on tools and sources, and clear task boundaries; scale from 1 agent for simple fact-finding to more than 10 subagents for complex research ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- [[Cognition]] (Walden Yan, one day earlier): "Don't Build Multi-Agents". Two principles: share full agent traces, not only messages; actions carry implicit decisions, and conflicting decisions carry bad results ([[2025-06-12 Don't Build Multi-Agents]]).
  - Flappy Bird example: one subagent builds a Super Mario style background, another a bird that does not match ([[2025-06-12 Don't Build Multi-Agents]]).
  - Default: a single-threaded linear agent with continuous context; for long tasks, a model that compresses history into key details, events and decisions ([[2025-06-12 Don't Build Multi-Agents]]).
  - "In 2025, running multiple agents in collaboration only results in fragile systems" ([[2025-06-12 Don't Build Multi-Agents]]).
- [[LangChain]] lists multi-agent as the "isolate" strategy of context engineering: separation of concerns, each agent with its own window ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Anthropic's context-engineering post: sub-agents work in clean windows and return condensed summaries of 1,000-2,000 tokens ([[2025-09-29 Effective Context Engineering for AI Agents]]).

### The 2026 position

- Anthropic (2026-01-23): multi-agent designs "typically use 3-10x more tokens"; they win only for context protection, parallelization and specialization ([[2026-11-30 Orchestration Engineering Research]]).
- Cognition (2026-04-22) changed its position in part: multi-agent works when "writes stay single-threaded"; a clean-context verifier helps a generator-verifier loop ([[2026-11-30 Orchestration Engineering Research]]).
- Google's scaling study: multi-agent helped on parallel tasks (+80.9%) and hurt on sequential ones (-39% to -70%) ([[2026-11-30 Orchestration Engineering Research]]).
- Inference (research notes): the consensus is "one agent by default, many agents for wide, parallel, verifiable work", not "never" ([[2026-11-30 Orchestration Engineering Research]]).
- [[Anthropic]]'s direction for coding ([[Lydia Hallie]], November 2026): one main session orchestrates, starts one session ("thread") per task and judges the results, and does not write code itself; it runs a model good at "deciding what to do and judging what comes back" (Fable), the threads a model good at doing the work (Opus 5.5). "Instead of talking to eight sessions, you're just talking to one." Her example is Claude Code projects (beta) ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Luke Alvoeiro]] ([[Factory AI|Factory]], May 2026) sorts multi-agent work into five strategies: **delegation** (one agent spawns another for a subtask), **creator-verifier** (a different agent checks; removes sunk-cost bias), **direct communication** (peer-to-peer without a coordinator; state fragments), **negotiation** (agents coordinate over shared resources; best when a win-win exists) and **broadcast** (one agent sends status and shared context to many; critical for coherence). [[Factory Missions]] composes all except direct communication ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Same talk: Factory tried parallel writers and "it doesn't really work" for software tasks (conflicting edits, duplicate work, inconsistent architecture, coordination overhead that eats the gains while burning tokens); it runs features serially and parallelizes only read-only work. "Slower on paper. But for multi-day runs, correctness compounds" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

![[raw/assets/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei/00-02-08.jpg]]

## Examples

- Claude Research: LeadResearcher plus parallel search subagents plus a CitationAgent ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- [[Ralph Loop|Ralph]]: the main context acts as a scheduler that spawns subagents; many may search or write, but only one runs build and tests ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Anthropic's long-running harness leaves open whether specialized agents (testing, QA, cleanup) beat one general coding agent ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- [[Claude Code]] in June 2025 spawned subtasks but never worked in parallel with them; the subagent usually answered a question rather than writing code ([[2025-06-12 Don't Build Multi-Agents]]).
- Visual QA: six critics (video and stills for three screen sizes) work in parallel, and one agent merges the six reports and lists the fixes ([[2026-12-21 How to Review AI-Generated Code]]). Inference: this fits the "wide, parallel, read-mostly" case, because the critics do not write code.
- Multiplayer factories: [[Patrick Debois]] describes agents that belong to different people writing to one main, "not running, you know, by design together". Without an orchestrator, they need split, claim, isolate, adapt, rerun, read-check and verify steps; an Anthropic Frontier Red Team lab experiment cited on his slide "consistently saw a multiagent turf war" ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Conflict Resolution]] and [[Concurrent Delivery]].
- [[Matt Pocock]]'s definition for a workshop audience: a subagent is a delegation to another LLM with an isolated context window, which "explores a ton of stuff and then just drip feeds the important stuff back up to the orchestrator agent"; an explore subagent spent 93.7k tokens while the parent's count barely rose ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). His [[Sandcastle]] runs planner, implementers, reviewer and merger as separate agents ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- [[Thariq Shihipar]] ([[Anthropic]], late 2025): subagents are "a very very important way of managing context"; a search subagent does the work and returns only the final result. For a large spreadsheet, one read subagent per sheet returns a summary and the main agent may spawn more. He calls subagents "a great primitive" of the [[Claude Agent SDK]] ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Factory Missions]] (Sep 2026): an orchestrator, worker agents "in a sequence. So they don't work in a swarm or parallel", each handing over to the next for a fresh context, with parallel subagents only for small tasks inside a worker, and validators that did not write the code ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). Inference: this matches Cognition's "writes stay single-threaded" and Google's finding that multi-agent setups hurt sequential work.

## Related Ideas

- [[Orchestration Engineering]]: the sibling page. This page covers whether to use several agents and the evidence on both sides; Orchestration Engineering covers how to run them (control, visibility, merge, patterns, frameworks). Inference: the 2025 posts and LangChain say "multi-agent"; the deck and the 2026 vendor docs say "orchestration".
- [[Context Engineering]]: isolation of context is the main reason to split ([[2025-07-02 LangChain Context Engineering for Agents]]; [[2026-11-30 Orchestration Engineering Research]]).
- [[Context Compaction]]: Cognition's alternative to splitting for long tasks ([[2025-06-12 Don't Build Multi-Agents]]).
- [[Worktree Isolation]]: how coding setups keep parallel writers apart ([[2026-11-30 Orca Repo]]).

## Open Questions

- Contradiction (2025): Cognition calls multi-agent systems fragile; Anthropic reports a 90.2% gain. Both agree coding is a poor fit ([[2025-06-12 Don't Build Multi-Agents]]; [[2025-06-13 How We Built Our Multi-Agent Research System]]). Inference: the answer depends on task type (parallel read-only research vs coding with shared decisions).
- Does multi-agent beat one coding agent for long-running work ([[2025-11-26 Effective Harnesses for Long-Running Agents]])?
- Do smarter models reduce the need? Google says they "accelerate" it; the same paper finds negative returns above about 45% single-agent baseline ([[2026-11-30 Orchestration Engineering Research]]).
- Factory describes Missions as workers in sequence in Sep 2026 ([[2026-09-27 What It Actually Takes to Build a Software Factory]]) but as work "split into parallel tracks" in June 2026 ([[2026-06-15 Factory 2.0]]); the May 2026 talk also says serial, and lists further parallelizing missions as an open question ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). See [[Factory Missions#Open Questions]].
