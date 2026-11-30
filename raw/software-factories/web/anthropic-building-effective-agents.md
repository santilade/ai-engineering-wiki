# Building effective agents

- URL: https://www.anthropic.com/engineering/building-effective-agents
- Author / org: Erik S. and Barry Zhang, Anthropic (Engineering)
- Published: 2024-12-19
- Fetched: 2026-11-29

Note: the fetched page carries an editor's note that much of the tooling landscape it describes has changed since December 2024, and points to Claude Managed Agents for the current approach. The fetched version lists the Claude Agent SDK, Strands Agents SDK (AWS), Rivet and Vellum as frameworks, and names Claude Haiku 4.5 and Claude Sonnet 4.5 in the routing example.

## Key points
- Across dozens of customer teams, the most successful agent implementations used simple, composable patterns, not complex frameworks or specialized libraries.
- Anthropic calls all variants "agentic systems" but separates two architectures: workflows (LLMs and tools orchestrated through predefined code paths) and agents (LLMs dynamically direct their own processes and tool usage).
- Find the simplest solution possible and add complexity only when needed; this may mean not building an agentic system at all. Agentic systems trade latency and cost for better task performance.
- Workflows give predictability and consistency for well-defined tasks; agents fit when flexibility and model-driven decisions are needed at scale. For many applications, optimizing a single LLM call with retrieval and in-context examples is enough.
- Frameworks simplify low-level tasks but add abstraction layers that hide prompts and responses, make debugging harder, and tempt developers to add complexity. Start with LLM APIs directly; if you use a framework, understand the code under it.
- Building block: the augmented LLM (retrieval, tools, memory). Tailor these to the use case and give the LLM an easy, well-documented interface; Model Context Protocol is one way to do this.
- Prompt chaining: a sequence of LLM calls where each processes the previous output, with optional programmatic checks ("gates") on intermediate steps. Use when a task decomposes cleanly into fixed subtasks; trades latency for accuracy.
- Routing: classify an input and direct it to a specialized follow-up task. Separates concerns; use when distinct categories are better handled separately and classification is accurate (for example, easy questions to smaller models, hard ones to more capable models).
- Parallelization: sectioning (independent subtasks in parallel) and voting (same task several times for diverse outputs). Examples include a separate model instance screening for guardrails, automated evals where each call checks a different aspect, and multiple prompts reviewing code for vulnerabilities.
- Orchestrator-workers: a central LLM dynamically breaks down tasks, delegates them to worker LLMs and synthesizes results. Differs from parallelization because subtasks are not predefined; suited to coding changes across many files and multi-source search.
- Evaluator-optimizer: one LLM call generates, another evaluates and gives feedback in a loop. Fits when evaluation criteria are clear and iterative refinement gives measurable value (signs: human feedback improves responses, and an LLM can give such feedback).
- Agents: plan and operate independently after the task is clear, get "ground truth" from the environment at each step, can pause for human feedback, and often use stopping conditions such as a maximum number of iterations. They are typically LLMs using tools based on environmental feedback in a loop.
- Use agents for open-ended problems where the number of steps cannot be predicted and no fixed path can be hardcoded. Autonomy means higher cost and compounding errors; test extensively in sandboxed environments with guardrails.
- The patterns are not prescriptive; measure performance and iterate, and add complexity only when it demonstrably improves outcomes.
- Three core principles: keep the agent design simple, make planning steps transparent, and craft the agent-computer interface (ACI) through tool documentation and testing.
- Appendix 1: customer support and coding agents are promising because they combine conversation and action, have clear success criteria, allow feedback loops and include human oversight. Coding output is verifiable by automated tests, but human review stays crucial for broader system requirements.
- Appendix 2: tool definitions deserve as much prompt engineering as the overall prompt. Give the model tokens to think, keep formats close to natural internet text, and avoid formatting overhead (line counts, string escaping).
- Invest as much effort in the ACI as in HCI: write tool docs like docstrings for a junior developer, test tool use with many inputs, and "poka-yoke" tools. For SWE-bench, Anthropic spent more time optimizing tools than the overall prompt; requiring absolute filepaths removed a class of mistakes.

## Quotes
- "Workflows are systems where LLMs and tools are orchestrated through predefined code paths."
- "Agents, on the other hand, are systems where LLMs dynamically direct their own processes and tool usage, maintaining control over how they accomplish tasks."
- "When building applications with LLMs, we recommend finding the simplest solution possible, and only increasing complexity when needed. This might mean not building agentic systems at all."
- "You can add programmatic checks (see "gate” in the diagram below) on any intermediate steps to ensure that the process is still on track."
- "In the evaluator-optimizer workflow, one LLM call generates a response while another provides evaluation and feedback in a loop."
- "They are typically just LLMs using tools based on environmental feedback in a loop."
- "To repeat: you should consider adding complexity only when it demonstrably improves outcomes."
- "While building our agent for SWE-bench, we actually spent more time optimizing our tools than the overall prompt."
