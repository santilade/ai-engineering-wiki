---
type: entity
created: 2026-12-06
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/humanlayer-show-me-skill]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]", "[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]", "[[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[Factory AI]]", "[[Context Compaction]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-08-12 show-me Skill Post]]", "[[Dark Factory]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Phase Boundaries]]", "[[Matt Pocock]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[Agentic Control Loops]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Research Plan Implement]]", "[[Loop Engineering]]", "[[2026-12-07 One Rule One Throwaway Skill]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, context-engineering]
aliases: [Human Layer]
---

HumanLayer is the company that [[Dex Horthy]] co-founded and led as CEO, described by them as "the multiplayer coding agent workspace". It became part of [[Factory AI|Factory]] about a week before the talk "12-factor factories and the war on slop", given at AI Engineer Code Summit around 12 Nov 2026 and published 23 Nov 2026; Inference: so the move was in early November 2026 ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Details

- Joined Factory; the talk gives no terms and no date beyond "about a week ago" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). Gabriel Orlanski's post of 12 Nov 2026 already names Dex Horthy "at HumanLayer (now Factory)" ([[2026-11-12 Slop Is Moving Up the Stack]]).
- In August 2025 HumanLayer described "frequent intentional compaction" for coding agents: a research-plan-implement workflow built around context, with window use kept at 40-60% and progress written to a markdown file between phases ([[2026-11-30 Context Engineering Research]]). See [[Context Compaction]].
- Ran a fully lights-off factory from July 2025 (people read only specs and tickets). By about the third issue that the agents could not solve, in November 2025, the team rewrote from scratch; a co-founder worked 2 weeks by hand ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]). See [[Dark Factory]].
- The essay calls HumanLayer an "agentic IDE and collaboration platform", free for teams up to 3, that aims at "better verifiers for software maintainability"; the later talk calls it "the multiplayer coding agent workspace" ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]; [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Matt Pocock]] attributes the smart zone and dumb zone idea to [[Dex Horthy]], "who runs a company called HumanLayer" (April 2026) ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Phase Boundaries]].
- Publishes the `show-me` skill in `humanlayer/skills` ([[2026-08-12 show-me Skill Post]]).
- [[Matt Pocock]] names the HumanLayer skills repo as the home of `show-me`, the model for his PR summaries (September 2026) ([[2026-09-26 Fixing the PR Bottleneck]]).
- [[Laurie Voss]] (October 2026) cites the HumanLayer reversal on reading code ("I was wrong. Please, please read the code.", [[Dex Horthy]]) as evidence that taking humans out of review backfires ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- [[Kyle Mistele]], a co-founder, presented HumanLayer's loop practice at World's Fair (July 2026): a daily GitHub Actions loop migrates the oRPC API to Effect one procedure at a time, with an ast-grep sensor, hand-written golden patterns, a versioned feedback file, `/iterate` PR comments and at most one open PR per loop; the actuator step runs `npx @humanlayer/cli@latest codelayer`. HumanLayer was hiring in San Francisco and pitching to teams on mission-critical systems (([[2026-07-25 Loop Engineering from First Principles]])). See [[Agentic Control Loops]].
- Publishes the `design-control-loop` skill in `humanlayer/skills` ([[2026-07-25 Loop Engineering from First Principles]]).
- Its research-plan-implement workflow is presented as a general pattern by Kilo Code's Brendan O'Leary (April 2026), with [[Dex Horthy]] quoted on the slides ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Research Plan Implement]].
- Its open-sourced repository pairs a permanent `effect-program-design` skill (the end state) with a throwaway `migrate-orpc-to-effect` skill ("Migrate a single oRPC procedure ... one at a time"), the pattern Justin Poehnelt recommends for migrations ([[2026-12-07 One Rule One Throwaway Skill]]).

## Relationships

- [[Dex Horthy]]: co-founder and former CEO.
- [[Factory AI]]: the company it is now part of.
- [[Kyle Mistele]]: co-founder ([[2026-07-25 Loop Engineering from First Principles]]).
- See also: [[Loop Engineering]].

## Open Questions

- Partly answered: the exact date of the move to Factory is not stated. The talk was given on the day of Orlanski's 12 Nov 2026 post and published 23 Nov 2026, so "about a week ago" points to early November 2026 ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
  - Partly answered (2027-01-01): the move happened no later than 12 Nov 2026, when Orlanski's post already says "HumanLayer (now Factory)" ([[2026-11-12 Slop Is Moving Up the Stack]]). Inference: the 12-factor talk, given "about a week" after the move, is therefore no later than about 19 Nov 2026.
