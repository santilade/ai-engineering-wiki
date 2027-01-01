---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/dex-horthy/transcript.txt]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]"]
related: ["[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Enterprise AI Adoption]]", "[[Stephanie Jarmak]]", "[[Sampled Review]]", "[[Agent Verification]]", "[[Frontier Development]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[AI Product Engineering]]", "[[Disposable vs Durable Software]]", "[[Factory Metrics]]", "[[Human-in-the-Loop]]", "[[Product Engineer]]"]
supersedes: []
superseded_by: []
tags: [enterprise, product, coding-agents, companies]
aliases: [Amp Code, ampcode, AmpCode, Sourcegraph Amp, Sourcegraph]
---

Amp is a coding agent and the company that builds it. It started in January 2025 inside Sourcegraph, a roughly 200-person enterprise code-search company, and was spun out as its own company with 21 people (spin-off completed May 2026), led by Quinn Slack, formerly Sourcegraph's CEO ([[2026-11-25 How 21 People Built a 100M Agent Company]]). It is the wiki's main example of a small company organized around its own agent.

## Details

- Product: work happens in shared threads (teammates can join and talk in a thread, and the agent listens); Orbs are its cloud agents; it has multiplayer, dictation and an Android app; plugins can add tools with human-approval dialogs (the site-admin plugin that sends bug-fix emails) ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Working model (as of November 2026, per its CEO): no task tracker, support system or PMs; one meeting a week; no code review, pushing to main about 130 times a day with about 10 minutes from push to production; a bug loop that fixes a report, finds everyone else affected in the logs, and emails them with $10 in credits after a human approves each email (about $390K credited since August 2026) ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Business claims: profitable, more than $100M ARR, 40 to 50 times more efficient than "old-fashioned companies" (self-reported, no method given) ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Positioning: "frontier" over "enterprise-ready" — best models with no admin restrictions, multi-tenant cloud only, consumption pricing ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- Other mentions in the wiki: Mitchell Hashimoto uses Amp's deep mode, which he says is basically GPT-5.2-Codex ([[2026-02-05 My AI Adoption Journey]]); Amp is one of the backers listed for the Agent Trace Spec ([[2026-05-03 Context Is the New Code]]); it is listed among coding harnesses a team can buy ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]); [[Stephanie Jarmak]] ran much of its evaluation platform at Sourcegraph ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).

## Relationships

- People: Quinn Slack (CEO), Thorsten Ball (team member) ([[2026-11-25 How 21 People Built a 100M Agent Company]]); [[Stephanie Jarmak]] (former evals lead at Sourcegraph).
- Concepts: [[Enterprise AI Adoption]], [[Sampled Review]], [[Agent Verification]], [[Frontier Development]].
- See also: [[AI Product Engineering]], [[Disposable vs Durable Software]], [[Factory Metrics]], [[Human-in-the-Loop]], [[Product Engineer]].

## Open Questions

- All operating and revenue numbers come from the CEO's talk; no revert rate, incident rate or independent revenue figure is published.
- Whether Sourcegraph (code search) continues as a separate company after the spin-out is not stated in the wiki's sources.
  - Partly answered (2027-01-01): Slack says investors and employees have "ownership in both" companies after the spin-out (04:46), which implies Sourcegraph continues separately (Inference); who leads it now is not stated ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
