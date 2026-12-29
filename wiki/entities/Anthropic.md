---
type: entity
created: 2026-11-30
updated: 2026-12-29
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]"]
related: ["[[Claude Code]]", "[[Claude Agent SDK]]", "[[Model Context Protocol]]", "[[Context Engineering]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Tool Engineering]]", "[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Long-Running Agents]]", "[[Structured Outputs]]", "[[OpenAI]]", "[[Cognition]]", "[[Google ADK]]", "[[2026-11-30 Harness Engineering Research]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Addy Osmani]]", "[[Agentic AI Foundation]]", "[[Agent Skills]]", "[[Code Mode]]", "[[Context Compaction]]", "[[Graph Engineering]]", "[[Agent Benchmarks]]", "[[Factory Metrics]]", "[[Context Rot]]", "[[Memory Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Offline Memory Consolidation]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-14 Multiplayer Software Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-labs, llm-agents]
aliases: []
---

Anthropic is the AI company behind Claude and its products claude.ai, [[Claude Code]] and Claude Cowork ([[2026-11-30 Harness Engineering Research]]), and the [[Claude Agent SDK]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). Its engineering blog and docs are a main source in this wiki on agent patterns, context engineering, tool design, evals, multi-agent systems and long-running harnesses ([[2024-12-19 Building Effective Agents]]; [[2025-09-29 Effective Context Engineering for AI Agents]]).

## Details

### Published guidance

- "Building Effective Agents" (2024-12) separates workflows (predefined code paths) from agents (the LLM directs its own process) under the name "agentic systems" ([[2024-12-19 Building Effective Agents]]). Across dozens of customer teams, the most successful implementations used simple, composable patterns, not complex frameworks ([[2024-12-19 Building Effective Agents]]).
- For SWE-bench it spent more time optimizing tools than the overall prompt ([[2024-12-19 Building Effective Agents]]).
- Claude's Research feature is an orchestrator-worker multi-agent system: an Opus 4 lead with Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on an internal research eval ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- It published principles for tool design and an agent-driven tool improvement process ([[2025-09-11 Writing Effective Tools for Agents]]).
- It views context engineering as the natural progression of prompt engineering ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- It published an initializer-agent plus coding-agent harness for coding across many context windows with the Claude Agent SDK ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- It published agent eval guidance: grader types, pass@k vs pass^k, and 20-50 initial tasks ([[2026-01-09 Demystifying Evals for AI Agents]]).
- It maintains Claude prompting best-practices docs on platform.claude.com ([[2026-11-30 Claude Prompting Best Practices]]).
- "Building multi-agent systems: when and how" (2026-01-23): multi-agent designs "typically use 3-10x more tokens"; split by context, not by job title; three cases where multi-agent wins (context protection, parallelization, specialization) ([[2026-11-30 Orchestration Engineering Research]]).

### Evals and validation

- A statistical approach to evals (2024-11) and an infrastructure-noise study (2026-02-05) ([[2026-11-30 Evaluation Engineering Research]]).
- Behavior eval tools Bloom (2025-12-19) and Petri ([[2026-11-30 Evaluation Engineering Research]]).
- Structured outputs entered beta on 2025-11-14 ([[2026-11-30 Validation Engineering Research]]).
- Constitutional Classifiers (early 2025) cut jailbreak success from 86% to 4.4% with 23.7% compute overhead; the next generation (January 2026) claims about 1% compute overhead and 0.05% refusals on harmless traffic. These are vendor figures ([[2026-11-30 Validation Engineering Research]]).
- It describes the agent loop as gather context, take action, verify results: "Verification is how agents check their work before responding" ([[2026-11-30 Validation Engineering Research]]).

### Products and safety

- It uses three isolation patterns by product: an ephemeral gVisor container (claude.ai), an OS-level sandbox with human approval (Claude Code), and a full local VM that mounts only the chosen folder (Claude Cowork) ([[2026-11-30 Harness Engineering Research]]).

### Cited in talks

- Patrick Debois's slides relay that merged changes a day at Anthropic grew from 2,500 to 30,000+ between May and September 2026, that source control and CI are "developer infrastructure built for human scale", that agents wait on a person for ~80% of interactive session time, and that an Anthropic Frontier Red Team lab experiment "consistently saw a multiagent turf war" ([[2026-12-14 Multiplayer Software Factories]]).

## Relationships

- Makes [[Claude Code]] ([[2026-11-30 Harness Engineering Research]]) and the [[Claude Agent SDK]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Its June 2025 multi-agent post and [[Cognition]]'s "Don't Build Multi-Agents" frame the [[Multi-Agent Systems]] debate ([[2026-11-30 Orchestration Engineering Research]]).
- Treats compaction as context management, not memory, where [[Google ADK]] writes compaction summaries into the durable session ([[2026-11-30 Memory Engineering Research]]).
