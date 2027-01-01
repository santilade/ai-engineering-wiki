---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-00-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-02-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-06-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-07-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-08-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-10-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-11-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-12-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-13-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-14-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-16-20.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]"]
related: ["[[Zach Lloyd]]", "[[Warp]]", "[[Warp Factories]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[Software Factory]]", "[[Self-Improvement Loop]]", "[[Inner Loop and Outer Loop]]", "[[Agent Skills]]", "[[Issue Triage]]", "[[Spec-Driven Development]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Human-in-the-Loop]]", "[[Assistance vs Automation]]", "[[Product Engineer]]", "[[Orchestration Engineering]]", "[[Memory Engineering]]", "[[Factory Metrics]]", "[[AI Slop]]", "[[Claude Code]]", "[[Codex]]", "[[Helios vs Warp Factories]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Taste]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Suraj Gupta]]", "[[2026-09-27 Building Self-Improving Agent Software Factories]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, cloud-agents, open-source, self-improvement]
aliases: [Software Engineering Is Becoming Factory Engineering, Self-Improving Software Factories The New Open Source Model, Zach Lloyd World's Fair Talk]
---

A 20-minute talk by [[Zach Lloyd]], founder and CEO of [[Warp]], at the AI Engineer World's Fair 2026 (slide title "Self-Improving Software Factories: The New Open Source Model"; posted 27 Sep 2026). Thesis: software engineering is becoming factory engineering, and every sizable project will run a software factory the way every project now has CI/CD. He explains why Warp open-sourced its terminal (to run a public factory on it), tours the factory floor stage by stage, shows Warp's factory primitives and a skill-improvement loop, and points to a starter repo ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). Video: https://www.youtube.com/watch?v=tUPPVhBBcoM

## Relation to the other Warp talk

This is a different talk from [[2026-11-09 How to Build a Software Factory That Improves Itself]], not a second recording of it. It is earlier (World's Fair, posted 27 Sep 2026; the other talk was given at AI Engineer New York on 14 Oct 2026 and posted 9 Nov 2026), shorter, has no product demo and centres on open source. It shares the factory loop slide, the "factory engineering" idea and the self-improvement argument; those are kept on the existing pages and only the new details are added here. What this talk adds: the open-source rationale and build.warp.dev, the "every project will have a factory" prediction, stage-by-stage advice (triage, product spec vs tech spec, review, verification, monitoring), a "factory primitives" architecture with control, execution and data planes, the inner/outer skill loop, and Q&A on build vs buy, new grads and taste.

Naming note: the November Code Summit keynote shows this talk's YouTube title, "Software Engineering Is Becoming Factory Engineering", as its on-screen title. Its content follows the November Warp Factories talk, not this one. See [[2026-11-20 Engineer Your Coding Agents Like Any Other System]].

## Key Points

### Thesis: from interactive agents to automation

- About the speaker: former principal engineer at Google who led engineering on the Google Docs suite, 20+ years an engineer, "still shipping frequently" but has not written a line of code in six months (00:30, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- About Warp (as of this talk): an open-source agentic development environment that started as a terminal with built-in agents, open-sourced "a couple months ago"; over 60,000 GitHub stars (slide: 62K), a couple hundred contributors, over 800,000 active developers; slide: "From the terminal to the cloud". Its focus is shifting from interactive development to automating development (00:55, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-00-52.jpg]]

- Thesis slide: "Software engineering will become factory engineering." (01:36) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- "The evolution of agentic development": Chat → AI Autocomplete (Cursor, Copilot) → Interactive Agents (marked "TODAY": you tell [[Claude Code]] or Warp what to do) → Automated Agents. He expects the move to automation over "the next 6 months, a year, hard to predict the pace" (01:55–02:24, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Assistance vs Automation]].
- Show of hands: almost everyone builds with agents and with several at once; fewer than half run agents in the cloud; "some" have automated the whole lifecycle (triage, spec, implement, review, ship) (02:25–03:02, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-02-24.jpg]]

### The software factory loop

- Every project of significant size will have "this big loop". "There's nothing that complicated about loops. This loop says a cloud software factory. This loop could literally just say like the software development life cycle." (03:22) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- The loop: ideas come in at the top ("New product idea or bug reported"); agents triage; for complicated work they write a spec; humans review the spec; agents implement; a human and an agent review the code; agents verify; a human reviews the product; ship, monitor, repeat. The blue boxes are where humans step in (03:40, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Software Factory]] and [[Human-in-the-Loop]].
- If this is what software engineering looks like, "software engineers are going to be the ones who end up building and managing these factories" (04:06) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-06.jpg]]

### Why Warp went open source: a public factory

- "One of the main reasons that Warp open source[d] was to build a public factory": build.warp.dev shows every issue flowing through Warp's system, its state, and which agents and contributors work on it; "a proto-factory done at scale. It's not working perfectly, but it is working." ([04:30](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=270s), slide "Warp Contributions") ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- Software is getting cheaper to build (slide: cost falling over time) and, as a corollary, trivial to clone (slide "Time to clone:" shows Same.dev's "Make anything"). "It's very hard to build a software business if it's free to build software", especially when a competitor can clone you (05:06–05:35, slides) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- A great product is necessary but no longer enough: "You need an advantage beyond the product": distribution, ecosystem, community, brand, data, capital. Startups lack these, but "can still break through" by building in the open, which builds ecosystem, community and brand ("from being like hated on Hacker News to like tolerated"). It took Warp five years of building closed to make the move (05:54–07:05, slides) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- The traditional pain of open source (noisy issues, sloppy PRs, "code review hell", time spent verifying changes) can now be managed: what made Warp decide was that it built "a whole set of automations, really a software factory, around managing the open source project". Slide: "Building a software factory is the solution." (07:05–07:35, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-04-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-06-18.jpg]]

### What a factory needs

- "The components of an effective software factory": Automation, Context + Skills, Human in the loop ("when things get stuck on the factory"), Self-improvement ("think of this as loops"). "It's really not that complicated to start" (07:50, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- Done right, "Agents help: Contributors Contribute, Maintainers Maintain" (08:30, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- "There's nothing special about open source here. Every sizable project can benefit from a factory." He predicts every company and open-source project "will have at its core a software factory kind of like the way that CI/CD became just like oh of course you have that" ([08:40](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=520s)–08:58, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-07-50.jpg]]

### Touring the factory floor

- The factory floor is "basically a graph of steps" defining how software gets built for your product, and "it looks pretty similar for every product": things come in, flow through and get stuck at certain points (09:05) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- **Inputs** are ideas from your team or users, arriving through channels: task trackers, Slack or Teams, the terminal or IDE, and monitoring systems (09:25, slide "1. Inputs") ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- **Triage** is "a really important step": an agent looks at each issue as it comes in; if it is easy and unambiguous, just implement it. "This is how you can actually get going with a factory." Hard issues go to a spec agent (10:03) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Issue Triage]].
- **Specs**: Warp has an agent write two: a product spec ("What are the product behaviors and invariants") and a tech spec ("What's the architecture and code shape") (10:36, slide "3. Specs") ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Spec-Driven Development]].
- **Implementation**: a coding agent running somewhere in the cloud makes a diff; any of many coding agents can do it (10:50) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- **Review** is "in many ways the most painful part". Have an agent do code review first; over time deciding when humans review becomes "a risk management exercise", but keep a step where humans can (11:00–11:20) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Code Review Agents]].
- **Verification**, "very important ... for certain types of apps": computer use, where the computer uses the code the agent produced and records videos and screenshots; CI/CD still applies (11:20–11:46) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Agent Verification]].
- **Monitoring**: agents do not stop when code ships; they watch whether it crashes and whether it is used, and that output feeds back into the top of the factory. Slide "8. Monitoring": "Create agents to respond to production events", e.g. server error → automated fix (11:46–12:15, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-10-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-11-50.jpg]]

### Build or buy, and the factory primitives

- He mentions a talk earlier that day where Uber described an internal version of such a factory. Most organizations can build a simple version easily, but one that scales takes "a lot of stuff", so "you should probably [be] focusing on your own product not building this infrastructure" (12:00–12:36) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- The "a lot of stuff" slide is a dense requirements list ("not supposed to read this"), for example Slack- and GitHub-initiated agent runs, CI and scheduled triggers, intent classification and routing, durable execution, human-in-the-loop gates, bounded retry and rollback, workflow versioning, per-run and per-user cost guardrails, isolated per-run sandboxes, non-human identity for agents, governed MCP gateway, secrets handling, rule and skill evals. Several items name Webflow, so the list appears to come from one company's requirements (12:16, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- "The factory primitives" (13:05, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]):
  - Entry points: Terminal (Agentic Development Environment), Oz Web, Integrations, CLI/API/SDK, Mobile, each an agent dashboard.
  - Agent Control Plane: Agent Configuration (Skills, Model / Harness, Environments, Tools / MCP, Permissions, Memory), Orchestration (Smart Agent Routing, Rules), Administration (Cost Controls, Governance, Billing, User Management, Evals).
  - Agent Execution: Hosting and Deployment (Warp Hosted Cloud, Self-hosted Infra), Multi-harness (Warp Agent, Claude Code, Codex), Multi-agent (Orchestrator Agent, Validator Agent, Builder Agent).
  - Agent Data Plane: Artifacts, Warp Drive, Skills, Memory, Knowledge Bases, Rules.
- In the talk: ways to get work in; a control plane that distributes work across the factory floor; cloud sandboxes where the work happens, with a choice of harness and model; and "a really important thing", a data plane under the factory "that lets agents remember what they've done, learn, improve over time" (12:36–13:24) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Orchestration Engineering]] and [[Memory Engineering]].
- Inference: this is an earlier, four-layer version of the seven-layer "Factories Stack" in [[2026-11-09 How to Build a Software Factory That Improves Itself#The factories stack]]; the later stack adds Factories-as-Code, Inference and Improvement as their own layers.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-12-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-13-22.jpg]]

### Measure and improve: skill loops

- "The factory is not just like a product. It's also a mindset": measure efficiency (how much software shipped, at what cost in human time and token time) and improve it over time (13:24–13:50) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Factory Metrics]].
- Loops "sound complicated, they're not that complicated": agents improve by observing what they do and where they fail. A common one is a skill loop: factory agents run skills, and observer agents watch how the skills are applied, look for issues and improve the skills. Example: a code review agent leaves comments, senior engineers correct them, and an observer agent uses those corrections to improve the review agent for the next run ([13:58](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=838s)–14:44) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Self-Improvement Loop]].
- Slide "And you need loops for improving this system.": Inner loop `issue-triage/SKILL.md` (new issues get created → triage agent classifies issues) linked to an Outer loop `improve-issue-triage/SKILL.md` (skill updater reviews comments → agent PRs improvements to skills) (14:20, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). See [[Inner Loop and Outer Loop]] and [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-14-44.jpg]]

### Where this leaves engineers

- "You're not just building the product, but you're building the thing that builds the product." It is closer to process engineering or manufacturing; he is "trying very hard" to get Warp's team into this mindset and "it's not always easy" (14:44–15:10) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- Is it a bummer? It depends on where your joy is: everyone will write less code; if your joy is shipping product, "it's never been a better time". "Everyone in here is going to code less, but they're going to ship more." He calls factory engineering "meta engineering": how do you engineer your system of agents (15:16–15:54) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). Closing slide: "We are all becoming factory engineers." See [[Product Engineer]].
- Starter repo: "Cloud Factory Demo", "the canonical source for a simple cloud factory: a set of agent skills and GitHub Actions workflows for moving work from an incoming issue to a verified change". It uses Warp's agent platform, but "you honestly you don't have to use it"; it shows how to set up a triage or spec-writing agent (16:20, slide) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]). The QR code's URL is not given in the transcript or description.

![[raw/assets/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll/00-16-20.jpg]]

### Q&A

- Build vs buy, given he builds factories himself: "everyone's going to deploy some sort of factory", and the engineering challenge left is tuning it: "are these the right skills for my domain? Is this factory building my product in the right way?" Most companies should still focus on their core product ([17:00](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1021s)–17:49) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- Advice for new graduates: adaptability, critical thinking and speed of learning matter most; there is still "a ton of value" in understanding the underlying systems and architecture and being able to reason about the code and the specs agents write. Warp is "hiring more people than we've ever hired" and looks for "really adaptable product focused thinkers"; he says the story of people not being hired because of AI is not Warp's experience (17:52–19:12) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).
- Taste: the factory metaphor "can kind of sound like mechanizing or dehumanizing", but "the only thing that matters is like are you building something useful?" A factory turning out things no one cares about is pointless; "human taste, human input, human product sense, humans like guiding at those touch points where you can't automate stuff is absolutely like essential" ([19:12](https://www.youtube.com/watch?v=tUPPVhBBcoM&t=1152s)–20:06) ([[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]).

## Entities

- [[Zach Lloyd]] (speaker), [[Warp]] (his company), [[Warp Factories]] (Inference: the "Warp agent platform" and the factory primitives describe the product later shown as Warp Factories; this talk never uses that name).
- [[Claude Code]] and [[Codex]] (harnesses on the primitives slide), Cursor (named in the autocomplete era).
- Passing mentions: Google Docs, GitHub Copilot, Same.dev (clone example on a slide), Hacker News, Slack, Teams, Uber (an internal factory described in another talk that day), Webflow (named on the requirements slide), Oz Web and Warp Drive (Warp product names on the primitives slide), GitHub Actions (starter repo).

## Concepts

- [[Software Factory]], [[Assistance vs Automation]], [[Issue Triage]], [[Spec-Driven Development]], [[Code Review Agents]], [[Agent Verification]], [[Human-in-the-Loop]], [[Self-Improvement Loop]], [[Inner Loop and Outer Loop]], [[Agent Skills]], [[Orchestration Engineering]], [[Memory Engineering]], [[Factory Metrics]], [[Product Engineer]], [[AI Slop]].

## Notable Quotes

- "Software engineering will become factory engineering." (slide, 01:36).
- "There's nothing that complicated about loops. This loop says a cloud software factory. This loop could literally just say like the software development life cycle." (03:22).
- "One of the main reasons that Warp open source[d] was to build a public factory." (04:30).
- "There's nothing special about open source here. Every sizable project can benefit from a factory." (slide, 08:40).
- "You're not just building the product, but you're building the thing that builds the product." (14:58).
- "Everyone in here is going to code less, but they're going to ship more." (15:43).
- "We are all becoming factory engineers." (slide, 15:54).

## Transcript Corrections

- 02:10 "Claude code" → "Claude Code" (VOCABULARY.md, wiki page [[Claude Code]]).
- 01:55 "cursor co-pilot" → "Cursor, Copilot" (context: named as AI autocomplete tools; slide "AI Autocomplete").
- 06:18 "a data mode" → "a data moat" (Inference: context; the slide lists "Data" among advantages).
- 16:20 "Warps agent platform" → "Warp's agent platform" (context).

## Open Questions

- 11:00: "people are a little bit tired of reviewing identical slop" [?]; perhaps "agentic slop" or "AI slop". Paraphrased as review being the most painful step; the word is not used in claims.
- 11:46: "our agents don't stop in your factory when code is shipped" [?]; read as "your agents"; the meaning (agents keep monitoring after ship) is clear from the slide.
- Numbers changed between the two Warp talks: here 60,000+ stars (slide 62K) and 800,000+ active developers; in [[2026-11-09 How to Build a Software Factory That Improves Itself]] about 65,000 stars and almost a million. Inference: growth between the July World's Fair and the 14 Oct 2026 talk, not a contradiction.
- The starter repo "Cloud Factory Demo" is only shown as a QR code; its URL and contents are not in raw/. A possible source to capture.
- The talk earlier that day where Uber described its internal factory (given by "my friend Adam") is not in raw/; a possible source.
- The requirements slide at 12:16 names Webflow repeatedly; the talk does not say whose list it is.
- Update 2026-12-30: the Uber talk is now in the wiki as [[2026-08-21 Building Blocks for Uber's Software Factory]] (Uday Kiran Medisetty and Adam Huda, "my friend Adam"); Uber built its whole factory stack in-house, against Lloyd's build-or-buy advice. See [[Software Factory]] Open Questions.
- Update 2026-12-30: the skill loop's demo repo is shown in [[2026-09-27 Building Self-Improving Agent Software Factories]] as `warpdotdev-demos/issue-triage-loop`, with skills named `triage-issue` and `improve-triage-skill` rather than the slide's names; whether it is the "Cloud Factory Demo" starter repo is not stated.
