---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-multi-agent-research-system]]"]
related: ["[[Anthropic]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Model Context Protocol]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[Prompt Engineering]]", "[[Deterministic Agent Guardrails]]", "[[2026-09-18 AI Evals FAQ]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[Shreya Shankar]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, agents, evals]
---

Anthropic engineering post (Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox, Daniel Ford, 2025-06-13) on Claude's Research feature: an orchestrator-worker multi-agent system, why it beats a single agent on breadth-first research, its token cost, prompting principles, evaluation and production lessons ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

## Key Points

### Architecture and results
- A lead agent plans research from the user query and spawns parallel subagents that search at the same time ([[Multi-Agent Systems]]) ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Research is open-ended and path-dependent, so a fixed or one-shot pipeline cannot handle it ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- "Search is compression": subagents work in their own context windows and condense the most important tokens for the lead; each also gives separation of concerns (distinct tools, prompts, trajectories) ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- On the internal research eval, Claude Opus 4 lead plus Claude Sonnet 4 subagents beat single-agent Opus 4 by 90.2%, mainly on breadth-first queries ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- In BrowseComp, three factors explained 95% of performance variance; token usage alone explained 80%, with tool-call count and model choice the others; multi-agent systems work mainly because they spend enough tokens ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Cost: agents use about 4x the tokens of chat, multi-agent systems about 15x; they need high-value tasks; domains where agents must share the same context or have many inter-agent dependencies, including most coding tasks, are a poor fit today ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Orchestrator-worker ([[Orchestration Engineering|Agent Orchestration Patterns]]): the LeadResearcher plans, saves the plan to Memory (context beyond 200,000 tokens is truncated), spawns subagents, synthesizes, decides whether more research is needed, then a CitationAgent attributes claims to sources ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Contrast with static [[Retrieval-Augmented Generation]]: multi-step search that adapts to new findings ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

### Prompting and tools
- Early failures: 50 subagents for simple queries, endless searching for nonexistent sources, agents distracting each other with updates; prompt engineering was the main lever ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Think like your agents (simulate with exact prompts and tools); teach the orchestrator to delegate (each subagent needs objective, output format, tool and source guidance, clear boundaries); scale effort to query complexity (1 agent and 3-10 tool calls for simple fact-finding, more than 10 subagents for complex research) ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- [[Tool Engineering|Agent Tool Design]] is critical: a tool-testing agent that rewrote a flawed [[Model Context Protocol|MCP]] tool description cut later agents' task completion time by 40% ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Start wide then narrow; use extended thinking for planning and interleaved thinking after tool results; parallel tool calling (3-5 subagents in parallel, each using 3+ tools in parallel) cut research time by up to 90% for complex queries ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Prompts encode heuristics, not rigid rules, plus explicit guardrails against spiraling, with a fast iteration loop backed by observability and test cases ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

### Evaluation ([[Evaluation Engineering|Agent Evaluation]])
- Agents take different valid paths, so judge outcomes and a reasonable process, not prescribed steps; start immediately with about 20 queries because early effect sizes are large ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- [[LLM-as-Judge]] with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency): a single LLM call with one prompt giving 0.0-1.0 scores and a pass/fail grade was most consistent and aligned with humans, compared with multiple judges ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Human evaluation catches what automation misses, for example agents preferring SEO content farms; small lead-agent changes can change subagent behavior unpredictably ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

### Production
- Agents are stateful and errors compound, so the system resumes from where errors occurred and combines model adaptability with deterministic safeguards (retry logic, checkpoints); full tracing supports debugging; rainbow deployments avoid breaking running agents ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Subagents run synchronously: simpler coordination but bottlenecks; async would add parallelism but harder result coordination, state consistency and error propagation ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- The prototype-to-production gap is often wider than expected; one failing step can change the whole trajectory ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).
- Appendix: for state-mutating agents, evaluate end state with discrete checkpoints; summarize phases into external memory ([[Memory Engineering|Agent Memory]]) and spawn fresh subagents for long conversations; let subagents write outputs to a filesystem and pass lightweight references to reduce the "game of telephone" ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

## Entities

- [[Anthropic]], [[Model Context Protocol]] ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

## Concepts

- [[Multi-Agent Systems]], [[Orchestration Engineering|Agent Orchestration Patterns]], [[Evaluation Engineering|Agent Evaluation]], [[LLM-as-Judge]], [[Tool Engineering|Agent Tool Design]], [[Memory Engineering|Agent Memory]], [[Retrieval-Augmented Generation]] ([[raw/software-factories/web/anthropic-multi-agent-research-system]]).

## Notable Quotes

- "Multi-agent systems work mainly because they help spend enough tokens to solve the problem." ([[raw/software-factories/web/anthropic-multi-agent-research-system]])
- "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries." ([[raw/software-factories/web/anthropic-multi-agent-research-system]])
- "When building AI agents, the last mile often becomes most of the journey." ([[raw/software-factories/web/anthropic-multi-agent-research-system]])

## Open Questions

- [[2025-06-12 Don't Build Multi-Agents]] (one day earlier) argues multi-agent collaboration is fragile in 2025; this post reports a 90.2% gain on breadth-first research. Both agree most coding tasks are a poor fit. See [[Multi-Agent Systems]].
- This post found one judge call for all rubric criteria most consistent; [[2026-09-18 AI Evals FAQ]] and [[2026-01-09 Demystifying Evals for AI Agents]] advise one judge per failure type or dimension. See [[LLM-as-Judge]].
