---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]"]
related: ["[[Software Factory]]", "[[Agents as Distributed Systems]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Agent Sandboxing]]", "[[Worktree Isolation]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Context Rot]]", "[[Stripe Minions]]", "[[Factory Metrics]]", "[[Human-in-the-Loop]]", "[[Phase Boundaries]]", "[[Agent Client Protocol]]", "[[Ramp Inspect]]"]
supersedes: []
superseded_by: []
tags: [software-factories, background-agents, multi-agent, coordination, vendor]
---

An 18-minute talk by Lou Bichard (field CTO at Ona, formerly a principal and platform engineer) at AI Engineer Europe 2026 (posted 23 May 2026). A software factory needs four primitives: agent runtimes, orchestration and triggers (all largely solved) and coordination, which is missing. Agents need to pick up tasks from each other, pass messages and prove they cleared each micro-step of the SDLC; GitHub and Linear are human tools that make poor coordination layers. His proposed shape: state machines, durable execution and gates packaged as a CLI any local coding agent can call. Vendor talk with an Ona demo ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). Video: https://www.youtube.com/watch?v=5Sui_OnSRlY

## Key Points

### Definitions and patterns

- A software factory is "a commitment to incrementally moving the human from in the loop to on the loop across the SDLC, such that work happens proactively when the human is not at the computer"; one engineer running many parallel agents is not one by his definition, and "we're extremely early" (00:48–01:48) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Software Factory]] and [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-01-48.jpg]]

- Patterns (from his site backgroundagents.com): swarms (one intent fanned out to agents and funneled back to one PR or task), fleets (agents fanned out across many repositories, e.g. CVE remediation, test coverage, enforcing a change across thousands of repos) and events (triggers such as a PR raised or a Linear ticket) (01:50–04:48) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Multi-Agent Systems]].
- Case studies (slides): [[Stripe Minions]], one-shot end-to-end coding agents, "~1,300 PRs/week. Human-reviewed, zero human-written code"; Ramp's Inspect, a background agent with full dev context, "~30% of merged PRs written by Inspect", a sandboxed VM on Modal running the full stack (Vite, Postgres, Temporal), wired into Sentry, Datadog, LaunchDarkly, Buildkite, GitHub and Slack, image snapshots rebuilt every 30 minutes for near-instant start (03:11–03:50) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]).

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-03-48.jpg]]

- Harness engineering, in his reading of OpenAI's post: an extension of context engineering where everything in the repo that gives the agent feedback (skills, AGENTS.md, tests) counts; run the agent, find where it gets lost, encode that back (04:49–05:40) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Harness Engineering]].

### Four primitives

- Slide "What a software factory needs": agent runtimes (where agents execute: environments, filesystems, tools), orchestration (kick off agents, manage workflow runs), triggers (cron, PR events, webhooks, manual) and coordination ("the missing layer: governs what work should happen, tracks progress, enforces gates, manages state") (05:43–06:06) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Orchestration Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-06-06.jpg]]

- Runtime comparison: threads (no isolation, shared memory and secrets, in-process coordination), [[Worktree Isolation|worktrees]] (git-level isolation, shared secrets, coordination through git branches, manual cleanup), containers or microVMs (process and filesystem isolation, minimal tooling, manual secret injection, no IDE), dev environments (full VM isolation, full toolchain, per-agent secrets, IDE access, coordination through an orchestration layer, managed lifecycle). Ona's position: proper development tasks need a VM, because a container "is not bulletproof isolation" and Kubernetes pods bring noisy neighbors (06:06–07:17) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-07-00.jpg]]

- Demo (pre-recorded): implementing OpenAI's Symphony from its spec two ways in Ona, process-level sub-agents inside one VM and a VM-level fleet where the agent creates more VMs ("technically infinite"), with message passing back to the parent; the open problem is UX for managing nested sub-agents (07:17–10:02) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]).

### Coordination is the gap

- "The SDLC is not five steps": inside Review alone, write the PR description (gate: description clear?), document trade-offs (gate: trade-offs noted?), request human review (gate: reviewer assigned?). "A human does this implicitly. An agent needs a gate at every step" (10:48–11:44) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Phase Boundaries]].

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-11-28.jpg]]

- Context is the hardest part: context rot, skipped steps, sycophantic agents that skip tests to finish (11:44–12:16) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Context Rot]].
- "GitHub is not a coordination layer": merge conflicts, CI failures and review comments pile up as noise that a human cannot read to decide where to step in; Symphony builds on Linear and suffers the same problem of reusing human tools (12:16–12:59) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]).

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-12-28.jpg]]

- "We're closer than you think. The primitives exist... CI is not the answer": state machines (explicit states with transitions and ownership, "not labels on a PR"), durable execution (workflows that survive restarts with retry, timeout and checkpointing), gates (human approval points, quality checks, policy enforcement in the workflow), packaged as a CLI that any local agent (Claude Code or another) calls to ask "have I achieved this part of my SDLC and can I proceed?". Others try graph workflows (n8n-style), ACPX on ACP from the OpenClaw community, or Fabro; he is unsure whether to release his prototype as an implementation or a standard (12:59–18:04) ([[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]). See [[Durable Execution]] and [[Agents as Distributed Systems]].

![[raw/assets/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona/00-13-28.jpg]]

## Entities

- [[Stripe Minions]], [[Ramp Inspect]]. Ona, Lou Bichard, Symphony: no pages (Ona single source; Symphony is mentioned elsewhere in passing).

## Concepts

- [[Software Factory]], [[Multi-Agent Systems]], [[Orchestration Engineering]], [[Agents as Distributed Systems]], [[Agent Sandboxing]], [[Worktree Isolation]], [[Harness Engineering]], [[Phase Boundaries]], [[Durable Execution]], [[Context Rot]], [[Human-in-the-Loop]], [[Factory Metrics]].

## Notable Quotes

- "GitHub is not a coordination layer for agents" (12:28).
- "A human does this implicitly. An agent needs a gate at every step" (slide, 11:28).

## Transcript Corrections

- 00:32, 02:22, 03:50 and others "Owner", "ONA" → "Ona" (slides; description)
- 03:34 "inspect" → "Inspect" (slide)
- 16:20 "NA10" → "n8n" (context; Inference)
- 17:25 "ACPX, which they built on top of ACP", "eight way" → ACPX on ACP; "A2A" (context; Inference)
- 17:25 "Fabro" → unclear [?] (no slide)

## Open Questions

- Ramp's share of AI-written PRs: Ona's slide says ~30% of merged PRs written by Inspect (spring 2026); Ryan Cooke's slide says >50% of merged PRs from AI (July 2026) and Dex Horthy's essay about 75% of code ([[Factory Metrics]]). Different dates and metrics (one tool vs all AI; PRs vs code).
- Bichard's coordination layer overlaps with [[Agents as Distributed Systems]] (explicit states, durable workflows) and with Patrick Debois's multiplayer factory (claims, ledgers); no standard exists yet.
- Fleet pattern and "fan out across thousands of repos" are vendor features; no outcomes were given.
