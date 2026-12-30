---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-09-00.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]"]
related: ["[[AI Engineering Disciplines]]", "[[Multi-Agent Systems]]", "[[Graph Engineering]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Ontology Engineering]]", "[[Evaluation Engineering]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Worktree Isolation]]", "[[Human-in-the-Loop]]", "[[Inner Loop and Outer Loop]]", "[[Phase Boundaries]]", "[[Tracer Bullets]]", "[[Doubt-Driven Development]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[Anthropic]]", "[[OpenAI]]", "[[Cognition]]", "[[LangChain]]", "[[LangGraph]]", "[[LangChain Deep Agents]]", "[[Microsoft Agent Framework]]", "[[Google ADK]]", "[[OpenAI Agents SDK]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[A2A Protocol]]", "[[Model Context Protocol]]", "[[Agentic AI Foundation]]", "[[Orca]]", "[[pstack]]", "[[poteto]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[Warp Factories]]", "[[Insight Helios]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 Orca Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-23 Insight Helios Demo]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[Steve Yegge]]", "[[Validation Engineering]]", "[[2026-11-30 Validation Engineering Research]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Agent Conflict Resolution]]", "[[Merge Queue]]", "[[Concurrent Delivery]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Grok Bot]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Model Routing]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, multi-agent, orchestration]
aliases: [Agent Orchestration Patterns, Orchestration Patterns, Multi-Agent Orchestration, Subagent Orchestration, Coordinator Agent, Chief of Staff Agent, Agent Teams, Workflow Patterns]
---

Orchestration engineering decides how many agents run, which agent controls them, what each one sees and how their results merge ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Orchestration Engineering Research]]). It is discipline 09 of the [[AI Engineering Disciplines]] map. The 2026 consensus in the research notes is one agent by default and several agents for wide, parallel, verifiable work ([[2026-11-30 Orchestration Engineering Research]]).

## Explanation

### The deck's definition

- Definition: use orchestration when one graph node is a full agent. You set which agent gives tasks, which reviews, how results merge and what each agent can see. Agents must not interfere with each other ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question it answers: "Which agent does each part?" Analogy: a film crew with a director, specialists for sound and light, and one editor who joins the parts ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Example, "Write a market report": a Planner, three parallel workers (Pricing, Competitors, Regulation) each with its own context, and a Reviewer that sees only their summaries and sends weak sections back ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Speaker note: each box has its own prompt, context, tools, loop and harness; orchestration controls how the boxes communicate ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- **One agent is still the default.** OpenAI: "Start with one agent whenever you can." LangChain: "Many agentic tasks are best handled by a single agent with well-designed tools." [[Anthropic]] (2026-01-23): teams spent months on multi-agent designs, then better prompting on one agent gave equal results; multi-agent designs "typically use 3-10x more tokens" ([[2026-11-30 Orchestration Engineering Research]]).
- **Architectures.** Google's 2026 study names five: single agent, independent, centralized, decentralized, hybrid ([[2026-11-30 Orchestration Engineering Research]]).
- **Building blocks.** [[LangChain]] (Sydney Runkle, 2026-01-14) names subagents, skills, handoffs and router, chosen by requirement: parallel distinct domains → subagents; many specializations → skills; sequential user-facing state changes → handoffs; parallel verticals then synthesis → router ([[2026-11-30 Orchestration Engineering Research]]).
- **Who owns the reply.** [[OpenAI]] frames the core choice as handoffs (a specialist takes over) vs agents-as-tools (the manager keeps the reply). "Splitting too early creates more prompts, more traces, and more approval surfaces" ([[2026-11-30 Orchestration Engineering Research]]).
- **Split by context, not by job title.** Anthropic: problem-centric splits (one agent for features, one for tests) are "often counterproductive"; context-centric splits are "usually effective" ([[2026-11-30 Orchestration Engineering Research]]).
- **Three cases where multi-agent wins** (Anthropic): context protection, parallelization (the benefit is thoroughness, not speed), and specialization (often 20+ tools or conflicting rules) ([[2026-11-30 Orchestration Engineering Research]]).
- **[[Cognition]] changed its position in part** (Walden Yan, 2026-04-22): multi-agent works when "writes stay single-threaded"; agent swarms are "mostly a distraction" ([[2026-11-30 Orchestration Engineering Research]]).
- **The model designs the team.** Developer-configured rosters (Claude Managed Agents, LangChain patterns) contrast with model-designed teams ([[Claude Code]] dynamic workflows, 2026-05-28) ([[2026-11-30 Orchestration Engineering Research]]).
- **Coding agents ship built-in orchestration.** [[Codex]] subagents (2026-03-04) spawn only when the user, AGENTS.md or a skill asks; Claude Code agent teams (experimental) add a lead, teammates, a shared task list and mailboxes ([[2026-11-30 Orchestration Engineering Research]]).
- **Different models for orchestrator and workers.** [[Lydia Hallie]] ([[Anthropic]], November 2026): in Claude Code projects (beta), a main session splits the request, starts a session per task, tracks what comes back and sends unfinished work back until it passes; it runs Fable ("decides and judges") and the threads run Opus 5.5 ("does the work"), set separately ([[2026-11-12 Rethinking Claude Code Best Practices]]).

### Older pattern catalog

- Anthropic's 2024 catalog builds on the augmented LLM (retrieval, tools, memory): prompt chaining with gates, routing, parallelization (sectioning, voting), orchestrator-workers (subtasks not predefined), evaluator-optimizer ([[2024-12-19 Building Effective Agents]]). It advises starting simple, maybe with no agentic system at all ([[2024-12-19 Building Effective Agents]]).
- [[LangGraph]] builds these as graphs: the Send API creates worker nodes for orchestrator-workers, and evaluator-optimizer loops "Rejected + Feedback" back to the generator ([[2026-11-30 LangGraph Workflows and Agents]]).
- Claude's Research feature is orchestrator-workers: a LeadResearcher, parallel search subagents and a CitationAgent ([[2025-06-13 How We Built Our Multi-Agent Research System]]).

## Examples

### Patterns named in 2026

- Single writer, many thinkers; generator-verifier with a clean-context verifier; "smart friend" escalation to a stronger model; manager/child split-execute-synthesize (a manager Devin spawns child Devins through an internal MCP); adversarial agents that "try to refute their findings" ([[2026-11-30 Orchestration Engineering Research]]).
- Shared task list with dependencies and hooks (`TaskCompleted`, `TeammateIdle`) that can reject completion; start with 3-5 teammates; "Three focused teammates often outperform five scattered ones" ([[2026-11-30 Orchestration Engineering Research]]).
- Coordinator and worker fleet: [[Grok Bot]]'s harness is built on long-lived coordinator bots that orchestrate worker agents, "like hiring a high-powered lawyer" who owns strategy and farms work out to paralegals. [[Jediah Katz]]: "the harness moves up a level: agents are the new building blocks", where yesterday's harnesses composed LLM calls ([[2026-10-19 Is the Agent Harness Dead]]).
- Warp's "factory primitives" (Sep 2026) put orchestration (smart agent routing, rules) in an agent control plane that distributes work across the factory floor, with orchestrator, validator and builder agents in the execution layer ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

### Skill packs and tools

- [[Addy Osmani Agent Skills]]: "the user (or a slash command) is the orchestrator. Personas do not invoke other personas"; depth at most one ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Five endorsed patterns: direct invocation, single-persona command, parallel fan-out with merge (`/ship`), user-driven sequential pipeline, research isolation. Four anti-patterns: router persona, persona calling persona, a sequential orchestrator that paraphrases, deep persona trees ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
  - Fan-out only when all four hold: no ordering issues, each persona gives a different kind of finding, the merge fits in the remaining context, and the wait is long enough that parallelism is noticeable ([[2026-11-18 Agent Skills Philosophies and Tips]]). A full-lifecycle orchestrator agent loses detail at each hand-off and uses about twice the tokens ([[2026-11-18 Agent Skills Philosophies and Tips]]).
  - Agent Teams only for competing hypotheses: "`/ship` is a verdict; Agent Teams is an investigation" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Matt Pocock Skills]]: `implement-spec` treats tickets as a task graph with a frontier of ready tickets; a fresh implementer subagent per ticket in its own worktree; a merger subagent merges each into an integration branch; one code review at the end ([[2026-11-27 Matt Pocock Skills Repository]]). Communication with subagents is sparse and goes through context pointers (spec, tickets, notes, commits); for truly AFK work a deterministic loop beats agent orchestration because no agent makes orchestration decisions ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Sandcastle]] (Pocock, April 2026): a deterministic TypeScript loop in which an Opus planner picks parallelizable issues from the backlog, each issue gets an implementer in its own worktree and Docker sandbox, a reviewer runs when there are commits, and a merger agent merges the branches and fixes type and test failures ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
  - The input is a Kanban board of [[Tracer Bullets|tracer-bullet]] issues with blocking edges, a DAG; Pocock prefers it to a numbered multi-phase plan because only one agent can work a sequential plan ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- [[pstack]]: `/arena` runs the same brief on several models in separate worktrees, a cross-vendor judge scores them, and the coordinator grafts ideas from losers onto the best base; `/swarm` partitions work across cloud workers that report PASS, ISSUES or BLOCKED with evidence, and "A gap does not count as a pass" ([[2026-11-26 pstack Repository Snapshot]]). Principle: "Instructions are not concurrency control" ([[2026-11-26 pstack Repository Snapshot]]).
- [[Orca]]: runs, tasks, dispatches, messages and decision gates; the coordinator starts workers and ends its turn, and Orca wakes it when a worker reports (no polling); a worker sends `worker_done` exactly once with task and dispatch IDs ([[2026-11-30 Orca Repo]]). Racing sends one prompt to three agents in three worktrees because "Different agents make different mistakes" ([[2026-11-30 Orca Repo]]).
- [[poteto]] runs more than ten coordinator agents ("chiefs of staff") at once, each owning an area and spawning sub-agents; batching related issues under one coordinator avoids duplicate work and shows the higher-level cause ([[2026-10-13 Michelin Kitchen Not Software Factory]]). A [[Cursor]] Projects coordinator does no implementation itself; it holds tasks and supervises sub-agents ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Warp Factories]]: a Foreman orchestrator dispatches each gated step (triage, spec, implementation, code review), runs cheap stages first and asks before an expensive stage ([[2026-11-30 Warp Factories Talk]]).
- [[Insight Helios]]: an orchestrator agent plus named role agents for stages and documents ([[2026-11-23 Insight Helios Demo]]).

### Frameworks

- [[Microsoft Agent Framework]] 1.0: sequential, concurrent, handoff, group-chat, Magentic; [[Google ADK]] 2.0 collaborative workflows; [[LangChain Deep Agents]] `task` tool for "context quarantine"; [[OpenAI Agents SDK]] handoffs and `Agent.as_tool()` ([[2026-11-30 Orchestration Engineering Research]]).
- [[A2A Protocol]] v1.0 (March 2026) joined the [[Agentic AI Foundation]] on 2026-08-17 ([[2026-11-30 Orchestration Engineering Research]]).

### Numbers

- Google scaling study (Kim et al., 180 configurations): centralized +80.9% on Finance-Agent (parallel); every multi-agent variant -39% to -70% on PlanCraft (sequential); independent agents amplify errors 17.2x vs 4.4x centralized; diminishing or negative returns once the single-agent baseline passes about 45% ([[2026-11-30 Orchestration Engineering Research]]).
- MAST taxonomy (Cemri et al., NeurIPS 2025): 14 failure modes in three groups (specification issues, inter-agent misalignment, task verification), from 1,600+ traces, Cohen's kappa 0.88 ([[2026-11-30 Orchestration Engineering Research]]).
- LangChain: on a repeat request skills and handoffs saved 40% of model calls, router 25%, subagents 0%; on a three-domain query subagents used about 9K tokens vs 15K for skills ([[2026-11-30 Orchestration Engineering Research]]).

### Failure modes

- Splitting sequential phases or tightly coupled work; parallel writers that conflict; verifiers that run one or two tests and declare early victory ([[2026-11-30 Orchestration Engineering Research]]).
- Agent teammates "can't approve a permission prompt or supply consent on your behalf" ([[2026-11-30 Orchestration Engineering Research]]); Orca escalates worker permission prompts to a person unless the user lets coordinators approve them ([[2026-11-30 Orca Repo]]).
- Diego Almeida says sub-agent routing and shared state between parallel agents do not work well today because they fight the KV cache ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Trace grading checks routing and handoffs ([[2026-11-30 Evaluation Engineering Research]]).
- Parallel writers that collide: [[Patrick Debois]] lists wait, retry, re-queue, repair and renegotiate as strategies during a run, and "Rerun, don't resolve" at integration; a clean merge can still break intent, so check what each agent read ([[2026-12-14 Multiplayer Software Factories]]). See [[Agent Conflict Resolution]] and [[Merge Queue]].

## Related Ideas

- [[Multi-Agent Systems]]: the sibling page on the architecture question (one agent or several, and the 2025 debate between Anthropic and Cognition). This page covers how to run a team once you have one: control, visibility, merge and failure handling. Inference: the research notes and vendors use "orchestration"; the 2025 posts and LangChain use "multi-agent".
- [[Graph Engineering]]: orchestration is the graph when nodes are full agents ([[2026-11-30 Orchestration Engineering Research]]).
- [[Context Engineering]]: the main reason to split is context isolation ([[2026-11-30 Orchestration Engineering Research]]).
- [[Worktree Isolation]]: the common way to keep parallel coding agents from overwriting each other ([[2026-11-30 Orca Repo]]).
- [[Agent Verification]] and [[Code Review Agents]]: verifier subagents and review agents are common team members ([[2026-11-30 Orchestration Engineering Research]]).
- [[Ontology Engineering]]: [[Model Context Protocol]] and A2A connect agents but give them no shared meaning ([[2026-11-30 Orchestration Engineering Research]]; [[2026-11-30 Ontology Engineering Research]]).
- [[Human-in-the-Loop]]: approval and escalation paths between agents and people; agents cannot approve on behalf of the user ([[2026-11-30 Orchestration Engineering Research]]; [[2026-11-30 Orca Repo]]).

## Open Questions

- The deck splits a market report by topic. Anthropic warns problem-centric splits are often counterproductive, while LangChain maps parallel distinct domains to subagents; the deck does not mention the one-agent default or the 3-10x token cost ([[2026-11-30 Orchestration Engineering Research]]; [[2026-11-03 AI Engineering Disciplines Deck]]).
- The deck's note says each box has its own harness; Codex subagents inherit the parent sandbox and Claude Code teammates start in the lead's permission mode ([[2026-11-30 Orchestration Engineering Research]]).
- Separate verifier or not: Cognition reports clean-context verifiers help notably; Anthropic says stronger orchestrators make separate verifiers matter less ([[2026-11-30 Orchestration Engineering Research]]).
- Google says smarter models "accelerate" the need for multi-agent systems; the same paper finds negative returns above about 45% single-agent baseline ([[2026-11-30 Orchestration Engineering Research]]).
- Subagents as tools vs true collaboration: Yan says inter-agent communication is the main open problem ([[2026-11-30 Orchestration Engineering Research]]).
- Inside the Osmani repo, docs/agents.md calls fan-out "the only orchestration pattern this repo endorses", while orchestration-patterns.md endorses five ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
