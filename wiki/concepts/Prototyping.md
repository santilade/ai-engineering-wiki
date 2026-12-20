---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]"]
related: ["[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Grilling]]", "[[Wayfinding]]", "[[Phase Boundaries]]", "[[Spec-Driven Development]]", "[[Feedback Loops]]", "[[Addy Osmani Agent Skills]]", "[[Tool Engineering]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[Spec Frameworks Compared]]", "[[12-Factor Factories]]", "[[2026-08-12 show-me Skill Post]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, software-design]
aliases: [throwaway prototype, prototype skill]
---

Throwaway code written to answer one design question by running something, instead of debating it in prose ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-26 pstack Repository Snapshot]]). [[Matt Pocock Skills]] and [[pstack]] both have a prototype step; pstack uses prototypes in place of a written plan ([[2026-11-26 pstack Repository Snapshot]]).

## Explanation

### Pocock's prototype skill

- Two branches ([[2026-11-27 Matt Pocock Skills Repository]]):
  - A logic or state question: one self-contained, shareable HTML file with a pure, liftable logic module, free-play buttons and guided walkthrough tabs, written for non-developers.
  - A UI question: three (at most five) structurally different variants on one route, selected with `?variant=` and a floating switcher hidden in production.
- Rules: throwaway and clearly marked, trivial to run, no persistence by default, no polish (no tests), and surface the state after every action ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Prefer variants inside an existing page, because "an empty route hides design problems" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Capture: fold the validated decision into real code; commit the prototype to a throwaway branch off main as a primary source, with a pointer to it from the implementation issue ([[2026-11-27 Matt Pocock Skills Repository]]).
- In the main flow the prototype is a detour from grilling, bridged by `/handoff` in both directions ([[2026-11-27 Matt Pocock Skills Repository]]).

### pstack's prototype playbook

- Throwaway sketches in a scratch directory, variants behind one switcher, a decision from screenshots or observed timing; the one playbook where speed beats polish ([[2026-11-26 pstack Repository Snapshot]]).
- On pstack's design ladder, a prototype is the tool for "a question you can answer by running something" ([[2026-11-26 pstack Repository Snapshot]]).
- pstack plans "through code": prototypes answer open questions first, and the written plan comes last ([[2026-11-26 pstack Repository Snapshot]]).

## Examples

- [[Wayfinding]] has a prototype ticket type, resolved with a human in the loop ([[2026-11-27 Matt Pocock Skills Repository]]).
- Anthropic's tool-writing guide uses Claude Code to prototype agent tools before evaluating them ([[2025-09-11 Writing Effective Tools for Agents]]).
- [[Addy Osmani Agent Skills]]' adoption guide lists skipping `/spec` for a prototype as a greenfield anti-pattern ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Related Ideas

- [[Spec-Driven Development]]: pstack's "the best spec is code" view uses prototypes where others write specs ([[2026-11-26 pstack Repository Snapshot]]).
- [[Grilling]]: Pocock's prototype answers a question that grilling cannot settle by talk ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Feedback Loops]]: "surface the state after every action" gives fast feedback to the human ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Phase Boundaries]]: the handoff around a prototype detour ([[2026-11-27 Matt Pocock Skills Repository]]).

## Open Questions

- Does a prototype need a spec? agent-skills treats skipping `/spec` for a prototype as an anti-pattern ([[2026-11-23 Addy Osmani Agent Skills Repo]]), while pstack uses prototypes instead of specs ([[2026-11-26 pstack Repository Snapshot]]). Inference: the two may mean different things by prototype (a first product version versus a throwaway experiment).
