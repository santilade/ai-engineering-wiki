---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]"]
related: ["[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Durable Execution]]", "[[Human-in-the-Loop]]", "[[LangGraph]]", "[[Google ADK]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-10-19 The Model Swap Workshop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, agent-workflows]
aliases: [MAF]
---

Microsoft Agent Framework is Microsoft's agent framework. Version 1.0 (2026-04-03) merges Semantic Kernel and AutoGen into one framework with graph workflows and built-in multi-agent orchestration patterns ([[2026-11-30 Graph Engineering Research]]; [[2026-11-30 Orchestration Engineering Research]]).

## Details

- AutoGen now gets only bug and security fixes ([[2026-11-30 Graph Engineering Research]]).
- Workflows are typed executors joined by conditional edges. They run in "supersteps" with a sync barrier and checkpoint at superstep boundaries ([[2026-11-30 Graph Engineering Research]]).
- APIs: a graph `WorkflowBuilder` plus an experimental Python functional API (`@workflow`, `@step`); checkpoints, human-in-the-loop, declarative workflows and topology visualization ([[2026-11-30 Graph Engineering Research]]).
- The workflow sets which steps run, in what order and with what gates; executors use agents where LLM reasoning helps ([[2026-11-30 Graph Engineering Research]]).
- Orchestration patterns: sequential, concurrent, handoff, group-chat and Magentic ([[2026-11-30 Orchestration Engineering Research]]).

- One of three frameworks in Pamela Fox's model-swap workshop repo, with LangChain v1 and Pydantic AI (June 2026) ([[2026-10-19 The Model Swap Workshop]]).

## Relationships

- A developer-written graph runtime of 2026, next to [[LangGraph]] and [[Google ADK]] 2.0 ([[2026-11-30 Graph Engineering Research]]). See [[Graph Engineering]].
- AutoGen, now in maintenance, was one of the libraries Cognition named in 2025 as pushing multi-agent architectures ([[2025-06-12 Don't Build Multi-Agents]]).
