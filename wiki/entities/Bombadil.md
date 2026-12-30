---
type: entity
created: 2026-12-29
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Agent Verification]]", "[[Formal Verification]]", "[[Grok Bot]]", "[[poteto]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[Property-Based Testing]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, testing]
aliases: []
---

Bombadil is a library from Antithesis for property-based testing of user interfaces. Its own test runner, not an agent, drives the UI with random clicks, fast random typing and every keyboard shortcut, to find edge cases that agent or human fuzzing would miss ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Details

- poteto spells the name on stream ("b o m b a d i l") and credits Oscar at Antithesis for working on it ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Why it complements agent fuzzing: an agent using the app "like a human would" cannot exhaustively test every edge case; property-based tests assert that outputs make sense for any input and run through thousands or millions of inputs ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- poteto's team started property-based UI testing with Bombadil and it has caught a few UI bugs ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Relationships

- Used by the [[Grok Bot]] team ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- An example of the runtime and testing layers of [[Agent Verification]]; Antithesis also appears in poteto's techniques list for deterministic simulation testing ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
