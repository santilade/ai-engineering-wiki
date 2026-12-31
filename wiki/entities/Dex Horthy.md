---
type: entity
created: 2026-12-06
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/software-factories/web/orlanski-slop-is-moving-up-the-stack]]", "[[raw/software-factories/web/humanlayer-show-me-skill]]", "[[raw/software-factories/web/horthy-slopcodebench-update-2026-10]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[HumanLayer]]", "[[Factory AI]]", "[[SlopCodeBench]]", "[[Anti-Slop Manifesto]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[AI Slop]]", "[[Software Factory]]", "[[Context Compaction]]", "[[Graph Engineering]]", "[[Matt Pocock Skills]]", "[[poteto]]", "[[Sampled Review]]", "[[Spec-Driven Development]]", "[[One-Way and Two-Way Doors]]", "[[Dark Factory]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Deterministic Agent Guardrails]]", "[[Feedback Loops]]", "[[OpenCode]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-08-12 show-me Skill Post]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Phase Boundaries]]", "[[Matt Pocock]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Multimodal Code Review]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Laurie Voss]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Research Plan Implement]]", "[[Context Rot]]", "[[Theory of Constraints]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, ai-slop, context-engineering]
aliases: [dexhorthy, "@dexhorthy", Dex]
---

Dex Horthy is a speaker and writer on coding agents, co-founder and former CEO of [[HumanLayer]], and (from about late 2026) part of [[Factory AI|Factory]]. They are known for 12-Factor Agents, for context engineering work in 2025, and for the talk "12-factor factories and the war on slop" ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Details

### Background

- Was CEO and co-founder of HumanLayer, "the multiplayer coding agent workspace", until about a week before the talk; HumanLayer is now part of Factory ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Says they did "the whole context engineering thing" about a year before the talk, and talked about it in June 2025 ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Author of 12-Factor Agents; factor 8 is "own your control flow" ([[2026-11-30 Graph Engineering Research]]).
- [[Matt Pocock]] credits Horthy with the idea that LLMs have a "smart zone" and a "dumb zone" in the context window ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Phase Boundaries]].
- Described "frequent intentional compaction" at HumanLayer in August 2025: a research-plan-implement workflow that keeps context window use at 40-60% ([[2026-11-30 Context Engineering Research]]). See [[Context Compaction]].
- Published a skill, "Show Me", for visual alignment (HTML mockups, tables, charts); about 40,000 installs ([[2026-12-06 12-Factor Factories and the War on Slop]]). The `show-me` skill in [[Matt Pocock Skills]] credits it ([[2026-11-27 Matt Pocock Skills Repository]]).
- Wrote the essay "Why Software Factories Fail, or: harness engineering is not enough", based on a keynote at AI Engineer World's Fair 2026 ([[2026-12-06 Why Software Factories Fail]]).
- Runs [[SlopCodeBench]] on each frontier model release and publishes the results in the HumanLayer repository `advanced-context-engineering-for-coding-agents`; the October 2026 update is the third in the series ([[2026-10-15 SlopCodeBench Update October 2026]]; [[2026-11-12 Slop Is Moving Up the Stack]]).
- `show-me` post (2026-08-12): install with `npx skills add humanlayer/skills --skill show-me`; 9 output forms (component trees, call stacks, diagrams, file layouts, pseudocode, types and signatures, diff syntax, HTML mockups, HTML diagrams); a hat tip to Matt Pocock's `/teach` skill for HTML explainers ([[2026-08-12 show-me Skill Post]]).
- [[Matt Pocock]] credits the `show-me` skill "from the [HumanLayer] skills repo" as the source of the pseudocode and diagram summaries in his `pr` skill: "a phenomenal skill" (September 2026) ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Multimodal Code Review]].

### Positions

- "Software factories is just good engineering": a factory is the pre-AI delivery process with an agent in the build step ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[Software Factory]].
- Not against software factories: an earlier talk, "Why Software Factories Fail", was read that way; the intended point was that certain choices make a factory fail ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Unattended models do not keep codebase quality over time, so people should keep their understanding of the system and the code; supported with [[SlopCodeBench]] data ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Think in [[Forward Pressure and Back Pressure]], not in "loops" ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Plan in proportion to expected pain: the chance that something must change times how hard the change is ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]].
- No one can sell a company the verification of its own code ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- AI cannot replace human judgment; it amplifies judgment or the lack of it. People still review a subset of outputs that depends on the stakes ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[Sampled Review]].
- Essay thesis: "no amount of harness engineering or loopsmaxxing can solve what is fundamentally a model-training issue". Benchmarks and RL rewards score tests passed, with no penalty for lower maintainability. Advice: "read the dang code"; a safe speed-up is 2 to 3 times, not 10 to 100 times ([[2026-12-06 Why Software Factories Fail]]).
- Essay workflow: four phases with a human in the loop (product review, system architecture, program design, vertical slices); about 40% of tasks are one-shot; "30 minutes of planning saves hours of review" ([[2026-12-06 Why Software Factories Fail]]).
- Quoted by [[Laurie Voss]] (October 2026, slide): "I was wrong. Please, please read the code." Voss says Horthy spent six months telling people not to read the code, then said on stage that skipping review was a disaster and whole systems had to be replaced ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). Inference: this matches the lights-off experiment and the "read the dang code" advice in [[2026-12-06 Why Software Factories Fail]].
- Voss's earlier talk (July 2026) dates it: Horthy told people not to review the code at the previous year's AI Engineer conference and retracted on stage in March 2026: "We tried not reading the code for like six months. It did not end well"; they had to rip out and replace large parts of the system. "That is not a benchmark. That is somebody who ran this experiment for real" ([[2026-09-30 The Death of the Code Review]]).
- Quoted on [[Kilo Code]]'s Brendan O'Leary's slides (April 2026): "A bad line of research = potentially hundreds of bad lines of code" and "AI cannot replace thinking. It can only amplify the thinking you have done — or the lack of thinking you have done"; O'Leary recommends Horthy's YouTube talks on the subject ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Research Plan Implement]].

## Relationships

- [[HumanLayer]]: co-founder and former CEO.
- [[Factory AI]]: joined with HumanLayer.
- [[Anti-Slop Manifesto]]: announced it; wrote it with other conference speakers and attendees, with thanks to swyx and "Philipp" ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- [[SlopCodeBench]]: did research with the lab of Gabriel Orlanski that runs it ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- [[Addy Osmani]]'s World's Fair closing keynote (July 2026) credits "Dex" with covering the software factory well in his talk at the same event. Inference: Horthy ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- [[poteto]]: Inference: the "Lauren" whom the speaker cites as having said the day before that much of this is long-standing practice ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- [[Kyle Mistele]]: HumanLayer co-founder; his July 2026 talk on control loops keeps people reading the code, in line with Horthy's later "please read the code" ([[2026-07-25 Loop Engineering from First Principles]]).
- See also: [[Context Rot]], [[Theory of Constraints]].

## Open Questions

- Role at Factory is not stated ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- The essay says "the lights off factory does not work" and "for now we're stuck reading the code"; the later talk says "I actually love software factories" and that people may stop reading most code. The talk frames this as a correction of how the essay was read, not as a change of position ([[2026-12-06 Why Software Factories Fail]]; [[2026-12-06 12-Factor Factories and the War on Slop]]).
- The essay says there are "no good benchmarks" for codebase quality over time and does not name SlopCodeBench; the later talk presents SlopCodeBench as one ([[2026-12-06 Why Software Factories Fail]]; [[2026-12-06 12-Factor Factories and the War on Slop]]).
- "Loops" or pressures? Horthy (December 2026) says to think in [[Forward Pressure and Back Pressure]] rather than "loops" ([[2026-12-06 12-Factor Factories and the War on Slop]]); his co-founder [[Kyle Mistele]] (July 2026) frames the same kind of work as control loops ([[2026-07-25 Loop Engineering from First Principles]]). Inference: a difference of framing, not of practice.
