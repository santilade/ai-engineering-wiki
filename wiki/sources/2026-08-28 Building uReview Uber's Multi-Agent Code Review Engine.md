---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-00-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-01-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-08-20.jpg]]"]
related: ["[[Uber]]", "[[Code Review Agents]]", "[[Agent Observability]]", "[[Inner Loop and Outer Loop]]", "[[Human-in-the-Loop]]", "[[Agent Skills]]", "[[Automatic Prompt Optimization]]", "[[Model Routing]]", "[[Factory Metrics]]", "[[Validation Engineering]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, agent-observability, enterprise]
---

A 15-minute talk by Will Bond (staff software engineer) and Ameya Ketkar (senior software engineer) of [[Uber]] in the AI Engineer World's Fair Leadership track "AI-Native Enterprises" (30 June 2026; posted 28 August 2026). uReview is Uber's in-house multi-agent code review service: several generators, post-processing that rates, filters and deduplicates comments, team-authored reviewers, and observability built on reply sentiment, addressal rate and agent trajectories. It posts about 25,000 comments a week, 67% of which get addressed, at 60% lower cost than the naive first build (Uber-reported) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). Video: https://www.youtube.com/watch?v=EL123UNokkI

It is the review talk the [[2026-08-21 Building Blocks for Uber's Software Factory|building-blocks talk]] pointed to, given next in the same room.

## Key Points

### Why build it

- Time to first review grew from about 3 hours in 2024 to 9 hours in 2026, as PR volume and size grew: "code review is now the bottleneck" (00:52). Context slide: thousands of engineers, hundreds of teams, 12 sites, six language-specific monorepos ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).
- Requirements slide (01:26): (1) Phabricator support, not just GitHub (Uber is migrating from Phabricator to GitHub and most vendors don't support it); (2) inner-loop reviews tuned to agent loops, so "our agents are getting the same code review, the same rules … as our humans do"; (3) team ownership, distributed customization through the existing ownership system; (4) internal context (postmortems, domain knowledge, internal signals); (5) tuning effort and cost to a change's risk and complexity ("not all code gets the exact same review"); (6) consistency of security and compliance reviews: "we can't rely on teams hoping to run the code review skill" (01:26–02:54) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-01-26.jpg]]

### Architecture

- Review surfaces (GitHub, Phabricator, the agent loop) feed the uReview service, which takes requests, brings in user feedback and routes. Several generators are tuned for different quality and cost points, and third-party review systems can be plugged in for comparison. Post-processing rates, categorizes, filters and deduplicates comments, so engineers "get only the highest confidence comments that are actionable" (02:57–03:42) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).
- Deterministic routing decides which team gets what kind of review, with which model and generators (08:54) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Model Routing]].

### Observability: from cost to trajectories

- At first uReview was a single per-file logic-check prompt, a "thorough review" agent and a dispatcher. Observability was cost, an NPS survey, Google Forms and Slack support, and the quality-to-cost ratio was "all over the place" (04:37) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).
- Then: sentiment of developer replies to uReview comments, classified into categories, which exposed fixable classes of problems; then **addressal rate** (does the developer address the comment?); then the **agent trajectory**, a runtime profile of tool calls and reasoning that shows why the agent did what it did, used to tune runtime and cost (05:03–06:32) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Agent Observability]].
- "The model doesn't know that it's wrong. It always confidently says 100% sure"; it needs each team's style guide, patterns and anti-patterns, and guardrails on what "not to waste turns doing", because a review must finish within a time budget (06:32–06:57) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).

### The review stack and team customization

- Slide "The Review Stack" (08:20), generic vs customized, single-file vs multi-file: **General Purpose** (bug and logic errors via in-house research-based prompts; zero-shot prompt); **Deep Reviews** (multi-file review with in-house, language-specific skills; a "GEPA-tuned agent skill"); **AI Linters** (team-authored rules on one concern, scoped to files; few-shot); **Custom Agents** (domain-specific agents with team guidelines; skill plus knowledge base, linked to past PRs) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Automatic Prompt Optimization]] and [[Agent Skills]].
- Rollout rides on Uber's ownership model; customizations are co-located with the code; trajectory, addressal and sentiment data are surfaced back to each team so a rule author can see that "not a lot of developers are liking it" and change it (08:54–09:28) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).
- "Writing the skill was very easy": teams asked Claude to read their past PR reviews and write one. "The hard part was how to run these skills at scale with consistent quality and low cost" (09:28–09:58) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b/00-08-20.jpg]]

### Results (Uber-reported)

- About 25,000 comments a week; 10% get some feedback; 4% of PRs get negative feedback; addressal rate about 67%; almost three quarters of high-severity issues addressed. Against a naive implementation, cost down 60% and quality and accuracy up about 70% (10:10–10:46) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Factory Metrics]].

### Inner loop and the expanding outer loop

- With the agentic SDLC, engineers touch code less; humans still approve, but Uber sees "a short path in the near future to a percentage of our code landing automatically, having automatic approvals" (11:35) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]).
- Tuning for the inner loop: accuracy must go up, or an agent fixes a low-quality comment, gets reviewed again and has to "fix backwards"; and agents will happily fix 100 nits that would frustrate an engineer (12:10) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Inner Loop and Outer Loop]].
- The feedback problem: uReview was tuned on human feedback, so removing humans from review raises the risk of "quality degradation, slop". Their position: not killing the outer loop but expanding it, moving human review "up a layer" to architecture, domain expertise and product thinking, away from performance and API-compatibility details (12:47–14:28) ([[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]). See [[Human-in-the-Loop]].

## Entities

- [[Uber]]: the company; uReview is one of its validation detectors in the factory flow.
- Will Bond and Ameya Ketkar: speakers; no pages (single source).
- Plain mentions: Phabricator, GitHub, Claude, GEPA; Uday (Uday Kiran Medisetty) and Adam (Adam Huda) from the previous talk.

## Concepts

- [[Code Review Agents]], [[Agent Observability]] (sentiment, addressal rate, trajectories), [[Inner Loop and Outer Loop]], [[Human-in-the-Loop]], [[Agent Skills]] (team-authored reviewers), [[Automatic Prompt Optimization]] (GEPA-tuned skill), [[Model Routing]], [[Factory Metrics]], [[Validation Engineering]].

## Notable Quotes

- "Code review is now the bottleneck that we are running into" (00:52).
- "The model doesn't know that it's wrong. It always confidently says 100% sure" (06:32).
- "Writing the skill was very easy … the hard part was how to run these skills at scale with consistent quality and low cost" (09:28).
- "Rather than killing the outer loop … we're really expanding the outer loop" (13:24).

## Transcript Corrections

- 00:01 "Amir" → "Ameya" (title, description)
- 00:24 and throughout "U Review", "you review" → "uReview" (title)
- 01:26 "Fabricator" → "Phabricator" (slide "Phabricator Support")
- 07:22 "nations" → "customizations" (chapter title "Letting hundreds of teams customize reviews"; context)
- 07:26 "as we'll presented" → "as Will presented" (context)
- 11:08 "Agentech SDLC" → "agentic SDLC" (context, 01:52)
- 12:10 "cavitation [?] of an agent": unclear; the meaning is an agent fixing a low-quality comment and then having to "fix backwards"

## Open Questions

- All numbers are Uber-reported; "quality and accuracy up about 70%" has no stated metric or eval set, and the 60% cost cut is against Uber's own naive first build.
- Every PR gets human review today, per the building-blocks talk ([[2026-08-21 Building Blocks for Uber's Software Factory]]); here Uber expects some code to land with automatic approval soon. The talk does not say what gates that or how uReview's human-feedback tuning continues without humans.
- The building-blocks talk describes uReview as "multi-agent review (runs as a Skill)"; here it is a service with generators, routing and post-processing. Inference: the skill is the inner-loop entry point to the same service.
- Robinhood's data platform already merges about 60% of its data-pipeline PRs with no human review, gated by scripts and protected categories ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
