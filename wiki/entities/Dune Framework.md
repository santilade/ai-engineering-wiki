---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[poteto]]", "[[Cursor]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Progressive Autonomy]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, framework, electron]
aliases: [Dune]
---
Closed-source client framework for Electron apps, "kind of like Next.js for Electron apps", that [[poteto]] built so bad code is hard to write; its value is the lint rules and constraints it encodes ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]], [[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).

## Details

### What it enforces

Both sources describe the same design: one way to do things, enforced by tooling, not prose.

- Very restrictive lint, one way to do things, one directory per feature, and a registry that discovers features by crawling the codebase ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).
- Bans React `useEffect` in product code; it is allowed only inside Dune APIs ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- Top-level Electron renderer and Electron main directories, with imports between them banned by a dependency-graph analyzer and lint rules ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).

### Origin

- Came from Grok Bot's eight god files of more than 10,000 lines each, which poteto split into feature directories in spring-summer 2026 ([[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]], [[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).

### How sources use it

- poteto's talk uses it as a worked example of [[Deterministic Agent Guardrails]] ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- The vault owner's workbook cites it as the top correction layer, architecture that makes the bad pattern impossible ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]). See [[Encode Lessons in Structure]].

## Relationships

- Built by [[poteto]] for Grok Bot ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]], [[2026-10-13 Michelin Kitchen Not Software Factory#The trust ladder (poteto's 2026 timeline)]]).

## Open Questions

- Owner: the vault owner's report calls it Cursor's internal framework ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]); the talk says it was built for Grok Bot, and poteto there calls [[Cursor]] the previous company ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
