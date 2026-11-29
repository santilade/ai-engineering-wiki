---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Context Engineering]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, planning, agent-skills]
aliases: [vertical slices, tracer-bullet tickets]
---
Work cut into narrow slices that each run a complete path through every layer (schema, API, UI, tests) and can be demonstrated alone. Matt Pocock uses it to cut specs into tickets, and Osmani's pack uses the same vertical slicing. Pocock quotes The Pragmatic Programmer among his sources ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]); Inference: the term comes from that book.

## Explanation

- Pocock's `to-tickets` rule: each slice spans schema, API, UI and tests, is demoable alone, and is sized for one fresh context window. Prefactoring comes first, and each ticket declares its blocking edges ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Wide refactors are the exception: expand, migrate in batches, contract ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- In Pocock's `tdd`, "horizontal slicing" is an anti-pattern and each test is a tracer bullet ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- "Tracer bullets" is one of Pocock's leading words that anchor agent behaviour ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).

## Elsewhere

- Osmani's `planning-and-task-breakdown` uses vertical slices with acceptance criteria; sizes run XS (1 file) to XL (8+ files, too large); "An agent performs best on S and M tasks"; split a task when its title contains "and" ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]). `/build` implements one thin vertical slice at a time: implement, test, verify, commit ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).
- The vault owner's kitchen POC (as of 2026-10-16) sizes each slice to about 100k tokens of a ~260k window ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).

## Related Ideas

- [[Spec-Driven Development]]: tickets are cut from the spec.
- [[Context Engineering]]: a slice sized for one fresh window.
- [[Test-Driven Development]].
