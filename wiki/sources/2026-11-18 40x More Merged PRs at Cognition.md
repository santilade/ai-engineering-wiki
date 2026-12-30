---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-01-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-02-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-06-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-07-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-09-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-11-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-12-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-13-14.jpg]]"]
related: ["[[Walden Yan]]", "[[Cognition]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Product Engineer]]", "[[Agent Verification]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Agent Skills]]", "[[Self-Improvement Loop]]", "[[Long-Running Agents]]", "[[Human-in-the-Loop]]", "[[Multi-Agent Systems]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-09-30 The State of AI in Software Development]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[2026-11-30 Orchestration Engineering Research]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, metrics, talk]
---

A 14-minute talk by [[Walden Yan]], co-founder and chief product officer of [[Cognition]], at the AI Engineer Code Summit (posted 18 Nov 2026; slide banner "A New Age of Software Engineering"). Cognition's merged PRs grew 40.4x in a year while R&D headcount grew 2.7x; he credits self-driving PRs by default, small pods with vertical ownership, a Slack-only workflow on top of fully local, hourly-rebuilt test VMs, agents that optimise the factory itself, and giving agents "jobs, not tasks" ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). Video: https://www.youtube.com/watch?v=U92J5mCDLMc

All numbers are Cognition's own, about its own product (Devin) used on its own codebase.

## Key Points

### The headline numbers

- Slide "Cognition's delivery capacity is exploding": monthly merged PR volume from 1x (Nov 2025) to 40.4x (Oct 2026), against engineering headcount (R&D) from 1x to 2.7x. Growth is steady, with the steepest rise from July to October 2026 (15x, 20x, 30x, 40.4x) (00:36, [slide](https://www.youtube.com/watch?v=U92J5mCDLMc&t=36s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- His reading: "each of our engineers is now more than 10x more productive than they were before", and the PRs are "just as high quality, if not higher quality than they were a year ago" (01:01, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=61s)). No quality, revert, incident or cost figure is shown ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). Inference: 40.4 / 2.7 is about 15x merged PRs per engineer. See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-01-28.jpg]]

### Self-driving by default

- The basic idea of a software factory: "by default everything should be self-driving". PRs go "from initial bug report to final merge and monitoring and maintenance without a single human involved"; where human judgment is needed, Devin escalates (01:42) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Software Factory]], [[Human-in-the-Loop]].
- Slide "Default autonomous; Human judgement where needed": a Devin at each of six stages, Triage (organise and prioritise requests; "P0 · triaged"), Build (implement features in parallel; "PR opened"), Test (verify changes in its development environment; "tests pass"), Review (identify bugs, escalate high-risk changes; "high risk: db migration" goes to an engineer; "approved"), Deploy (coordinate release with stakeholders; "shipped") and Oncall (investigate and resolve production issues; "healthy"). "Incidents · feedback · insights flow back into triage" (02:12, slide) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-02-12.jpg]]

### Small pods with vertical ownership

- Around March 2026 Cognition told its engineers that if they were "just picking off tickets off a [Linear] board and then sending that to an agent", they would not be set up for success, "cuz anything that is described and can be implemented will be able to send to [Devin]" (02:12–02:32) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Larger teams were split into pods of two or three engineers, each given "swarms of agents" and vertical responsibility: listening to customer bug reports, QA testing, product management; every engineer manages their own Linear board and sends the work to an agent (02:32–03:16) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Product Engineer]].
- Slide "We've restructured our teams to ship more": before, organised by role (one PM, four engineers, one QA and on-call); after, organised by vertical (e.g. Billing: PM + ENG; Mobile app: ENG + ENG; Integrations: ENG + QA), each vertical covering "product · eng · QA · oncall" (03:24, slide). Cognition says it helps large organisations make the same change (03:24) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-03-24.jpg]]

### Working entirely from Slack

- Slide "Debugging, Testing & Merging all from Slack", "Instant bug report turnaround" in four steps: customer reports a bug (shared Slack Connect channel `#team-listenlabs-cognition`), forwarded to the internal channel (`#internal-bug-reports`), Devin replies with a PR and proof ("PR is ready with all CI passing: GitHub (Devin Review). Tested both scenarios on the preview deployment (recording attached)"), shared back to the customer ("devin sent this proof back to me - fix will be in next release") (03:34–04:16, slide) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Agent Verification]].
- "We've abstracted away all the development to be based on evidence", videos sent back to the customer "without having to open an IDE or even GitHub most of the time". The end goal: the entire development lifecycle "without opening up an IDE or without opening up a single coding agent" (04:02–04:16, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=242s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-04-16.jpg]]

### Every service runs locally for agents

- "It's not just you purchase a coding agent, you got to go change the way you build" (04:28). Testing used to run against cloud deployments: a staging environment and database, live servers, engineers clicking through flows by hand (04:28–04:46) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Cognition migrated every service to run locally with Docker Compose and built mocked versions of every third-party service, all inside a single VM that every Devin has access to; no coding agent at the company touches live services to test its changes (04:46, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=286s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Agent Sandboxing]].
- The VMs are rebuilt every hour from the latest code; when a rebuild fails, Devin is the first responder and fixes the VM snapshot, so every agent spun up from Slack starts on a fresh machine with the latest code (05:17) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Sandbox Persistence]].
- Agents must be taught how to test the codebase; Devin writes and keeps updating its own skills for testing it as the codebase changes (05:46) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Agent Skills]].
- Result: "people do not need to open their laptops anymore to test any code changes"; several engineers develop on iPads. He argues this is also more secure: recent hacks come from leaked keys, "who knows what's on your developer machine", while cloud VMs are controlled (06:15–06:20) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Multiplayer tests: while building Devin's ability to join voice and Zoom calls, Devin created several accounts that joined the same Zoom call from within its VM and exchanged voice. Slide "Agent Testing of Multi-Player Setups": two Mac VMs in one Zoom meeting; the speaker VM runs `say -v Daniel -a "BlackHole 2ch" "... Devin, the secret color is teal. Please repeat the secret color."` into the BlackHole virtual audio device used as Zoom's microphone; the listener VM's Devin voice-mode transcript answers "Madrid." and "5." to spoken questions; "Devin hears only audio. Nothing is typed into the app" (06:42, slide) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-06-42.jpg]]

### Agents that improve the factory

- Recursive self-improvement is usually discussed for models, but with cloud agents every line, PR and decision is tracked, so agents can analyse that data to find wasted time and tokens, steps to turn into scripts, and tests to add (07:05–07:26) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Self-Improvement Loop]].
- Devin posts ideas daily in a channel, for example a Node setup change that shaves about a minute off CI, or a lint script that catches 20% more bugs before AI code review (07:26–07:50) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Slide "Recursive Self-Improvement for Agents": 1,346 past sessions analysed; what Devin found and changed: cost −18% ("Sessions re-run full CI on every small edit → tests scoped to the diff"); repeated failure, 0 retries ("One flaky e2e suite retried 12×/week → root cause fixed"); inefficient process, −31% test time ("Login by computer use repeated in 80% of test runs → saved as a skill"). "Every change flows back into the next sessions" (07:26, [slide](https://www.youtube.com/watch?v=U92J5mCDLMc&t=446s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-07-26.jpg]]

### Give agents jobs, not tasks

- The next step, which he says few people talk about: moving from giving agents tasks to giving them jobs, treating them "like co-workers" (07:50–08:12) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). See [[Long-Running Agents]].
- Slide "From delegating tasks to delegating outcomes": the human expresses a desire ("Make our P99 endpoint latency faster."); Devin defines goals and KPIs (from 840ms to a 500ms target; "5,000 ACUs approved"); Devin scans and creates tasks (14 issues: batch order lookups, add missing indexes, alert if P99 > 1s in Datadog, weekly report in Slack); Devin monitors and reports (phone notification: "P99 is down 65%. No regressions.") (08:23–09:06, slide) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- "We don't even want you to be prompting your agents most of the time. We want you to just be giving your agent goals that they can work toward over long durations of time" (09:06, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=546s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Measure what seems unmeasurable (click latency, layout shift via bounding boxes, onboarding retention); anything that boils down to a single number, "set up an agent to go optimize that number 24/7" (09:06–09:48) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-09-48.jpg]]

### Example 1: tuning inference on new GPUs

- Cognition was among the first to receive NVIDIA's Vera Rubin GPUs, for which no kernels existed, so it had to build its own inference stack (09:49) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- The goal given to the agent: push GPU throughput ("TPM") to its limits. Over about a week, on a permanently allocated set of GPUs, it found and tested strategies; the best went to a human engineer for final approval. Eight or nine improvements came from that goal, taking Rubin throughput from worse than GB300 to "significantly better than the previous class of GB300 GPUs" (10:09–10:54, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=609s)). No chart or numbers are shown ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

### Example 2: an Android app in 44 days

- Cognition had no capacity to staff an Android app. Engineer Samyok's idea: use the iOS app as the blueprint and tell Devin to keep Android at parity end to end. Not one session: permanent hooks against the codebase that monitor the iOS app, listening to Slack channels for user feedback, live QA of every detail (11:10–12:10) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Slide "Example 2: Android App From Scratch": "Auto-sync iOS Features" and "Monitors Slack channel for bug reports" (a Play Store open-testing question and an onboarding issue shown) (11:42, slide). Slide "44 days later, Devin has an Android app." shows sessions such as "Parity: sessions list vs iOS", "Parity: composer vs iOS", "Parity: diff cards vs iOS" and a "Security scan: Add rate limiting to the telemetry" (12:26, slide) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Most days no human message reaches the agent, and on those days it merges "upward of like 40 50 PRs a day", live QA-tested pixel for pixel against the iOS app, escalating only the most important decisions at the end of the day; engineers mostly watch the recordings in Slack (12:26–12:58, [video](https://www.youtube.com/watch?v=U92J5mCDLMc&t=746s)) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).
- Slide "What it took from Samyok": 183 messages, 1,961 words, 22 days without a single message over 44 days (messages per day in chat and Slack); sample messages "this is all just devin", "be more ambitious", "make sure all the sessions are ultra"; "Six pull requests merged for every message he sent" (13:14, slide). He insists "it's not a slop application" and that it will go live soon (13:14–13:24) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]). Inference: 183 × 6 is about 1,100 merged PRs.

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-11-42.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-13-14.jpg]]

### Closing

- "If you set up the loops for your agents correctly, you can do some pretty incredible stuff"; "most teams are limited by the amount of ambition they have" (13:31–13:42) ([[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]).

## Entities

- [[Walden Yan]] (speaker), [[Cognition]] (his company; Devin, Devin Review).
- Passing mentions: Samyok (Cognition engineer), Listen Labs (customer in the Slack Connect example), Linear, Slack, GitHub, Docker Compose, Zoom, BlackHole (virtual audio driver), Datadog, NVIDIA (Vera Rubin, GB300), Google DeepMind (event presenter).

## Concepts

- [[Software Factory]], [[Factory Metrics]], [[Product Engineer]], [[Agent Verification]], [[Agent Sandboxing]], [[Sandbox Persistence]], [[Agent Skills]], [[Self-Improvement Loop]], [[Long-Running Agents]], [[Human-in-the-Loop]], [[Multi-Agent Systems]].

## Notable Quotes

- "Each of our engineers is now more than 10x more productive than they were before." (01:01)
- "By default, our entire development process is just run by [Devin] from end to end." (02:08)
- "Anything that is described and can be implemented will be able to send to [Devin]." (02:32)
- "It's not just you purchase a coding agent, you got to go change the way you build." (04:28)
- "Every coding agent in our company now does not need to touch any live services at all to test their changes." (04:46)
- "We don't even want you to be prompting your agents most of the time." (09:06)
- "Most teams are limited by the amount of ambition they have." (13:42)

## Transcript Corrections

- 02:08 onward "Devon", "dev in", "open dev and" → "Devin" (description, slides, VOCABULARY.md, wiki page [[Cognition]])
- 02:12 "a linear board" → "a Linear board" (VOCABULARY.md; Inference: the issue tracker, as "manages their entire own linear board")
- 05:46 "self-maintain their training loops" → "testing loops" (Inference: context, the passage is about Devin keeping its testing skills current). Not used in quotes.
- 09:24 "P9 9 latency" → "P99 latency" (slide)
- 09:49 "Vera Rubin", 10:34 "Ruben GPUs" → "Rubin" (context: NVIDIA's Vera Rubin)
- 10:54 "GB 300s" → "GB300" (context: NVIDIA's GB300 GPUs)
- 11:10 "Samuel" → "Samyok" (slide "What it took from Samyok")
- 12:10 "sinking these things live" → "syncing" (slide "Auto-sync iOS Features")
- 08:40 "DataDog" → "Datadog" (product spelling)

## Open Questions

- Per-engineer gain vs other data: about 15x merged PRs per engineer (40.4x / 2.7x) at Cognition, against [[DX]]'s cross-company finding that "Nobody hit 2x, nobody hit 5x, nobody hit 10x" in PR throughput ([[2026-09-30 The State of AI in Software Development]]) and [[McKinsey]]'s top quartile at about 2x end to end ([[2026-11-08 What AI Coding Leaders Do Differently]]). Different populations (a coding-agent vendor on its own codebase vs survey and telemetry across companies), and merged PRs are activity, not value. Kept both on [[Factory Metrics#Open Questions]].
- Quality claim unmeasured: "just as high quality, if not higher" (01:01) comes with no revert, incident or review numbers. PR size and mix (the Android parity work, many small PRs) are not given.
- "Swarms of agents" per pod (02:32) vs Cognition's own April 2026 post, which called agent swarms "mostly a distraction" and kept writes single-threaded ([[2026-11-30 Orchestration Engineering Research]]). Inference: in the talk "swarms" likely means many parallel Devin sessions on separate tasks, not many agents writing to one task. Noted on [[Cognition#Open Questions]].
- "TPM" (10:09) as a GPU throughput measure is not defined; Inference: tokens per minute. "ACUs" on the 08:40 slide are not explained in the talk; Inference: Devin's compute billing unit.
- The Rubin tuning result has no numbers on screen; the "eight or nine" improvements are not listed.
- Cursor's internal flow described by [[Jediah Katz]] is nearly the same as Cognition's Slack flow: a bug posted in a channel, a cloud agent fixes it and posts before-and-after videos as proof ([[2026-10-19 Is the Agent Harness Dead]]).
- The iPad security argument matches [[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]] (move agents off laptops to controlled cloud environments).
