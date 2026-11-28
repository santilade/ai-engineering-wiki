---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Spec-Driven Development]]", "[[Grilling]]", "[[Agent Loop]]", "[[Software Factory]]", "[[Kitchen Project]]", "[[Factory Project]]", "[[Matt Pocock Skills]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[Matt Pocock]]", "[[Open WebUI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, planning, loops]
aliases: [pathfinder, Path Map]
---
Pathfinder is the planner in the vault owner's kitchen and factory POCs (as of 2026-10-16 and 2026-11-14) for efforts too big for one session: a versioned map of typed question nodes (grilling, research, prototype, task) that the person and the factory work through until no node is open, when the map becomes the plan. It plans and never builds. It is adapted from Pocock's `wayfinder` skill ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]], [[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).

## Explanation

- Kitchen POC version (operating model, 2026-10-16): a map of path nodes typed grilling, research, prototype or task; the `plan` CLI tracks node state so the model never works out which nodes are open. Planning runs on a `plan/<slug>` branch where the guard blocks writes outside `.kitchen/`, the ontology and ADRs ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- In that POC, the planner chooses between `grill-with-docs` and pathfinder by session count, not project size; both feed `to-spec` ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- Stage 3 design version (2026-11-14) for the factory POC, a hybrid of chat and loop: the map and node results live in the factory store. Grilling nodes are answered only by the person in a live session; research and prototype nodes run as factory runs, with prototypes on throwaway branches deleted at close ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- In that design, words pass between loop and person unchanged; writes are versioned; claims name the worker. When no node is open, the map becomes the plan result, then the plan approval gate, then `to-spec` ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- The map format comes from the kitchen pathfinder: `map.md`, one file per node, `plan map --json` version 3 ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- The Stage 3 design adds planning loops (pathfinder, to-spec, create-tickets) because it sees input quality as the weak point of the factory, and planning is the only part that needs a person while it works ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).

## Examples

- In the [[Factory Project]] POC (as of 2026-11-22), the `path-research` loop starts from a person on one node of a pathfinder map; the chat can chart a map of up to 12 nodes and start one read-only research run per open node ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- Kitchen POC sessions (as of 2026-10-25): the agent closes one node and waits for the person before it opens the next, and asks [[Grilling]] rounds through the harness ask tool ([[2026-11-28 Confirmed Past Session Conclusions#One Pathfinder Node at a Time]]).


## Related Ideas

- Pocock's `wayfinder`: plans a huge, foggy effort as a `wayfinder:map` issue indexing decision tickets typed research (AFK), prototype, grilling (human in the loop) or task; a "fog of war" section graduates into tickets as decisions land; it hands off to `to-spec` ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]], [[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]).
- [[Grilling]]: the node type only a person can answer.
- [[Spec-Driven Development]]: the closed map feeds the spec.

## Open Questions

> [!warning] Superseded (2026-11-28): the vault owner confirmed that `build-spec.md` is correct. The chat includes the grill, pathfinder, write-prd, write-tech-spec and create-tickets skills. The `interfaces.md` chat section (other skills, no planning or pathfinder sessions) is out of date.
- The factory docs disagree on the chat: `build-spec.md` lists a `pathfinder` chat skill and `interfaces.md` has path-map tools, but the `interfaces.md` chat section says the chat runs no planning or pathfinder sessions ([[2026-11-22 Factory Project Docs Snapshot#Open Questions]]).

- `path-research` is in `factory.yaml` but not in the build-spec scope list ([[2026-11-22 Factory Project Docs Snapshot#Open Questions]]).
