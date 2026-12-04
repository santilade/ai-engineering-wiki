---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-building-effective-agents]]"]
related: ["[[Anthropic]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[Tool Engineering]]", "[[Model Context Protocol]]", "[[Claude Agent SDK]]", "[[Evaluation Engineering]]", "[[Agent Verification]]", "[[Graph Engineering]]", "[[Agent Benchmarks]]", "[[Deterministic Agent Guardrails]]", "[[Retrieval-Augmented Generation]]", "[[Feedback Loops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agents, workflows, agent-patterns, tool-design]
---

Anthropic engineering post (Erik S. and Barry Zhang, 2024-12-19) that separates workflows from agents, catalogs five workflow patterns built on the augmented LLM, and argues for the simplest system that works ([[raw/software-factories/web/anthropic-building-effective-agents]]). The fetched page carries an editor's note that the tooling landscape has changed since December 2024 and points to Claude Managed Agents ([[raw/software-factories/web/anthropic-building-effective-agents]]).

## Key Points

### Workflows vs agents
- Across dozens of customer teams, the most successful agent implementations used simple, composable patterns, not complex frameworks or specialized libraries ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- [[Anthropic]] calls all variants "agentic systems" but separates workflows (LLMs and tools orchestrated through predefined code paths) from agents (LLMs that dynamically direct their own processes and tool usage) ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Find the simplest solution and add complexity only when needed; this may mean not building an agentic system at all, because agentic systems trade latency and cost for task performance ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Workflows give predictability for well-defined tasks; agents fit when flexibility and model-driven decisions are needed at scale; for many applications one optimized LLM call with retrieval and in-context examples is enough ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Frameworks hide prompts and responses behind abstraction layers, make debugging harder and tempt developers to add complexity; start with LLM APIs directly and understand the code under any framework you use ([[raw/software-factories/web/anthropic-building-effective-agents]]). The fetched version lists the [[Claude Agent SDK]], Strands Agents SDK (AWS), Rivet and Vellum as frameworks ([[raw/software-factories/web/anthropic-building-effective-agents]]).

### Building block and five workflow patterns ([[Orchestration Engineering|Agent Orchestration Patterns]])
- Augmented LLM: an LLM with retrieval, tools and memory, given an easy, well-documented interface; [[Model Context Protocol]] is one way to provide it ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Prompt chaining: a sequence of LLM calls, each processing the previous output, with optional programmatic "gates" on intermediate steps; use when a task decomposes cleanly into fixed subtasks; trades latency for accuracy ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Routing: classify an input and send it to a specialized follow-up task, for example easy questions to smaller models (Claude Haiku 4.5 in the fetched version) and hard ones to more capable models (Claude Sonnet 4.5) ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Parallelization: sectioning (independent subtasks in parallel) and voting (same task several times); examples are a separate guardrail-screening instance, automated evals where each call checks one aspect, and several prompts reviewing code for vulnerabilities ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Orchestrator-workers: a central LLM dynamically breaks down a task, delegates to worker LLMs and synthesizes results; subtasks are not predefined; suited to coding changes across many files and multi-source search ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Evaluator-optimizer: one LLM call generates, another evaluates and gives feedback in a loop; fits when evaluation criteria are clear and iteration gives measurable value ([[raw/software-factories/web/anthropic-building-effective-agents]]).

### Agents
- Agents plan and operate independently once the task is clear, get "ground truth" from the environment at each step, can pause for human feedback, and often stop on conditions such as a maximum iteration count; they are typically LLMs using tools based on environmental feedback in a loop ([[Loop Engineering|Agent Loop]]) ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Use agents for open-ended problems where the number of steps cannot be predicted; autonomy means higher cost and compounding errors, so test extensively in sandboxes with guardrails ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- The patterns are not prescriptive: measure performance, iterate, and add complexity only when it demonstrably improves outcomes ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Three core principles: keep agent design simple, make planning steps transparent, and craft the agent-computer interface (ACI) through tool documentation and testing ([[raw/software-factories/web/anthropic-building-effective-agents]]).

### Appendices
- Customer support and coding agents are promising: they combine conversation and action, have clear success criteria, allow feedback loops and include human oversight; coding output is verifiable by automated tests, but human review stays crucial for broader requirements ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- [[Tool Engineering|Agent Tool Design]]: tool definitions deserve as much prompt engineering as the overall prompt; give the model tokens to think, keep formats close to natural internet text, avoid formatting overhead such as line counts and string escaping ([[raw/software-factories/web/anthropic-building-effective-agents]]).
- Invest as much in ACI as in HCI: write tool docs like docstrings for a junior developer, test with many inputs, and "poka-yoke" tools; for SWE-bench Anthropic spent more time optimizing tools than the prompt, and requiring absolute filepaths removed a class of mistakes ([[raw/software-factories/web/anthropic-building-effective-agents]]).

## Entities

- [[Anthropic]], [[Claude Agent SDK]], [[Model Context Protocol]] ([[raw/software-factories/web/anthropic-building-effective-agents]]).

## Concepts

- [[Orchestration Engineering|Agent Orchestration Patterns]], [[Loop Engineering|Agent Loop]], [[Tool Engineering|Agent Tool Design]], [[Evaluation Engineering|Agent Evaluation]] (automated evals as a parallelization example) ([[raw/software-factories/web/anthropic-building-effective-agents]]).

## Notable Quotes

- "When building applications with LLMs, we recommend finding the simplest solution possible, and only increasing complexity when needed. This might mean not building agentic systems at all." ([[raw/software-factories/web/anthropic-building-effective-agents]])
- "They are typically just LLMs using tools based on environmental feedback in a loop." ([[raw/software-factories/web/anthropic-building-effective-agents]])
- "While building our agent for SWE-bench, we actually spent more time optimizing our tools than the overall prompt." ([[raw/software-factories/web/anthropic-building-effective-agents]])
