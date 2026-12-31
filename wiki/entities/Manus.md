---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]"]
related: ["[[Context Engineering]]", "[[Prompt Caching]]", "[[Context Failure Modes]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Philipp Schmid]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-09-14 Agents Without Code]]", "[[Bitter Lesson]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: []
---

General-purpose AI agent product. Its July 2025 post "Context Engineering for AI Agents: Lessons from Building Manus" set many production patterns for [[Context Engineering]], above all designing context around the KV cache ([[2026-11-30 Context Engineering Research]]).

## Details

- The post is by Yichao "Peak" Ji (2025-07-18). It makes KV-cache hit rate the key metric and treats the file system as external context ([[2026-11-30 Context Engineering Research]]).
- Numbers: input-to-output token ratio about 100:1; cached input $0.30/MTok vs $3/MTok uncached on Claude Sonnet; about 50 tool calls per typical task; framework rebuilt four times ([[2026-11-30 Context Engineering Research]]).
- Cache patterns: stable prefix, append-only context, deterministic JSON, and masking tools with logits instead of removing them mid-task (see [[Prompt Caching]]) ([[2026-11-30 Context Engineering Research]]).
- Restorable handles: drop a page's content but keep its URL; drop a document but keep its path ([[2026-11-30 Context Engineering Research]]).
- Recitation: Manus rewrites a todo.md so the global plan sits at the end of the context, where attention is strongest ([[2026-11-30 Context Engineering Research]]).
- Keep errors in: "Erasing failure removes evidence. And without evidence, the model can't adapt." ([[2026-11-30 Context Engineering Research]])
- Controlled variation: "the more uniform your context, the more brittle your agent becomes". A 20-resume batch drifted because the agent copied its own pattern (self-imitation, see [[Context Failure Modes]]) ([[2026-11-30 Context Engineering Research]]).

## Relationships

- [[Philipp Schmid]] reports that Manus refactored or rebuilt its harness five times in six months, as an example of "build to delete" in [[Harness Engineering]] ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Tool Engineering Research]]).

- Schmid repeats the figure on a July 2026 slide: "Refactored harness 5x in 6 months. Biggest gains from removing things" ([[2026-09-14 Agents Without Code]]).
- See also: [[Bitter Lesson]].

## Open Questions

- Rebuild count: the Manus post says the framework was "rebuilt four times" ([[2026-11-30 Context Engineering Research]]); Schmid says the harness was rebuilt five times in six months ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Tool Engineering Research]]). The two may count different periods.
- Keep errors in (Manus) vs clear stale tool results (Anthropic context editing). The notes infer the two fit if recent errors stay and only stale results go ([[2026-11-30 Context Engineering Research]]).
