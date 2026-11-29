---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Ubiquitous Language]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, software-design, agent-skills]
aliases: [deep module, codebase-design]
---
John Ousterhout's idea of a module that hides much behaviour behind a small interface; Pocock quotes Ousterhout's A Philosophy of Software Design among his sources ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]). Pocock uses it as the agent-era antidote to software entropy, his fix for the "ball of mud" failure mode.

## Explanation

- Pocock: agents accelerate software entropy, and the fix is to care about design. He runs `improve-codebase-architecture` every few days, using a deletion test and commit hot spots ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]). His README routes the "ball of mud" failure mode to this skill ([[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- The `codebase-design` vocabulary: module, interface, implementation, depth, seam (Michael Feathers), adapter, leverage, locality. It bans the words component, service, API and boundary ([[2026-11-27 Matt Pocock Skills Repo#Glossary conventions]]).
- The in-progress `setup-ts-deep-modules` skill enforces entry-point boundaries in TypeScript packages with dependency-cruiser rules ([[2026-11-27 Matt Pocock Skills Repo#Skill table]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: Inference: dependency-cruiser boundaries are the same kind of import-boundary check that poteto's [[Dune Framework]] uses ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- [[Encode Lessons in Structure]]: architecture is the top correction layer.
- [[Ubiquitous Language]]: Pocock's codebase-design vocabulary is itself a small glossary.
