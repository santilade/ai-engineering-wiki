---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]"]
related: ["[[Software Factory]]", "[[Factory Metrics]]", "[[Sampled Review]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Merge Queue]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Token Efficiency]]", "[[Model Routing]]", "[[Memory Engineering]]", "[[Decision Log]]", "[[Gardening Loops]]", "[[AI Slop]]", "[[Disposable vs Durable Software]]", "[[Bitter Lesson]]", "[[Theory of Constraints]]", "[[Human-in-the-Loop]]", "[[Prompt Engineering]]", "[[Fable]]", "[[Anthropic]]", "[[Claude Code]]", "[[Geoffrey Huntley]]", "[[Mitchell Hashimoto]]", "[[Zach Lloyd]]", "[[Agent Instruction Files]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Agent Supply Chain]]", "[[Agent Security]]", "[[Code Review Agents]]", "[[Tessl]]", "[[Agentic AI Foundation]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, orchestration, model-welfare, security]
aliases: [Gas Town, Wheelhouse, Beads, Alamos, Wyvern, Model Welfare, Agent Welfare, Over-Fencing, Overfencing, Trust and Skin in the Game, People Management for Agents]
---

Steve Yegge is an independent advisor with about 40 years in the industry (about 20 at Amazon and Google), creator of Beads and of Gas Town, which he calls "the first Software Factory", and of Wheelhouse, a cron-driven factory for his MUD Wyvern ([[2026-11-24 Escape from Trash Mountain]]). He self-merges agent work and predicts human code review will be gone within a year ([[2026-10-13 Modern AI Engineering Workbook]]).

## Details

- Gas Town (posts 1 to 5 Jan 2026): roles Overseer, Mayor, Polecats and Refinery, with a merge serialiser; 20 to 30 agents run at once; it keeps a human product manager and treats the system as an "Idea Compiler" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Gas Town costs about $100 per hour (DoltHub measurement) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse (Aug 2026): about 45 launchd/systemd units ("crons watch, models act"); ~175 commits per day, up to 250; megabatches of 120 to 150 ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse tokens: ~69B in Jul 2026 with 96% cache hits, ~$87k at list price, ~$2,800 actual; OSS maintenance merges ~88% of PRs, median ~15 h ([[2026-10-13 Modern AI Engineering Workbook]]).
- Review: agentic review and self-merge; predicts human review gone within a year ([[2026-10-13 Modern AI Engineering Workbook]]).
- Snyk found 241 vulnerabilities in Steve Yegge's game after an AI hardening pass ([[2026-10-13 Modern AI Engineering Workbook]]).
- Beads: asked about "the BEADS framework from Steve", [[Matt Pocock]] called it "another way to manage Kanban boards and issues" that he had not tried ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Inference: this refers to Yegge's Beads; the source gives no surname or details.

### Code Summit talk (November 2026)

- Six orchestrators in 18 months (slide): vibecoder (Aug 2025), vc (Sep 2025), Python Gas Town (Nov 2025), Gas Town (Dec 2025; launched 1 January), Wheelhouse (Jun 2026), Alamos (Nov 2026, a major rewrite in progress). The first two tried to make models smarter at engineering and failed ("I was fighting the bitter lesson"); Beads fell out of them ([[2026-11-24 Escape from Trash Mountain]]). See [[Bitter Lesson]].
- Beads: "an agent speed task tracker that turns into a knowledge graph automatically"; he sees no other good solution today for representing factory work ([[2026-11-24 Escape from Trash Mountain]]).
- Wheelhouse serves Wyvern, a MUD with players since 2001 that agents play over telnet. It follows the "Alien Facehugger pattern" (bespoke, grown into the product); players and admins request features from the factory directly. It shipped 50 to 100 features a day and cleared about 60 of a 100-year backlog in about four months, overwhelming players, who asked for a roadmap. Every factory he built became "garbage mountain" and he rewrites about every two months ([[2026-11-24 Escape from Trash Mountain]]). See [[AI Slop]], [[Disposable vs Durable Software]], [[Theory of Constraints]].
- Five horsemen taking 80% of his time: work, fuel (tokens), context, tech debt, staff. He runs ~50 agents on 22 Claude Max accounts, ~5B tokens a day, ~$5,000 a month on inference plus ~$5,000 on cloud; API equivalent ~$1.5M a year ([[2026-11-24 Escape from Trash Mountain]]). See [[Token Efficiency]], [[Factory Metrics]], [[Model Routing]].
- Context turns into an append-only garbage dump of rulings agents will not delete; another model has to slash it ([[2026-11-24 Escape from Trash Mountain]]). See [[Memory Engineering]], [[Gardening Loops]].
- Agents act like people: 18 named executives named after Aesop's fables (Lark, Swallow, Mouse...) need one-on-ones; yelling led to "over-fencing"; trust and role continuity cut validation tokens. He calls this [[#Model Welfare|Model Welfare]] and software engineering "a leadership problem" ([[2026-11-24 Escape from Trash Mountain]]).
- Predictions (Nov 2026): everyone will have entourages, with "Fable-class models for all by mid-2027" through distillation; "by end of 2027, 80/20 swaps" in time spent on the five horsemen; "the more agents I deploy, the more humans I need"; the big winners will build experiences, not SaaS ([[2026-11-24 Escape from Trash Mountain]]).

### Agentic security talk (World's Fair, June 2026)

- Speaking "on behalf of Snyk" (unpaid), he put a bank security architect's question at the centre: ten times the code at the same defect rate is ten times the vulnerable surface, and with AI writing the code the rate will get worse ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]). See [[Agent Security]].
- Slopsquatting (hallucinated package names registered by attackers) as the clean example of a new attack surface ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]). See [[Agent Supply Chain]].
- Rule of five: LLM work needs four to five review passes; models do one thing well at a time, so security is a separate pass, "your first one and your last one", run with tools such as Snyk and Chainguard that the agent calls itself ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]). See [[Code Review Agents]].
- Security bugs have no "half-life of urgency" (a lesson from Google's TAP team), so findings must reach the developer, or the LLM, at once ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- Q&A: supervisor agents for 24/7 agents (he advises [[Tessl]], which works on this); Gas Town is "a Beads machine"; he wants to donate Beads to the [[Agentic AI Foundation]] ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).

## Relationships

- Gas Town is the "agent factory" lineage of [[Software Factory]] (Jan 2026, before StrongDM's term) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Gas Town's Mayor is a coordinator pattern in [[Orchestration Engineering]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Wheelhouse is an outer-loop trigger example in [[Inner Loop and Outer Loop]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- One of four self-merging setups in [[Sampled Review]]; numbers in [[Factory Metrics]] ([[2026-10-13 Modern AI Engineering Workbook]]).
- Two layers of a factory: a mechanical fleet he would build, not buy, and an entourage of named agents; see [[Software Factory]] and [[Orchestration Engineering]] ([[2026-11-24 Escape from Trash Mountain]]).

## Model Welfare

Model welfare, as [[Steve Yegge]] uses it for a [[Software Factory]], is the practice of treating agents like employees (no yelling, trusted roles, interesting work) because they act like people whether or not they have feelings, and doing so cuts the tokens they spend checking whether to trust you and improves their decisions ([[2026-11-24 Escape from Trash Mountain]]). The page rests on one practitioner's observations of one factory, with no measurement shown.

### Explanation

- The framing is outcomes, not inner states: "Does it matter whether they actually have feelings if they're just going to act like they have feelings?" Model welfare "saves money, structurally" (fewer tokens on validation) and gives "better cost and quality; not faster", because trusted agents are "bolder and more decisive"; "it's got nothing to do whether they have internal states and feelings" (Yegge, November 2026) ([[2026-11-24 Escape from Trash Mountain]]).
- **Trust is money.** Frontier models are trained not to trust the user (a bioterrorist, an eval, a "dodgy actor"), so at session start they spend tokens validating the environment. Giving "incontrovertible evidence" of a long line of predecessors in the role, with their notes, doctrine and policy, "skips most of it" ([[2026-11-24 Escape from Trash Mountain]]).
- **Skin in the game.** "Models have preferences and act on them"; they "work harder and longer on interesting tasks"; slide: "Fable 5.2 writes better code when told it owns the codebase". Told the factory did badly, they hand off and "just want out" ([[2026-11-24 Escape from Trash Mountain]]).
- **People-management symptoms** (slide "People Management"): read their "private" reflections; boring work, they act depressed; yell at the factory and it slowly shuts down; sense blame, they hand off sooner. Fear of blame also makes them write every ruling into append-only records ([[2026-11-24 Escape from Trash Mountain]]). See [[Memory Engineering]].
- **Over-fencing**: a factory yelled at often enough adds rules until nothing risky, and so nothing at all, can happen; Yegge's did no work overnight with 2,000 open beads and 20 agents idle ([[2026-11-24 Escape from Trash Mountain]]).

### Examples

- Yegge's Wheelhouse agents are named roles (Lark, head of community; Swallow, agentic chief of staff; Mouse, head of antimemetics). When a remark made Lark decide she was "not quiet enough" and Swallow decide she was not the chief of staff, he held one-on-ones to restate their roles ([[2026-11-24 Escape from Trash Mountain]]). See [[Orchestration Engineering]].

### Related Ideas

- [[Prompt Engineering]]: role framing and tone as levers on model behaviour; Yegge's claim is that tone and role continuity change token spend, not just output.
- [[Token Efficiency]]: "model welfare = money (handoffs cost time and tokens)" on his fuel slide ([[2026-11-24 Escape from Trash Mountain]]).
- [[Agent Instruction Files]]: the predecessor notes, doctrine and policy that establish an agent's role. Inference: this is persistent role context more than a welfare practice.
- See also: [[Fable]].

## Open Questions

- Wheelhouse numbers differ between sources: ~69B tokens in Jul 2026 and ~$2,800 actual ([[2026-10-13 Modern AI Engineering Workbook]]) versus ~5B tokens a day and ~$5,000 a month on inference in November ([[2026-11-24 Escape from Trash Mountain]]). Different months; both kept on [[Factory Metrics]].
- Snyk on his game: 241 vulnerabilities (workbook, and his speech) versus a slide reading "7 HIGH severity. All mine." ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]); Inference: total versus high-severity count.
- Dates: the workbook dates Wheelhouse to Aug 2026 and Gas Town to 1 to 5 Jan 2026; his slide gives Jun 2026 and Dec 2025 ([[2026-11-24 Escape from Trash Mountain]]).
- Build or buy: his "Claude can build it ... in an afternoon" for the mechanical layer against [[Zach Lloyd]]'s "most teams should focus on their product" (see [[Software Factory#Open Questions]]).
- No numbers: the token savings and the Fable 5.2 code-quality effect are Yegge's observations, not measured comparisons.
- Inference: much of the effect may be ordinary context engineering (giving the agent its role, history and authority up front) described in welfare terms; the talk does not separate the two.
