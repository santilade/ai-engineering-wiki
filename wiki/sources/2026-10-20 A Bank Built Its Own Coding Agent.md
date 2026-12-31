---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-00-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-01-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-02-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-04-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-06-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-08-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-10-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-10-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-12-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-14-16.jpg]]"]
related: ["[[Model Context Protocol]]", "[[Model Gateway]]", "[[Agent Sandboxing]]", "[[Agent Readiness]]", "[[Issue Triage]]", "[[Claude Tag]]", "[[Human-in-the-Loop]]", "[[Factory Metrics]]", "[[Software Factory]]", "[[Zach Lloyd]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Harvey]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, cloud-agents, mcp, regulated-industries]
---

A 15-minute talk by Felippe Felisola Caso and Francesco Galletta of Monzo, the UK digital bank, at AI Engineer New York (13 October 2026; posted 20 October 2026), titled on the slide "Compound value from building Monzo's in-house agent using LLMs". Agent Chip started in January 2026 as a Slack emoji you react with to turn a message into a prompt; it now authors over 10% of merged PRs across Monzo's tech teams and runs more than 1,800 tasks a day (Monzo-reported). Their explanation is "LLMs" read as "lots of little multipliers": a platform Monzo already had (alerting, monitoring, staging, queues, deployment), an MCP gateway, and a sandboxed agent orchestration system, which together turn the agent itself into a building block ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). Video: https://www.youtube.com/watch?v=adfw3xJBx1o

## Key Points

### Scale and the agent

- Slide (00:44): engineers maintain over 3,000 backend services, over 12,000 data warehouse models and dozens of ML predictors (credit and financial-crime decisions among them) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- The `#agent-chip` channel went viral in January 2026: "Write a prompt, react with (agent-chip). Profit." It became "an always available teammate" in Slack: answer questions, explain architecture, do code reviews, take Linear tickets (01:37–02:43) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- Today Agent Chip "authors over 10% of all merged PRs across tech" (data, ML, backend, app) and runs more than 1,800 tasks a day; business users use it to answer questions and write queries (02:53) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Factory Metrics]].
- On [[Claude Tag]]: "Are we saying that we want to brag that we built Claude Tag 6 months before Anthropic released it? We could be" (03:40) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- Context: they cite a Pragmatic Engineer piece on the state of the tech industry in 2026 quoting a post from X, "if you're not building your own AI coding harness, are you even a serious tech company?" (01:22) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-00-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-02-52.jpg]]

### Lots of little multipliers

- What made Agent Chip work quickly was the existing platform (slide, 04:44): queuing abstractions, third-party integrations, monitoring, alerting, database abstractions, a staging environment, easy deployment ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Agent Readiness]].
- Step 1, an MCP gateway, built first for local coding agents: internal services and knowledge sources sit behind a Monzo MCP server that handles authentication and authorization per agent and gives "deterministic behavior" in choosing what to expose (05:04–05:59) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Model Context Protocol]] and [[Model Gateway]].
- Step 2, the agent orchestration system (05:59–08:37): remote agents run in sandboxes in an isolated Kubernetes namespace, separate from production, because "we are a bank, we live in a regulated environment, so we want to make sure that the non-determinism from the agents is controlled". Each sandbox pod has an agent image (the exact CLIs, environment and credentials it gets, via the gateway) and a proxy that grants only chosen egress (GitHub, for example); the agent runs in "the box inside the box inside the box" ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-06-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-08-22.jpg]]

### The agent as a building block

- With those blocks, Slack, GitHub, Linear and internal systems all connect to the orchestration system, and Agent Chip becomes a block other teams build on (08:37–09:20) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- Observed outcomes: more breadth and volume of tasks per engineer, because "we don't need people to be babysitting their agents"; routine processes automated so humans focus on ambiguous problems (09:30) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- Incident mode (10:00): when an incident is declared, Agent Chip joins the channel and posts a plan (read the channel; investigate logs, metrics, traces, pod health and config changes; keep a live summary; post findings with source references; open a draft PR if it finds a likely fix with high confidence; monitor up to 60 minutes or until "incident resolved"). "We don't want the agent to be saying a lot of things during an incident"; humans control how much it does ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Issue Triage]].
- Squad-ask channels (10:42): Agent Chip drafts answers to cross-team questions for a human in the loop, sometimes resolving the ask itself ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]). See [[Human-in-the-Loop]].
- Agent Chip On Call (11:26): watches dbt alert failures and investigates, opening a draft fix PR if genuine; a proactive version watches backend changes for likely effects on data before the next batch run ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).
- Non-engineers ask Agent Chip for a working draft tested in staging, "and then, and only then, involve an engineer" for review and deployment; "this doesn't change the rigor" (12:12–12:57) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-10-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-12-06.jpg]]

### Why keep building it in-house

- Composable (a building block for new use cases with Monzo's security requirements built in); provider-agnostic ("the little blue-green agent box … can be very easily swapped" for any model); and moving to a bigger development window (backend, app, staging, data tests, maybe predictors). "Doesn't mean that we are necessarily married to Agent Chip until the end" (12:57–15:06) ([[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]).

![[raw/assets/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso/00-14-16.jpg]]

## Entities

- Monzo: the bank; no page of its own (single source). Agent Chip: its in-house agent, described here.
- [[Model Context Protocol]]: Monzo's MCP gateway.
- [[Claude Tag]]: named as Anthropic's later product doing what Agent Chip does.
- Plain mentions: Slack, GitHub, Linear, dbt, Kubernetes, Gergely Orosz (The Pragmatic Engineer).

## Concepts

- [[Agent Readiness]] (platform as multiplier), [[Model Gateway]] (MCP gateway), [[Agent Sandboxing]] (isolated namespace, egress proxy), [[Issue Triage]] (incident mode, on-call), [[Human-in-the-Loop]] (drafts for humans), [[Factory Metrics]], [[Software Factory]].

## Notable Quotes

- "LLMs in this case stands for lots of little multipliers" (03:52).
- "We are a bank, we live in a regulated environment, so we want to make sure that the non-determinism from the agents is controlled" (06:50).
- "We don't want the agent to be saying a lot of things during an incident and testing hypotheses live" (10:07).

## Transcript Corrections

- 00:12 "Felipe" → "Felippe" (title slide)
- 00:12 "Monzo sync house agents" → "Monzo's in-house agent" (slide)
- 01:37 "Agent chip", 03:52 "Agent Ship" → "Agent Chip" (slide `#agent-chip`)
- 00:44 "13,000 data warehouse models" → "12,000" (slide says "over 12,000"; speech says "around 13,000")
- 02:53 "back in engineering" → "backend engineering" (context)
- 10:42 "Mondzo" → "Monzo" (context)
- 13:46 "plat provider agnostic" → "provider-agnostic" (slide)
- 15:06 "lots of data multipliers" → "lots of little multipliers" (slide)

## Open Questions

- All numbers are Monzo-reported, with no figures on review load, defects or cost; "10% of merged PRs" counts authorship, not unreviewed merges.
- Build or buy: Monzo, [[Uber]] ([[2026-08-21 Building Blocks for Uber's Software Factory]]) and [[Harvey]] ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]) all built in-house cloud agent platforms, while [[Zach Lloyd]] argues most organizations should not build factory infrastructure themselves ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Monzo's reasons are regulatory control, composability and provider independence.
