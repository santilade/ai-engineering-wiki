---
type: concept
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]"]
related: ["[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[Dex Horthy]]", "[[12-Factor Factories]]", "[[Feedback Loops]]", "[[Ralph Loop]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Deterministic Agent Guardrails]]", "[[Formal Verification]]", "[[Loop Engineering]]", "[[Software Factory]]", "[[Issue Triage]]", "[[Geoffrey Huntley]]", "[[AI Slop]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]", "[[2026-10-18 Stop Telling Agents How]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-verification, agent-loop]
aliases: [Backpressure, Back Pressure, Forward Pressure]
---

Forward pressure is what makes work start in a software factory with no person to start it. Back pressure is every check that rejects or improves agent output before a person sees it. [[Dex Horthy]] presents the pair as a more useful frame than "loops" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Explanation

### Forward pressure

- The question: what causes new work to start? (04:06) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]])

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-06-18.jpg]]

- Route feature requests directly to the factory.
- Route incidents to the factory, so that the person paged at 3:00 in the morning gets a pull request that is likely to fix the problem, not only a stack trace.

### Back pressure

- The problem it answers: an agent builds in minutes or hours, but review and testing done the old way still take hours or days ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Means: agentic code review, agentic regression testing, CI/CD checks, unit tests, static scanning, security checks, linters, and formal verification such as Lean checks ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). See [[Code Review Agents]], [[Deterministic Agent Guardrails]] and [[Formal Verification]].
- Aim: agents hill-climb to a better outcome without humans, and the quality of what leaves the build step goes up ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Geoffrey Huntley]] used "backpressure" earlier for the same thing in the Ralph loop: type systems, tests, static analysers and security scanners reject invalid generation, and "the wheel has got to turn fast" ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- [[OpenProse]] (October 2026) uses PR-triggered review jobs as "backpressure from the app itself" on its developer agents: dozens of PRs in a few days, some through 14 review rounds ([[2026-10-18 Stop Telling Agents How]]).

### The interplay

- The tactical question behind the hype about loops: how to start work automatically, and how to make sure that the easy problems are fixed and the result is as good as it can be autonomously when a person touches it ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Inference: forward pressure with weak back pressure moves the queue to human review; this matches Matt Pocock's "accelerators without brakes make a slop cannon", recorded in [[AI Slop]].

- [[Matt Pocock]] uses accelerators and brakes for the same pair: triggers started by agents or deterministic code accelerate the factory; brakes (automated checks, automated review, human review) "slow down" and "increase quality", and "counterintuitively" let you go faster. Without them, a "slop cannon" ([[2026-09-26 Fixing the PR Bottleneck]]). His brakes include the human review that Horthy's back pressure aims to come before.

## Related Ideas

- [[Feedback Loops]] and [[Agent Verification]]: the signals that back pressure is made of.
- [[Ralph Loop]]: the earlier use of the word.
- [[Loop Engineering]]: the "loops" frame that this one refines.
- [[Issue Triage]]: Inference: triage is where forward pressure enters a factory.
- [[12-Factor Factories]]: this is practice 1, titled "Loops = Forward Pressure + Backpressure" on the slide (06:04) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- [[Agentic Control Loops]]: [[Kyle Mistele]], Horthy's HumanLayer co-founder, frames the same machinery as control loops (July 2026) ([[2026-07-25 Loop Engineering from First Principles]]). Inference: his schedule is forward pressure; his sensor, CI gate and one-open-PR rule are back pressure.
