---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[2026-08-20 The Era of Compound Engineering]]", "[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[Self-Improvement Loop]]", "[[Taste]]", "[[Human-in-the-Loop]]", "[[Grilling]]", "[[Token Efficiency]]", "[[Memory Engineering]]", "[[Agent Skills]]", "[[Dark Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Software Factory]]", "[[Long-Running Agents]]", "[[Theory of Constraints]]", "[[Issue Triage]]"]
supersedes: []
superseded_by: []
tags: [software-factories, compound-engineering, workflow, knowledge-capture]
aliases: [Compounding Engineering, Compound Engineering Plugin, ce-plugin]
---

Compound engineering is Kieran Klaassen's (Every, Cora) method for agent-driven development in which every unit of work leaves the system better at the next one: half of the time goes to building the feature and half to codifying what was learned, so that "the next feature should be easier to build because you ship this one" ([[2026-08-20 The Era of Compound Engineering]]). The term is associated with Every; the workbook notes that Dan Shipper's Every column uses it ([[2026-10-13 Modern AI Engineering Workbook]]).

## Explanation

- The loop: brainstorm → plan → work → review → polish → compound → repeat. The human's brain is "on" at both ends (deciding the problem at the start, raising the bar at the end) and the middle runs autonomously for hours ("the human AI sandwich") ([[2026-08-20 The Era of Compound Engineering]]).
- Four pillars: extract, don't repeat ("made the same call twice? You failed the first"); the middle runs without you; document the thinking, not the code; always at least 50% extraction ([[2026-08-20 The Era of Compound Engineering]]).
- Knowledge lives in the repo as solution documents rather than an ever-growing CLAUDE.md; Klaassen claims this saves tokens in the long run, because stored answers remove correction, review and research passes (no measurements given) ([[2026-08-20 The Era of Compound Engineering]]).
- The premise: "Implementation is getting cheap. Judgment isn't." What compounds is judgment and taste, captured so later agents start from them ([[2026-08-20 The Era of Compound Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-16-34.jpg]]

## Examples

- The open-source compound engineering plugin (Codex, Claude Code, Cursor and others): `/ce-ideate` (argue what to build from the backlog and strategy), `/ce-doc-review` (sharp questions on a document), `/ce-brainstorm` (few, well-chosen questions), `/lfg` (hours of plan, work, review, test, PR with before/after video), `/ce-polish` (raise the bar on the running product) and `/ce-compound` (store the lesson) ([[2026-08-20 The Era of Compound Engineering]]).
- A polish pass found a logo mark shown twice; the fix was a stored rule ("only ever one mark") rather than a one-off edit ([[2026-08-20 The Era of Compound Engineering]]).

## Related Ideas

- [[Retrospective Loop]] and [[Encode Lessons in Structure]]: the same move of routing each correction to a durable home; compound engineering budgets half of all time for it.
- [[Self-Improvement Loop]], [[Memory Engineering]]: solution documents as repository memory.
- [[Taste]] and [[Human-in-the-Loop]]: where the human stays.
- [[Dark Factory]]: Klaassen positions compound engineering against "dark factory" hype; the workbook separates the two terms ([[2026-10-13 Modern AI Engineering Workbook]]).

## Open Questions

- Token savings and plugin adoption are self-reported, without numbers ([[2026-08-20 The Era of Compound Engineering]]).
- How many clarifying questions to ask: few (Klaassen) or one at a time until shared understanding ([[Grilling]]).
