---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-20-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-04-44.jpg]]"]
related: ["[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Paul Bakaus]]", "[[Impeccable]]", "[[AI Slop]]", "[[Agent Skills]]", "[[Taste]]", "[[Prompt Engineering]]", "[[2026-09-10 Design at the Speed of Adjectives]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, design, ai-slop]
aliases: [Anti-Attractor, Force Divergence, Shave the Safe Picks, Divergence Seeding, Escape the Average]
---

Forced divergence is [[Paul Bakaus]]'s name for techniques that push a model away from its most likely output, the median that makes AI design look the same everywhere. A ban does not do it: it only moves the model to the next cluster. Divergence needs an "anti-attractor", an input the model could not have predicted ([[2026-09-21 The Dark Arts of Skill Engineering]]).

## Explanation

- The problem: "The median is the model's gravity. Even 250 lines of real taste can't out-write it." Named bans (the original frontend-design skill: never Inter, Roboto, Arial, purple gradients, Space Grotesk) over-apply and relocate the model: ban Inter and it reaches for the next nearest font in latent space, so "slop is a moving target" ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[AI Slop]].
- The anti-attractor is "a random seed of sorts" that comes from the user or from a script, "something that is completely unexpected to the model" ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Three techniques, cheapest first; "Each one makes the average harder to fall back into" ([[2026-09-21 The Dark Arts of Skill Engineering]]):
  1. **Shave the safe picks**: "name your top 3 fonts, now discard all three". Removing the top predictions lands further out in latent space, but convergence returns after a while.
  2. **Generate many, rank for novelty**: write about 50 ideas, then a blind sub-agent keeps the 5 most distinct. The ranker must be a sub-agent, since it carries none of the session's prior context and can reorder freely.
  3. **Seed from outside the model**: a script hands the model a starting point it never starts from, for example `node palette.mjs --from 8f2a`, which picks one of 100+ hand-chosen primary colors to build a palette around. The user can still reject the proposal; the seed only turns the work in a new direction.

![[raw/assets/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g/00-20-24.jpg]]

## Examples

- [[Impeccable]] uses the first technique in `reference/brand.md` and the third in `palette.mjs`, so the same brief can produce very different designs: "I didn't want to have the whole internet look like everything else" ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Radiant Shaders, Bakaus's shader library of about a hundred shaders: asked for new shader ideas, the model repeated itself. He seeded it with celebrities ("what would Rihanna look like as a shader?"), generated many ideas and had a sub-agent rank them ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- The talk's starter skill ships `scripts/seed.mjs`, "the entropy half of 'force divergence'", and `/spellbook diverge` bans the monoculture (Inter plus warm cream), seeds entropy and proposes three different redesigns ([[2026-09-21 The Dark Arts of Skill Engineering]]).

## Related Ideas

- [[AI Slop]]: divergence is Bakaus's answer to design slop, where bans and rubrics only move the tell.
- [[Multi-Agent Systems]]: the novelty ranker relies on a fresh context, the same reason other sources give for clean-context verifiers.
- [[Taste]]: Inference: a seed breaks sameness but does not choose well; Bakaus keeps the human as the judge of taste ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- [[Prompt Engineering]]: the first technique is a pure prompt; the other two move the decision out of the prompt.
- See also: [[2026-09-10 Design at the Speed of Adjectives]].

## Open Questions

- No measurement is shown of how far each technique moves outputs or how long "shave the safe picks" holds before convergence returns ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Spoken vs slide numbers: 100 shader ideas ranked (speech) against about 50 ideas with 5 kept (slide) ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Bans still in use elsewhere: [[Anthropic]]'s May 2026 evaluator rubric and few-shot examples target "purple gradients, general kind of AI slop type aesthetics" ([[2026-05-18 Build Agents That Run for Hours]]); Bakaus argues bans relocate rather than remove the tell. Inference: a rubric grades the result, so it may avoid the relocation problem a ban in the generator's prompt has.
