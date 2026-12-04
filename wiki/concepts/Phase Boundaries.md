---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]"]
related: ["[[Matt Pocock Skills]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Context Rot]]", "[[Orchestration Engineering]]", "[[Grilling]]", "[[Prototyping]]", "[[Human-in-the-Loop]]", "[[One-Way and Two-Way Doors]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Tracer Bullets]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, coding-agents]
aliases: [context hygiene, smart zone, clear vs compact vs handoff]
---

The decision points between phases of an agent session (for example grilling, implementation, QA) where the user chooses how to carry context forward: continue, clear, hand off, use a subagent, or compact ([[2026-11-27 Matt Pocock Skills Repository]]). The idea comes from [[Matt Pocock Skills]].

## Explanation

- Five options, checked top to bottom; the first yes wins ([[2026-11-27 Matt Pocock Skills Repository]]):
  1. Continue: the next phase needs this one as a primary source, or there is room left in the smart zone.
  2. `/clear`: the context is irrelevant to what comes next.
  3. `/handoff`: only for a new harness, a new directory, a colleague, or forking a side task.
  4. Subagent: the task can run AFK.
  5. `/compact` with an instruction: the default fallback, not the first thing to reach for.
- Smart zone: about 150k tokens on state-of-the-art models, within which the model still reasons sharply ([[2026-11-27 Matt Pocock Skills Repository]]).
- Every move except Continue turns a primary source into a lossy secondary source; clearing a relevant context loses the why, and that cost cannot be undone ([[2026-11-27 Matt Pocock Skills Repository]]).
- Decide only at a boundary; in the middle of a phase, continue or split work into subagents; compacting mid-phase loses the thread ([[2026-11-27 Matt Pocock Skills Repository]]).
- `handoff` writes a document to the OS temp directory with "suggested skills", references existing artifacts, and redacts secrets; it buys portability, not compression ([[2026-11-27 Matt Pocock Skills Repository]]).

## Examples

- In Pocock's main flow, [[Grilling]], spec and tickets stay in one unbroken window until after `to-tickets`; each `implement` run then starts fresh ([[2026-11-27 Matt Pocock Skills Repository]]).
- A [[Prototyping|prototype]] detour is bridged by `/handoff` in both directions ([[2026-11-27 Matt Pocock Skills Repository]]).
- Every skill that dispatches subagents asks for a fresh context window, because Codex forks the parent conversation by default ([[2026-11-27 Matt Pocock Skills Repository]]).

## Related Ideas

- [[Context Engineering]], [[Context Compaction]] and [[Context Rot]]: phase boundaries are a user-level rule for when to compact or clear. Inference: the smart zone is Pocock's practical answer to context rot.
- [[Orchestration Engineering]]: the subagent option moves work out of the main context ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[One-Way and Two-Way Doors]]: Pocock treats losing the why as a one-way cost ([[2026-11-27 Matt Pocock Skills Repository]]).
