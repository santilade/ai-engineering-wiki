---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-15-our-agents-shipped-6000-prs-now-they-build-features-alex-leb]]", "[[raw/software-factories/dex-horthy]]", "[[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]"]
related: ["[[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]", "[[Issue Triage]]", "[[Code Review Agents]]", "[[Memory Engineering]]", "[[Agent Benchmarks]]", "[[Greptile]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]", "[[Agent Security]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, posthog, product-analytics, self-driving, security, tools]
aliases: [PostHog Self-Driving, Replay Vision, PostHog Scouts, StampHog, PostHog Wizard, Warlock, Context Mill]
---

PostHog is an open-source product platform (analytics, session replay, experiments, feature flags, error tracking, data warehouse). Its "self-driving" product turns product signals into ranked reports and sandboxed PRs, and PostHog uses it heavily on itself ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).

## Details

- Self-driving (vendor-reported, July–October 2026): 315k+ reports, 66k+ PRs created, 23k+ merged, 2.8M+ sandboxes, 10.7k orgs reached ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Components: triggers (issues, errors), about 40 internal sources plus external ones, a research pipeline that groups and filters, scouts (scheduled agents with markdown memory), Replay Vision (a vision encoder over session recordings), a report-ranking model, follow-up checks after merge, and stacked feature PRs ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Internal engineering: up to 10,000 PRs a month; an in-house review pipeline with isolated review, cross-vendor validation and implementation agents; StampHog approves simple PRs from authors with good history in that code; about 2–2.5 trillion tokens a month ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- Named by Dex Horthy as a feature-flag system to give agents ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- PostHog Wizard (Sarah Sanders, 2026): an agentic CLI that installs PostHog into a codebase in five to six minutes, about 8,000 users a week (vendor figure); its context mill ships docs, prompts and example apps as skill bundles over MCP, and the open-source Warlock scanner checks that content and the agent's output with YARA rules ([[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]).
- Chosen by an agent: asked for the best analytics service, Claude Code recommended PostHog over Mixpanel because of its MCP and API, and Liad Yosef's team switched (June 2026) ([[2026-09-16 Rebuilding the Web for Agents]]).

## Relationships

- Former customer of [[Greptile]] (and CodeRabbit), replaced by its own reviewer ([[2026-12-15 Our Agents Shipped 6000 PRs PostHog Self-Driving]]).
- See also: [[Software Factory]].
