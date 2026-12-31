---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]"]
related: ["[[Graph Engineering]]", "[[AI Engineering Disciplines]]", "[[Loop Engineering]]", "[[Durable Execution]]", "[[Orchestration Engineering]]", "[[Human-in-the-Loop]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[LangGraph]]", "[[Microsoft Agent Framework]]", "[[Google ADK]]", "[[Claude Code]]", "[[OpenAI]]", "[[Hamel Husain]]", "[[LangChain]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[OpenAI Agents SDK]]", "[[Model Context Protocol]]", "[[A2A Protocol]]", "[[Prompt Injection]]", "[[Code Review Agents]]", "[[Agent Benchmarks]]", "[[Long-Running Agents]]", "[[LLM-as-Judge]]", "[[Bitter Lesson]]", "[[Dex Horthy]]", "[[Peter Steinberger]]", "[[Lance Martin]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[Bun]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, graph-engineering, workflows, research-notes]
aliases: []
---

Research notes compiled by Claude from web sources on 2026-11-30 for discipline 08 (graph) of the [[AI Engineering Disciplines]] deck. They trace how "graph engineering" became a term in July 2026, how frameworks moved agent graphs from visual canvases into code, and the debate on whether the term is new or a relabel. Secondary source: each claim depends on the linked original page ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Summary

- [[Graph Engineering]] designs the order of steps and the paths between them. Nodes are steps (LLM calls, agents, tools, code, humans); edges are transitions with conditions, branches, parallel paths and stops. Google's ADK 2.0 team: a workflow is a directed graph where "nodes can be tools, LLM agents, or code" and edges define routing ([Why we built ADK 2.0](https://developers.googleblog.com/why-we-built-adk-20/), 2026-07-01) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- No canonical definition exists. SmartScope's fact-check gives a working definition: agents, code, tools, humans and evaluators are nodes; edges and shared state govern "dependencies, branching, parallelism, retries, termination, and permissions" ([SmartScope](https://smartscope.blog/en/blog/graph-engineering-loop-engineering-logic-review/)) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Origin of the term: on 2026-07-18 [[Peter Steinberger]] posted "Are we still talking loops or did we shift to graphs yet?"; about 4.5 hours later [[Hamel Husain]] published an X Article titled "Loop Engineering Is Dead. Enter Graph Engineering." Louis-François Bouchard says it was "mostly a meme about coining terms" that quickly became a "discipline" ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- A 35-author survey (Feng et al., August 2026, [arXiv 2608.21156](https://arxiv.org/abs/2608.21156)) puts graph engineering at the end of a sequence: prompt, context, harness, loop, then graph engineering, defined as building "explicit, dynamic, evolving graph structures representing tasks, agents, and system states" ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Scope boundary with orchestration: the survey and hype pieces often use "graph engineering" to mean multi-agent coordination; vendor docs use "workflow" or "graph" for step order and "orchestration" for the agent team. The deck follows the vendor split ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Key Points

### What changed in 2025-2026

- **2025-04, "workflows vs agents" settled.** Harrison Chase ([[LangChain]]) argued most production systems mix workflows and agents, and "how agentic" a system is matters more than the label; most "agent frameworks" (for example the OpenAI Agents SDK) are agent abstractions, not orchestration layers ([How to think about agent frameworks](https://www.langchain.com/blog/how-to-think-about-agent-frameworks)) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2025-07, the bitter-lesson counterpoint.** Lance Martin's fixed 2024 research workflow could not use tool calling or MCP, and its fixed section-by-section structure gave disjoint reports. Rules: know which model assumptions your structure depends on, re-check as models improve, "make structure easy to remove" ([Learning the Bitter Lesson](https://rlancemartin.github.io/2025/07/30/bitter_lesson)) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2025-10-22, [[LangGraph]] 1.0.** Same primitives (state, nodes, edges); focus on the runtime: durable state, built-in persistence, human-in-the-loop pause. The new `create_agent` loop runs on the LangGraph runtime ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2025-10-06, OpenAI Agent Builder.** A visual canvas with nodes: Start, Agent, Note; File search, Guardrails, MCP; If/else (CEL expressions), While, Human approval; Transform, Set state ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2026-04-03, [[Microsoft Agent Framework]] 1.0.** Merges Semantic Kernel and AutoGen (AutoGen gets only bug and security fixes). Workflows are typed executors joined by conditional edges, run in "supersteps" with a sync barrier, and checkpoint at superstep boundaries ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2026-05 to 2026-08, [[Google ADK]] 2.0.** The "Workflow Runtime" moves ADK "from a hierarchical agent executor to a graph-based execution engine". Python GA 19 May 2026, Go 30 June 2026, TypeScript 21 August 2026; the 1.x wrapper agents (SequentialAgent, ParallelAgent, LoopAgent) log a deprecation warning in TypeScript but still work ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2026-05-28, [[Claude Code]] dynamic workflows.** The model writes the orchestration script itself and runs "tens to hundreds of parallel subagents" in one session; progress is saved, so a stopped job resumes ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **2026-11, OpenAI shuts down Agent Builder.** OpenAI docs: "OpenAI is deprecating Agent Builder", "scheduled to shut down on November 30, 2026". ChatKit stays; no replacement named ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Inference (notes): in 2026 the graph moved from a drag-and-drop canvas into code. Two forms remain: graphs developers write (LangGraph, Microsoft Agent Framework, ADK 2.0) and graphs the model writes at run time (Claude Code dynamic workflows) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Core techniques and patterns

- **Deterministic backbone, agentic nodes.** Fixed routing for known steps, agents only for ambiguous steps. ADK 2.0: "Developers shouldn't have to choose between flexibility and predictability." Microsoft: the workflow sets which steps run, in what order, with what gates; executors use agents where LLM reasoning helps ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Loops inside nodes.** "Every box in the graph still runs its own loop inside." Common recommendation: a graph at the orchestration layer, loops inside the nodes, once money, compliance or multi-day work is involved (SmartScope; Noqta) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]). See [[Loop Engineering|Agent Loop]].
- **Conditional edges and human gates.** Branch on a typed result (for example an eligibility decision) and pause for human approval; one example invoice agent sends amounts above 10,000 to a human (Noqta) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]). See [[Human-in-the-Loop]].
- **Strict state boundaries.** Each agent node gets only the data it needs, which also limits context bloat (ADK 2.0) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Durable execution and checkpoints.** Save state at each node or superstep so a crash resumes, not restarts. On Temporal only workflow code must be deterministic; LLM calls and tool calls run as "Activities"; after a crash the event history replays, so the agent does not ask the LLM again for decisions already made ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]). See [[Durable Execution]].
- **Agent loop as a fixed graph.** Temporal writes the agent loop as a `while` loop in the workflow: each turn calls an LLM activity to choose the next action, then a tool activity. "The loop structure stays fixed while the LLM's choices vary." Multi-step plans can run each step as a child workflow ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Own your control flow.** Factor 8 of 12-Factor Agents (Dex Horthy): write your own switch/loop so you can break, switch, summarize or add LLM-as-judge between steps, instead of letting a framework own it ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Model-written graphs.** In Claude Code dynamic workflows, Claude plans from the prompt, splits the work, runs subagents in parallel, has other agents "try to refute their findings", and checks results before combining ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Searched graphs.** AFlow (ICLR 2025 oral, [arXiv 2410.10762](https://arxiv.org/abs/2410.10762)) treats workflow design as Monte Carlo Tree Search over code-represented graphs of LLM nodes, with reusable "operators" such as ensemble and review-and-revise ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Static DAG harness.** A 2026 position paper (Hu Wei, [arXiv 2604.11378](https://arxiv.org/abs/2604.11378)) proposes a "Structured Graph Harness": move control flow out of the context window into an explicit static DAG, keep plans immutable within a version, separate planning, execution and recovery. It trades expressiveness for controllability and verifiability, with no empirical results ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Tools, frameworks and standards

- LangGraph 1.0 (Oct 2025): state, nodes, edges; durable runtime; HITL; named users Uber, LinkedIn, Klarna ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Microsoft Agent Framework 1.0 (Apr 2026): graph `WorkflowBuilder` plus an experimental Python functional API (`@workflow`, `@step`); checkpoints, HITL, declarative workflows, topology visualization ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Google ADK 2.0 (2026): graph, dynamic (code loops and branches) and collaborative (coordinator plus subagents) workflows ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Temporal: durable execution for agent loops, with decision history as the recovery log ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- OpenAI Agent Builder: visual node canvas, shut down 30 November 2026 ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Claude Code dynamic workflows: model-written orchestration scripts; in Claude Code CLI, Desktop, VS Code, and through the Claude API, Bedrock, Vertex AI and Foundry ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- AFlow (MetaGPT extension): automatic workflow search ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- No graph-format standard exists; MCP and A2A standardize tool and agent connections, not step order (inference by the notes' author from the absence of any graph spec) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Numbers and evidence

- ADK 2.0 internal demo (gemini-3.5-flash, mock APIs): workflow 2,265 tokens per run vs 5,152 for a plain LLM agent (about 50% less); 5.7 s vs 7.2 s latency (about 20% less). Google calls the numbers illustrative ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- AFlow: 5.7% average gain over baselines on six benchmarks; smaller models beat GPT-4o on some tasks at 4.55% of its cost ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Lance Martin's final, less structured research agent scored 43.5 on Deep Research Bench, top 10 at the time ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Claude Code dynamic workflows: a Zig-to-Rust port of the Bun runtime (about 750,000 lines) reached a 99.8% test pass rate in eleven days, with hundreds of agents and two reviewers per file ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- A survey of 70 open-source agent systems (Hu Wei, April 2026, arXiv 2604.18071) found five recurring architecture patterns; a widely shared claim that 60% of them use a plain agent loop could not be confirmed from the abstracts ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Evidence gap: SmartScope found "no comparative benchmark" showing graphs improve reliability and rates "Graphs necessarily improve reliability" as "Insufficient evidence" ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Failure modes and anti-patterns

- **Frozen assumptions.** Rigid edges become a bottleneck as models improve; graphs "freeze your assumptions" (Noqta). Martin's fixed decomposition gave disjoint reports and blocked tool use ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Graph too early** can turn a two-hour task into a long framework project (DEV Community) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Plain loop limits (the case for graphs).** A loop's state is a message blob with no typed snapshot; without checkpoints a crash restarts from zero; blast radius is unbounded because all tools are bound for the whole run; HITL is awkward (Noqta). The position paper adds implicit step dependencies, unbounded recovery loops and mutable history ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **LLM as router** is "slow, costly, and variable"; deterministic routing avoids loops and skipped steps (ADK 2.0) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Framework mismatch with durable runtimes.** LangChain argues Temporal's determinism forces workarounds (worker versioning, patching) for non-deterministic LLM behavior (vendor comparison); Temporal answers that only orchestration code must be deterministic ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Hidden context in abstractions.** Agent abstractions can hide what context reaches the LLM at each step (Chase) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Open debates

- **New discipline or relabel?** Bouchard: "we keep renaming the layer of the system we're focused on." SmartScope rates "graph execution for agents is a new technology" as False and "graph engineering makes loop engineering unnecessary" as Unsupported. The August 2026 survey treats it as the next paradigm ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Who draws the graph?** Developers (ADK 2.0, Microsoft), the model at run time (Claude Code dynamic workflows), or automatic search (AFlow) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Structure vs [[Bitter Lesson|bitter lesson]].** Martin: make structure easy to remove. Google: structure cuts tokens, latency and prompt-injection paths, since "the workflow runtime lacks the pathways" to run unauthorized actions ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- **Layered architecture by component.** A September 2026 study of three enterprise apps (Grynets et al., [arXiv 2609.13577](https://arxiv.org/abs/2609.13577)): probabilistic parts propose; deterministic parts own routing, authorization, validation, persistence and idempotency; choose frameworks per component ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

### Relation to the other disciplines

- Loop (05): a loop is a node with an edge to itself; the graph contains loops rather than replacing them ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- [[Context Engineering|Context]] (02): strict state boundaries per node are a context control; Chase calls controlling context per step the core job of a framework ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- [[Harness Engineering|Harness]] (06): the graph limits what an injected prompt can trigger, so it is also a safety boundary; graphs are "the specification of what the system is allowed to do, expressed as code" (Noqta) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Validation (07): guardrail nodes (PII, jailbreak, hallucination) and review-and-revise operators sit on edges ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- [[Orchestration Engineering|Orchestration]] (09): when a node is a full agent, the graph becomes an agent team (Claude dynamic workflows, Codex subagents) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Memory (04): checkpoints and event histories are durable run state ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Evaluation (11): AFlow uses benchmark scores as the search signal for the graph ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Entities

- [[LangGraph]], [[LangChain]], [[Microsoft Agent Framework]], [[Google ADK]], Temporal, [[Claude Code]], [[OpenAI]] (Agent Builder), [[Hamel Husain]] ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Mentioned in passing: Peter Steinberger, Louis-François Bouchard, Lance Martin, SmartScope, Noqta (author "AI Bot", rated low reliability by the notes), AFlow / MetaGPT ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Concepts

- [[Graph Engineering]], [[Loop Engineering|Agent Loop]], [[Durable Execution]], [[Human-in-the-Loop]], 12-Factor Agents, [[Orchestration Engineering|Agent Orchestration Patterns]] ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Notable Quotes

- "Loop Engineering Is Dead. Enter Graph Engineering." (title of Hamel Husain's X Article, 2026-07-18) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- "The loop structure stays fixed while the LLM's choices vary." (Temporal) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- "Make structure easy to remove." (Lance Martin) ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).

## Open Questions

- Discipline order: the survey's sequence is prompt, context, harness, loop, graph; the deck ([[2026-11-03 AI Engineering Disciplines Deck]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]], slide 2) puts Loop (05) before Harness (06). The notes call the two sequences "almost the same" ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- Scope: the deck separates graph (08) from orchestration (09) as vendors do; the survey and hype pieces fold multi-agent coordination into "graph engineering" ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
- No comparative benchmark shows graphs improve reliability; the only numbers are a vendor demo (ADK) and AFlow's benchmark gains ([[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]).
