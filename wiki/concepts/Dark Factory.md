---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Software Factory]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Sampled Review]]", "[[Agent Verification]]", "[[poteto]]", "[[Matt Pocock]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[Andrej Karpathy]]"]
supersedes: []
superseded_by: []
tags: [software-factories, automation, metaphors]
aliases: [Lights-Out Factory, Dimmer Switch]
---
A dark factory is the extreme end of agentic development: nobody writes or reads the code, and automated validation replaces human review. The sources treat it as a pole to measure against; poteto and Pocock settle on a "dimmer switch" instead ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]], [[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).

## Explanation

- Coined by Dan Shapiro (Glowforge) in Jan 2026 as level 5 of 5 of agentic development: nobody writes or reads the code. It is often misattributed to Dan Shipper (Every), who uses "compound engineering" ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
- The name comes from FANUC's lights-out plant, which runs without people in the room ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
- Lineage: Shapiro, then StrongDM (no human writes or reviews code; StrongDM also coined [[Software Factory]]), then Simon Willison's write-up. In this lineage validation replaces review ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).
- The workbook frames the competing metaphors as answers to one question: who is responsible for what leaves the system ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).

## Examples

- poteto's setup is partly dark: agents merge overnight. But unlike vibe coding, the code and the environment are everything, so poteto and Pocock choose a dimmer switch and the [[Michelin Kitchen]], because a restaurateur still drops by to taste ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- In the talk, poteto describes the end state of deterministic guardrails as "nothing left to review": agents merge their own PRs, and a release-triggered fuzzing project opens and auto-merges fix PRs ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- Self-merging teams named by the workbook: OpenAI's internal product, StrongDM, poteto and Steve Yegge, all on greenfield-ish or single-team codebases; none publishes a revert rate ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]], [[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).

## Related Ideas

- [[Progressive Autonomy]]: the gradual path the other sources take instead of switching the lights off.
- [[Sampled Review]]: the dimmer-switch setting, where a person checks a sample after merge.
- [[Agent Verification]]: what must be strong before review can go.

## Open Questions

- Shapiro's five levels are cited only through relays, because the workbook could not open his site ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
