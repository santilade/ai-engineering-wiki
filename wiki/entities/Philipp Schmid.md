---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]"]
related: ["[[Harness Engineering]]", "[[Tool Engineering]]", "[[Manus]]", "[[Andrej Karpathy]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Phil Schmid]
---

Author of "The importance of Agent Harness in 2026" (2026-01-05), a piece on [[Harness Engineering]] that argues for light harnesses that can be deleted as models improve ([[2026-11-30 Harness Engineering Research]]).

## Details

- Analogy: the model is the CPU, the context window is RAM, the harness is the operating system and the agent is the application. A harness is "more than a framework, it comes with batteries included": prompt presets, tool-call handling, lifecycle hooks, planning, filesystem access and sub-agents ([[2026-11-30 Harness Engineering Research]]).
- "Build to delete": keep the harness light so logic can be removed when a new model makes it unnecessary. Schmid reports that Vercel removed 80% of its agent's tools and that [[Manus]] rebuilt its harness five times in six months ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Tool Engineering Research]]).
- Over-engineered control flow breaks with each model update ([[2026-11-30 Harness Engineering Research]]).
- "The harness is the dataset": captured trajectories are the competitive edge ([[2026-11-30 Harness Engineering Research]]).

## Relationships

- The CPU and RAM half of the analogy matches the one credited to [[Andrej Karpathy]] (LLM = CPU, context window = RAM) ([[2025-07-02 LangChain Context Engineering for Agents]]). Inference: Schmid extends it with the harness as operating system.
- [[Jediah Katz]] makes the same "build to delete" point: "Harnesses will be designed to be deleted", and his [[Data Flywheel]] (harness tasks become training data, so the model absorbs the harness) is close to Schmid's "the harness is the dataset" ([[2026-10-19 Is the Agent Harness Dead]]).

## Open Questions

- Schmid's "five times in six months" for Manus conflicts with the Manus post's "rebuilt four times"; the periods may differ ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Context Engineering Research]]).
