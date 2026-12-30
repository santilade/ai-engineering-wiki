---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[poteto]]", "[[Agent Verification]]", "[[Formal Verification]]", "[[Validation Engineering]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[Property-Based Testing]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, testing]
aliases: [copyconstruct, "@copyconstruct"]
---

Cindy Sridharan (@copyconstruct) is an engineer whose chart of testing techniques [[poteto]] used to argue that verification is what makes agent-written code trustworthy. All facts here come through poteto's talk ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Details

- About six months before the talk, Cindy Sridharan said they could not trust agents because subtle bugs were getting merged; the missing piece was verification, and now 70% of Cindy Sridharan's daily tokens go to verification ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- A tweet dated Nov 5, 2026 shows a chart of testing techniques by stage ([[2026-11-30 poteto Talk Turning Slop Into Gold]]):
  - Pre-production: unit, functional, component, fuzz, property-based, formal verification, static analysis, mutation, coverage, benchmark, contract, lint, acceptance, regression, smoke, usability, UI/UX, penetration tests, threat modeling, performance tests.
  - Deploy: integration tests, tap compare, load tests, shadowing, config tests, soak tests.
  - Release: canarying, monitoring, traffic shaping, feature flagging, exception tracking.
  - Post release: teeing, profiling, logs and events, chaos testing, monitoring, A/B tests, tracing, dynamic exploration, real user monitoring, auditing, oncall experience.
- Tweet text: "this is what I necessarily require to trust agent generated code. It's not optional anymore, imo." ([[2026-11-30 poteto Talk Turning Slop Into Gold]])
- poteto's reading: none of these techniques are new; they were "prohibitively expensive" before, and agents cut the cost, so "we are entering a golden age of software testing and verification" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Relationships

- Cited by [[poteto]] as evidence for [[Agent Verification]]; the chart includes [[Formal Verification]] and many run-time checks related to [[Validation Engineering]].

## Open Questions

- The chart and quotes reach the wiki only as a slide redrawn in poteto's talk and an auto-generated transcript; the original tweet is not in the raw files ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
