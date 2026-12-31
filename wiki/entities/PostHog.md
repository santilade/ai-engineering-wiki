---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]", "[[raw/software-factories/dex-horthy]]"]
related: ["[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Memory Engineering]]", "[[Agent Benchmarks]]", "[[Greptile]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, posthog, product-analytics, self-driving]
aliases: [PostHog Self-Driving, Replay Vision, PostHog Scouts, StampHog]
---

PostHog is an open-source product platform (analytics, session replay, experiments, feature flags, error tracking, data warehouse). Its "self-driving" product turns product signals into ranked reports and sandboxed PRs, and PostHog uses it heavily on itself ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).

## Details

- Self-driving (vendor-reported, July–October 2026): 315k+ reports, 66k+ PRs created, 23k+ merged, 2.8M+ sandboxes, 10.7k orgs reached ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Components: triggers (issues, errors), about 40 internal sources plus external ones, a research pipeline that groups and filters, scouts (scheduled agents with markdown memory), Replay Vision (a vision encoder over session recordings), a report-ranking model, follow-up checks after merge, and stacked feature PRs ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Internal engineering: up to 10,000 PRs a month; an in-house review pipeline with isolated review, cross-vendor validation and implementation agents; StampHog approves simple PRs from authors with good history in that code; about 2–2.5 trillion tokens a month ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Named by Dex Horthy as a feature-flag system to give agents ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Relationships

- Former customer of [[Greptile]] (and CodeRabbit), replaced by its own reviewer ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
