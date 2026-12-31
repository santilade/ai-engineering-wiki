---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/web/langchain-memory-overview]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]"]
related: ["[[LangChain]]", "[[LangSmith]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Memory Engineering]]", "[[Context Engineering]]", "[[Durable Execution]]", "[[Human-in-the-Loop]]", "[[Tool Search]]", "[[Microsoft Agent Framework]]", "[[Google ADK]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2026-11-30 LangChain Memory Overview]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-11-30 Graph Engineering Research]]", "[[Loop Engineering]]", "[[Structured Outputs]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, agent-workflows, evals]
aliases: []
---

LangGraph is [[LangChain]]'s graph-based framework and runtime for agents and workflows: a StateGraph of nodes and edges over typed state, with checkpointers for persistence and stores for long-term memory ([[2026-11-30 LangGraph Workflows and Agents]]; [[2026-11-30 LangChain Memory Overview]]).

## Details

- It offers persistence, streaming, debugging support and deployment for agents and workflows ([[2026-11-30 LangGraph Workflows and Agents]]).
- Graph model: nodes are functions that return state updates; `add_edge` joins nodes from START to END; `add_conditional_edges` routes with a function; the graph is compiled before `invoke` ([[2026-11-30 LangGraph Workflows and Agents]]).
- The Send API creates worker nodes at run time for orchestrator-worker; each worker has its own state and writes to a shared key ([[2026-11-30 LangGraph Workflows and Agents]]).
- `ToolNode` is a prebuilt tool executor with parallel execution, error handling and state injection ([[2026-11-30 LangGraph Workflows and Agents]]).
- Memory: short-term memory is agent state saved by a checkpointer per thread; long-term memory lives in stores as JSON documents under a namespace and key, with semantic search ([[2026-11-30 LangChain Memory Overview]]).
- Context-engineering features: a checkpointed scratchpad, LangMem long-term memory, Bigtool semantic tool search, summarize and trim utilities, state schemas, sandboxes (E2B, Pyodide), and supervisor and swarm libraries ([[2025-07-02 LangChain Context Engineering for Agents]]).
- 1.0 (2025-10-22) keeps the same primitives (state, nodes, edges) and focuses on the runtime: durable state, built-in persistence and a human-in-the-loop pause. LangChain's `create_agent` loop runs on it; named users include Uber, LinkedIn and Klarna ([[2026-11-30 Graph Engineering Research]]).
- In the [[Kiro]] workshop demo (November 2025), the spec agent implemented session persistence as a custom S3 checkpointer on LangGraph's `BaseCheckpointSaver` interface, threaded by `thread_id`, for an agent deployed to AWS AgentCore ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

- The demo travel agent in [[Arize AI]]'s evals workshop (October 2026) is a LangGraph agent of modular sub-agents (research, local, budget) with no supervisor, traced span by span for evals ([[2026-10-25 How to Write Your First AI Eval]]).

- [[Lyft]]'s customer-support multi-agent system is built on LangGraph and evaluated against a simulated user in an offline τ²-Bench-style setup (July 2026) ([[2026-07-19 Build Evals That Actually Matter]]).

## Relationships

- Made by [[LangChain]]; traced with [[LangSmith]] ([[2025-07-02 LangChain Context Engineering for Agents]]).
- One of the developer-written graph runtimes of 2026, next to [[Microsoft Agent Framework]] and [[Google ADK]] 2.0 ([[2026-11-30 Graph Engineering Research]]). See [[Graph Engineering]].
- Implements Anthropic's workflow patterns (prompt chaining, routing, parallelization, orchestrator-worker, evaluator-optimizer) ([[2026-11-30 LangGraph Workflows and Agents]]). See [[Orchestration Engineering]].
