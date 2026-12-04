---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/langgraph-workflows-and-agents]]"]
related: ["[[LangGraph]]", "[[LangChain]]", "[[LangSmith]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[Graph Engineering]]", "[[Structured Outputs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, workflows, agent-patterns, langgraph]
---

LangGraph Python documentation page (no author or date) that implements the standard workflow and agent patterns (prompt chaining, parallelization, routing, orchestrator-worker, evaluator-optimizer, agent loop) as `StateGraph` graphs ([[raw/software-factories/web/langgraph-workflows-and-agents]]).

## Key Points

### Basics
- Workflows have predetermined code paths and run in a set order; agents are dynamic and define their own processes and tool usage ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- [[LangGraph]] offers persistence, streaming, debugging support and deployment; the page recommends tracing with [[LangSmith]] ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Any chat model with structured outputs and tool calling works; the examples use Anthropic models; patterns build on LLMs plus tool calling, structured outputs and short-term memory ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Each pattern is a `StateGraph` over a typed state: nodes are functions that read state and return updates; edges via `add_edge` from `START` to `END`; branching via `add_conditional_edges` with a routing function; the graph is compiled before it is invoked ([[raw/software-factories/web/langgraph-workflows-and-agents]]).

### Patterns ([[Orchestration Engineering|Agent Orchestration Patterns]])
- Prompt chaining: each call processes the previous output; for well-defined tasks with verifiable steps; the example gate function routes "Pass" to end or "Fail" to improvement steps via a conditional edge ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Parallelization: independent subtasks at once (speed) or the same task several times (confidence); several edges leave `START` and an aggregator node combines outputs ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Routing: direct input to context-specific tasks (pricing, refunds, returns) using a structured-output schema as routing logic and a conditional edge ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Orchestrator-worker: break a task into subtasks, delegate, synthesize; fits when subtasks cannot be predefined (updates across an unknown number of documents). The `Send` API creates worker nodes dynamically with specific inputs; each worker has its own state and writes to a shared key the orchestrator reads ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Evaluator-optimizer: one call generates, another evaluates; on refinement requests (from the evaluator or a human-in-the-loop) feedback loops back until acceptable; used for criteria that need iteration, such as translation. The evaluator returns a structured grade and feedback; a conditional edge routes "Accepted" to `END` or "Rejected + Feedback" back to the generator ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- Agents ([[Loop Engineering|Agent Loop]]): typically an LLM acting with tools in continuous feedback loops for unpredictable problems; more autonomy than workflows, but you still define the toolset and behavior guidelines; the example loops between an LLM node and a tool node until there is no tool call ([[raw/software-factories/web/langgraph-workflows-and-agents]]).
- `ToolNode` is a prebuilt node for tool execution with parallel execution, error handling and state injection; tools see only state values passed to it ([[raw/software-factories/web/langgraph-workflows-and-agents]]).

## Entities

- [[LangGraph]], [[LangChain]], [[LangSmith]] ([[raw/software-factories/web/langgraph-workflows-and-agents]]).

## Concepts

- [[Orchestration Engineering|Agent Orchestration Patterns]], [[Loop Engineering|Agent Loop]] ([[raw/software-factories/web/langgraph-workflows-and-agents]]).

## Notable Quotes

- "Workflows have predetermined code paths and are designed to operate in a certain order." ([[raw/software-factories/web/langgraph-workflows-and-agents]])
- "The `Send` API lets you dynamically create worker nodes and send them specific inputs." ([[raw/software-factories/web/langgraph-workflows-and-agents]])
- "Agents have more autonomy than workflows, and can make decisions about the tools they use and how to solve problems." ([[raw/software-factories/web/langgraph-workflows-and-agents]])
