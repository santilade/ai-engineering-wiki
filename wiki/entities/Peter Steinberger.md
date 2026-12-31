---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-02-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-03-36.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]"]
related: ["[[2026-07-09 The Golden Age of AI Engineering]]", "[[OpenAI]]", "[[Codex]]", "[[Loop Engineering]]", "[[Orchestration Engineering]]", "[[Inner Loop and Outer Loop]]", "[[Context Compaction]]", "[[Human-in-the-Loop]]", "[[Theory of Constraints]]", "[[Capability Overhang]]", "[[Harness Engineering]]", "[[Software Factory]]", "[[Graph Engineering]]", "[[Hamel Husain]]", "[[Laurie Voss]]", "[[Jason Liu]]", "[[Alexander Embiricos]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Kyle Mistele]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[Lethal Trifecta]]", "[[Dark Factory]]", "[[Taste]]", "[[Offline Memory Consolidation]]", "[[Prompt Injection]]", "[[2026-12-13 Keep the Harness Own Your Inference]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, openai, agent-loops]
aliases: [steipete, Clawfather, The Clawfather]
---

Peter Steinberger (steipete) created OpenClaw, an open-source personal-assistant agent, and is now a Member of Technical Staff at [[OpenAI]] (name card: "Clawfather, OpenClaw & Member of Technical Staff, OpenAI"). His line "you should be designing loops that prompt your agents" is a starting point for [[Loop Engineering]], and in July 2026 he described managing a long-running manager agent instead of many terminals ([[2026-07-09 The Golden Age of AI Engineering]]).

## Details

### State of the Claw (April 2026)

- At AI Engineer Europe (posted 17 Apr 2026) he gave a five-month update on [[OpenClaw]]: about 30,000 commits and nearly 2,000 contributors, 1,142 security advisories in 69 days (87% of "critical" ones rejected), a strict documented trust model, and an independent OpenClaw Foundation so the project "cannot be under one company" even though he joined [[OpenAI]] ([[2026-04-17 State of the Claw]]).
- On security: "If you build a permission system, finish it"; the real risk is the [[Lethal Trifecta]], which is "not anything special to OpenClaw" ([[2026-04-17 State of the Claw]]).
- Workflow then: from almost 10 parallel sessions down to five or six windows as models got faster; parallel work is "basically a workaround" until tokens are faster ([[2026-04-17 State of the Claw]]).
- Against the [[Dark Factory]]: it assumes you know everything you want up front, "the waterfall model again"; good software comes from building in steps and changing your mind, and "the bottleneck is still [thinking] and like having taste" ([[2026-04-17 State of the Claw]]). See [[Taste]].
- Skills he wants engineers to build: taste, system design and saying no, "because even the wildest idea is just a prompt away" ([[2026-04-17 State of the Claw]]).

### Loops over prompts

- Tweet of 7 June 2026 (8.4M views on his slide): "Here's your monthly reminder that you shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents." ([[2026-07-09 The Golden Age of AI Engineering]]). The workbook lists it as the origin of loop engineering, dated 8 Jun 2026 ([[2026-10-13 Modern AI Engineering Workbook]]); [[Laurie Voss]] relays the same argument ([[2026-09-30 The Death of the Code Review]]).
- On 2026-07-18 he posted "Are we still talking loops or did we shift to graphs yet?", about 4.5 hours before [[Hamel Husain]]'s "Loop Engineering Is Dead. Enter Graph Engineering." ([[2026-11-30 Graph Engineering Research]]). See [[Graph Engineering]].

### Managing the manager (July 2026)

- From juggling 10 or more terminals ("I was the scheduler, the router, and the memory") to talking to "a long-running manager, which delegates work to a team"; he still pairs directly with a worker for tricky work ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Orchestration Engineering]].
- Three enablers: server-side compaction (persistent context), coordination (delegation) and automations that wake the manager (triggers): "There's your loop" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Context Compaction]].
- His bottleneck moved from tokens to compute (moved tests to separate machines) to attention, which "I can't simply add more of"; watching an agent generate code is now "a little bit of a waste of time" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Theory of Constraints]] and [[Human-in-the-Loop]].
- Open-source issue loop: the manager judges a new issue against the project's goals, notes and vision, spawns a worker that implements and tests, another agent reviews, and he reviews once (PR, diff, maybe a video or a VNC-able build); "The agent runs the inner execution loop. I set the direction and I make decisions in the outer loop" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Inner Loop and Outer Loop]] and [[Software Factory]].
- The manager should not be tied to a laptop or "trapped inside your app": reachable by text or Slack, able to use any of his machines and choose cloud or local. OpenClaw's gateway and nodes and Codex's moving work between hosts are not "the final form" ([[2026-07-09 The Golden Age of AI Engineering]]).
- "Models are advancing faster than the harnesses and organizations around them. Designing those things is the next engineering problem"; "The future is not 20 terminals. It's better loops" ([[2026-07-09 The Golden Age of AI Engineering]]). See [[Capability Overhang]] and [[Harness Engineering]].
- Two more loop tweets, on [[Kyle Mistele]]'s slides (July 2026): 28 Apr 2026, "codex now runs on each commit we land, reviews it - and if a booboo is found, a new codex spins up and (if still relevant) makes a PR for the fix. Then a review agent spins up. If an issue is found, another agent will fix the issues. (up to 5 loops)", with an `openclaw-clownfish` fix PR; and a 7 Jun reply, "Don't worry it'll take 3 months until it's there. We'll be talking about fleets that design your loops then." ([[2026-07-25 Loop Engineering from First Principles]]).

## Relationships

- Works at [[OpenAI]]; introduced by [[Alexander Embiricos]] and [[Romain Huet]] as having "pushed us to be more AGI pilled" ([[2026-07-09 The Golden Age of AI Engineering]]). Uses [[Codex]] threads, automations and compaction for his manager loop.
- Inference: his manager thread is close to [[Jason Liu]]'s pinned Chief of Staff and monitor threads ([[2026-07-24 Setting Yourself Up for Success]]).
- OpenClaw appears across the wiki as an always-on agent people run on Mac minis or VPSs ([[2026-07-13 From Fork to Fleet]]) and as a coding agent with all three legs of the [[Lethal Trifecta]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Created [[OpenClaw]] and is setting up its foundation; part of his OpenAI role is helping OpenAI avoid mistakes OpenClaw already made ([[2026-04-17 State of the Claw]]).

## Open Questions

- Tweet date: 7 June 2026 on his slide vs 8 Jun 2026 in the workbook ([[2026-10-13 Modern AI Engineering Workbook]]). Inference: time zones.
- "Better loops" (July 2026) vs [[Stanislav Zmiev]]'s claim that loop engineering ended with GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). See [[Loop Engineering#Open Questions]].
- Two weeks after "loops", his "or did we shift to graphs yet?" helped start the graph-engineering meme ([[2026-11-30 Graph Engineering Research]]); whether he meant it as a joke or a position is not in the sources.
- Does the OpenClaw loop setup work? Mistele says "it's not clear how well this works yet": OpenClaw "notoriously has stability issues" (slide: an openclaw/openclaw "Install Confidence 0–10" history that falls to 0.5 before recovering to 10.0) and the approach is "really expensive" without a lab's token budget ([[2026-07-25 Loop Engineering from First Principles]]). The slide does not say who computes the score.

![[raw/assets/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay/00-03-36.jpg]]
- Stability, from his side: in April 2026 he said many releases broke over the previous two or three months because security advisories consumed him ([[2026-04-17 State of the Claw]]), which supports Mistele's July remark.
- Parallel sessions: in April 2026 he ran five or six windows and called parallel work a workaround until models are faster ([[2026-04-17 State of the Claw]]); in July 2026 he described moving from 10+ terminals to a single manager agent ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: two stages of the same move away from hand-scheduling many sessions.
