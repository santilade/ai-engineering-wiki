---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-02-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-03-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-04-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-05-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-07-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-08-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-12-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-15-00.jpg]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Agent Skills]]", "[[Leading Words]]", "[[Progressive Disclosure]]", "[[Skill Evals]]", "[[Superpowers]]", "[[Skill Libraries Compared]]", "[[Grilling]]", "[[Tracer Bullets]]", "[[Phase Boundaries]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Ubiquitous Language]]", "[[Architecture Decision Records]]", "[[Human-in-the-Loop]]", "[[Deep Modules]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Philipp Schmid]]", "[[2026-09-10 Design at the Speed of Adjectives]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, prompt-engineering, context-engineering]
aliases: [Building Great Agent Skills, The Missing Manual, How To Write Great Skills, Skill Hell]
---

A 21-minute recorded talk by [[Matt Pocock]] for the AI Engineer World's Fair (San Francisco), which he could not attend in person; posted 29 Jun 2026. Slide title "The Missing Manual: How To Write Great Skills". Against "skill hell" (many freely available skills and no way to tell good from bad), he gives a four-part checklist for writing and auditing [[Agent Skills]]: **trigger**, **structure**, **steering**, **pruning**, and announces a `writing-great-skills` skill in [[Matt Pocock Skills]] that encodes it ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). Video: https://www.youtube.com/watch?v=UNzCG3lw6O0

## Key Points

### Skill hell and the missing rubric

- After tutorial hell and framework hell comes "skill hell": skills are freely available to download and contribute to, but people "don't really know how the pieces all work together", can't tell a good skill from a bad one, try everything at once and don't get the results the skills promise. It holds for organizations too, which have no understanding of how to turn their operating procedures into skills an agent can run (00:28–01:28) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Pocock feels some guilt, since his repo is "one of the most popular engineering skill sets out there" (01:28) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- What is missing: "There's no shared rubric, no framework for looking at a skill and making it better" ([01:56](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=116s)) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- The checklist (02:12, slide): 1. Trigger (how the skill is invoked), 2. Structure (its internal layout), 3. Steering (how the skill gets the agent to do what you want), 4. Pruning (make it as small as possible: remove the irrelevant and the no-ops). It is encoded in the skill `writing-great-skills` (02:35); the description links `skills/productivity/writing-great-skills/SKILL.md` ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). The 2026-11-27 snapshot records its rename to `writing-for-agents` ([[2026-11-27 Matt Pocock Skills Repository]]).

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-02-34.jpg]]

### 1. Trigger: user-invoked or model-invoked

- He is often asked how his skills compare with [[Superpowers]] (slide: "mattpocock/skills vs obra/superpowers"); the answer is the difference between user-invoked and model-invoked skills (03:22) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Any skill can be invoked by the user (a slash command or however the harness does it). A model-invoked skill also puts its description in the agent's context; the agent reads it, decides to invoke the skill, and pulls the `SKILL.md` ("where the meat of the skill is") into its window. The description is a "context pointer" to another file. It is optional: drop it from the agent's context and the skill becomes user-invoked only (03:49–04:50) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- On screen (04:52): `codebase-design` is model-invoked, with the description "Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary."; `grill-me` sets `disable-model-invocation: true`, so its description shows only to the user ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Deep Modules]].
- Tip #1 (slide): "Decide if your skill is user-invoked or model-invoked" (05:14) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- The two costs (05:14–06:06) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]):
  - Model-invoked skills add **context load**: each description costs tokens on every request and is one more thing for the agent to think about; a hundred model-invoked skills means a hundred descriptions in context.
  - User-invoked skills add **cognitive load** on the user: "the more skill you require from the pilot".
- Superpowers is "primarily model invoked skills. It gives the agent superpowers"; Pocock prefers "to be in full control": small context load, more cognitive load on him, so he has to know the skills deeply (06:06) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Why he prefers user invocation: a model-invoked skill carries "a cost in unpredictability", because the model may not follow a context pointer "even if it's absolutely perfect for the task". That unpredictability makes people "eval their skills to make sure they're being called at the right time, which is really nasty and it's a problem I prefer to avoid" ([06:32](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=392s)–07:06). Both kinds have costs, "so it's not an easy decision" ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Skill Evals]].

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-03-22.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-04-52.jpg]]

### 2. Structure: steps and reference, and a minimal SKILL.md

- Two units (07:29, slide): **Steps**, "the step-by-step procedure", and **Reference**, "supporting information". A skill can be only one of them; thinking in these two units "really helps just break them down" ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Example `to-prd` (08:10, slide), which writes a product requirements document from the current context window: 1. Find relevant context, 2. Confirm test seams (with the user: "a little human in the loop checkpoint ... which I find really important"), 3. Write the PRD. Its reference: what a test seam is, and a literal markdown PRD template. To write a skill from scratch: work out the steps, then the reference those steps need, kept "in a separate little spot" ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Human-in-the-Loop]].
- Tip #3: make the main `SKILL.md` as small as possible. A skill is a description, a `SKILL.md`, and reference that branches off it; smaller skills are easier to maintain and audit, and every word shaved is tokens saved (09:00) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- The branch test: reference used in only one branch of the skill is a candidate to move out of `SKILL.md`. `to-prd` has one branch that needs both pieces of reference every time, so they stay inline. `domain-modeling` has two or three branches (update the local glossary `CONTEXT.md`, write architectural decision records, or neither), so its `CONTEXT.md` and ADR templates move to separate markdown files in the skill folder behind a context pointer ("If you need the template or if you need to update the context.md file, go to this file"), which he calls an "external reference" (09:28–11:01) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Progressive Disclosure]], [[Ubiquitous Language]], [[Architecture Decision Records]].
- Rule: "Hide branching reference material behind context pointers" ([11:29](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=689s)) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-07-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-08-10.jpg]]

### 3. Steering: leading words and legwork

- Steering fixes "the agent doesn't do what I want": you think the skill is clear and the agent doesn't do the thing. His main reason is not using **leading words**, "the kind of main thing I want you to get from this talk" (11:54) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Leading Words]].
- A leading word packs a lot of meaning into a small space (Inference: "light vert" is *Leitwort*, the literary-theory term he alludes to). Mechanism (12:36, slide "Leading Word -> Reasoning Tokens -> Changes Behavior"): you put the word in the skill; the agent repeats it to itself in its thinking tokens and in its output; the repetition re-emphasizes what you want and changes its behavior ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Example: agents code layer by layer (database, schemas, API endpoints, front end) instead of getting something small working first. Rather than "don't code layer by layer", use the leading word "vertical slice", a well-known development term that triggers the agent's priors, repeated throughout the skill (13:06–13:32) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Tracer Bullets]].
- You can tell it worked: the reasoning traces say "we're going to do this as a thin vertical slice", and implementation plans improve. Most people already use such phrases; his ask is to use them consistently and watch them appear in the thinking traces. If the agent still misbehaves, make the leading words "more consistent, more powerful", and look for others: "English is a pretty wide API"; agents are good at suggesting candidates ([14:02](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=842s)–14:34) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Failure Mode #2 (slide, 15:00): "The agent didn't do enough legwork" on a step, such as asking clarifying questions or exploring the codebase ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Plan mode is the classic case: it has two steps, ask clarifying questions and create a plan, and in "every single implementation of plan mode I've tried" the questioning step gets too little legwork, because the agent sees its goal is the plan and "eagerly creates the plan" (15:00–15:28) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Grilling]].
- His fix: split the phases into separate skills, `grill-with-docs` (the questioning phase) and then `to-prd`, so "the agent only sees one step at a time". Hiding the future goal and steps increases legwork on the current one; it is not always necessary, but where you want more legwork "there's no technique like it" ([15:55](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=955s)–16:25) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]). See [[Phase Boundaries]].

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-12-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual/00-15-00.jpg]]

### 4. Pruning: duplication, sediment, no-ops

- Massive skills are usually a symptom of another failure mode (16:48) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]):
  - **Duplication**: give every part a single source of truth; don't repeat a piece of reference (the PRD template, what a test seam is) or a step in several places, even across reference files (17:13).
  - **Sediment**: when many people contribute to a shared markdown file, each adds and nobody dares delete or change others' text, so irrelevant and badly placed material piles up. Fix structure first: keep only what is relevant to all branches, move the rest into its branch, and "kill it dead" if stale (17:38–18:05).
  - **No-ops**, "really common when an agent writes your skills": text that appears to do something but does not change behavior. Example: a paragraph in an implement skill telling the agent to write long detailed commit messages; delete it and the agent would probably still write one (18:30).
- How his skills stay small: "deletion tests", compacting into leading words, nothing irrelevant, no sediment ([18:30](https://www.youtube.com/watch?v=UNzCG3lw6O0&t=1110s)) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- Recap (19:08): check the trigger fires at the right times and whether it imposes context or cognitive load; structure into steps and reference, with single-branch material outside `SKILL.md`; steer with leading words visible in the reasoning traces and decide whether to split a skill to hide the next phase; prune sediment, crud and especially no-ops ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).
- He suggests running `writing-great-skills` over community-authored skills to check that skills you pull in are any good (19:55) ([[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]).

## Entities

- [[Matt Pocock]]: speaker; author of [[Matt Pocock Skills]]; newsletter at aihero.dev; was planning an "AI coding crash course".
- [[Superpowers]] (obra/superpowers): his foil for model-invoked skills.
- Skills named: `codebase-design`, `grill-me`, `to-prd`, `domain-modeling`, `grill-with-docs`, `writing-great-skills` ([[Matt Pocock Skills]]).

## Concepts

- [[Agent Skills]]: the four-part checklist.
- [[Leading Words]]: the main steering technique.
- [[Progressive Disclosure]]: branching reference behind context pointers.
- [[Skill Evals]]: trigger evals as a cost he avoids with user invocation.
- [[Grilling]] and [[Phase Boundaries]]: splitting plan mode into `grill-with-docs` and `to-prd` for legwork.
- [[Tracer Bullets]]: "vertical slice" as the leading-word example.
- [[Context Engineering]] and [[Prompt Engineering]]: context load versus cognitive load; words as levers.
- [[Ubiquitous Language]] and [[Architecture Decision Records]]: the two branches of `domain-modeling`.
- [[Skill Libraries Compared]]: user-invoked Pocock versus model-invoked Superpowers.

## Notable Quotes

- "There's no shared rubric, no framework for looking at a skill and making it better." (01:56)
- "The more skill you require from the pilot." (05:39, on user-invoked skills)
- "This unpredictability leaves people to need to eval their skills to make sure they're being called at the right time, which is really nasty and it's a problem I prefer to avoid." (07:06)
- "Hide branching reference material behind context pointers." (11:29)
- "English is a pretty wide API." (14:34)
- "We have step one and step two, but the agent only sees one step at a time." (15:55)

## Transcript Corrections

- 00:00 "Air Engineer World's Fair" → "AI Engineer World's Fair" (channel metadata, context)
- 03:22 "superpowers" → Superpowers, obra/superpowers (slide)
- 04:52 "code base design" → `codebase-design`; "grill me" → `grill-me` (on-screen tabs)
- 06:06 "Matt Percot skills" → "Matt Pocock skills" (slide "mattpocock/skills", title card "Matt Pocock")
- 07:42, 09:28, 09:56, 15:55 "2 PRD", "2PRD" → `to-prd` (wiki page Matt Pocock Skills: the to-prd to to-spec rename; context)
- 10:27, 11:01 "context.md" → `CONTEXT.md` (wiki pages Ubiquitous Language and Matt Pocock Skills)
- 15:55 "grill with docs" → `grill-with-docs` (on-screen tab, wiki page Grilling)
- 12:22 "light vert" → "Leitwort" (context: "if you like literary theory"; Inference, probable)
- 19:55 "my papago skills" → "my Matt Pocock skills" (context; Inference, probable)
- 02:35, 19:55 "writing great skills" → `writing-great-skills` (description link)

## Open Questions

- Trigger evals: Pocock calls evaluating whether model-invoked skills fire "really nasty" and avoids the problem with user invocation, while [[Addy Osmani Agent Skills]] gates CI on trigger evals and [[Nick Nisi]] says to A/B test every skill ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). The two positions cover different things: Pocock talks about routing, Nisi about whether a skill helps once loaded. Two weeks later [[Philipp Schmid]] agreed user-invoked skills are underrated for the agents developers use, but said model invocation is "the only option available for production agents", where trigger failures cause over half of skill failures, so trigger evals cannot be designed away there ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals#Open Questions]].
- Splitting for legwork: here splitting a sequence is the strong fix ("there's no technique like it"); the later `writing-for-agents` reference says to sharpen a step's completion criterion first and split by sequence only when the cut earns it ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: the advice was refined between June and November 2026, not reversed.
- Superpowers as "primarily model invoked": the wiki has no primary snapshot of Superpowers; other sources record only its `SessionStart`-hook router ([[Superpowers]]).
