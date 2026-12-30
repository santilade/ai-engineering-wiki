---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]"]
related: ["[[2026-07-06 Field Guide to Fable]]", "[[Thariq Shihipar]]", "[[Fable]]", "[[Capability Overhang]]", "[[Grilling]]", "[[Prototyping]]", "[[Decision Log]]", "[[Code Explainers]]", "[[Wayfinding]]", "[[Spec-Driven Development]]", "[[Human-in-the-Loop]]", "[[Theory of Constraints]]", "[[Cognitive Debt]]"]
supersedes: []
superseded_by: []
tags: [software-factories, planning, coding-agents, prompting]
aliases: [Unknown Matrix, The Unknown Matrix, Map Is Not the Territory, The Map Is Not the Territory, Blind Spot Pass, Unknown Unknowns, Implementation Notes, implementation-notes.md]
---

[[Thariq Shihipar]]'s method for working with a capable agent such as [[Fable]]: before and during a run, surface the decisions your plan has not specified ("unknowns"), using the model itself, because a model that covers a lot of ground will hit many of them ([[2026-07-06 Field Guide to Fable]]).

## Explanation

- **The map is not the territory.** The plan, prompt and spec in your head are the map; the codebase, the real world and its constraints are the territory. "Whenever Claude runs into something in the territory that's not in the map, I call that an unknown": a decision point you have not specified ([[2026-07-06 Field Guide to Fable]]).
- "Fable is bottlenecked by my ability to match the map and the territory — to find my unknowns" (slide). It is one of the first models where he must do this first, because "it's going to traverse such a large area" ([[2026-07-06 Field Guide to Fable]]).
- **The Unknown Matrix**: known knowns (what you want; what goes in the prompt), known unknowns (what you know you have not figured out), unknown knowns (too obvious to write down, but you would "know it when I see it"), unknown unknowns (what, if you knew it, "could change how I prompt Claude") ([[2026-07-06 Field Guide to Fable]]).

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-09-16.jpg]]

## Examples

Shihipar's techniques, each with a prompt on a slide ([[2026-07-06 Field Guide to Fable]]):

- **Blind spot pass** (unknown unknowns): "Can you do a blind spot pass to help me figure out my relevant unknown unknowns and help me prompt better?" The model reads the relevant module, git history or Slack if told where context lives. It also teaches new fields (his example: color grading).
- **Brainstorms and prototypes** (unknown knowns): "Make me an HTML page with 4 wildly different design directions so I can react to them." See [[Prototyping]].
- **Interviews**: have Claude interview you, with context such as "prioritize questions that would change the architecture". See [[Grilling]].
- **References**: "One of the best ways to give Claude a map is to give it another map": point at existing code (a Rust crate whose backoff semantics to reimplement in TypeScript) or an HTML mock-up for a React component.
- **Implementation notes** (unknowns met during the run): "Keep an implementation-notes.md file. If you hit an edge case that forces you to deviate from the plan, pick the conservative option, log it under 'Deviations,' and keep going." See [[Decision Log]].
- **Quizzes** (after the run): an HTML report on the change with "a quiz at the bottom on the changes that I must pass", so you can represent the work in a PR. See [[Code Explainers]].

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-10-12.jpg]]

## Related Ideas

- [[Wayfinding]]: Matt Pocock's map of decision tickets with a "Not yet specified" fog section is a multi-session version of the same idea, mapping open decisions before work ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: Shihipar's version is lighter, done within one task through prompts.
- [[Spec-Driven Development]]: the spec is the map; references and interviews are ways to fill it (Inference).
- [[Theory of Constraints]]: Shihipar puts the bottleneck on the human's map-matching, not the model ([[2026-07-06 Field Guide to Fable]]).
- [[Human-in-the-Loop]] and [[Cognitive Debt]]: the quiz keeps the human "really in the loop" ([[2026-07-06 Field Guide to Fable]]), the same gate [[Geoffrey Litt]] uses against cognitive debt ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Capability Overhang]]: Part 1 of the same talk; this is "unhobbling yourself" ([[2026-07-06 Field Guide to Fable]]).
