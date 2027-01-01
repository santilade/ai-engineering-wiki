---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]"]
related: ["[[Enterprise AI Adoption]]", "[[Factory Metrics]]", "[[Spec-Driven Development]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Taste]]", "[[Software Factory]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, leadership, software-factories, metrics]
aliases: [Agents Dont Do Standups, Building the Post-Engineer Engineering Org, PFF Case Study]
---

An 18-minute AI Engineer Europe talk (posted 15 May 2026) by Mike Spitz, CTO of the sports-data company PFF, on a three-month case study (January to March 2026): two senior engineers working agent-first against the rest of a roughly 10-person team, same codebase and customers. His reframe was to stop asking how to make engineers faster and ask how to make the agents faster; that removed Scrum's ceremonies (standups, sprint planning, refinement, retros) in favour of a spec, a lightweight design document (LDD), auto-generated tickets and PRs, split code review and a QA agent on staging ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

Video: https://www.youtube.com/watch?v=VMemhtlsoNk

All numbers are PFF's own (self-reported), from one two-person team; Spitz himself notes that a smaller team is faster anyway.

## Key Points

### Setting and reframe

- PFF serves NFL and NCAA teams and runs a consumer arm (fantasy football, betting, a mock draft tool): "100m+ pageviews/yr" and "9m+ mock drafts started/yr" (slide); about 200 employees and 20 engineers, fully distributed (India, Spain, the US), and falling behind competitors (00:30–01:40) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Spitz experimented personally from November 2025 when a new Claude model shipped (Inference: Claude Opus 4.5), then spun the work out to two engineers, the strongest front-end and one of the strongest full-stack engineers (01:02–01:46) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- The reframe: the industry's perks and processes (Agile Manifesto, craftsmanship, foosball tables, sleeping pods) exist because engineers were the bottleneck; now ask "how do you help make the agents quicker?" (01:47–02:28) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-01-02.jpg]]

### Results (self-reported)

- Deploy frequency 25x: the two engineers deployed five times a day, the roughly 10-person team once every five days (slide "5 per day vs 1 per week, compared to team average"); he flags that small teams are always faster, though the pair still had to coordinate every deploy with the bigger team (02:30–03:16) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Output: PR counts and lines of code are not useful measures, so PFF "blended the number of tickets with the code complexity" and got 10x (03:16–03:38) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- The results slide tells a smaller story: "5 features shipped by 2 engineers over 7 weeks — with one engineer freed for a new product at week 3.6"; without AI 16 weeks (both engineers fully occupied), with AI 7 weeks, "capacity multiplier 2.7x" (28 engineer-weeks of output from 10.2 of input). In speech: under two months against an estimated four. The compounding effect is that one engineer is unblocked in under a month and starts other work (03:38–04:17) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Customer quality: "statistically significant surveys" gave an average 8.6/10 across the five features, against roughly 7 to 7.5 before AI (no method shown) (04:17–04:53) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-02-30.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-03-38.jpg]]

### Scrum did not survive

- No project manager, no "games of telephone"; ceremonies gave way to huddle sessions every other day (30 to 60 minutes, engineers plus someone from product and design) to show what was built and get instant feedback, deploying MVPs to production early (04:53–05:58) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Workflow "Spec → LDD → Tickets + PRs" (slide): the agent interviews the team to write the spec; a skill writes a lightweight design document by analysing all earlier LDDs, so new work keeps the same ethos; LDDs are circulated for engineer feedback; then tickets and PRs are created automatically. He says it is not specific to Claude Code (05:58–06:51) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Sprint planning went because estimates "don't really make any difference"; once token subsidies end, PFF expects to estimate token spend instead. Standups went because tickets update from PR state (open → in progress, review, merged → closed). Refinement happens in the spec and LDD, and auto-generated tickets are cut so they do not block each other, with any dependency flagged. Retrospectives were replaced by customer surveys and delivery metrics, with engineers asked to flag issues immediately rather than at sprint end (06:51–08:28) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-05-44.jpg]]

### Who should start, and how

- Pick the engineers with the best system knowledge (the person everyone is told to ask), go slowly rather than giving everyone coding assistants at once, and experiment on non-critical systems first: he shipped small proof-of-concept features with little traffic before moving to the 100-million-pageview product (08:28–09:28) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- "Not everyone can drive a sports car": curious engineers who dig into how things are built thrive; engineers who need a very prescriptive spec will struggle (09:28–10:08) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

### Guardrails and review gates

- Slide "Guardrail architecture: agent specific review gates": (1) verifiable, deterministic tasks (unit tests, E2E tests, linters, PR prerequisites, plus org-specific ones such as feature flags for trunk-based development and analytics for interactive elements); (2) agentic review with human steering: agents review what engineers hate hearing from each other (variable names, style, opinions), which removes the emotional side; (3) tiered human review: heavy at system design, light at code except security, heavy at the end for product feel (10:09–11:20) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Product feel: tools let anyone build anything in an hour, but much of it has "the brand feel and the product feel of something that's been created by [Claude Code]", so engineers must spend time making it feel like the rest of the company's products (11:20–12:00) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-11-20.jpg]]

### The lifecycle as a factory

- Treat the development lifecycle like a car factory and break it into composable steps (branch names, feature flags, the API pattern you use), each abstracted into a composable skill (slide "The autonomous loop: prerequisites") (12:00–12:41) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- He avoids consuming other people's skills that carry strong software opinions contrary to your org's, because they cause conflicts (12:41–13:06) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Spec, LDD, ticket and PR are "pretty much fully autonomous". After every merge the PR deploys to staging and a QA agent reads the tickets' acceptance criteria and tests against them, flagging failures; the next step (planned, not built) is an agent that turns failed criteria into PRs so the system can "self-heal" (13:06–14:10) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Where humans stay (slide "Where we still use humans"): security ("ensure agents haven't performed any shortcuts"), product feel ("does it feel like another vibe coded app, or part of our brand?"), and scale and engineering complexity ("are we expending tokens on work we don't need to do? Prevent over-engineering but ensure it won't break down"), which a prescriptive LDD helps prevent (14:10–14:48) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-14-44.jpg]]

### The playbook

- Do (slide): start with boring, repetitive tasks engineers hate (most buy-in); remove as much redundant process as possible ("what is the purpose of this meeting?"); encode your team's patterns as skills (PFF: the service repository pattern for every API); build guardrails before autonomy; pick your best engineers to build this out (14:48–15:40) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Don't (slide): onboard everyone at once ("we've given everyone a [Claude Code, Codex] and given them a hackathon" is why many rollouts have not panned out); a one-size-fits-all approach; be too conservative ("the asymmetric risk is too large"); do too much at once ("this needs a phased approach") (15:40–16:16) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).
- Small companies have a huge advantage: this is easy with 20 engineers and hard with 100, 1,000 or 10,000; yet falling a few months behind compounds into six or twelve (16:16–17:20) ([[raw/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri]]).

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-14-48.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-05-15-agents-dont-do-standups-building-the-post-engineer-engineeri/00-16-16.jpg]]

## Entities

- PFF (Pro Football Focus; no page, one talk). Mike Spitz (no page, first source featuring him). [[Claude Code]] and Codex (named as the tools handed out in failed rollouts).

## Concepts

- [[Enterprise AI Adoption]] (hub: removing ceremonies, phased rollout), [[Factory Metrics]] (PFF's self-reported numbers), [[Spec-Driven Development]] (spec → LDD → tickets → PRs), [[Agent Skills]] (team patterns as composable skills), [[Code Review Agents]] (agents take style, humans take design), [[Agent Verification]] (QA agent against acceptance criteria), [[Taste]] (product feel), [[Software Factory]] (the lifecycle as a factory).

## Notable Quotes

- "Instead of figuring out how we can help engineers go and output more, how do you help make the agents quicker?" (01:47)
- "Scrum did not survive." (04:53)
- "Not everyone can drive a sports car." (09:28)
- "We've given everyone a [Claude Code, Codex] and given them a hackathon and like, 'Sweet, we've done everything.' … It's just not that easy." (15:40)

## Transcript Corrections

- 00:14 "host engineering org" → "post-engineer engineering org" (title)
- 01:02 "Cloud Ops coming out" → a new Claude model, probably Claude Opus 4.5 (Inference: context, November 2025; VOCABULARY.md)
- 06:30, 11:20, 15:40 "cloud code" → "Claude Code" (VOCABULARY.md)
- 15:40 "cloud code codex" → "Claude Code, Codex" (VOCABULARY.md)
- 05:58 "LDDs" kept: lightweight design documents (speech, slide "Spec → LDD")
- 01:02 "drafts" → "mock drafts" (slide "9m+ mock drafts started/yr")

## Open Questions

- Two different multipliers: the speech (and the video description) give 10x output by tickets times code complexity, the results slide gives a 2.7x "capacity multiplier" and 7 weeks against 16. They may measure different things (complexity-weighted output against engineer-weeks), but the talk does not reconcile them; this page reports both. Both are self-reported from one pair of hand-picked senior engineers.
- The counterfactual of 16 weeks is PFF's own estimate, and the customer-survey method (sample, questions) is not shown.
- Removing retrospectives in favour of customer surveys, and planning in favour of no estimates, is reported for a two-person team; how it holds for the 10-person team or the wider org is not said. Compare [[Amp]]'s 21-person version ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
