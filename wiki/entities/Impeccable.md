---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]"]
related: ["[[2026-09-10 Design at the Speed of Adjectives]]", "[[Paul Bakaus]]", "[[Agent Skills]]", "[[Leading Words]]", "[[AI Slop]]", "[[Taste]]", "[[Human-in-the-Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, design, agent-skills]
aliases: [impeccable.style, Impeccable skill]
---

Impeccable (impeccable.style) is [[Paul Bakaus]]'s design skill that "turns your coding harness into a better designer". It rides on top of a harness rather than replacing it, works across [[Claude Code]], GitHub Copilot, [[Cursor]] and [[Codex]], and gives the user design commands (adjectives and verbs) whose project-specific meaning it defines ([[2026-09-10 Design at the Speed of Adjectives]]).

## Details

- Commands shown on a slide: bolder, quieter, distill, warmer, polish, denser, harden, sharper, calmer, overdrive, airier, lusher, clarify, grittier; invoked as `/bolder`, `/quieter`, `/distill` ([[2026-09-10 Design at the Speed of Adjectives]]).
  - distill: simplify. harden: make the design work everywhere (performance on weak devices, responsiveness). overdrive: deliberately over the top, a half-joke that "has a rabid fan base" ([[2026-09-10 Design at the Speed of Adjectives]]).
  - bolder means "not gradients, not glass, not neon but actually hierarchy, scale, decisive type", things that do not break the design system. The file loaded for bolder tells the agent: show someone your work and say AI made this bolder; "if they believe you, you failed" ([[2026-09-10 Design at the Speed of Adjectives]]).
- Built around a map of the design workflow: initialization and shaping, crafting, iterating, hardening and polish, then design-system and design-debt cleanup ([[2026-09-10 Design at the Speed of Adjectives]]).
- Demo (July 2026): "make the workflow section bolder" on a bland page, with Impeccable versus GPT-5.5 on extra-high reasoning with no skill; Bakaus says the skill's version still had AI tells such as numbered sections ([[2026-09-10 Design at the Speed of Adjectives]]).
- No automatic mode, by design: a pull request adding one was to be closed, because "the point is to give you a way to steer" ([[2026-09-10 Design at the Speed of Adjectives]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]

## Relationships

- Example of [[Agent Skills]] built on [[Leading Words]]: each command word is defined in a file the skill loads ([[2026-09-10 Design at the Speed of Adjectives]]).
- Aimed at [[AI Slop]] in visual design ("Claude beige", purple gradients) ([[2026-09-10 Design at the Speed of Adjectives]]).

## Open Questions

- No eval of the skill is shown; the evidence is one side-by-side demo. See [[Skill Evals]].
