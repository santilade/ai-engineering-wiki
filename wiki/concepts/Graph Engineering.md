---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[AI Engineering Disciplines]]", "[[Loop Engineering]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Durable Execution]]", "[[Human-in-the-Loop]]", "[[LangGraph]]", "[[LangChain]]", "[[Google ADK]]", "[[Microsoft Agent Framework]]", "[[OpenAI]]", "[[OpenAI Agents SDK]]", "[[Claude Code]]", "[[Hamel Husain]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Validation Engineering]]", "[[Evaluation Engineering]]", "[[Model Context Protocol]]", "[[A2A Protocol]]", "[[Anthropic]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Graph Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Prompt Injection]]", "[[Smart Software]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[Dex Horthy]]", "[[Peter Steinberger]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Claude Managed Agents]]", "[[Lance Martin]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[Bun]]", "[[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, agent-workflows]
aliases: [Agent Workflow Graph, Agent Workflows, Workflow Graphs, Graph Discipline]
---

Graph engineering is the design of the order of steps in an agent system and the paths between them: nodes (LLM calls, agents, tools, code, humans) joined by edges with conditions, branches, parallel paths and stops ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Graph Engineering Research]]). It is discipline 08 of the [[AI Engineering Disciplines]] map. The term became popular in July 2026, and sources disagree on whether it is a new discipline or a new name for workflows ([[2026-11-30 Graph Engineering Research]]).

## Explanation

### The deck's definition

- Definition: divide a task into nodes (steps, agents, tools) and edges (connections). A graph can have branches, parallel paths and human checkpoints ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question it answers: "Which step comes next?" Analogy: an organization chart and a flowchart together ([[2026-11-03 AI Engineering Disciplines Deck]]).
- "A loop is one node that points to itself. A graph is the full map." Each node can have its own prompt, context and loop ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Example: a support-ticket pipeline goes Classify, then a Billing, Tech or Refund branch, then Reply. A "Human OK" checkpoint holds the reply when a refund is above a limit ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- No canonical definition exists. SmartScope's working definition: agents, code, tools, humans and evaluators are nodes; edges and shared state govern "dependencies, branching, parallelism, retries, termination, and permissions" ([[2026-11-30 Graph Engineering Research]]).
- The [[Google ADK]] 2.0 team: a workflow is a directed graph where "nodes can be tools, LLM agents, or code" and edges define routing ([[2026-11-30 Graph Engineering Research]]).
- Origin of the term: on 2026-07-18 [[Peter Steinberger]] posted "Are we still talking loops or did we shift to graphs yet?"; about 4.5 hours later [[Hamel Husain]] published the X Article "Loop Engineering Is Dead. Enter Graph Engineering." Louis-François Bouchard calls it "mostly a meme about coining terms" that quickly became a "discipline" ([[2026-11-30 Graph Engineering Research]]).
- A 35-author survey (Feng et al., August 2026, arXiv 2608.21156) puts it last in the sequence prompt, context, harness, loop, graph engineering, and defines it as building "explicit, dynamic, evolving graph structures representing tasks, agents, and system states" ([[2026-11-30 Graph Engineering Research]]).
- Older roots: [[Anthropic]]'s 2024 post split "workflows" (LLMs and tools run through predefined code paths) from "agents" (the LLM directs its own process) and listed workflow patterns: prompt chaining with gates, routing, parallelization, orchestrator-workers, evaluator-optimizer ([[2024-12-19 Building Effective Agents]]). The [[LangGraph]] docs build the same patterns as a StateGraph of nodes, edges and conditional edges ([[2026-11-30 LangGraph Workflows and Agents]]).
- 2025-04: Harrison Chase ([[LangChain]]) argued most production systems mix workflows and agents, and "how agentic" a system is matters more than the label ([[2026-11-30 Graph Engineering Research]]).
- 2025-07: [[Lance Martin]]'s fixed research workflow could not use tool calling or MCP and gave disjoint reports. Martin's rule is "make structure easy to remove"; the final, less structured agent scored 43.5 on Deep Research Bench (top 10 at the time) ([[2026-11-30 Graph Engineering Research]]).
- Inference (research notes): in 2026 the graph moved from drag-and-drop canvases into code. Developers write it (LangGraph, [[Microsoft Agent Framework]], ADK 2.0) or the model writes it at run time ([[Claude Code]] dynamic workflows). The visual canvas OpenAI Agent Builder (2025-10-06) is scheduled to shut down on 2026-11-30 with no replacement named ([[2026-11-30 Graph Engineering Research]]).

### Patterns

- **Deterministic backbone, agentic nodes.** Fixed routing for known steps; agents only for ambiguous steps. ADK 2.0: "Developers shouldn't have to choose between flexibility and predictability" ([[2026-11-30 Graph Engineering Research]]).
- **Loops inside nodes.** "Every box in the graph still runs its own loop inside"; a common recommendation is a graph at the orchestration layer and loops inside nodes once money, compliance or multi-day work is involved ([[2026-11-30 Graph Engineering Research]]).
- **Conditional edges and human gates.** Branch on a typed result and pause for approval; one example invoice agent sends amounts above 10,000 to a human ([[2026-11-30 Graph Engineering Research]]). See [[Human-in-the-Loop]].
- **Strict state boundaries.** Each agent node gets only the data it needs, which also limits context bloat ([[2026-11-30 Graph Engineering Research]]).
- **Durable execution and checkpoints.** Save state at each node or superstep so a crash resumes, not restarts; on Temporal only the workflow code must be deterministic, and LLM and tool calls run as activities ([[2026-11-30 Graph Engineering Research]]). See [[Durable Execution]].
- **Own your control flow.** Factor 8 of 12-Factor Agents (Dex Horthy): write your own switch or loop so you can break, summarize or add LLM-as-judge between steps ([[2026-11-30 Graph Engineering Research]]).
- **Model-written graphs.** In Claude Code dynamic workflows the model plans, splits the work, runs subagents in parallel and has other agents "try to refute their findings" ([[2026-11-30 Graph Engineering Research]]).
- **Searched graphs.** AFlow (ICLR 2025 oral) runs Monte Carlo Tree Search over code-represented workflow graphs: 5.7% average gain on six benchmarks, and smaller models beat GPT-4o on some tasks at 4.55% of its cost ([[2026-11-30 Graph Engineering Research]]).
- **Static DAG harness.** A 2026 position paper (Hu Wei, arXiv 2604.11378) proposes moving control flow out of the context window into an immutable, versioned DAG; it has no empirical results ([[2026-11-30 Graph Engineering Research]]).

### Evidence and failure modes

- The ADK 2.0 internal demo: workflow 2,265 tokens per run vs 5,152 for a plain LLM agent, 5.7 s vs 7.2 s latency. Google calls the numbers illustrative ([[2026-11-30 Graph Engineering Research]]).
- SmartScope found "no comparative benchmark" showing graphs improve reliability ([[2026-11-30 Graph Engineering Research]]).
- Failure modes: frozen assumptions as models improve; a graph too early; an LLM as router is "slow, costly, and variable"; abstractions that hide what context reaches the LLM ([[2026-11-30 Graph Engineering Research]]).
- The case for graphs over plain loops (Noqta, rated low reliability by the notes): loop state is a message blob, a crash restarts from zero, the blast radius is unbounded, HITL is awkward ([[2026-11-30 Graph Engineering Research]]).
- Safety: Google says "the workflow runtime lacks the pathways" to run unauthorized actions; Noqta calls graphs "the specification of what the system is allowed to do, expressed as code" ([[2026-11-30 Graph Engineering Research]]).
- An enterprise study (Grynets et al., arXiv 2609.13577): probabilistic parts propose; deterministic parts own routing, authorization, validation, persistence and idempotency ([[2026-11-30 Graph Engineering Research]]).

## Examples

- [[LangGraph]] 1.0 (2025-10-22): state, nodes, edges, durable state, persistence and human-in-the-loop pause ([[2026-11-30 Graph Engineering Research]]).
- [[Microsoft Agent Framework]] 1.0 (2026-04-03): typed executors, conditional edges, supersteps with a sync barrier, checkpoints at superstep boundaries ([[2026-11-30 Graph Engineering Research]]).
- [[Google ADK]] 2.0 (Python GA 2026-05-19): "from a hierarchical agent executor to a graph-based execution engine" ([[2026-11-30 Graph Engineering Research]]).
- [[Claude Code]] dynamic workflows (2026-05-28): a Zig-to-Rust port of Bun (about 750,000 lines) reached a 99.8% test pass rate in eleven days ([[2026-11-30 Graph Engineering Research]]).

- [[Claude Managed Agents]] Flows (October 2026): the model-written graph moves to an API. Lead agent → its plan → phase 1 → phase 2 → gate → phase 3 → result, run durably as one run with events at each phase start and end; finished steps never re-run after a restart. You cannot inject a step into a running plan; you interrupt and the lead starts a new flow ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Jarred Sumner ([[Bun]], Nov 2026) used Claude Code dynamic workflows (research → plan → write → review → benchmark) with Opus 4.5 to 4.8, then moved to long-lived subagents with Opus 5.5 and [[Fable]] 5.2 ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Deterministic before agentic (ZS Associates, July 2026): signal detection in a pharma analytics system moved out of the agent into a statistical pipeline with thresholds and prioritization that queues signals; the agent wakes on a queued signal and only investigates. "A language model is a reasoning engine, not a statistics engine" ([[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]).

## Related Ideas

- [[Loop Engineering]]: a loop is a node with an edge to itself; the graph contains loops rather than replacing them ([[2026-11-03 AI Engineering Disciplines Deck]]; [[2026-11-30 Graph Engineering Research]]).
- [[Orchestration Engineering]]: when a node is a full agent, the graph becomes an agent team ([[2026-11-30 Orchestration Engineering Research]]). Vendor docs use "workflow" or "graph" for step order and "orchestration" for the team; the deck follows that split ([[2026-11-30 Graph Engineering Research]]).
- [[Harness Engineering]]: the graph limits what an injected prompt can trigger, so it is also a safety boundary ([[2026-11-30 Graph Engineering Research]]).
- [[Context Engineering]]: per-node state boundaries are a context control ([[2026-11-30 Graph Engineering Research]]).
- [[Validation Engineering]]: guardrail nodes and review-and-revise operators sit on edges ([[2026-11-30 Graph Engineering Research]]).
- [[Evaluation Engineering]]: AFlow uses benchmark scores as the search signal for the graph ([[2026-11-30 Graph Engineering Research]]).
- No graph-format standard exists; [[Model Context Protocol]] and [[A2A Protocol]] standardize connections, not step order (inference in the research notes) ([[2026-11-30 Graph Engineering Research]]).
- [[Bitter Lesson]]: [[Stanislav Zmiev]] applies it to all agent workflows and dates their end to specific model releases ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- New discipline or relabel? Bouchard: "we keep renaming the layer of the system we're focused on"; SmartScope rates "graph engineering makes loop engineering unnecessary" Unsupported; the August 2026 survey treats it as the next paradigm ([[2026-11-30 Graph Engineering Research]]). The deck presents it as a distinct layer ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Scope vs the deck: the deck separates graph (08) from orchestration (09); the survey and hype pieces fold multi-agent coordination into "graph engineering" ([[2026-11-30 Graph Engineering Research]]).
- Order vs the deck: the survey sequence is prompt, context, harness, loop, graph; the deck puts Loop (05) before Harness (06) ([[2026-11-30 Graph Engineering Research]]; [[2026-11-03 AI Engineering Disciplines Deck]]).
- Structure vs [[Bitter Lesson|bitter lesson]]: Martin says make structure easy to remove; Google says structure cuts tokens, latency and injection paths ([[2026-11-30 Graph Engineering Research]]).
- Who draws the graph: developers, the model at run time, or automatic search ([[2026-11-30 Graph Engineering Research]])?
- No comparative benchmark shows that graphs improve reliability; the only numbers are a vendor demo and AFlow ([[2026-11-30 Graph Engineering Research]]).
- Bun port size and duration: about 750,000 lines in eleven days ([[2026-11-30 Graph Engineering Research]]) vs "about a million lines" in six days with the same 99.8% test pass rate, per [[Laurie Voss]], who adds that the port has 13,044 `unsafe` blocks against 73 in a comparable hand-written project ([[2026-09-30 The Death of the Code Review]]).
- Sumner's own slide gives the Bun Zig-to-Rust port as 11 days, which supports the research note's eleven days over Voss's six ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
