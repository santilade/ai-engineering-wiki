---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-12.jpg]]"]
related: ["[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[Case Harness]]", "[[Agent Skills]]", "[[Skill Evals]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies]
aliases: [WorkOS CLI, AuthKit]
---

WorkOS is a company whose authentication product, AuthKit, ships as SDKs for many frameworks and languages (AuthKit Next.js, AuthKit React, WorkOS Node, Kotlin, Ruby, PHP). Its developer experience team, including [[Nick Nisi]], builds both an internal agent harness and agent-driven tools for customers ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). It was a platinum sponsor of AI Engineer Europe 2026 ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Details

- **WorkOS CLI.** `workos install` detects the project type (Next.js, TanStack Start, Ruby), installs AuthKit, can replace an existing Auth0 setup, and provisions a WorkOS account the user can claim later, in under five minutes, for "zero friction" onboarding ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- The CLI's early failure: in a TanStack Start project it reported "Integration Complete" after editing `start.ts`, which has an implicit contract with the bundler; the build then failed ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-07-12.jpg]]

- **Skills for the CLI.** Nisi first generated more than 10,000 lines of skills from the WorkOS docs (10,739 on the slide), each tagged with a hash of its docs section; evals took 68 minutes per scenario and results got worse. The replacement is 553 lines of hand-written gotchas (for example, in Next.js you cannot call redirects outside the proxy), at 6 minutes per scenario ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). See [[Agent Skills]], [[Skill Evals]].
- Nisi frames the company's "agentic experience" as equal to developer experience, because "increasingly the pipeline to get to that developer is through agents" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Relationships

- Employs [[Nick Nisi]], who built the internal harness [[Case Harness|Case]] ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
