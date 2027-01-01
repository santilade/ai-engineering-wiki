---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]"]
related: ["[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[Case Harness]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[Cognition]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Model Gateway]]", "[[Product Engineer]]", "[[Decision Log]]", "[[Spec-Driven Development]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Issue Triage]]", "[[Semantic Layer]]", "[[Self-Improvement Loop]]", "[[Deterministic Agent Guardrails]]", "[[Memory Engineering]]", "[[Human-in-the-Loop]]", "[[OpenCode]]", "[[Model Context Protocol]]", "[[Cloudflare]]", "[[2026-04-28 Cross-App Access for MCP]]", "[[Cross-App Access]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies, tools, security]
aliases: [WorkOS CLI, AuthKit, TARS, Horizon, Work OS]
---

WorkOS is a company whose authentication product, AuthKit, ships as SDKs for many frameworks and languages (AuthKit Next.js, AuthKit React, WorkOS Node, Kotlin, Ruby, PHP). Its developer experience team, including [[Nick Nisi]], builds both an internal agent harness and agent-driven tools for customers ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). Its product engineering team runs an internal software factory, TARS on top of Horizon, built around the company's own planning process and an internal MCP gateway ([[2026-09-27 No That's Not a Software Factory]]). It was a platinum sponsor of AI Engineer Europe 2026 ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Details

- **WorkOS CLI.** `workos install` detects the project type (Next.js, TanStack Start, Ruby), installs AuthKit, can replace an existing Auth0 setup, and provisions a WorkOS account the user can claim later, in under five minutes, for "zero friction" onboarding ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- The CLI's early failure: in a TanStack Start project it reported "Integration Complete" after editing `start.ts`, which has an implicit contract with the bundler; the build then failed ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-12.jpg]]

- **Skills for the CLI.** Nisi first generated more than 10,000 lines of skills from the WorkOS docs (10,739 on the slide), each tagged with a hash of its docs section; evals took 68 minutes per scenario and results got worse. The replacement is 553 lines of hand-written gotchas (for example, in Next.js you cannot call redirects outside the proxy), at 6 minutes per scenario ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). See [[Agent Skills]], [[Skill Evals]].
- Nisi frames the company's "agentic experience" as equal to developer experience, because "increasingly the pipeline to get to that developer is through agents" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- **Software factory: TARS and Horizon** (Ryan Cooke, Product Engineering; World's Fair, 2 July 2026) ([[2026-09-27 No That's Not a Software Factory]]):
  - First version: a sandbox on Cloudflare running OpenCode, fed prompts. It was "pretty indistinguishable" from engineers running Claude Code on laptops, so WorkOS moved to encoding its engineering process into the factory ([[2026-09-27 No That's Not a Software Factory]]).
  - **TARS** is the product people use, in Slack, Linear, GitHub and a web UI; it receives instructions, opens PRs, reports status and subscribes to webhooks, so a completed Linear ticket makes it pick up the next unblocked one. **Horizon** is the infrastructure: Cloudflare Containers, webhook-driven orchestration, an OpenCode runtime, warm-pooled sandboxes, "event loop from Linear to repo and back" ([[2026-09-27 No That's Not a Software Factory]]).
  - Process encoded: WorkOS has no product managers on teams; engineers write a Hilltop document (a PRD with purpose, customer voice, competitive analysis, early designs, milestones). A PM agent drafts the Hilltop from a brief, splits approved work into issues with dependency chains, humans review and add context, an implementation agent works issues as they unblock, humans review the PR, and after merge Horizon unblocks the next issue ([[2026-09-27 No That's Not a Software Factory]]). See [[Spec-Driven Development]], [[Product Engineer]].
  - A `/kickoff` Slack command creates the Linear project, Notion brief, Hilltop draft, decision log and open questions; the demo project was an internal KEK API for Vault, a WorkOS product Cooke leads ([[2026-09-27 No That's Not a Software Factory]]). See [[Decision Log]].
  - The MCP gateway ("context engine") connects internal systems including Snowflake semantic tables, with tool descriptions that say how WorkOS organizes data; it is now used from Slack and by other internal tools. Devin and local Claude Code read the same tickets and docs through MCP ([[2026-09-27 No That's Not a Software Factory]]). See [[Model Gateway]].
  - TARS also triages Slack bug reports and support requests in shared customer channels, and is building WorkOS's own sandbox infrastructure to replace sandboxes-as-a-service. Next is a memory layer scoped per user, per team and org-wide by WorkOS identity ([[2026-09-27 No That's Not a Software Factory]]).
  - Measures: defect rate, time to recovery and adoption (engineers moving from local harnesses to cloud sandboxes), not PR counts; no values are given ([[2026-09-27 No That's Not a Software Factory]]). See [[Factory Metrics]].
  - Authorization for the factory's agents is unsolved, by Cooke's account ([[2026-09-27 No That's Not a Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos/00-03-48.jpg]]
- Auth for agent clients (Garrett Galow, head of product, April 2026): WorkOS powers login for Anthropic, Cursor and OpenAI and implements the client side of [[Cross-App Access]] (SSO with XAA, ID-JAG request, token exchange) for Cursor and Anthropic; server-side support was "soon" ([[2026-04-28 Cross-App Access for MCP]]).

## Relationships

- Employs [[Nick Nisi]], who built the internal harness [[Case Harness|Case]] ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Employs Ryan Cooke, who presented the TARS and Horizon factory ([[2026-09-27 No That's Not a Software Factory]]).
- Uses [[Cognition]]'s Devin alongside its own agent ([[2026-09-27 No That's Not a Software Factory]]).

## Open Questions

- Horthy's essay lists WorkOS among companies whose agent factories ship "on the order of 75%" of their code ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]); Cooke's talk gives no share and argues such output numbers are the wrong measure ([[2026-09-27 No That's Not a Software Factory]]).
- Nisi's [[Case Harness|Case]] (developer experience) and Cooke's TARS (product engineering) are both internal WorkOS agent systems; neither source says whether they share infrastructure.
