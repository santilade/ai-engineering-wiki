---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-01-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-03-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-03-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-06-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-09-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-09-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-10-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-11-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-15-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-15-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-16-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-18-00.jpg]]"]
related: ["[[WorkOS]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Model Context Protocol]]", "[[Semantic Layer]]", "[[Memory Engineering]]", "[[Self-Improvement Loop]]", "[[Issue Triage]]", "[[Product Engineer]]", "[[Spec-Driven Development]]", "[[Decision Log]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Human-in-the-Loop]]", "[[Deterministic Agent Guardrails]]", "[[Cognition]]", "[[OpenCode]]", "[[Claude Code]]", "[[Stripe Minions]]", "[[Spotify Honk]]", "[[Dex Horthy]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Nick Nisi]]", "[[Cloudflare]]", "[[Ramp Inspect]]"]
supersedes: []
superseded_by: []
tags: [software-factories, factory-metrics, mcp, product-engineering, enterprise]
aliases: [No That's Not a Software Factory, Ryan Cooke WorkOS Talk, TARS and Horizon Talk]
---

An 18-minute talk by Ryan Cooke (Product Engineering, [[WorkOS]]) at the AI Engineer World's Fair (Expo Stage, 2 July 2026; posted 27 Sep 2026). His claim: "Sandbox + Model + Repo" is a necessary but incomplete software factory, because WorkOS's first version of it was indistinguishable from engineers running [[Claude Code]] on laptops; what differentiates a factory is encoding the company's engineering process (planning docs, ticket dependency chains, review, conventions) into it, and measuring outcomes rather than output. WorkOS's factory is TARS (the agent people talk to in Slack, Linear and GitHub) on top of Horizon (the infrastructure), fronted by an internal MCP gateway it calls the "context engine" ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). Video: https://www.youtube.com/watch?v=HvboD89DyQ8

## Key Points

### Output metrics hide what's working

- The "standard setup" since Ramp's background-agent post: a sandbox with your code, an agent such as a Claude Code or [[OpenCode]] session, a prompt, a PR you merge (00:26–00:53) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- The industry reports output: slide "The Industry Is Measuring Output" lists Ramp >50% of merged PRs from AI, Spotify 1,500+ AI-generated PRs merged, Stripe 1K+ merged PRs per week, Abnormal 13% and Coinbase 5% of merged PRs from AI, captioned "These are production rates. Not value-delivered rates." (01:26, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Factory Metrics]].
- Output metrics "can actually disguise how well these systems are working": a rising share or count of PRs does not show whether output drives outcomes. With full-time teams building the factory, WorkOS needs to know whether it adds value (01:59–02:36) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- The outcome they want: faster feature delivery. "The dream of the software factory is that it gives each of our engineers a small engineering team for themselves", so the result must be building and shipping more, and complex features getting built faster (02:37) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-01-26.jpg]]

### Why a basic sandbox wasn't enough

- WorkOS started like everyone else: a sandbox on Cloudflare with OpenCode inside, fed prompts. It "was not an incremental increase or an exponential increase over engineers just driving [Claude Code] on their laptops. It was actually pretty indistinguishable for us" (03:12–03:43). Slide: "Sandbox + Model + Repo = Necessary. Incomplete. Every serious team has checked this box. So what's left?" ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- The answer: "embed our engineering processes into the factory itself"; producing code is not sufficient, the factory should automate the other work engineers do to ship products (03:48) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-03-12.jpg]]

### TARS and Horizon

- Slide "What We Built: Horizon / TARS" (04:08, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]):
  - **TARS, the product**: "What users interact with. Slack, Linear, GitHub, web UI. Receives instructions, opens PRs, reports status." TARS subscribes to webhooks so it can track project progress as well as produce code.
  - **Horizon, the infrastructure**: "Cloudflare Containers, webhook-driven orchestration, OpenCode runtime. Warm-pooled sandboxes. Event loop from Linear to repo and back." Cooke likens it to Ramp's Inspect and Stripe's Minions; it sits in front of an MCP gateway.
- Webhooks move the factory from code work to product-engineering work. Linear tickets can block each other; because TARS gets a webhook when a ticket completes, it picks up the next ticket in the cycle, so a dependency map made during planning can be executed autonomously (05:22) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Between tickets an engineer can ask TARS to re-evaluate the Linear project and report missing tickets: "as you do work, you're learning about where the gaps in your plan" are, and the agent keeps the plan fresh (05:58) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-03-48.jpg]]

### The blueprint: Hilltop docs and the PM agent

- WorkOS runs a [[Product Engineer|product engineering]] culture: engineers own product functions and teams have no product managers. A ritual of that process is the Hilltop document, a PRD covering the project's purpose, what customers are saying, competitive analysis, early design screens and major milestones (06:32–07:28) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Slide "The Blueprint: WorkOS engineering culture, made executable": Hilltop Documents ("Write the narrative before writing code"), Small Teams ("Humans weigh trade-offs"), Dependency Chains ("Plans highlight blockers and branches"), Review-First Loop ("Confident AI reviews are easily merged") (06:30, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Given the Hilltop, an agent breaks it into units of work; when the Hilltop's Linear ticket is reviewed and approved, the webhook lets work start automatically: "we don't need a human to be shepherding this agent through every single step of the life cycle" (07:28–08:00) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- The PM agent, slide "Encoding the planning process" (08:09, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]):
  1. PM agent reads the Hilltop doc: divides the project into issues with explicit dependency chains.
  2. Human reviews and adds context: issues reflect real decisions; context injected for implementation.
  3. Implementation agent picks up issues: works in order as issues unblock.
  4. PR opened, human reviews: quality gate of correct diff, tests pass, lint clean.
  5. After merge, Horizon auto-unblocks: dependency graph evaluated; next issue starts immediately.
- Humans can step in at each stage, and commenting on AI-generated tickets with guidance is common; the point is the cold-start problem (08:36) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-06-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-11-58.jpg]]

### Demo: kicking off a project from Slack

- Project: a new internal API for Vault, a product Cooke leads. A `/kickoff` command in Slack with a few sentences creates the Linear project, the Notion brief, the Hilltop draft, a decision log and open questions; Cooke then fills in what is underspecified and hands back to TARS (08:55–09:31) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- On screen in `#proj-vault-kek-api`: "TARS bootstrap complete for Vault Internal KEK API" with a project home holding Brief, Hilltop and Decision Log; the brief is a draft whose Open Questions section flags ambiguities (auth model, schema and tenancy, latency budget, audit logging, DR posture, volume) to approve in Linear before implementation; "Decision logged: Defer rotation orchestration, DEK persistence, and KEK migration out of scope for v1"; later a list of five decisions logged from the Hilltop draft and "Hilltop draft is ready for review", asking reviewers to challenge anything wrong before `/breakdown` runs (09:04, 10:58, screen) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Decision Log]].
- The Linear project is seeded with process milestones as tickets: Write the Brief and Brief review (done), Write the hilltop doc, Hilltop Review, Security self assessment, Infra self assessment, Testing, Observability, Update SDKs, Changelog & Blog, Product Demo, Announce in `#all-shipped`, Close the loop with customers (09:54, screen) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Blank-page effect: more teams now write briefs and Hilltops because the agent seeds them. Agents sometimes "grossly [overestimate]" scope and the team cuts it, "but that's fine", since editing is simpler than setting up every primitive by hand (10:17–10:45) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- The same tickets and docs serve other agents: engineers point Devin ([[Cognition]]) at them, or a local Claude Code with Opus pulls them through MCP. The security team joins project channels to weigh in (11:02–11:46) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-09-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-09-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-10-58.jpg]]

### The MCP gateway as a context engine

- Early on WorkOS built its own MCP gateway, the "context engine": it connects to all internal systems and also builds system prompts and context on how and when to use each tool (11:59) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Model Gateway#The MCP gateway]].
- It connects to Snowflake, the main data lake, where WorkOS built semantic tables describing product utilization and customer conversations. The tool descriptions list the tables, what they contain and when to query them, which orients the agent to "how we use our tools, how we've organized [Linear and] Snowflake" (12:27–12:52) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Semantic Layer]].
- The surprise: the gateway is now used well beyond the coding agent, for example querying data and customers directly from Slack, and other internal tools are built on it (12:52–13:37) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- His advice to anyone starting a factory: invest in an internal MCP gateway that connects all your tools and describes how to use them and how you organize the information in them (13:37) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Model Context Protocol]].

### Bugs, support and owning the sandbox

- TARS listens through webhooks to bug reports in Slack, triages them and opens fix PRs. Many customers share Slack channels with WorkOS, and TARS triages their support requests because it can read the code and see where the customer is running into problems (14:07–14:46) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Issue Triage]].
- TARS is building WorkOS's own sandbox infrastructure, to move off sandboxes-as-a-service: they want deep control over session information and to move workloads around their infrastructure (14:46–15:14) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Agent Sandboxing]].
- Slide "Infrastructure alone doesn't produce this. Encoding how we build software did." (14:04, slide; frame pruned as text only) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

### Next: a company-wide memory layer

- An evergreen context of what each person works on, their team, the products they own, and at organization level "the semantics about [WorkOS] and how we do our work", usable by the factory and lifted out into the company's other AI tools (15:27) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Slide "Memory: The Next Layer. Learnings compound across the org, scoped by WorkOS identity, not by harness": Per-User (what this engineer works on, preferences, context from past sessions), Per-Team (how the team scopes work, conventions, team-level patterns and decisions), Org-Wide (WorkOS-wide standards, golden principles, company-level judgment calls) (15:14, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Memory Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-15-14.jpg]]

### How WorkOS measures success

- Slide "What Actually Differentiates a Software Factory": output metrics (PRs merged per week, % of code written by AI, lines of code generated, agent throughput, time to first token) against outcome metrics (feature delivery time improving? defect rate stable at scale? engineer leverage growing? does the agent follow your process? does the system compound over time?), with the quote "AI doesn't change the underlying quality of an org's engineering culture. Teams with strong practices get more out of AI than those without" (unattributed on the slide) (15:57, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).
- Concretely: defect rate and time-to-recovery metrics, because they worry about instability; and adoption as an anecdotal signal, engineers using TARS and choosing to move from local harnesses into cloud sandboxes (16:28) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-15-56.jpg]]

### Owning the infrastructure to self-improve

- Because they own the infrastructure they can see what happens in it and use that to self-improve the factory: point agents at sessions to find gaps, a skill to build because the agent made a mistake, skills now obsolete because the code changed since they were written six months ago (17:02–17:28) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Self-Improvement Loop]].
- Slide: "Every run ships work and produces the next set of fixes: better verification, clearer guidelines, tighter paved paths, so the platform learns faster than the failures repeat." and "Your product engineering process is the blueprint for every agent workflow you build." (16:56, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-16-56.jpg]]

### Wrap-up

- Slide "A Software Factory Is:" Sandbox + Model + Repo as the necessary condition, plus how you plan work (Hilltop docs, issues, dependency chains), how you scope features (small teams, explicit acceptance criteria), how you verify ("Enforced gates, not prose instructions") and your conventions (judgment calls that define your engineering culture). "The unlock isn't infrastructure. It's institutional knowledge, made executable." (18:00, slide) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Deterministic Agent Guardrails]].
- Unsolved at WorkOS: authorization. "This is something I don't talk about because we haven't figured it out yet for ourselves" (18:29) ([[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]). See [[Agent Permissions]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-18-00.jpg]]

## Entities

- [[WorkOS]] (speaker's employer; TARS, Horizon, the context engine, Vault). Ryan Cooke (speaker) has no page of his own; he appears in this source only.
- [[Cognition]] (Devin), [[OpenCode]], [[Claude Code]], [[Stripe Minions]], [[Spotify Honk]].
- Passing mentions: Ramp and its background agent Inspect, Abnormal, Coinbase, Cloudflare (Containers), Linear, GitHub, Slack, Notion, Snowflake, Opus.

## Concepts

- [[Software Factory]], [[Factory Metrics]], [[Model Gateway]], [[Model Context Protocol]], [[Semantic Layer]], [[Memory Engineering]], [[Self-Improvement Loop]], [[Issue Triage]], [[Product Engineer]], [[Spec-Driven Development]], [[Decision Log]], [[Agent Sandboxing]], [[Agent Permissions]], [[Human-in-the-Loop]], [[Deterministic Agent Guardrails]].

## Notable Quotes

- "This is just really output metrics that ... can actually disguise how well these systems are working." (01:26)
- "The dream of the software factory is that it gives each of our engineers a small engineering team for themselves." (02:37)
- "It was actually pretty indistinguishable for us." (03:43)
- "We don't need a human to be shepherding this agent through every single step of the life cycle." (08:00)
- "It's well worth your time to invest in an internal MCP gateway server." (13:37)
- Slide: "The unlock isn't infrastructure. It's institutional knowledge, made executable." (18:00)

## Transcript Corrections

- 00:26 "Ramp blogged about their inspects" → Ramp's Inspect, its background coding agent (Inference: context, and 04:38 "Inspects and Minions" pairs it with Stripe's Minions)
- 00:53 "a Claude code section or an open code" → "a Claude Code session or an OpenCode [one]" (slide "OpenCode runtime", VOCABULARY.md)
- 03:12 "an open code model router" → OpenCode (slide "OpenCode runtime"); Inference: "model router" may describe OpenCode's provider switching
- 03:12, 11:02 "cloud code", "local cloud code" → Claude Code (VOCABULARY.md)
- 05:58 "missing now tickets" → "missing new tickets" (context)
- 06:32 onward "hilltop" → Hilltop (description, slide "Hilltop Documents")
- 08:55 "Vaults" → Vault (screen "Vault Internal KEK API")
- 09:04 "Tarsin goes in" → "TARS then goes in" (Inference: context)
- 09:04 "the notion document" → Notion (context, screen shows notion.so link)
- 15:27 "Work OS" → WorkOS (description, slide)
- 17:28 "continues verification. Semi-online" → "continuous verification" (Inference: context); "Semi-online" left as [?]

## Open Questions

- "Semi-online" [?] (17:28): possibly a garbled phrase about verification done online or partly online; no slide shows it.
- Horthy's essay counts WorkOS among the companies whose agent factories ship "on the order of 75%" of their code ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]), while Cooke says WorkOS's first sandbox factory was "pretty indistinguishable" from local Claude Code and argues shares of AI code are the wrong measure. Different claims (share vs value) and dates, but the 75% figure for WorkOS is not in this talk.
- Ramp's number differs: this slide gives ">50% of merged PRs from AI"; Horthy's essay groups Ramp with ~75% of code ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]). PRs and code are different measures, and the dates differ.
- Stripe's "1K+ merged PRs per week" matches the workbook's 1,000 (up to 1,300+) per week for [[Stripe Minions]] ([[2026-10-13 Modern AI Engineering Workbook]]); Spotify's "1,500+" matches [[Spotify Honk]]'s November 2025 figure. Abnormal (13%) and Coinbase (5%) appear nowhere else in the wiki and the slide gives no dates or sources.
- No outcome numbers are shown: the talk names defect rate, time to recovery and adoption as WorkOS's measures but gives no values, before or after.
- Contrast with [[Uber]]: Uber also runs an MCP gateway, one of its six factory building blocks, but stresses its token savings; Cooke stresses the tool descriptions as context and the gateway's reuse outside coding ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Authorization for factory agents is unsolved at WorkOS, an auth company, by its own account (18:29).
- Name collision: "Inspect" is also the UK AISI evaluation harness mentioned on [[METR]]; Ramp's Inspect is a different product.
