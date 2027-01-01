---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]"]
related: ["[[Software Factory]]", "[[Dark Factory]]", "[[Progressive Autonomy]]", "[[Trust Ladder]]", "[[Sampled Review]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Gardening Loops]]", "[[poteto]]", "[[Matt Pocock]]", "[[pstack]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[Software Atelier]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Answerability]]", "[[Taste]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Software Orchestra]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents]
aliases: [Michelin Kitchen Metaphor]
---

[[poteto]]'s (Lauren Tan) metaphor for agent-driven engineering at scale: a kitchen that scales output but keeps quality, taste and the chef's name on the plate, in contrast to a "software factory" that suggests volume without craft. The head chef designs the kitchen before adding cooks.

## Explanation

- poteto prefers "Michelin kitchen" to "software factory" because "factory" suggests volume without craft ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The chef is the tech lead or CEO of the kitchen: not cooking every dish but deciding ordering, storage, prep and how the room runs. Agents write the code, but the engineer's name stays on it ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- The head chef designs the kitchen, chooses equipment, trains staff, sets staffing ratios and inspects the final dish; if a cook keeps tripping over a station, redesign the station ([[2026-10-13 Modern AI Engineering Workbook]]).
- Skills, environment and codebase are the new ingredients; adding cooks to a disorganised kitchen only adds stress ([[2026-10-13 Modern AI Engineering Workbook]]). [[Matt Pocock]]: "my kitchen has a capacity of one" ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Tan's talk was posted 21 Sep 2026 ([[2026-10-13 Modern AI Engineering Workbook]]).

### The mapping

- Home cook doing everything = micromanaging one agent; family crowding in = agents without structure ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Sous chefs = sub-agents; executive chef = coordinator agent (Cursor Projects) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Knives carried between jobs = your own skills; dull knives = not knowing your tools; garlic press = CLIs, scripts and codemods; where things live = conventions, framework and lint ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Orders at the pass = triggers from Slack, X, email and Linear; tasting = reviewing PRs, at scale by sampling; second and third restaurant = running many projects; chef's name = your reputation ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Chain of restaurants (a Gordon Ramsay analogy): once one kitchen runs alone, open more; opening chats by hand is carrying orders to chefs yourself ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- "Bring your own knives": trust is trust in your own sharpened tools, and every set looks different ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Dimmer switch, not fully dark: a restaurateur still drops by to taste ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Examples

- The pstack README states the same rule as sequencing: go deep first to go fast; fearless parallelism only after one agent can be trusted to write verifiable code ([[2026-10-13 Modern AI Engineering Workbook]]).
- A third-party "michelin-kitchen" plugin (p10ns11y/plugins) derived from the talk encodes "events over timers" and "deterministic glue in a CLI inside the skill"; its JSON-stdout and no-LLM rules are the plugin author's additions ([[2026-10-13 Modern AI Engineering Workbook]]).
- At the Code Summit (Nov 2026), an audience member offered "Michelin kitchen" when [[Kent C. Dodds]] asked for a better name than "software factory"; he kept "software factory" because "when you say software factory people kind of get it. We just hate it" ([[2026-12-02 Closing the Agentic Loop]]).

## Related Ideas

- [[Software Factory]] and [[Dark Factory]] are the metaphors it argues against; the workbook says all three answer one question: who is responsible for what leaves the system. Pocock's factory definition is closer to the kitchen than to the dark factory ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Progressive Autonomy]] is the career path through the kitchen (home cook to restaurant chain); [[Trust Ladder]] orders where to fix the kitchen.
- [[Sampled Review]] is "tasting"; [[Orchestration Engineering]] covers the sous chef and executive chef roles; [[Inner Loop and Outer Loop]] covers the orders arriving at the pass.
- [[Software Atelier]]: [[Armin Ronacher]]'s workshop metaphor (November 2026) makes a similar case against volume without craft, from one engineer's point of view: learn the workshop before building the factory ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Software Orchestra]]: [[Charlie Holtz]]'s metaphor (June 2026) also rejects the factory, with a human conductor of people and agents who zooms in on details only when needed ([[2026-09-27 Orchestras Not Factories]]).

## Open Questions

- The workbook knows Tan's talk only through third-party summaries ([[2026-10-13 Modern AI Engineering Workbook]]).
  - Answered (2027-01-01): the wiki now has primary material: a report built from the conversation's auto-captioned transcript ([[2026-10-13 Michelin Kitchen Not Software Factory]]) and poteto's own talks ([[2026-11-30 poteto Talk Turning Slop Into Gold]]; [[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- [[Zach Lloyd]] (Nov 2026) rejects metaphors of "growing a garden or following a recipe" in favour of engineering a measured system, while keeping the word "factory" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). He names no one, but this runs against poteto's preference for a kitchen over a factory.
  - poteto goes further than preferring a kitchen (2027-01-01): their tweet calls "software factory" "a meaningless weasel word" (19:52, slide), and they say "Mute the word factory" (1:19:25) ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
