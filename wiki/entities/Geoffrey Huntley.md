---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]"]
related: ["[[Ralph Loop]]", "[[Loop Engineering]]", "[[Agent Verification]]", "[[Spec-Driven Development]]", "[[Encode Lessons in Structure]]", "[[Long-Running Agents]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Loop Engineering Research]]", "[[Agent Instruction Files]]", "[[Prompt Engineering]]", "[[Context Rot]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Forward Pressure and Back Pressure]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[2026-10-19 The Model Swap Workshop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, loop-engineering]
aliases: [ghuntley, Huntley]
---

Geoffrey Huntley is the engineer who named and popularised the "Ralph" (Ralph Wiggum) technique: running a coding agent in an endless loop on a fixed prompt, steered by specs and kept honest by backpressure ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).

## Details

- Introduced Ralph in a blog post on 2025-07-14 as a Bash loop that pipes `PROMPT.md` into a coding agent forever ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Demoed Ralph on 19 Jun 2025, before the post; the workbook's vocabulary timeline lists "Ralph loop" (Huntley, Jun/Jul 2025) before "dark factory" and "software factory" (2026) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Used Ralph to build CURSED, a programming language absent from training data ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Claims Ralph can replace most outsourcing at most companies for greenfield projects, expecting about 90% completion; says "There is no way this is possible without senior expertise guiding Ralph"; would not use it in an existing codebase ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Works with about 170k of usable context and says the more is used, the worse the outcomes ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Tunes the Ralph prompt "like a guitar", adding "signs" against repeated mistakes; there is no perfect prompt ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Avoids agent-to-agent setups, comparing them to non-deterministic microservices ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Anthropic's Andrew Wilson (May 2026) dates the Ralph technique to July 2025 and its wide uptake to about December 2025, and quotes its "deterministically bad in an undeterministic world" framing ([[2026-05-18 Build Agents That Run for Hours]]).
- [[Kyle Mistele]] (July 2026) calls Ralph "a sharp tool" for solo, non-critical work, says Huntley was "out in the hall" at World's Fair and would say Ralph "is a teaching device" that some read too literally ([[2026-07-25 Loop Engineering from First Principles]]). See [[Ralph Loop#Open Questions]].

- Credited by Pamela Fox (June 2026, with Huntley in the audience) for the Ralph loop as a way to force agents that stop early to keep going ([[2026-10-19 The Model Swap Workshop]]).

## Relationships

- Origin of the [[Ralph Loop]], later packaged as an Anthropic-verified Claude Code plugin; the 2026 loop-engineering research names Huntley's post as the origin ([[2026-11-30 Loop Engineering Research]]).
- Huntley's backpressure idea (tests, types, static analysis reject bad output) is an early form of [[Agent Verification]] ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Ralph's specs and plan, loaded every loop, are an early form of [[Spec-Driven Development]] ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- [[Stanislav Zmiev]]'s graph starts the Ralph loop at Huntley's post and ends it at GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- See also: [[Steve Yegge]].
