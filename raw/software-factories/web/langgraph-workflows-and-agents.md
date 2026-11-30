# Workflows and agents

- URL: https://docs.langchain.com/oss/python/langgraph/workflows-agents
- Author / org: LangChain (LangGraph documentation, Python); no individual author stated
- Published: not stated (documentation page, fetched in its current form)
- Fetched: 2026-11-29

## Key points
- The guide reviews common workflow and agent patterns: workflows have predetermined code paths and run in a set order; agents are dynamic and define their own processes and tool usage.
- LangGraph offers persistence, streaming, debugging support and deployment for agents and workflows. The page recommends tracing the patterns with LangSmith.
- Any chat model that supports structured outputs and tool calling can be used; the examples use Anthropic models.
- Workflows and agents build on LLMs plus augmentations such as tool calling, structured outputs and short-term memory.
- In the code examples, each pattern is a `StateGraph` over a typed state: nodes are functions that read state and return updates, edges are added with `add_edge` (from `START` to `END`), branching uses `add_conditional_edges` with a routing function, and the graph is compiled before it is invoked.
- Prompt chaining: each LLM call processes the previous output; used for well-defined tasks that break into smaller, verifiable steps. The example has a gate function that checks the output and routes to "Pass" (end) or "Fail" (further improvement steps) through a conditional edge.
- Parallelization: run independent subtasks at the same time (speed) or the same task several times (confidence). In the example, several edges leave `START` so nodes run in parallel, and an aggregator node combines their outputs.
- Routing: process an input, then direct it to context-specific tasks (for example pricing, refunds, returns). The example uses a structured-output schema as routing logic and a conditional edge.
- Orchestrator-worker: the orchestrator breaks a task into subtasks, delegates them to workers and synthesizes outputs. It fits when subtasks cannot be predefined, such as updates across an unknown number of documents.
- LangGraph has built-in support for orchestrator-worker through the `Send` API, which creates worker nodes dynamically with specific inputs; each worker has its own state and writes to a shared state key the orchestrator reads.
- Evaluator-optimizer: one LLM call creates a response and another evaluates it; if the evaluator or a human-in-the-loop asks for refinement, feedback goes back and the response is recreated until acceptable. Used when there are success criteria but iteration is needed (for example translation).
- In the evaluator-optimizer example, the evaluator returns a structured grade and feedback, and a conditional edge routes "Accepted" to `END` or "Rejected + Feedback" back to the generator, forming a loop in the graph.
- Agents are typically an LLM performing actions with tools in continuous feedback loops, for unpredictable problems and solutions. They have more autonomy than workflows, but you still define the toolset and behavior guidelines. The example agent loops between an LLM node and a tool node via a conditional edge that ends when there is no tool call.
- `ToolNode` is a prebuilt node that executes tools and handles parallel tool execution, error handling and state injection; tools can only access state values passed to the `ToolNode`.

## Quotes
- "Workflows have predetermined code paths and are designed to operate in a certain order."
- "Agents are dynamic and define their own processes and tool usage."
- "Prompt chaining is when each LLM call processes the output of the previous call."
- "Orchestrator-worker workflows are common and LangGraph has built-in support for them."
- "The `Send` API lets you dynamically create worker nodes and send them specific inputs."
- "This loop continues until an acceptable response is generated."
- "Agents have more autonomy than workflows, and can make decisions about the tools they use and how to solve problems."
