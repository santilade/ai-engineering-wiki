---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Test-Driven Development]]", "[[Ubiquitous Language]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Feedback Loops]]", "[[Architecture Decision Records]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Modern AI Engineering Workbook]]"]
supersedes: []
superseded_by: []
tags: [software-factories, architecture, software-design]
aliases: [deep module, codebase-design, seam, deletion test, deepening]
---

Modules that hide a lot of behaviour behind a small interface at a clean seam, so that the interface is also the test surface (John Ousterhout's idea) ([[2026-11-27 Matt Pocock Skills Repository]]). [[Matt Pocock Skills]] uses them as the fix for the "ball of mud" that agents produce when they "accelerate software entropy" ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

- The problem: "We built a ball of mud"; the README quotes Ousterhout ("The best modules are deep") and Kent Beck ("Invest in the design of the system every day") ([[2026-11-27 Matt Pocock Skills Repository]]).
- Vocabulary in `codebase-design`: module; interface (everything a caller must know, including invariants, error modes and performance); implementation; depth (leverage at the interface); seam (from Michael Feathers); adapter; leverage (for callers); locality (for maintainers). Avoid the words component, service, API and boundary ([[2026-11-27 Matt Pocock Skills Repository]]).
- Principles: depth is a property of the interface; the deletion test (if deleting a module makes complexity vanish, it was a pass-through); the interface is the test surface; one adapter means a hypothetical seam, two adapters mean a real seam ([[2026-11-27 Matt Pocock Skills Repository]]).
- The skill rejects Ousterhout's depth as a line-count ratio, because it rewards padding ([[2026-11-27 Matt Pocock Skills Repository]]).
- Dependency categories: in-process, local-substitutable (for example PGLite), remote but owned (ports and adapters), true external (mock) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Testing rule "replace, don't layer": delete old unit tests of shallow modules once interface tests exist ([[2026-11-27 Matt Pocock Skills Repository]]).
- The workbook summarises the purpose: deep modules make the interface the test surface for agents ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- Design it twice: three or more parallel fresh subagents each design a radically different interface under a different constraint, then the designs are compared on depth, locality and seam placement ([[2026-11-27 Matt Pocock Skills Repository]]).
- `improve-codebase-architecture` surveys hot spots from recent commits (YAGNI scoping) for deepening opportunities and writes a Tailwind plus Mermaid HTML report with before and after diagrams; it never edits code: "a survey, not a rescue" ([[2026-11-27 Matt Pocock Skills Repository]]). Pocock runs it every few days ([[2026-10-13 Modern AI Engineering Workbook]]).
- `setup-ts-deep-modules` (beta) enforces package entry points with dependency-cruiser through four error rules (entry-point boundary, freedom inside a package, tests through entry points, no cycles), discourages barrel files, and proves each rule bites with a pass, fail, pass sequence ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- `to-spec` asks for the highest seam possible: "the ideal number is one" ([[2026-11-27 Matt Pocock Skills Repository]]).

## Related Ideas

- [[Test-Driven Development]]: Pocock's `tdd` agrees the seams up front, and deep modules give it a stable interface to test through ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Feedback Loops]]: in `diagnosing-bugs`, "If no correct seam exists, that itself is the finding" ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]]: dependency-cruiser rules turn the design rule into a check that fails ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Ubiquitous Language]]: the skill fixes its own design vocabulary and bans vague words ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Architecture Decision Records]]: a rejected deepening candidate can get an ADR so later surveys do not suggest it again ([[2026-11-27 Matt Pocock Skills Repository]]).
