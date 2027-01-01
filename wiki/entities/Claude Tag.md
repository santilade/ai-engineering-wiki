---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]", "[[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/enterprise/ai-engineer/2026-09-03-your-company-brain-will-leak-secrets-how-we-stopped-it-for-b]]"]
related: ["[[Anthropic]]", "[[Lance Martin]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-07-06 Field Guide to Fable]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Harness Engineering]]", "[[Claude Code]]", "[[Claude Managed Agents]]", "[[Capability Overhang]]", "[[GitHub Ace]]", "[[Long-Running Agents]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-08-22 Give the Agent a Budget Not a Token]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[AI Product Engineering]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [software-factories, anthropic, products, agent-harness, product]
aliases: [Org-Level Harness, Org-Level Harnesses, Multiplayer Harness]
---

Claude Tag is [[Anthropic]]'s proactive, multiplayer agent, reached through Slack. [[Lance Martin]] presents it as the first "org-level harness": one harness that everyone in an organisation can use, with its own identity and credentials and access to organisation-wide context ([[2026-07-22 Claude for Long-Horizon Tasks]]).

## Details

- Not "just a Slack bot": the reaction at release was "Ah, Slack bot", but what matters is "a very very rich kind of system underneath it" ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Single-player vs multiplayer: [[Claude Code]] runs on your machine with local context you have configured; Claude Tag is shared by the organisation, its identity and credentials "are not tied to a given user", and it reads organisational context ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Uses Martin names: checking others' work before running an experiment, deduplicating findings, internal research, and a fully configured harness for new employees on day one, where a personal harness can take weeks or months to set up with the right connectors ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Proactive: it can be configured to alert people to things in the org context they might need to know, where locally scoped agents only react to steering ([[2026-07-22 Claude for Long-Horizon Tasks]]). [[Thariq Shihipar]] likewise says Claude Tag "acts proactively", waking itself to work in multiplayer settings ([[2026-07-06 Field Guide to Fable]]).
- Inside Anthropic (October 2026) the company is "very like Claude Tag pilled": Claude Tag reviews the last 24 hours of Jira activity and proposes ticket changes ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Martin's predictions from it: harnesses that work across organisations and many users on longer time frames, proactive async agents, and one harness steered by many people at once ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Monzo's Agent Chip, a Slack agent triggered by an emoji reaction or mention since January 2026, does similar work; its builders joke that they "built Claude Tag 6 months before Anthropic released it" (Oct 2026) ([[2026-10-20 A Bank Built Its Own Coding Agent]]).
- Used by Anthropic's CI team to own feature-flag rollouts from Slack: it asks clarifying questions, ramps flags on canary and proposes production promotion, with each action stamped with the agent's identity (Sachin Malhotra, July 2026) ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- How Anthropic uses it (Mike Krieger, 2026): "most usage is actually much more delegating ... via tagging", with Claude Code kept for interactive work; multiplayer visibility raises ambition, as when a colleague made Claude responsible for a part of the code base, a feedback channel and API changes. The host put it at 60-something percent of Anthropic's code (unconfirmed) ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

## Relationships

- Product of [[Anthropic]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Inference: [[GitHub Ace]] (April 2026) is another multiplayer agent environment, built around shared sessions rather than a Slack identity.
- An example of the org-level layer in [[Harness Engineering]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).

## Open Questions

- The sources do not describe how Claude Tag scopes permissions when its credentials are not tied to a user, or which connectors it has.
- Tanmai Gopal (PromptQL, June 2026) argues Claude Tag did not become the company brain because its per-channel memory is "one more silo", and his design gives the agent no credentials of its own, the opposite of Claude Tag's organisation-level identity ([[2026-09-03 Your Company Brain Will Leak Secrets]]).
