---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]"]
related: ["[[2026-07-25 Loop Engineering from First Principles]]", "[[HumanLayer]]", "[[Dex Horthy]]", "[[Agentic Control Loops]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Human-in-the-Loop]]", "[[2026-05-03 Context Is the New Code]]", "[[Geoffrey Huntley]]", "[[Peter Steinberger]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, loop-engineering]
aliases: [0xblacklight, "@0xblacklight"]
---

Kyle Mistele is a co-founder of [[HumanLayer]] (X: @0xblacklight; site blacklight.sh). At AI Engineer World's Fair (July 2026) he gave "Loop Engineering from First Principles", which applies control theory to coding loops ([[2026-07-25 Loop Engineering from First Principles]]).

## Details

- Argues that loops piping a prompt to an agent produce 40,000-line PRs nobody reads; for teams with real customers, regulation and SLAs he proposes [[Agentic Control Loops]] that open one small PR at a time ([[2026-07-25 Loop Engineering from First Principles]]).
- Rejects the "build loops, spend as many tokens as possible, don't read the code" position; his slide: "Build Loops / Read the Code / Preserve Human Ownership / Maintain + Improve Code Quality / Solve Hard Problems in Complex Codebases" ([[2026-07-25 Loop Engineering from First Principles]]).
- Calls the plain [[Ralph Loop]] "blind" and not incremental, but credits it as "a sharp tool" for solo, non-critical work and says "the best Ralphs are actually applying control theory" ([[2026-07-25 Loop Engineering from First Principles]]).
- Runs HumanLayer's daily oRPC-to-Effect migration loop in GitHub Actions, with an ast-grep sensor, golden patterns, a versioned feedback file, `/iterate` comments and a one-open-PR rule ([[2026-07-25 Loop Engineering from First Principles]]).
- His rule for the controller: "I don't think you should ever send an agent to do deterministic code's job" ([[2026-07-25 Loop Engineering from First Principles]]).

## Relationships

- Co-founder of [[HumanLayer]] with [[Dex Horthy]] (the talk does not name Horthy; the HumanLayer page does).
- Published the `design-control-loop` skill in `humanlayer/skills` ([[2026-07-25 Loop Engineering from First Principles]]).
- See also: [[Geoffrey Huntley]], [[Peter Steinberger]].
