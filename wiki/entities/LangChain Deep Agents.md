---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]"]
related: ["[[LangChain]]", "[[LangSmith]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Doom Loop]]", "[[Agent Verification]]", "[[Orchestration Engineering]]", "[[Agent Benchmarks]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[Multi-Agent Systems]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, coding-agents, harness-engineering]
aliases: [Deep Agents]
---

LangChain Deep Agents is [[LangChain]]'s agent harness: planning, a filesystem, subagents through a `task` tool and detailed prompts ([[2026-11-30 Orchestration Engineering Research]]). A 2026 LangChain post showed that harness-only changes raised its Terminal Bench 2.0 score from 52.8% to 66.5% with the model fixed ([[2026-11-30 Harness Engineering Research]]).

## Details

- Released July 2025; subagents run through a `task` tool for "context quarantine" ([[2026-11-30 Orchestration Engineering Research]]).
- "Improving Deep Agents with harness engineering" (Vivek Trivedy, 2026-02-17): with gpt-5.2-codex fixed, Terminal Bench 2.0 rose from 52.8% to 66.5% (89 tasks), from outside the top 30 to the top 5 ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Loop Engineering Research]]). The post gives no score per change except for reasoning budgets ([[2026-11-30 Loop Engineering Research]]).
- Harness changes ([[2026-11-30 Loop Engineering Research]]):
  - a self-verification loop;
  - `PreCompletionChecklistMiddleware`, which stops the agent before exit and forces a verification pass against the task spec;
  - `LoopDetectionMiddleware`, which counts edits per file;
  - time-budget warnings;
  - a "reasoning sandwich": xhigh reasoning for planning and verification, high for building, scored 66.5% vs 63.6% all-high and 53.9% all-xhigh;
  - trace analysis that turns failures into harness fixes, with [[LangSmith]] tracing.

## Relationships

- Made by [[LangChain]] ([[2026-11-30 Orchestration Engineering Research]]).
- Evidence for [[Harness Engineering]]: the same model scored very differently under a different harness ([[2026-11-30 Harness Engineering Research]]).
- `LoopDetectionMiddleware` targets the [[Doom Loop]] ([[2026-11-30 Loop Engineering Research]]).
