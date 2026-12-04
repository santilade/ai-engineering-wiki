---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]"]
related: ["[[Anthropic]]", "[[Claude Code]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Context Compaction]]", "[[Loop Engineering]]", "[[OpenAI Agents SDK]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Loop Engineering Research]]", "[[2024-12-19 Building Effective Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, llm-agents]
aliases: []
---

The Claude Agent SDK is [[Anthropic]]'s general-purpose agent harness, with built-in context management such as compaction ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).

## Details

- It compacts the context as the context limit nears ([[2026-11-30 Loop Engineering Research]]).
- Compaction alone was not enough for long work: Opus 4.5 looping across windows with only the prompt "build a clone of claude.ai" fell short of a production-quality app ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). Anthropic's answer was an initializer agent plus a coding agent that work across many context windows on top of the SDK ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- The fetched version of "Building Effective Agents" lists it among agent frameworks, next to the advice to start with LLM APIs directly and understand the code under any framework ([[2024-12-19 Building Effective Agents]]).

## Relationships

- Made by [[Anthropic]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Loop choice: keep one context and compact it (Codex, Claude Agent SDK) vs restart with fresh context each cycle and keep state in files and git (Ralph, Cursor) ([[2026-11-30 Loop Engineering Research]]). See [[Loop Engineering]] and [[Context Compaction]].
- Base for the [[Long-Running Agents]] harness pattern ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
