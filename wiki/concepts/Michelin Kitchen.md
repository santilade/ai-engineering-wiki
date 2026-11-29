---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Software Factory]]", "[[Dark Factory]]", "[[Progressive Autonomy]]", "[[Agent Orchestration Patterns]]", "[[Sampled Review]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Agent Skills]]", "[[poteto]]", "[[Matt Pocock]]", "[[Kitchen Project]]", "[[Hermes]]", "[[OpenCode]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, metaphors, operating-model]
aliases: [AI Kitchen, Kitchen Metaphor, Chain Restaurant Chef Tiers, Chain Restaurant Chef]
---
poteto's metaphor for agent engineering that scales output but keeps craft, taste and the chef's name on the plate, offered as a counter to "software factory". The vault owner's AI Kitchen operating model, the plan of the [[Kitchen Project]] proof of concept (POC), takes the name and splits an agent setup into three tiers: chain, restaurant, chef ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]], [[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).

## Explanation

- [[poteto]] prefers "Michelin kitchen" to "software factory" because factory suggests volume without craft ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- The chef is the tech lead: not cooking every dish, but deciding ordering, storage, prep and how the room runs. Skills, environment and codebase are the new ingredients ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- The workbook calls it a deliberate counter-metaphor to both the [[Dark Factory]] and the agent factory (Yegge's Gas Town): the head chef designs the kitchen, chooses equipment, trains staff and inspects the dish; a cook who keeps tripping over a station means redesign the station ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]).
- "Fix the kitchen, not the cook": the same shortcut across several agents means amend skills, constraints, lint and types ([[Encode Lessons in Structure]]) ([[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]).
- Bring your own knives: trust in agents is trust in your own sharpened tools ([[2026-10-13 Michelin Kitchen Not Software Factory#Skills philosophy]]).

### The mapping

| Kitchen | Agent engineering |
| --- | --- |
| Home cook | Micromanaging one agent |
| Family crowding in | Agents with no structure |
| Sous chefs | Sub-agents |
| Executive chef | Coordinator agent (Cursor Projects); see [[Agent Orchestration Patterns]] |
| Own knives | Your own skills |
| Garlic press | CLIs, scripts, codemods |
| Where things live | Conventions, framework, lint rules |
| Orders at the pass | Triggers from Slack, X, email, Linear |
| Tasting | PR review by sampling ([[Sampled Review]]) |
| Second and third restaurant | Many projects at once |
| Chef's name on the menu | Your reputation |

([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]])

- Chain of restaurants: once one kitchen runs without the chef, open the second and third; each project or big chat is a restaurant. Pocock adds that opening chats by hand is carrying orders to the chefs yourself ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- Dimmer switch, not lights out: poteto's setup is partly dark, but poteto and Pocock settle on the kitchen because a restaurateur still drops by to taste ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).

## The vault owner's three tiers

The AI Kitchen operating model turns the chain-of-restaurants and own-knives images into three tiers. This is a kitchen POC choice as of 2026-10-16, not a final design ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]):

- Chain: the versioned `kitchen` repository ([[Kitchen Project]]) with the operating model, workflow contract, role skill templates, schemas, the `kitchen` Python package and harness adapters; the team edits it by MR.
- Restaurant: each project repository, with AGENTS.md, `.agents/skills/`, the verify skill, lint rules and ratchets, one-way-door paths, approved plans, a pinned `kitchen` version and `KITCHEN.md`.
- Chef: each person's harness home ([[Hermes]] or [[OpenCode]] config plus `~/.config/kitchen`): config, SOUL.md, routing, memory, personal skills and guard rules; private.

Planned rules across tiers in the POC ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]):

- Precedence: project skills shadow local skills, which shadow external ones.
- Procedures are copied by `kitchen init`, not linked; code is pinned; `KITCHEN.md` is the handover document.
- Self-improvement runs at two speeds: the chef tier learns freely; shared rules change only by promotion through an MR.
- The plan uses onboarding a person in five steps in under an hour as the test of whether the tiers leak.

In the 2026-11-28 snapshot the kitchen POC draws the tiers as three levels (KITCHEN, PROJECT, LOCAL AGENT) and keeps the tier names in its ontology. Each level extends the one above, and a lesson that is good for all climbs a level; the retro sends a lesson about a kitchen skill, CLI or guard to the kitchen repository by MR, and the person decides ([[2026-11-28 Kitchen Repo Docs Snapshot#Purpose and Stages]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]).

## Related Ideas

- [[Software Factory]]: the term the metaphor argues against.
- [[Progressive Autonomy]]: poteto's trust ladder, the path from home cook to chain.
- [[Inner Loop and Outer Loop]]: orders at the pass are the outer loop.

## Open Questions

- The metaphor is poteto's; the three-tier split is the vault owner's extension ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Talk date: the workbook says poteto's talk was posted 21 Sep 2026; the podcast report places it in early October ([[2026-10-13 Modern AI Engineering Workbook#Open Questions]]).
- In the talk poteto frames the same idea as "trust" rather than as a kitchen ([[2026-11-28 Poteto Slop Into Gold Talk#Speaker and thesis]]).
