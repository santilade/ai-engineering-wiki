---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]"]
related: ["[[2026-09-10 Design at the Speed of Adjectives]]", "[[Impeccable]]", "[[Leading Words]]", "[[Taste]]", "[[AI Slop]]", "[[Matt Pocock]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Forced Divergence]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Harness Engineering]]", "[[Human-in-the-Loop]]", "[[LLM-as-Judge]]", "[[Product Engineer]]", "[[Prompt Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, design, people]
aliases: [pbakaus]
---

Paul Bakaus (Renaissance Geek, Inc.) is a toolmaker of more than 20 years and the author of [[Impeccable]], a design skill for coding agents. He argues that design cannot be one-shot and that people should steer agents with design adjectives and verbs whose meaning a skill defines ([[2026-09-10 Design at the Speed of Adjectives]]).

## Details

- Spoke in the AI Designers/Design Engineers track of the AI Engineer World's Fair on 1 Jul 2026 (posted 10 Sep 2026) ([[2026-09-10 Design at the Speed of Adjectives]]).
- Method: when he builds a tool he maps the target user's workflow first, then picks injection points along it; for design those run from shaping through crafting, iterating, hardening and polish to design debt cleanup ([[2026-09-10 Design at the Speed of Adjectives]]).
- Positions: "You cannot oneshot design"; pixel-level direct manipulation is too low a level and prompting "design this for me" too high; AI-generated design slop moved from purple gradients to "Claude beige"; Impeccable will never get an automatic mode; taste can be amplified but not "lab grown" ([[2026-09-10 Design at the Speed of Adjectives]]).
- Ships experimental commands (for example `overdrive`) and keeps those the community takes to; also maintains a shader library, Radiant Shaders ([[2026-09-10 Design at the Speed of Adjectives]]).
- Links: https://x.com/pbakaus, https://www.paulbakaus.com/ ([[2026-09-10 Design at the Speed of Adjectives]]).

- Gave "The Dark Arts of Skill Engineering", a one-hour World's Fair workshop (demo clock Mon Jun 29; posted 21 Sep 2026) on the nine techniques inside Impeccable, from blind sub-agents to per-model builds. Thesis: "prompting is sort of like the starter level, but harness engineering is where you should end up"; a skill should be treated as an extension of the harness ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Says he once "turned the web orange": he wrote jQuery UI, whose orange default theme people did not change, which is how he reads purple gradients (Tailwind's default sample pages) and Claude beige ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Forced Divergence]].
- Runs a private eval harness that replicates Claude Code, Codex and Gemini, simulates the user with an LLM, scores with a mixture of design judges and ablation-tests every line of Impeccable ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Skill Evals]].
- Positions from the workshop Q&A: taste evals work "marginally better than random"; most skills "should probably be written by the individual users", and shared skills need far more testing across models; he rarely uses MCP because it "polluted my context many times"; there is "no industry standard for distribution yet" ([[2026-09-21 The Dark Arts of Skill Engineering]]).

## Relationships

- Author of [[Impeccable]].
- Borrows the Leitwort idea from [[Matt Pocock]] ([[Leading Words]]) ([[2026-09-10 Design at the Speed of Adjectives]]).
- See also: [[Human-in-the-Loop]], [[LLM-as-Judge]], [[Product Engineer]], [[Prompt Engineering]].
