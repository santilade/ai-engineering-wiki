---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-49-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-44-10.jpg]]"]
related: ["[[2026-09-10 Design at the Speed of Adjectives]]", "[[Paul Bakaus]]", "[[Agent Skills]]", "[[Leading Words]]", "[[AI Slop]]", "[[Taste]]", "[[Human-in-the-Loop]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Forced Divergence]]", "[[Skill Evals]]", "[[Deterministic Agent Guardrails]]", "[[Harness Engineering]]", "[[Generator-Evaluator Loop]]"]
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

## Internals (June 2026 workshop)

Bakaus calls Impeccable "bionic": scripts run inline at set points, with prose around them ([[2026-09-21 The Dark Arts of Skill Engineering]]).

- Origin: a single `normalize` skill that brought Claude's designs back to the design system of an enterprise app he was building, grown from [[Anthropic]]'s frontend-design skill ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- One skill, routed internally: `impeccable critique`, `impeccable polish` and other sub-commands each load their own `.md` file, and the brief decides whether rules for the **brand** register (landing pages) or the **product** register (app UI) load ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Critique: two sub-agents blind to each other, an LLM design director and a deterministic design linter (contrast, font count, edge spacing) with browser evidence, synthesized by the main thread. In Codex, which spawns sub-agents only on the user's request, it asks once or reports "Assessment independence: degraded" ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Generator-Evaluator Loop]].
- Divergence: "name your top 3 fonts, now discard all three" in `brand.md`, and `palette.mjs`, which seeds a palette from 100+ hand-picked primary colors ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Forced Divergence]].
- Memory: critiques are saved in a git-ignored `.impeccable` folder at the repo root, so later commands in new sessions see past critiques and the user's rejections ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- `context.mjs` runs on every call: it merges `PRODUCT.md` (audience, goals) and `DESIGN.md` into the session, returns structured JSON with next steps when they are missing, and offers self-updates ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Design hooks for Claude Code, Cursor, Codex and GitHub Copilot: `PostToolUse` findings after each edit, and a `PreToolUse` write gate that denies the edit in Cursor, where Composer ignored post-hoc findings; ignore rules per file and within a CSS rule ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Deterministic Agent Guardrails]].
- Live mode: a poller script and a snippet in the dev server connect the in-app browser to the chat; the user picks an element and gets three variants to cycle, accept or discard, without MCP ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Builds per harness and per model (`transformers/*`, `build.js`): a substitution variable picks the ask-user tool, XML blocks add per-model "overfitting avoidance rules", and a `codex.md` gives GPT models eight gates to pass and log. Its own installer CLI replaces `npx skills`, which cannot install per-harness builds ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Testing: end-to-end tests in the repo (LLM-driven and Playwright) plus a private eval harness with per-line ablation ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Skill Evals]].
- Licensed Apache 2.0 ([[2026-09-21 The Dark Arts of Skill Engineering]]).

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-49-22.jpg]]

## Relationships

- Example of [[Agent Skills]] built on [[Leading Words]]: each command word is defined in a file the skill loads ([[2026-09-10 Design at the Speed of Adjectives]]).
- Aimed at [[AI Slop]] in visual design ("Claude beige", purple gradients) ([[2026-09-10 Design at the Speed of Adjectives]]).

## Open Questions

- No eval of the skill is shown; the evidence is one side-by-side demo. See [[Skill Evals]].
- Evals, answered in part (2026-12-30): Bakaus describes a private eval harness (20 niches, GPT-5.5, Opus and Sonnet, 5 to 10 runs per release, comparison against the frontend-design skill, per-line ablation) but shows no results ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- The workshop says the old version of Impeccable in the demo repo did not spawn sub-agents in Cursor with Composer, so the two-sub-agent critique was not shown live ([[2026-09-21 The Dark Arts of Skill Engineering]]).
