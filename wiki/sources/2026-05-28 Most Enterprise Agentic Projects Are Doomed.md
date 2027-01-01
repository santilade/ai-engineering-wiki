---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]"]
related: ["[[Enterprise AI Adoption]]", "[[Progressive Autonomy]]", "[[Data Flywheel]]", "[[Factory Metrics]]", "[[AI Product Engineering]]", "[[Model Gateway]]", "[[Human-in-the-Loop]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, leadership, autonomy]
aliases: [Five Enterprise Tensions, Most Enterprise Agentic Projects Are Doomed Heres Why, Accenture Enterprise Tensions Talk]
---

A 20-minute AI Engineer Europe talk (posted 28 May 2026) by Jess Grogan-Avignon and Jack Wang of Accenture on why agentic projects in very large enterprises (telecoms, utilities, government, healthcare, consumer goods) stall after the code works: their application took about 2 weeks to build and another 12 months to reach production, because infrastructure, security, AI gateway, data governance and application teams all had to align. They name five "enterprise tensions" that predict a project's fate: speed (a human operating system at human pace), value (finance wired for certainty), delivery (agents treated like features), trust (success defined by completion) and moat (static data instead of compounding feedback), with a prescription per tension ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

Video: https://www.youtube.com/watch?v=AGkzpxMdPn8

The statistics are Accenture's own research, with no method shown; the case is one unnamed client. It is a consultancy's view of its own clients.

## Key Points

### The setting

- Enterprises built "control, process, repeatability, governance, layers and layers of it" because a bad deployment can take down national infrastructure; it worked, "but always at human pace" (slide "Our world: structured for success at human pace") (00:15–01:24) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Accenture's research: 88% of companies "remain stuck" and 12% reach what it calls "AI Achievers"; the rest are piloting and spending millions with little return (slide; self-reported, no sample or method given) (01:24–01:56) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- A decision a startup takes in an afternoon can take an enterprise six months or more; firms such as Klarna, Shein and "Octopus" (Inference: Octopus Energy) redefine the game meanwhile. The speakers contrast consultancies that "ran the workshop" and went home with their own practice of staying through delivery (01:56–02:32) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- The drag is not data or API availability but "the entire enterprise scaffold itself", the thing that made these companies successful (02:32–03:12) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-02-56.jpg]]

### 1. Speed: a human operating system at human pace

- The C-suite is convinced ("the CEOs are terrified of being left behind"), yet enterprise speed has not shifted; the cause is "a human operating system" for data access, security reviews and deployment, where most enterprises never invested like a tech company and balanced minimal engineering with stakeholder meetings (03:13–04:05) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- The case: integrating a client's centralized AI gateway, every configuration change in a templated test setup needed manual review before a test could run; they automated that, built the application in about 2 weeks, and then waited 12 months for production while five teams aligned. Their analogy: a Google search where three teams review the results, legal signs off, and a quarter-end change freeze adds two weeks (04:05–05:20) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]). See [[Model Gateway]].
- Handing coding agents to developers moves the bottleneck to code review and deployment, and coding agents turn PMs, designers and domain experts into builders, so "the supply of deployable code is exploding": GitHub commits, 1bn in 2025 and a 2026 forecast of 14bn at about 275 million a week (slide "GitHub Commits") (05:03–06:24) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]). See [[Human-in-the-Loop]].
- "The real tech debt goes beyond legacy code": years of underinvestment in engineering automation and CI/CD. Pathway: "Every human process now needs to become executable, adaptive code", "not another meeting, not a sign-off chain, code", which AI can help build faster and cheaper (slide) (06:00–06:48) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-06-48.jpg]]

### 2. Value: finance wired for certainty

- Business cases assume three things are knowable up front: scope and solution, expected value, cost and time. With agentic AI, "solution and value is often emergent" and execution cost drops massively, so firms can attempt what was "previously economically impossible": new products, services and customer experiences (slide) (06:48–08:00) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- AI Achievers show about 50% higher revenue growth than peers, "not from cost cutting" but from new things (slide; Accenture research, self-reported) (08:00–08:12) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Successes are emergent: Cursor's vibe-coder users did not exist when it launched, Claude Code was not on a roadmap months ahead; Walmart built a social-trend scanner and generative designer to compete with Shein and Temu; JPMorgan productized an internal productivity tool into a revenue stream (08:12–09:22) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Reframe the question to "what is the cost of NOT doing this?" (slide), and "your CFO needs to think like a VC": back a portfolio, expect most bets to fail, look for the ones that compound along a power law; "if your finance function cannot think like that, that is where your transformation should start" (09:22–10:30) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-09-30.jpg]]

### 3. Delivery: agents treated like features

- Data scientists and ML engineers have always worked by hypothesis, experiment and statistical confidence while the organization ran on Jira boards and PI planning; "agentic delivery is your world, not theirs", because models are non-deterministic and agent behavior is emergent, so it cannot be scoped as a feature build or milestoned as a fixed program (10:31–11:27) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- The "delivery illusion" (slide): effort goes into utopian design up front, guaranteed performance and status updates rather than building the thing (11:27–12:16) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Fix: hypothesis-driven delivery, with the program reshaped around building statistical confidence in small build-evaluate-iterate loops; hire, train and value people who are comfortable with ambiguity, report what they learned rather than what they delivered, and translate statistics into stakeholder confidence (slide: upskill PMs, delivery leads, architects and BAs) (12:19–13:12) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-12-16.jpg]]

### 4. Trust: success defined by completion

- "Completed features are not the most valuable thing you ship" (slide): trust in the outputs (content quality, accuracy, security, responsibility, privacy) is; each agentic delivery is a deposit into or withdrawal from a trust account with stakeholders, leadership and customers (13:14–14:24) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Agents are not traditional automation that is built and turned on: behavior is emergent and cannot all be tested up front, especially in autonomous processes, so besides the eval suite you need a way to raise autonomy in production (14:24–15:22) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- The exposure ladder (slide "Pathway to trust: each step up in agent autonomy is gated by evidence in outcomes"):
  - Shadow mode: the agent runs alongside the human process (prod or pre-prod, on live data) but cannot affect outcomes; compare its answers with human decisions and iterate.
  - Advisory mode: the agent runs live but only recommends; humans approve or reject, which is another signal.
  - Controlled autonomy: the agent triggers actions in narrow, low-risk scenarios with clear limits and kill switches.
  - Expanded autonomy: wider scope once confidence in the target behaviors is reached.
  - Each step is gated by evidence in outcomes, "not based on completion of activities in a project plan or pass-fail testing": "engineer for trust, not just for completion" (15:22–16:48) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]). See [[Progressive Autonomy]].

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-16-22.jpg]]

### 5. Moat: static data instead of compounding feedback

- "In a recursive world where AI codes AI" (slide `f = lambda: f()`), anything shipped can be cloned the minute it goes viral. CRM, ERP and SOPs, the "transactional memory", got you to the table but every competitor has a version: "a floor, not a fortress" (16:48–17:42) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- The moat is "living memory": the edge cases, corrections, emotional intent and actual behavior of your customers at your scale and context. Shipping is the start of the race; every feature should generate a feedback signal or deliver on what the signal already taught, "because if it does neither, you're building something anyone can copy. … Feedback is the only moat" (17:14–18:28) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]). See [[Data Flywheel]] and [[AI Product Engineering]].

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-17-42.jpg]]

### The prescription

- Start now: deliver differently and measure in confidence (shape projects around hypotheses, run small loops of experiment, evaluate, iterate); make finance a transformation partner, not a gatekeeper (a portfolio of bets rather than per-project justification; value beyond the certainty of cost-out); make governance speed an engineering problem, the CTO's "ultimate tech debt" (build governance-as-code to move faster with control); and, for CEOs, the moat is what you learn and compound every day, not what you hold from yesterday (slide) (18:28–20:10) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).
- Closing line: "Bet like a VC, upgrade for machine speed, and engineer for trust with the feedback loop from day one" (20:10) ([[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]).

![[raw/assets/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g/00-19-26.jpg]]

## Entities

- Accenture (speakers' firm; no page, one talk plus a passing mention on [[2026-09-27 What It Actually Takes to Build a Software Factory]]). Jess Grogan-Avignon and Jack Wang (no pages, first source featuring them).
- Cursor and Claude Code (emergent product successes), Klarna, Shein, Temu, Walmart, JPMorgan, GitHub, Google (plain mentions).

## Concepts

- [[Enterprise AI Adoption]] (hub), [[Progressive Autonomy]] (the exposure ladder), [[Data Flywheel]] (feedback as moat), [[Human-in-the-Loop]] (approval as the bottleneck), [[Model Gateway]] (the centralized AI gateway in the case), [[Factory Metrics]] (Accenture's 88% and 50% figures), [[AI Product Engineering]] (features can be cloned).

## Notable Quotes

- "Every single human process needs to become adaptable, executable code. Not another meeting, not a sign-off chain, code." (06:24)
- "Your CFO needs to think like a VC." (09:31)
- "Engineer for trust, not just for completion." (16:22)
- "Feedback is not the option. Feedback is the only moat." (18:02)

## Transcript Corrections

- 01:36 "80%" → "88%" (slide "88% of companies remain stuck")
- 01:24 "AI achiever" → "AI Achievers" (slide)
- 08:12 "live coders" → "vibe coders" (VOCABULARY.md, context)
- 08:12 "Cloud code" → "Claude Code" (VOCABULARY.md)
- 08:49 "JP Morgan" → "JPMorgan" (spelling)
- 01:56 "Octopus" kept as heard; Octopus Energy is an inference (context: UK firms named beside Klarna)
- 11:00 "the modern IT crowd" kept: a reference to the TV comedy The IT Crowd (context)

## Open Questions

- The 88% stuck, 12% AI Achievers and 50% higher revenue growth figures are Accenture's research with no sample, period or definition of "achiever" shown; they are not comparable with DX's field data or Factory's leader-laggard gap on [[Factory Metrics]] without a method.
- GitHub commits: the video description says GitHub "averaged 275 million commits per week in 2025", while the speech and slide give 1bn for 2025 and 275 million a week "this year" (2026, forecast 14bn). The slide's version is used here; the talk names no GitHub source.
- "Approval chains as code" versus Amp's "no code review": both target the same bottleneck, but Accenture would keep control by automating the gates while [[Amp]] removed review ([[2026-11-25 How 21 People Built a 100M Agent Company]]). No source compares incident rates. See [[Enterprise AI Adoption#Open Questions]].
- Who presented which tension is not stated in the captions; the page attributes the talk to both speakers.
- "falling behind in a world that accelerating beyond what they can compute" (01:36) [?]: possibly "compete"; not used as a claim.
