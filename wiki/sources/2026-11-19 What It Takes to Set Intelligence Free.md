---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]"]
related: ["[[Lovable]]", "[[AI Product Engineering]]", "[[Multi-Agent Systems]]", "[[Long-Running Agents]]", "[[Durable Execution]]", "[[Sandbox Persistence]]", "[[Context Compaction]]", "[[Inner Loop and Outer Loop]]", "[[Agent Verification]]"]
supersedes: []
superseded_by: []
tags: [product, software-factories, agent-infrastructure, long-running-agents]
aliases: [What It Takes to Set Intelligence Free, Fabian Hedin Talk, Lovable Agent Runtime Talk]
---

A 22-minute AI Engineer Code Summit talk (posted 19 November 2026) by Fabian Hedin, co-founder and CTO of [[Lovable]], on the architecture behind Lovable's move from 30-minute agent runs to runs "without any any sort of bound" (10+ hours). Lovable "almost failed" betting on a multi-agent framework too early; it went back to one main LLM in late 2024 and now runs agents again on three pieces: an agent runtime (per-agent inbox, Git-like append-only task history that forks, prompts rendered from that history, stateless worker processes that survive 700+ deploys a day), a computer (VM checkpoints with memory and running processes, resumed in about 230 ms, forked with copy-on-write RAM, and OJ, Lovable's Rust rewrite of Vite) and verification (an inner loop during the turn, an outer loop of product and business metrics between turns) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).

Video: https://www.youtube.com/watch?v=pZWPq_ZAmM4

All figures are Lovable's own (self-reported); the OJ slide says "Production test, September 2026. Results vary by app."

## Key Points

### Lovable almost failed by betting on agents too early

- The first product, GPT Engineer (spring 2023), had the same chat-plus-preview UI as today but one prompt and "one LLM call per user message", enough for one-page apps (01:44) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- Expecting intelligence to keep improving, they built a "very sophisticated, dare I say, beautiful" agent framework (slide: "Jan 2024 First agent framework", async tasks and subagents): a main agent talking to the user spawned specialized agents (first-generation, front-end, back-end) that messaged each other. "In the end it it didn't work at all. We just made the product worse" (02:12–03:07) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Multi-Agent Systems]].
- "Before we ran out of money" they went back (late 2024) to smaller LLMs doing knowledge retrieval plus one main LLM writing to the user and the code in the same message (slide: "one-shot edits in XML"); it was responsive and reliable (03:08). "In 2023 … the intelligence was simply not there"; "now it is", and agents run in production at "over a billion tokens per minute" (01:14, 03:42) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-02-12.jpg]]

### What matters is outcomes, not code

- Lovable's thesis: "you won't have to care about the code" in the same way; developer tools are moving to the same chat-and-output interface. For users the outcome is a business that makes money, so the platform has three layers, each inspectable by the agent: **Agent** (full-stack apps, browser verification, GitHub and code ownership, generated MCP servers), **Cloud** (database and auth, storage, edge functions, hosting, security scanners, backups and logs) and **Business** (payments and subscriptions, emails, SEO and AI search, Google and Meta ads, analytics and conversions, growth plans) (04:00–07:48) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[AI Product Engineering]].

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-05-56.jpg]]

### From 30 minutes to 10+ hours

- Lovable used to cap agents at 30 minutes because they were not reliable for longer; the cap is gone, and agents can work 10+ hours. Running that long takes an agent runtime ("pick up and plan its work"), a computer ("a place to do the work") and verification ("a place to check its work") (07:52–08:51) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Long-Running Agents]].

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-08-20.jpg]]

### 1. The agent runtime

- **Always-on agents with an inbox.** Three sources talk to an agent: a human, other agents and scheduled wake-ups. Each agent has its own inbox; an agent control plane (ACP on the slide) starts agents and wakes one when its inbox gets a message, and the agent copies the message into its trajectory (task history) between steps (08:54–09:50) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- **Git-inspired task history.** The trajectory is an append-only log in which each event points to its parent; two events pointing to the same parent make a fork, so parallel agents can start from any point without copying the shared history ("a fork points to the same parent and copies nothing"). Unlike Git there is no merge: semantically it is unclear what merging two agent trajectories would mean (10:12–11:10) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- **Prompts are built from the history, not stored as it.** The history holds every event (tool calls, failures, platform events), and the prompt for each step is rendered from it. Reason: compaction and summarization should differ by model and context length, so separating prompt from task history lets them "render prompts for for any type of model or or any type of task" (11:14–12:30) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Context Compaction]].
- A debug tool replays a run event by event (156 events in the demo) and re-renders the UI at any point (12:30) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- **Stateless workers.** The process running an agent persists into the task history after every call, tool call and turn, so processes come and go: "a run can stop between steps. Another process picks it up from the record" (slide). Lovable deploys this system about 700 times a day, once every two minutes, and a 10-hour task must neither be interrupted nor left on an old deploy (a Linux kernel security fix must roll out ASAP) (13:10–14:30) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Durable Execution]].

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-10-12.jpg]]

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-11-14.jpg]]

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-13-40.jpg]]

### 2. The computer

- After "a lot of iterations and a lot of vendors" for sandboxes, Lovable built its own checkpointing: a **golden checkpoint** holds the OS, system services, common tools and a dev server ready to start, including disk, memory and running processes; a new project copies it in about 230 ms (slide: "A VM resumes in 230 ms"; "We run around 1M sandboxes a day. Reusing setup matters at that scale") (14:38–15:27) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- A checkpoint is saved at the end of every agent turn and resumed in place in under a second, so idle computers spin down (after about 10 minutes away) without the user noticing and requests in transit are not dropped; external databases and services stay outside the snapshot (slide) (15:48) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- **Forking computers.** The Drafts feature tries different approaches side by side by forking the computer from one snapshot, potentially hundreds at once. Copy-on-write on RAM makes a fork nearly free: drafts share every page until one writes to it. Memory is streamed, so a VM boots before all of its few hundred MB arrive, OS pages first (16:20–18:02) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Sandbox Persistence]].
- **OJ: Vite rewritten in Rust** (open source, github.com/lovablelabs/oj). Every preview runs a real dev server; OJ is one Rust binary with no Node.js underneath: 2x faster cold starts, 14 s to 3 s for a ready preview, 6.5x less dev-server memory than Node plus Vite, so more previews fit on a machine. Owning the process also lets them control how it writes to memory, which helps copy-on-write forks (18:06–19:13) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-15-00.jpg]]

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-16-52.jpg]]

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-18-06.jpg]]

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-18-48.jpg]]

### 3. Verification: fix it now, improve it later

- **Inner loop, during the turn** ("the agent sees it and fixes it right away"): build, lint and type errors, runtime errors, browser and visual checks in a headless browser, judges in the turn, domain scanners, backend logs and usage, guardrails and notices, user-triggered fixes (19:36) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).
- **Outer loop, between turns** ("the horizon between turns is long"): product metrics (production signals, visitor behaviour, what users tell you, automatic A/B tests on copy) and business metrics (transactions and conversions from the payments Lovable runs), so the agent can optimize "not only the the code … but the business strategy around your product". The slide adds: "Production outcomes reach the agent only as next-turn findings, never as a training signal" (20:07–21:02) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]). See [[Inner Loop and Outer Loop]], [[Agent Verification]].
- Close: "billions of tokens per minute", several agents per computer, and "agents talking to agents … this time it's it's actually working and it's working at scale" (21:10) ([[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]).

![[raw/assets/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova/00-20-20.jpg]]

## Entities

- [[Lovable]] (speaker's company). Fabian Hedin (co-founder and CTO; no page, first source featuring him). GPT Engineer (Lovable's 2023 product name), Vite, Node.js, GitHub, Google and Meta (ads) are plain mentions.

## Concepts

- [[Multi-Agent Systems]] (the early framework that failed, and the return), [[Long-Running Agents]] (30 minutes to 10+ hours), [[Durable Execution]] (task history outside the process), [[Context Compaction]] (prompt rendered per model from the history), [[Sandbox Persistence]] (golden checkpoints, per-turn snapshots, copy-on-write forks), [[Inner Loop and Outer Loop]] and [[Agent Verification]] (two verification loops), [[AI Product Engineering]] (outcomes over code).

## Notable Quotes

- "We almost failed as a company because we thought back in 2023 that hey, … these agents are the future, so let's build for them now." (00:42)
- "In the end it it didn't work at all. We just made the product worse." (02:40)
- "What matters is is actually not the code … what matters is is the outcomes." (05:20)
- "Unlike Git, we cannot merge agent [trajectories], but we can kind of spawn them out." (11:05)

## Transcript Corrections

- 10:12–11:05 "agent directories" → "agent trajectories" (inference: context; he has just defined the trajectory as a Git-like log)
- 13:10 "Labbable" → "Lovable" (title)
- 16:20 "a feature in in level" → "a feature in Lovable" (inference: context); "the aided runtime" → "the agent runtime" (slide)
- 17:51 "shapes off" → "shaves off" (inference: context)
- 18:06 "V8" → "Vite"; "V2 uses Node.js" → "Vite uses Node.js"; "V itself" → "Vite itself" (slide, description)
- 18:06 "code starts two times faster" → "cold starts two times faster" (slide)
- 18:06 "from 40 seconds to three seconds" → "from 14 seconds to 3 seconds" (slide: "14s → 3s")
- 19:20 "this dev service" → "this dev server" (inference: context)
- 21:50 "lab.dev" → "lovable.dev" (inference: context; Lovable's domain appears in the demo frames)

## Open Questions

- Timeline: the speech puts the bet on agents "back in 2023", while the slide dates the first agent framework January 2024 and the return to one LLM late 2024. The wiki uses the slide dates.
- Scale figures differ within the talk: "over a billion tokens per minute" (03:42) versus "billions of tokens per minute" (21:10); with 700+ deploys a day, about 1M sandboxes a day and 230 ms resume, all self-reported with no method given.
- The multi-agent reversal ("this time it's actually working") sits against [[Factory AI|Factory]]'s finding that parallel writers do not work for software tasks; Hedin does not say whether Lovable's agents write in parallel to the same project or fork into separate Drafts. See [[Multi-Agent Systems#The 2026 position]].
- "Never as a training signal" (slide) is a design statement about the outer loop; compare Lovable's run-time knowledge injection in [[2026-06-02 How Lovable Self-Improves Every Hour]], which also improves the agent without training.
