---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-01-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-48.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]", "[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]", "[[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]"]
related: ["[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Clare Liguori]]", "[[Kiro]]", "[[Agent Instruction Files]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Human-in-the-Loop]]", "[[Long-Running Agents]]", "[[Spec-Driven Development]]", "[[Feedback Loops]]", "[[Theory of Constraints]]", "[[One-Way and Two-Way Doors]]", "[[Factory Metrics]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Enterprise AI Adoption]]", "[[2026-10-21 One Day 1000 Dollars in Tokens AI War Room for Legacy Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-adoption, organizational-change, enterprise]
aliases: [Frontier Developer, Frontier Developers, Frontier Engineering, Frontier Development Team, Five Habits of Frontier Developers, AI-Native Development]
---

Amazon's internal name, as presented by [[Clare Liguori]] (June 2026), for the early-adopter phase after code completion, chat and vibe coding: engineers who hand-write 1 to 2% of their code, let agents run for hours without intervention and keep several agents busy in parallel. Amazon's evidence is that this way of working, not the tool, separates teams with a median 4.5x gain from those under 3x ([[2026-08-28 From AI-Assisted to AI-Native]]).

## Explanation

### Three behaviours

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-01-40.jpg]]

1. Hands-off coding: hand-write 1 to 2% of the code produced ([[2026-08-28 From AI-Assisted to AI-Native]]).
2. Interact with agents infrequently: aim for runs of hours on their own ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Long-Running Agents]].
3. Minimize agent idle time: multiple agents continuously active on a steady stream of tasks ([[2026-08-28 From AI-Assisted to AI-Native]]).

### Evidence from Amazon

- Pathfinder (Bedrock Mantle): six very senior engineers built a new inference data plane with [[Kiro]] in 76 days against a 30-person, 18-month estimate; commits went from 2 to 40 a week ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Sprint (Prime Video Financial Systems): six engineers, 10 days, delivery estimate from 90 to 24 weeks, with no on-call, few meetings and three weeks of task preparation by a senior engineer ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Pilot (Amazon Stores, 2025): 50 ordinary brownfield teams; measured by production deployment velocity, 25 teams got under 3x, 25 got a 4.5x median (some past 10x). The difference was whether they intentionally changed their way of working ([[2026-08-28 From AI-Assisted to AI-Native]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen/00-05-48.jpg]]

### Five habits

1. **Invest in agent context**: write down what used to pass through Slack, onboarding, reviews and stand-ups; after each agent mistake ask what the skills or steering files are missing; after each model release ask whether each entry is still needed or "just bloating context" ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Agent Instruction Files]], [[Context Engineering]].
2. **Slow down to speed up**: productivity drops first while teams build context, improve tool error messages, add tools and MCP servers, restructure the codebase or even move to a typed language with good compiler errors (TypeScript, Rust) ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Tool Engineering]].
3. **Feed agents, don't babysit them**: give the task plus how to self-validate, so the agent only comes back once it compiles, passes tests and meets a coverage bar; then move that into the steering file ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Human-in-the-Loop]].
4. **Make intent explicit**: for ambiguous, complex features write (or have Kiro generate) a spec first, because iterating on a document is easier than on code spread across a codebase ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Spec-Driven Development]].
5. **Shift testing left**: linters, unit, integration, performance and security tests, and local deterministic mock services, so the agent gets a fast local feedback loop and can self-correct for hours ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Feedback Loops]].

### What is still hard

- Burnout: "FOMAT: Fear Of Missing Agent Time"; cognitive load grows with parallel agents; reviewing AI output is harder than writing it for early-career engineers ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Organizations must accept the initial slowdown (about two months per team), avoid going too broad too fast, and expect new bottlenecks: decisions to build and launch approvals become "the long pole" once code takes one to two months ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Theory of Constraints]], [[One-Way and Two-Way Doors]].
- [[McKinsey]] (October 2026) makes a similar case from consulting clients: published wins come from pilots and greenfield front-runner teams ("10x productivity in like 6 days, whereas it would have taken 9 months"), and the hard part is scaling across the organisation; it targets "2x capacity at flat headcount within 18–24 months" with 2-to-4-person pods ([[2026-11-08 What AI Coding Leaders Do Differently]]). Like Amazon's figures, these are self-reported and unaudited.
- Outside Amazon, [[Amp]] (Quinn Slack, November 2026) is an extreme case: as CEO of the 200-person Sourcegraph he could not get the company to change its processes, so a 20-person team was carved out and spun out; with no hiring for most of a year, it dropped code review, the task tracker, PMs and most meetings (self-reported) ([[2026-11-25 How 21 People Built a 100M Agent Company]]). See [[Enterprise AI Adoption]].
- Decision speed at a regulated insurer: GEICO found major work "stuck behind the speed of collaboration and intelligence" and answered with a one-day war room of decision makers around an agent fleet ([[2026-10-21 One Day 1000 Dollars in Tokens AI War Room for Legacy Code]]).

## Related Ideas

- [[Factory Metrics]]: Amazon's numbers next to other published ones; like most, they are self-reported throughput without quality data ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Inference: the three behaviours describe an individual engineer working towards a [[Software Factory]]-like setup (many agents, little intervention), but Liguori frames it as habits of a team, not as a factory.
- [[Charlie Holtz]] (June 2026) uses "frontier" for tools rather than team practice: stay near it (try new tools the day they ship, or be "three to six months behind"), but not at it, where you spend all your time on your workflow ([[2026-09-27 Orchestras Not Factories]]).

## Open Questions

- The 4.5x median is internal and self-reported; the [[2026-12-06 Faros AI Engineering Report 2026]] finds throughput gains alongside larger rises in review time, incidents and bugs. No quality data is given for Amazon's teams.
