---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]", "[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]", "[[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]", "[[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]", "[[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]"]
related: ["[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Frontier Development]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Cross-App Access]]", "[[Shadow AI]]", "[[AI Sovereignty]]", "[[Agent Readiness]]", "[[Product Engineer]]", "[[AI Product Engineering]]", "[[Sampled Review]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[2026-09-30 The State of AI in Software Development]]", "[[2026-04-27 Gateways Are All You Need]]", "[[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[Domain-Native AI Organization]]", "[[2026-11-20 How to Build an Agent That Builds the Culture]]", "[[Ramp Inspect]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]", "[[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]", "[[Progressive Autonomy]]", "[[Human-in-the-Loop]]"]
supersedes: []
superseded_by: []
tags: [enterprise, hub, org-design, leadership]
aliases: [Enterprise AI, AI Adoption, AI Transformation, AI-Native Organization, AI-Native Company, AI Org Design, Organizational Change for AI]
---

Enterprise AI adoption is the hub of the wiki's `enterprise` line: how organizations, not only individual engineers, take up agents. It covers why existing companies find it hard to change, how teams and roles are reorganized around agents, what leaders measure, and the governance (gateways, identity, sovereignty) that large buyers require. Its first dedicated source is Quinn Slack's account of running [[Amp]] with 21 people ([[2026-11-25 How 21 People Built a 100M Agent Company]]); earlier pages on adoption, platforms and governance from other lines feed it.

## Explanation

### Change the way of working, not only the tool

- Amazon's evidence (Clare Liguori, AWS, June 2026): teams that deliberately changed how they work got a median 4.5x gain, the rest under 3x; Amazon calls the new way [[Frontier Development]], and decision speed becomes the bottleneck ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Even a CEO finds it hard: as CEO of the 200-person Sourcegraph, Quinn Slack could in theory remove mandatory review and other processes "and yet it was very hard"; he carved out a 20-person team, then spun it out as Amp ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Constraint as forcing function: unable to hire for most of a year, Amp's 21 people dropped the task tracker, support system, PMs and code review, worked entirely in agent threads and met once a week (self-reported) ([[2026-11-25 How 21 People Built a 100M Agent Company]]). See [[Sampled Review]] and [[Product Engineer]] for the role changes.

### Org design and roles

- Fewer roles, more ownership: at Amp "everyone talks to customers", there are no PMs, and the weekly meeting decides what ships; Slack attributes this to everyone holding a large stake ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Domain experts as owners of quality in vertical AI teams: see [[Domain-Native AI Organization]] (product line).

### Adopt by default, not by mandate

- One shared agent for the whole company (Zach Bruggeman, Ramp, November 2026): 15 minutes of setup per engineer becomes 250 hours across 1,000 engineers, and again every time the frontier moves, with advances that "never spread equally"; so Ramp runs "one single Inspect for the whole company", pushes any pattern that helps everyone to everyone at once, and says it "never needed to mandate usage" because the shared baseline removed the pull of personal setups (self-reported) ([[2026-11-20 How to Build an Agent That Builds the Culture]]). See [[Ramp Inspect]].
- Public by default replaces training: every agent session is visible inside the company, so people learn by watching teammates' sessions, with no "how to use AI" trainings; the tool team watches the same sessions to decide what to build next ([[2026-11-20 How to Build an Agent That Builds the Culture]]).
- Trust is built socially: adoption "has been a massive trust building exercise for every engineer this year"; PRs that carry the session, tool calls, screenshots and a verification recording let reviewers see why a change can be trusted, and debugging in public turned a skeptical bug reporter into a collaborator within an hour ([[2026-11-20 How to Build an Agent That Builds the Culture]]). See [[Agent Verification]].
- Let builders extend the shared tool without asking: two engineers built Ramp's in-house reviewer (Review Buddy) on the agent's pull-request triggers, which pushed the tool team from "just a coding agent" to the full prompt-to-ship cycle ([[2026-11-20 How to Build an Agent That Builds the Culture]]). See [[Code Review Agents]]. Compare Amp's opposite scale choice, a 21-person spin-out rather than one shared tool in a large company ([[2026-11-25 How 21 People Built a 100M Agent Company]]).

### Opinionated agents scale like process

- Why individuals got faster and companies did not (Mitchell Troyanovsky, Basis, November 2026): firms scale by process that leaders trust to generalize, since "humans are already used to working with non-deterministic systems", their co-workers. Coding-style agents break this twice: a competency gap (they "outsource the complexity to the user", who must manage skills, memories and theory of mind) and a process gap (each user customizes how the work is done, while process "should be coming from senior leadership down") ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]).
- The remedy is agents that are simple and reliable, which means opinionated: the same rule on every PDF, primary sources before any tax conclusion, no plug entries to make a reconciliation tie. Written-down opinions become behavior specs that a judge checks on every run, with forking and sub-agent simulations to find the fix; trust then grows as with a new co-worker, by blast radius and evidence. He gives no adoption numbers ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]). See [[Evaluation Engineering]] and [[Progressive Autonomy]].

### Make governance an engineering problem

- The approval chain, not the code, is the bottleneck (Jess Grogan-Avignon and Jack Wang, Accenture, AI Engineer Europe 2026): an agentic application took about 2 weeks to build and another 12 months to reach production because infrastructure, security, AI gateway, data governance and application teams had to align; enterprises run "a human operating system" built for human pace, and coding agents only move the queue to review and deployment ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]). See [[Model Gateway]] and [[Human-in-the-Loop]].
- "Every human process now needs to become executable, adaptive code" (slide): governance-as-code, CI/CD and engineering automation as "the ultimate tech debt", owned by the CTO ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]).
- Finance as a transformation partner: business cases assume scope, value and cost are knowable up front, which agentic work breaks; "your CFO needs to think like a VC" and fund a portfolio of bets, asking "what is the cost of NOT doing this?" ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]).
- Deliver by hypothesis, not milestone: small build-evaluate-iterate loops that build statistical confidence, with teams that report what they learned; autonomy then rises in production through shadow, advisory, controlled and expanded modes, each gated by evidence in outcomes ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]). See [[Progressive Autonomy]].
- Accenture's own research puts 88% of companies "stuck" and its "AI Achievers" at about 50% higher revenue growth than peers (self-reported, no method shown) ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]).

### Measure what changed

- Field data from DX on about 200,000 engineers: deploys up, change failure rate volatile, a median +7.7% throughput; code generation "was never the bottleneck" ([[2026-09-30 The State of AI in Software Development]]). See [[Factory Metrics]] for published numbers and how to read them.
- Self-reported outliers sit at the other end: Amp claims more than $100M ARR with 21 people and 40 to 50 times the efficiency of "old-fashioned companies", with no method given ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Codebase hygiene predicts whether adoption helps or degrades code, in Factory's framing ([[Agent Readiness]]).

### Governance, platform and security

- Enterprises stall at a handful of MCP servers because observability, access control and security are unsolved; Karan Sampath (Anthropic) argues for one blessed gateway as root of trust ([[2026-04-27 Gateways Are All You Need]]). See [[Model Gateway]] and [[Cross-App Access]].
- At Netflix scale (10,000+ employees), MCP "solved the connection, not the disagreement": tool collisions, RBAC as a stopgap and evals in CI on every connector ([[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]).
- Laptop coding agents hit the [[Lethal Trifecta]], and rollout blockers push employees to [[Shadow AI]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Production programs rest on evaluation, observability, data foundation, orchestration and governance (Databricks) ([[2026-06-18 The Production AI Playbook]]).
- Sovereignty: control over data flow, model choice, infrastructure and operations, often through self-hosting; see [[AI Sovereignty]] ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).

## Related Ideas

- [[Frontier Development]], [[Factory Metrics]], [[Agent Readiness]], [[Product Engineer]], [[Sampled Review]], [[Model Gateway]], [[Cross-App Access]], [[Shadow AI]], [[AI Sovereignty]], [[AI Product Engineering]] (the product line's hub), [[Amp]], [[Ramp Inspect]], [[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]] (Basis: opinionated agents as process). [[2026-05-28 Most Enterprise Agentic Projects Are Doomed]] (Accenture: five enterprise tensions).

## Open Questions

- Enterprise-ready versus frontier: Slack says building for the "median enterprise buyer" (customer model choice, self-hosted single-tenant, predictable costs, keeping legal and security happy) makes a product obsolete within months ([[2026-11-25 How 21 People Built a 100M Agent Company]]), while the governance and sovereignty sources treat those controls as what large organizations need before they adopt at all ([[2026-04-27 Gateways Are All You Need]]; [[AI Sovereignty]]). Each side is a vendor describing its own buyers; no source measures which wins adoption.
- Can an existing large company adopt Amp's practices, or only a spin-out with equity for everyone? Slack himself says "you couldn't run most companies like that" ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Mandate or baseline: Ramp reports adoption without a mandate once a shared agent is the default ([[2026-11-20 How to Build an Agent That Builds the Culture]]); no source in the line compares mandated and unmandated rollouts, and the Ramp account comes from the tool's own builders.
- Top-down opinions or bottom-up extension: Basis argues agents must carry leadership's process rather than each user's setup ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]), while Ramp lets engineers extend a shared agent and Amp runs with almost no process ([[2026-11-20 How to Build an Agent That Builds the Culture]]; [[2026-11-25 How 21 People Built a 100M Agent Company]]). The user bases differ (accounting staff against engineers), so this may be scope rather than conflict.
- Automate the gates or remove them: Accenture would turn approval chains into code and keep control ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]), while Amp removed code review altogether ([[2026-11-25 How 21 People Built a 100M Agent Company]]). Neither source gives incident or revert rates that would show which keeps risk lower.
