---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-00-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-01-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-02-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-02-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-04-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-05-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-06-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-07-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-13-26.jpg]]"]
related: ["[[Paul Bakaus]]", "[[Impeccable]]", "[[Leading Words]]", "[[Agent Skills]]", "[[AI Slop]]", "[[Taste]]", "[[Human-in-the-Loop]]", "[[Matt Pocock]]", "[[Prompt Engineering]]", "[[Product Engineer]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[2026-10-06 Cooking with Codex]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-04-17 State of the Claw]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[Forced Divergence]]"]
supersedes: []
superseded_by: []
tags: [software-factories, design, agent-skills, ai-slop, taste]
aliases: [Design at the Speed of Adjectives, Paul Bakaus Impeccable Talk]
---

A 16-minute talk by [[Paul Bakaus]] (Renaissance Geek, Inc.) in the AI Designers/Design Engineers track of the AI Engineer World's Fair (1 Jul 2026; posted 10 Sep 2026) on how he built [[Impeccable]], a design skill that rides on a coding harness. His argument: you cannot one-shot design, pixel-level direct manipulation is too low a level and "design this for me" prompts are too high, and the missing middle is steering the agent with design adjectives and verbs (bolder, quieter, distill, polish, harden) each loaded with a defined meaning; so Impeccable will never get an automatic mode ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). Video: https://www.youtube.com/watch?v=v42opQpCy60

## Key Points

### Cold open: same prompt, with and without the skill

- [[Impeccable]] is "a design skill that turns your coding harness into a better designer and hopefully you into a better designer"; it works across harnesses: Claude Code, GitHub Copilot, Cursor, Codex (00:20) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). The talk is about his approach to building it, not the tool itself (00:49).
- Demo on a deliberately bland landing page (a fictional product, "Lumina"): the prompt "make the workflow section bolder", once with Impeccable installed and once on the same project with GPT-5.5 on extra-high reasoning and no skill. The slide sets them side by side ("No skill · just the model" vs "With Impeccable") (01:20–02:26) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- He admits the skill's output is not perfect: its numbered section labels are "a very typical AI slop [tell]" that GPT and Claude both love and that sometimes creeps in (01:30) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). The comparison answers users who suspect a placebo effect; he leaves the verdict to the room. Inference: one demo, no measured eval.

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-02-26.jpg]]

### Roles blur, the handoff breaks

- Engineers and designers are blurring: "I've seen more people become design engineers than ever"; users tell him Impeccable "gives me this shared language of design that everybody can communicate now in" (02:46) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[Product Engineer]].
- The waterfall handoff (PM defines the what, design, critique, then engineering builds) "is just not real anymore" and is collapsing in small and large companies (03:11) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

### The missing middle between pixels and prompts

- Two worlds today: **direct manipulation** in pixel space (Figma, Webflow: margins, paddings) or **fully agentic** ("please design this for me"), which people chase because everyone else is "going crazy with loops and loopmaxxing". The middle ground is unexplored: "what is the exact level of control? How can we insert the human in the loop at the exact right time?" (03:51–04:19) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[Human-in-the-Loop]].
- Slide: a line from **Pixels** ("too low") to **Prompts** ("too high"), with a question mark in the middle: "nobody built a tool here" (04:32). His example of the wrong tool for the job is the popular tweet about centering a [div] with Opus. For most work, adjusting padding, margins and spacing directly "is actually at a elevation that's too low" (04:32–05:08) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-04-32.jpg]]

### Slop is a moving target: Claude beige

- The fully agentic output most people can spot is the purple-gradient page (slide: dark page, "Build faster with intelligent workflows"), but "there are no purple gradients anymore in most frontier models" (05:11–05:15) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- What replaced it he calls **Claude beige**: beige palettes, Instrument Serif fonts, italics. "It's not necessarily a bad design. It's just everything that comes out of Claude['s] design looks that way", and when everything looks the same you get "algorithmic unilo" [?] (05:41) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[AI Slop]].
- On the "2026 version of AI slop" page (slide: beige "Build faster with *intelligent* workflows for modern teams", caption "Nobody decided anything here"): "nobody decided anything on this page ... it's maybe competent but completely empty" (07:50) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-05-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-07-50.jpg]]

### You cannot one-shot design

- His "first hot take": "You cannot oneshot design", not now and "maybe not ever" (05:58). Slide: "~~One-shot.~~ Context-rich, multi-shot." Good design needs context (what you are building, for whom) and iteration, and design involves several people with opinions, users included: "design is messy. It's process", and wishing it away by telling an agent to solve it will not work (06:18–06:43) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- Without the language of design, you or your stakeholders get frustrated fast ("make it pop"). The questions to ask first: what is the emotional territory, what should this never feel like, what is the reference, who is the audience. No design director at the best studio would nod "got it" and walk away (06:52–07:40) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-06-18.jpg]]

### Steering with adjectives and verbs

- Thesis: a tool "that gives you just the amount of control needed to steer your agent in the right direction with adjectives and verbs" (08:16). The slide's words: bolder, quieter, distill, warmer, polish, denser, harden, sharper, calmer, overdrive, airier, lusher, clarify, grittier. Distill means simplify; harden means make the design work across the board (performance on weak devices, responsiveness) (08:26) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- Origin: watching an engineer who never touched design and a designer attempt the same task with the same model and harness, he saw "a stark difference ... based on the language that they use". Impeccable compresses that language into a skill (08:54) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- Slide example: a perfume card ("Dusk") as baseline, `/bolder`, `/quieter` and `/distill` (09:22) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-08-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-09-22.jpg]]

### What "bolder" means in your context

- Asked plainly to make something bolder, GPT or Claude "doesn't know anything about what you mean" and does what it wants: new colors, new gradients. In Impeccable, bolder is "not gradients, not glass, not neon but actually hierarchy, scale, decisive type", things that do not break your design system and raise the user's attention (09:40–10:07) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- A sentence from the file Impeccable loads for bolder: show someone your work and say AI made this bolder; "if they believe you, you failed". The agent applies the test to itself and often reflects that it did bad work (10:07) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- "An adjective is a [Leitwort]", a term he takes from [[Matt Pocock]]: words that already mean something to the model, which you infuse with the meaning for your domain, so "the right altitude really shifts" (10:07–11:34) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[Leading Words]].
- "An adjective with nothing behind [it] is just a nicer prompt": the word has many meanings in the training data, so you have to tell the agent which one you mean (13:51) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- Limits: not every problem can be solved at that altitude. Exploratory work at the start and the last polish remain; AI is not yet good enough to replace humans for "the last 5, 10, maybe even 20% of the work to get it from good to great" (11:34) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

### Map the workflow, then pick injection points

- After 20+ years building tools, he maps the target user's workflow first. Design is not linear: many stages, many people. He mapped each part and chose injection points: initialization and shaping, crafting, iterating with the verbs and adjectives, hardening and polish, and finally bringing work back into the design system with design debt cleanup (12:02–12:35) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).
- `overdrive`, a half-joke command that makes something completely over the top, "has a rabid fan base" (slide); he used it on an event-horizon shader for his library Radiant Shaders. He ships uncertain commands, tests them with the community and keeps what sticks (13:00–13:26) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]).

![[raw/assets/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge/00-13-26.jpg]]

### No auto mode; taste is not lab-grown

- His most requested feature is an automatic mode ("let Impeccable do all the work by itself"). "That's not the point. The point is to give you a way to steer what you want to end up with." An open pull request adding it will be closed: "There is no auto and there will be no auto" (14:05–14:32) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[Human-in-the-Loop]].
- Taste can be amplified ("amplified craft"): tools can sharpen it and bring more of it out. But "I really do not think it can be lab grown": taste is contextual, cultural, "it's scars", and once everybody replicates the same thing it stops counting as taste. "I'm not trying to solve taste with my tools" (14:32–15:14) ([[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]). See [[Taste]].

## Entities

- [[Paul Bakaus]] (speaker), [[Impeccable]], [[Matt Pocock]] (source of the Leitwort term).
- Passing mentions: Renaissance Geek, Inc. (his company), Microsoft (track presenter on the stream), Claude Code, GitHub Copilot, Cursor, Codex, GPT-5.5, Opus, Figma, Webflow, Instrument Serif, Radiant Shaders.

## Concepts

- [[Leading Words]], [[Agent Skills]], [[AI Slop]], [[Taste]], [[Human-in-the-Loop]], [[Prompt Engineering]], [[Product Engineer]].

## Notable Quotes

- "You cannot oneshot design." (05:58)
- "Nobody decided anything on this page ... it's maybe competent but completely empty." (07:50)
- "Not gradients, not glass, not neon but actually hierarchy, scale, decisive type." (10:07)
- "Show someone your work and say AI made this bolder. If they believe you, you failed." (10:07, from the skill file)
- "An adjective with nothing behind [it] is just a nicer prompt." (13:51)
- "There is no auto and there will be no auto." (14:32)
- "I really do not think it can be lab grown." (14:32, on taste)

## Transcript Corrections

- 00:20 "cloth code" → "Claude Code" (VOCABULARY.md, description)
- 00:20 "github, copilot" → "GitHub Copilot" (description)
- 00:20 onward "impeccable" → [[Impeccable]] (slide, description)
- 01:30 "AI slop tail" → "AI slop tell" (Inference: context)
- 01:30 "GPD55 on extra high" → "GPT-5.5 on extra high" (VOCABULARY.md, context)
- 03:51 "web flow" → "Webflow" (context)
- 03:51 "loop maxing" → "loopmaxxing" (VOCABULARY.md)
- 04:32 "centering a diff with opus" → "centering a div with Opus" (Inference: context, the CSS meme)
- 05:15 "AI slot patterns" → "AI slop patterns" (context)
- 05:41 "instrument serif" → "Instrument Serif" (description)
- 05:41 "claw design" → "Claude['s] design" (Inference: context, "Claude beige"; could also be a product name)
- 06:18 "soloreneur" → "solopreneur" (context)
- 07:40 "design dire not nods" → "design director nods" (context)
- 09:40 "boulder" → "bolder" (slide)
- 10:07 "light wart" → "Leitwort" (VOCABULARY.md "light vert", wiki page [[Leading Words]])
- 10:07 "Matt Puk" → "Matt Pocock" (wiki page)
- 12:35 "design deck cleanup" → "design debt cleanup" (description)
- 13:00 "rabbit about this" → "rabid" (slide "It has a rabid fan base")
- 13:26 "radiant shaders" → "Radiant Shaders" (context, his shader library)
- 14:32 "lab ground" → "lab grown" (speaker's own correction, description)

## Open Questions

- "algorithmic unilo" [?] (05:41): his name for the sameness of AI design output; no slide shows it.
- Purple gradients: [[Anthropic]]'s May 2026 workshop still built an evaluator rubric to stop "purple gradients, general kind of AI slop type aesthetics" ([[2026-05-18 Build Agents That Run for Hours]]); Bakaus (July 2026) says frontier models no longer produce them and slop moved to Claude beige. Not a conflict: the tell moved, which fits his "moving target". See [[AI Slop#Open Questions]].
- Can taste be trained? Bakaus says taste cannot be "lab grown", while Anthropic writes design taste into rubrics and post-training ([[2026-05-18 Build Agents That Run for Hours]]) and [[Addy Osmani]] says taste decays like any capability ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). Kept both on [[Taste#Open Questions]].
- Leading words vs magic phrases: [[Gabriel Chua]] says magic-phrase prompting is over for reasoning models ([[2026-10-06 Cooking with Codex]]). Bakaus's "an adjective with nothing behind [it] is just a nicer prompt" suggests a middle answer: a leading word works when a file defines it. See [[Leading Words#Open Questions]].
- No measurement: the with/without comparison is one prompt on one page, judged by the audience.
- How Impeccable works inside (blind critique sub-agents, divergence seeds, hooks, per-harness builds, per-line ablation) is covered by his longer workshop at the same conference ([[2026-09-21 The Dark Arts of Skill Engineering]]).
