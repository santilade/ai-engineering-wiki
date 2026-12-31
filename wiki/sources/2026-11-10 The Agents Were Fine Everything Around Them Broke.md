---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-00-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-00-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-01-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-02-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-02-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-03-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-04-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-05-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-06-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-07-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-07-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-09-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-09-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-10-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-10-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-11-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-12-14.jpg]]"]
related: ["[[Harvey]]", "[[Harness Engineering]]", "[[Merge Queue]]", "[[Concurrent Delivery]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Issue Triage]]", "[[Feedback Loops]]", "[[Factory Metrics]]", "[[Claude Code]]", "[[Cursor]]", "[[Codex]]", "[[Software Factory]]", "[[Agent Verification]]", "[[Multi-Agent Systems]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-platform, cloud-agents, merge-queue]
---

A 13-minute talk by Joey Wang, engineering lead at [[Harvey]], at the AI Engineer Code Summit 2026 (online; posted 10 November 2026). Spectre, Harvey's internal cloud agent platform, has merged 10,000+ agent-written PRs across seven app repos and ran about 45,000 tasks in October 2026. His lesson: "what broke wasn't the agents" but the harness around them: triggers, follow-up loops, capacity and merging. Three stories: let engineers pick their agent while one platform owns what happens after the code; make every action callable so agents can drive Spectre; and the alert storm, the full cluster and the merge bottleneck that followed (Harvey-reported; "every number in this talk was counted from our own repositories and systems") ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). Video: https://www.youtube.com/watch?v=ktbAVYsAxpk

## Key Points

### Scale and the harness as product

- More than one agent task started every minute last month; 10,000+ agent-written PRs merged across seven app repos; about 45,000 tasks in October, up from about 10,000 in May; about 460 people used it last month. Since the summer, work beyond code: data questions answered in Slack, a marketing storyboard for a product video (00:00–01:15) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Quote slide (01:16) from Harvey's "Building Spectre" post (7 April 2026): "A thin wrapper is fine until you need durability, shared visibility, retry semantics, cost accounting, multi-provider support, and collaboration surfaces. At that point the harness becomes the product" ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Harness Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-00-54.jpg]]

### Story 1: own what happens after the code

- Why build when Claude Code and Cursor exist? "We don't replace them. We run them." Laptop agents don't scale past five to ten; the cloud layer supplies secrets in one place (scoped, short-lived tokens per task), the real stack (validation with real data and access), triggers (alerts, Linear, schedules, PR events), one policy (same rules and audit trail for every agent) and fair capacity (01:46–02:28) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Pick your agent interface: Claude Code, Codex, Cursor, ChatGPT Dots, Slack or web, or by hand; laptop agents call Spectre through skills and plugins, the agents run inside its sandbox, and sessions can move to the cloud and back. The answer to "how do I get secrets and the real stack in Cursor?" became "just ask Cursor to use Spectre" (02:44–03:32) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- "Writing the code is step one" (03:32): triggers → end-to-end validation (a real copy of the stack, evidence on the PR) → follow-up loop (fixes CI, keeps up with main) → review policy (one policy and one queue for every PR, whichever agent wrote it) → nudges to owners in working hours; once approved the agent can auto-merge. Example: an alert at 2 a.m. starts an agent that writes a fix and posts the proof before anyone wakes ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Issue Triage]].
- "If you only build one of those stages … build a follow-up loop": switched on for everyone in early October, four out of five agent PRs merged into the backend repo that month had been through it. "That's the difference between agents that write code and an agent that finished the job" (04:18) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Feedback Loops]].
- Projects hold team knowledge (slide, 04:44): a charter written by people, memory written by agents, skills pinned by the team, artifacts, sharing and a history of who ran each turn; any agent in the project sees the same page ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-02-28.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-03-32.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-04-44.jpg]]

### Story 2: if you can click it, an agent can call it

- In May exactly one task came from the terminal; the rule became "if a person can click it, an agent can call it": the `spectre` CLI starts tasks, turns on the follow-up loop and auto-merge, and publishes pages, callable from laptop agents, from sandboxes (with a scoped four-hour token) and from CI (05:20) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- By October the CLI started about 6,500 tasks a month; the web app's share fell from 40% to 19% of tasks; CLI-started tasks merged more PRs (about 1.7k vs 1.2k in October); new users start hundreds of tasks a month and never open the app (06:00) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Agents driving agents (06:26): a Claude Code session split a ticket into 10 milestones, kept one and handed nine to Spectre, each in its own sandbox; Cursor writes a change and asks Spectre to validate it; ChatGPT Dots triages Spectre's questions and replies through the CLI ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Multi-Agent Systems]].
- The slowest step "wasn't the model. It was git": checkout with submodules averaged 13 s (worst case 700+ s). Fix: a bare clone of each repo on every node, a background job publishing immutable generations, and tasks that clone by reference and fetch only their branch, about 5 s (07:16) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Sandbox Persistence]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-06-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-07-16.jpg]]

### Story 3: then it broke

- Alert storm, 14 August: a bad release fired one alert per workspace into one channel, and a workflow tagged the agent on each; about 2,000 tasks started instead of the usual about 50, about 1,300 by bots, 0 of 27 nodes free at the peak, 1,000+ failed attempts to schedule a pod. Fix: a repeat alert joins the investigation already open (07:40–08:26) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- One person fills the cluster, 23 October: about 950 tasks from one engineer's command line in about 3 hours, about 380 sandboxes pending at the node limit, "no cap on concurrent sandboxes per person". "That's not a user problem. That's our problem" (08:26–08:53) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Four days later, a fair launch queue (09:00): interactive work goes first (40 slots held for people at a keyboard); 25 tasks at once per person, borrowing up to 50 when the cluster has room; queued tasks show their place in web, CLI and Slack. In a synthetic 300-task burst, task-list p95 fell from 1.7 s to 71 ms and worker heartbeat p95 from 5.3 s to 19 ms ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Did it work? Busiest day each month: about 1.1k tasks (98% finished) in July, about 2k (89%) on 14 August, about 4.4k (94%) on 4 November, after alert de-duplication, bulk cancel for admins, the fair queue and more sandbox nodes; "we changed several things at once, so I cannot tell you which fix mattered the most" (09:32–10:06) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Merging became the bottleneck: PRs company-wide jumped about 60% in one month; a merge that took 15–30 minutes took over an hour in the queue; 80+ PRs waited when the merge queue had to be switched off. Now a PR rebases on main, reruns CI and merges if green, and "if main breaks, your CI breaks with it". "We haven't cracked this one yet" (10:08–10:44) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Merge Queue]] and [[Concurrent Delivery]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-07-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-09-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-10-08.jpg]]

### Automations and what's next

- The fastest-growing source of work is automations: agents that wake on a schedule or an event (triage an alert, read a PR, write a post), about 13k tasks in October; about 110 people had one running. Guardrails from day one: after five failures in a row it switches itself off, and it can carry a budget or an expiry date, "because when no one's watching, an agent can start thousands of tasks, too" (10:50–11:38) ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).
- Open problems (11:40): an agent in every Slack channel that never logs off; every PR proving it works before a human looks (today one merge in 20 carries that proof); merging when agents never stop opening PRs ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]). See [[Agent Verification]].
- Takeaways (12:14): own what happens after the code is written; make every action something an agent can call; cap what any one person, agent or alert can start. "The work that's left is the harness that runs it, checks it, and gets it merged" ([[raw/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-10-50.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-10-the-agents-were-fine-everything-around-them-broke-joey-wang/00-12-14.jpg]]

## Entities

- [[Harvey]]: the company; Spectre is its internal cloud agent platform.
- [[Claude Code]], [[Cursor]], [[Codex]]: agent interfaces Spectre runs.
- Plain mentions: ChatGPT Dots, Slack, Linear, Joey Wang (speaker; no page).

## Concepts

- [[Harness Engineering]] (the harness as the product), [[Feedback Loops]] (follow-up loop), [[Issue Triage]] (alerts start agents), [[Agent Sandboxing]] and [[Sandbox Persistence]] (clone by reference), [[Merge Queue]], [[Concurrent Delivery]], [[Multi-Agent Systems]] (agents driving Spectre), [[Agent Verification]] (proof on PRs), [[Factory Metrics]], [[Software Factory]].

## Notable Quotes

- "At some point, a harness becomes the product" (01:16; Harvey blog, April 2026).
- "We don't replace them. We run them" (01:46).
- "If you only build one of those stages that I described, build a follow-up loop" (04:18).
- "If a person can click it, an agent can call it" (05:20).
- "That's not a user problem. That's our problem" (08:53).

## Transcript Corrections

- 00:16 "The thing that broke was an agent" → "The thing that broke wasn't the agents" (slide "what broke wasn't the agents")
- 01:16 "hardness, odd things" → "harness, all the things"; "checking out the ripple" → "checking out the repo" (context; slide "every repo")
- 01:46 "clock or cursor" → "Claude Code or Cursor" (slide)
- 02:44 "use vector", 05:20 "spectctor" → "Spectre" (title of the platform; slides)
- 03:10 "Cloud code, codeex" → "Claude Code, Codex"; "trag" → "ChatGPT Dots" (Inference: slide lists ChatGPT Dots among agent interfaces)
- 03:32 "the real group starts" → "the real work starts" (slide "the real work starts")
- 04:44 "Adrian write down" → "agents write down" (slide "Memory: written by agents")
- 06:00 "6,500 ts" → "6,500 tasks" (slide)
- 07:16 "model syncing" → "model thinking" (Inference: context; slide "wasn't the model")
- 08:06 "room left for a single note" → "a single node" (slide "0 of 27 nodes free")
- 09:00 "task lit" → "task list" (slide)
- 10:08 "the model neck moves" → "the bottleneck moves" (slide "Merging became the bottleneck")
- 12:14 "Make Eric action" → "make every action" (slide)

## Open Questions

- All numbers are Harvey-reported from its own systems. Finish rates and busiest-day counts mix several fixes at once, as Wang says.
- Merging at agent volume is unsolved: Harvey had to switch its merge queue off and fall back to rebase-rerun-merge, which lets a broken main break everyone's CI. [[Merge Queue]] sources present queues as the answer to agent PR volume; Harvey's experience is that its queue could not keep up.
- Only one merge in 20 carries proof that it works; compare Robinhood's scripted checks ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).
