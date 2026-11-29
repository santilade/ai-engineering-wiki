---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/interfaces]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Spec-Driven Development]]", "[[Ubiquitous Language]]", "[[Pathfinder]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Addy Osmani Agent Skills]]", "[[Kitchen Project]]", "[[Factory Project]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, planning, agent-skills]
aliases: [grill-me, grill-with-docs, grill me]
---
The agent interviews the user relentlessly, round by round over a design tree, until both share an understanding of what to build. It is Matt Pocock's fix for misalignment and his most popular skill; the vault owner's POCs try it as the first step of planning (kitchen POC as of 2026-10-16, factory POC design as of 2026-11-14).

## Explanation

- Pocock routes the failure mode "misalignment" to grilling and calls it a skill to use on every change ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]], [[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- Mechanics: the subject is mapped as a design tree. Each round asks the whole frontier (every decision whose prerequisites are settled), numbered, each with a recommended answer worded so "yes" accepts it ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Facts are the agent's job (looked up by a fresh subagent); decisions are the user's. Grilling is done when the frontier is empty ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- `grill-me` is stateless; `grill-with-docs` adds domain modeling and writes `GLOSSARY.md` and ADRs inline ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- By decision there is no question cap and no harness question tool: structured pickers push towards multiple-choice answers ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).
- The word itself steers agents: "grill" means interrogate the user before building ([[2026-10-13 Michelin Kitchen Not Software Factory#Intent and language]]).

## How others see it

- The comparison video calls `grill me` Pocock's most popular skill and "the single best skill I'd install first"; Pocock's core question is "do we agree on what we're building?" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]). For a small feature, the presenter advises a quick grill-me session, then TDD ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Convergence and the presenter's advice]]).
- Osmani's repo describes Pocock's pack as strong on the grill-me interview, and its own `interview-me` skill as close to it ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]], [[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).

## In the vault owner's designs

- The kitchen POC (as of 2026-10-16) keeps Pocock's planning skill names (grilling, domain-modeling, grill-with-docs, to-spec), rewritten for the kitchen ([[2026-10-16 AI Kitchen Operating Model#Decisions]]). The planner enters through `grill-with-docs` or `pathfinder`, then `to-spec`; the choice depends on session count, not project size ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- In the Stage 3 design's [[Pathfinder]] (2026-11-14), grilling nodes are answered only by the person in a live session, while research and prototype nodes run as factory runs ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- Kitchen POC choice (as of 2026-10-25, restated 2026-11-03): grilling asks through the harness question tool by default, prose only on request, and in [[Pathfinder]] sessions the agent waits for the person before the next node ([[2026-11-28 Confirmed Past Session Conclusions#One Pathfinder Node at a Time]]; [[2026-11-28 Confirmed Past Session Conclusions#Grilling Round 1 Asks Scope]]). This differs from Pocock's pack, which has no harness question tool by decision ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]]).
- Kitchen POC choice (as of 2026-11-03): round 1 always asks what the change applies to and what it leaves alone. Evidence from one planning session: grilling settled ten decisions but missed what the change must not touch ([[2026-11-28 Confirmed Past Session Conclusions#Grilling Round 1 Asks Scope]]).
- POC lesson (kitchen, 2026-10-25): with grilling as the default node type, the kitchen maps were mostly grilling nodes. [[Pathfinder]] now types a node by what settles it, so only a choice that the person alone can make becomes a grilling node, and the vault owner can ask for research-led closing, where each grilling node comes with a recommendation ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]; [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-12 Quality Loop]]).


## Related Ideas

- [[Spec-Driven Development]]: grilling feeds `to-spec`.
- [[Ubiquitous Language]]: `grill-with-docs` writes the glossary as terms settle.
- [[Pathfinder]]: grilling as one node type in a larger planning map.

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that `build-spec.md` is correct. The chat includes the grill, pathfinder, write-prd, write-tech-spec and create-tickets skills. The `interfaces.md` chat section (other skills, no planning or pathfinder sessions) is out of date.
- The factory POC docs (2026-11-22) disagree on whether the chat runs grilling: `build-spec.md` lists a `grill` chat skill, while `interfaces.md` says the chat runs no planning sessions ([[2026-11-22 Factory Project Docs Snapshot#Open Questions]]).

