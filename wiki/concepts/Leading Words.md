---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Agent Skills]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[Tracer Bullets]]", "[[Grilling]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-06 Cooking with Codex]]", "[[Gabriel Chua]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[Paul Bakaus]]", "[[Impeccable]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, prompt-engineering]
aliases: [Leading Word, Leitwort, leading-word technique]
---

A leading word is a short term that already carries a lot of meaning from the model's pretraining (for example "vertical slice", "tracer bullets", "fog of war", "grill") and that a skill or prompt repeats so the agent picks it up, thinks with it and changes its behavior. [[Matt Pocock]] calls it the main steering technique for [[Agent Skills]] ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).

## Explanation

- Mechanism (June 2026 talk): the word goes into the skill text; the agent repeats it back to itself in its thinking tokens and in its output to you; the repetition re-emphasizes the behavior the word names and changes what the agent does. Slide: "Leading Word -> Reasoning Tokens -> Changes Behavior" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- It fixes "the agent doesn't do what I want" when you thought the skill was clear ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Check it in the traces: if the skill says "vertical slice", the reasoning should say "we're going to do this as a thin vertical slice". If the agent still misbehaves, make the words "more consistent, more powerful" and look for others; agents are good at suggesting candidates ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- In the `writing-for-agents` reference (snapshot 2026-11-27), a leading word is "a compact concept already living in the model's pretraining that the agent thinks with while running the document"; it is repeated "as a token, never as a sentence", builds up a distributed definition, and should be front-loaded in context pointers, where it does its triggering work. Writers should hunt for restated triads and long pointers that could collapse into one word: "fewer tokens, and a sharper hook for the agent to hang its thinking on" ([[2026-11-27 Matt Pocock Skills Repository]]).
- The same reference says negation makes the banned behavior more available, so prompt the positive ([[2026-11-27 Matt Pocock Skills Repository]]). The talk's example does this: "vertical slice" in place of "don't code layer by layer" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- A distinct leading word you actually type in prompts is also a reason to split off a model-invoked skill that it triggers ([[2026-11-27 Matt Pocock Skills Repository]]).

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-12-36.jpg]]

## Examples

- "Vertical slice" against layer-by-layer coding (database, schemas, API, front end), which triggers the agent's priors from development terminology ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). See [[Tracer Bullets]].
- "TDD", "tautological", "grill", "verification", "gardening": [[poteto]] and Pocock's examples of single words that change behavior more than a paragraph ([[2026-10-13 Michelin Kitchen Not Software Factory]]). See [[Grilling]] and [[Test-Driven Development]].
- `writing-fragments` (beta) treats a leading word as the most valuable fragment a writing session can produce ([[2026-11-27 Matt Pocock Skills Repository]]).

- Design adjectives as leading words ([[Paul Bakaus]], July 2026): [[Impeccable]] commands such as bolder, quieter, distill and harden are words the model already knows, each infused with a project-specific meaning in a file the skill loads; bolder resolves to "hierarchy, scale, decisive type" rather than gradients, glass and neon. Bakaus credits Pocock for the term: "an adjective is a [Leitwort]". His caveat: "an adjective with nothing behind [it] is just a nicer prompt" ([[2026-09-10 Design at the Speed of Adjectives]]).

## Related Ideas

- [[Prompt Engineering]]: words as compressed intent ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Context Engineering]]: leading words cut tokens while sharpening behavior, part of keeping `SKILL.md` small ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Inference: the name likely comes from *Leitwort*, a literary-theory term for a repeated key word in a text; the talk's caption reads "light vert, if you like literary theory" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).

## Open Questions

- No source in the wiki measures the effect; the evidence is practitioners reading reasoning traces. A with/without run (see [[Skill Evals]]) would test it.
- [[Gabriel Chua]] ([[OpenAI]], June 2026) says the "magic phrase" kind of prompt engineering is over for reasoning models and that clear instructions and context matter instead ([[2026-10-06 Cooking with Codex]]). Whether leading words count as magic phrases or as clear, compressed context is not settled by either source. See [[Prompt Engineering#Open Questions]].
- Bakaus's caveat ("an adjective with nothing behind [it] is just a nicer prompt") suggests a middle reading: the word steers only when a file defines what it means, which makes it compressed context rather than a magic phrase ([[2026-09-10 Design at the Speed of Adjectives]]). Inference: this does not settle whether the bare word or the definition does the work.
