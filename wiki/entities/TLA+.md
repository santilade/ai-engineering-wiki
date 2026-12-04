---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[Formal Verification]]", "[[pstack]]", "[[Grok Bot]]", "[[poteto]]", "[[Agent Verification]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[One-Way and Two-Way Doors]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, tools]
aliases: [TLA Plus, TLC]
---

TLA+ is a specification language with a model checker (TLC) that explores every reachable state of a model ([[2026-11-26 pstack Repository Snapshot]]). In this wiki's sources the Grok Bot team uses it on user flows, and pstack's formal-verification and statechart skills use it as the default tool ([[2026-11-30 poteto Talk Turning Slop Into Gold]]) ([[2026-11-26 pstack Repository Snapshot]]).

## Details

- The Grok Bot team uses TLA+ to model-check major user flows such as notifications across multiple devices and platforms ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- pstack's `/create-formal-verification-skill` makes TLA+ the default tool, in any language, for questions about whether events can happen in a bad order ([[2026-11-26 pstack Repository Snapshot]]).
- pstack `/statechart` checks a TLA+ model with TLC (installed with Java via mise on first run), turns each reader rule into an INVARIANT, and draws a Mermaid statechart marking states that break a rule (`breaks`, `mayBreak`) with the shortest path to each; above 500 states it draws only the bug paths; after the first break each rerun stops at 100,000 distinct states ([[2026-11-26 pstack Repository Snapshot]]).
- `/statechart` ships 33 test-corpus reports (Counter variants, DieHard, Login, MediaPlayer, TwoPhase and others); for example DieHard has 16 states and its NotSolved rule breaks with a 6-step shortest path ([[2026-11-26 pstack Repository Snapshot]]).
- The poteto and Matt Pocock conversation names TLA+ and Lean as separate proof languages that a language like Bend could merge with code ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Relationships

- Tool of [[Formal Verification]]; used by [[Grok Bot]] and by [[pstack]] skills written by [[poteto]].
- Complements runtime [[Agent Verification]]: TLA+ checks every step order in a model, runtime verification checks one change on the running app.
