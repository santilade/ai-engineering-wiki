---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]"]
related: ["[[2026-11-20 How to Build an Agent That Builds the Culture]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[Enterprise AI Adoption]]", "[[Factory Metrics]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Stripe Minions]]", "[[Modal]]", "[[Shadow AI]]"]
supersedes: []
superseded_by: []
tags: [enterprise, software-factories, coding-agents, background-agents]
aliases: [Inspect, Ramp, Review Buddy, Ramp's Inspect]
---

Inspect is the background coding agent that Ramp (the corporate card and spend-management company) built for itself starting in late 2025: every session runs remotely in a sandbox and is multiplayer and public inside the company, and it is reachable from its own UI, Slack and Linear. By November 2026 Ramp says it writes and ships about 75% of Ramp's code, and it is sold outside Ramp at inspect.com ([[2026-11-20 How to Build an Agent That Builds the Culture]]). Not to be confused with the UK AISI "Inspect" evaluation harness mentioned on [[METR]].

## Details

- Architecture (Ona's slide, spring 2026): a background agent with full dev context, a sandboxed VM on [[Modal]] running the full stack (Vite, Postgres, Temporal), wired into Sentry, Datadog, LaunchDarkly, Buildkite, GitHub and Slack, with image snapshots rebuilt every 30 minutes for near-instant start ([[2026-05-23 The Missing Primitive for Agent Swarms]]). Ramp's own slide: sandboxes in under 5 seconds, all internal context wired up, agents working multiplayer ([[2026-11-20 How to Build an Agent That Builds the Culture]]).
- Ramp's background-agent blog post set the "standard setup" others copy (sandbox, agent session, prompt, PR you merge); WorkOS likens its Horizon factory to Inspect and [[Stripe Minions]] ([[2026-09-27 No That's Not a Software Factory]]).
- One agent for the whole company: improvements anyone proposes reach everyone, often invisibly; usage was never mandated (self-reported) ([[2026-11-20 How to Build an Agent That Builds the Culture]]).
- Every change shows its work: PRs carry the session conversation, tool calls, before and after screenshots and a verification agent's browser recording ([[2026-11-20 How to Build an Agent That Builds the Culture]]). See [[Agent Verification]].
- Review Buddy: an in-house code review agent two Ramp engineers built on Inspect's pull-request automation triggers, replacing a rotation of off-the-shelf review products ([[2026-11-20 How to Build an Agent That Builds the Culture]]). See [[Code Review Agents]].

## Relationships

- Peers: [[Stripe Minions]] (Stripe), WorkOS Horizon. Discussed on [[Enterprise AI Adoption]] as an adoption-by-default case and on [[Factory Metrics]] for its share figures.
- See also: [[Shadow AI]].

## Open Questions

- Ramp's share of AI-written work differs by source and date: ~30% of merged PRs by Inspect (spring 2026), >50% of merged PRs from AI (July 2026), about 75% of code (Horthy; Bruggeman, November 2026). See [[Factory Metrics]].
