---
type: concept
created: 2026-12-06
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/dmmulroy-anti-slop-readme]]", "[[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[Factory AI]]", "[[SlopCodeBench]]", "[[Anti-Slop Manifesto]]", "[[Forward Pressure and Back Pressure]]", "[[Software Factory]]", "[[AI Slop]]", "[[Spec-Driven Development]]", "[[One-Way and Two-Way Doors]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Decision Log]]", "[[Prototyping]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[Tracer Bullets]]", "[[Notion]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, ai-slop]
aliases: [12 Factor Factories, Twelve-Factor Factories, Expected Pain, Unified Forge, AI-Native Forge]
---

12-Factor Factories is [[Dex Horthy]]'s list of practices for the design of a [[Software Factory]], offered as the "timeless" parts under the hype, in the same way that the speaker's earlier work distilled context engineering ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Explanation

The talk (AI Engineer Code Summit, published 23 Nov 2026) announces 12 practices and says that earlier versions had about nine. The captured title slides number eight of them (1, 2, 3, 6, 7, 8, 9, 12); the rest are placed by the order of the talk, and no fifth practice is spoken ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

1. **Loops = Forward Pressure + Backpressure** (slide title). Start work automatically, and fix the easy problems before a human touches the result. See [[Forward Pressure and Back Pressure]].
2. **Know your enemy.** Unattended models do not keep codebase quality over time. Keep your understanding of the system and the code if the codebase must last. Evidence: [[SlopCodeBench]].
3. **Plan before you build**: "30 minutes up front saves hours during review" (slide). Agree on what to build and how, to lower the chance of rework. Size the plan by expected pain (below).
4. **Align visually** (number inferred). Use mockups, tables and charts, not walls of text (the speaker's "Show Me" skill).
5. (Not spoken; no slide captured.)
6. **Help Agents test their work** (slide title). Screenshots, browsers, videos, curl; the agent must be able to build, run and test the product in its environment. See [[Agent Verification]].
7. **Fight Slop with Deterministic Tools** (slide title; spoken "fight slop with lint rules"). Use anti-slop rule sets for your language. See [[Deterministic Agent Guardrails]].
8. **Slop is a Tool** (slide title). Vibe coding, prototypes, side projects and flagged experiments do not need perfect code. See [[Prototyping]].
9. **Let Models Experiment** (slide title: "PostHog, Statsig, LD, whatever"): give models a feature flagging system, so they can try things and see what performs better.
10. **Compound over time** (number inferred). Eval everything; learn from past sessions. See [[Self-Improvement Loop]] and [[Retrospective Loop]].
11. **Unify your forge** (number inferred). Keep plans, specs, prompts, designs and sessions with the code, so that the decisions behind the code can be read with it. See [[Decision Log]].
12. **You can't buy everything** (slide title). Infrastructure, harness and control plane can be bought or built; the dev environment has "no good abstraction"; verification of your code cannot be bought. See [[Harness Engineering]] and [[Agent Sandboxing]].

### Expected pain

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-10-08.jpg]]

- "expected pain = P(you'll have to change it) × how painful the change is" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Illustrative points from the slides: a 2-minute prompt, about 50% chance of rework; a 5-hour spec, about 10%; 20 hours of hand-written code, about 0%. About 80% of the expected pain goes away with the first part of the up-front effort (10:08–10:54) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Use: do not argue with the model about the colour of a button; do get database schemas right, because they are hard to change later. Where to be on the range depends on the problem and the codebase ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Inference: this is the same test as [[One-Way and Two-Way Doors]], with a probability added.

### Unified forge

- Sequence on the slide: git patches on email lists; GitHub, with centralized commits; then a period with centralized patches but plans, specs, session traces, designs and pasted model answers spread across Slack, Google Docs, Notion, Linear, GitHub and workstations; then a "centralized AI-native forge" that holds all of them ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Related Ideas

- [[Software Factory]]: the speaker's base model is the pre-AI delivery process with an agent in the build step.
- [[Spec-Driven Development]]: practice 3 gives a rule for how much spec to write.
- [[AI Slop]] and [[Anti-Slop Manifesto]]: the second half of the same talk.
- [[Factory AI]]: the vendor stack shown under practice 12.
- The earlier essay gives the planning practice in more detail: product review, system architecture, program design (types, signatures, call-stack trees, file-tree diffs) and vertical slices, with review of 100 to 200 lines per 1 to 3 slices ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]). See [[Tracer Bullets]].
- Practice 6 in sources: `dmmulroy/anti-slop` is a set of Oxlint rules (18 generic and 5 opt-in), not about 100 ESLint rules, and its README points to `cloudflare/oxlint-config` ([[2026-12-06 anti-slop Oxlint Rules README]]).

## Open Questions

- Partly answered: the transcript gives 11 practices that can be told apart, not 12. The video frames show the numbered slides 1, 2, 3, 6, 7, 8, 9 and 12; practice 5 is neither spoken nor captured ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- The rework percentages are the speaker's illustration, not measured data ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
