---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-05-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-10-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-14-12.jpg]]"]
related: ["[[Cognition]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Merge Queue]]", "[[Agent Conflict Resolution]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Human-in-the-Loop]]", "[[Capability Overhang]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-10 The Agents Were Fine Everything Around Them Broke]]", "[[Harvey]]"]
supersedes: []
superseded_by: []
tags: [software-factories, orchestration, cloud-agents, hiring]
---

A 15-minute talk by Ryan Carson, founder and CEO of Untangle (an AI paralegal for family law, sold to law firms) and a four-time founder, at AI Engineer New York (14 October 2026; posted 9 November 2026). Untangle runs all engineering on Devin ([[Cognition]]) in the cloud: each human talks, mostly by voice, to an "engineering manager" agent session that never writes code and manages up to about 20 builder agents through a Linear board, with a scheduled check-in, capped review loops, QA agents, recorded videos, and a merge-queue manager agent. The step he won't skip is watching each feature's video before saying "ship it". He also hires by agent-ranked screen recordings and a paid 16-hour trial ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). Video: https://www.youtube.com/watch?v=BTtyguoPvBU

## Key Points

### The org chart

- "Managing people is like managing agents" (01:02). Humans set weekly priorities and talk to customers; a manager agent ("literally just a session", named engineer manager) "never writes code", takes the human's audio, and asks one question at a time with a recommendation; it pulls tickets from Linear by dependency ("no ticket, no work"; one ticket per PR) (01:55–03:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Orchestration Engineering]].
- Each manager runs about 20 builder agents at once (five to 25), "bottlenecked by your ability to talk to the manager agent"; you never enter builder sessions; the manager answers their technical questions and unblocks them (03:29–04:25) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Multi-Agent Systems]].
- "You can't trust your manager agent to do this … it's not deterministic": an automation makes the manager read every child session every 15 minutes (the slide says 10) and push things along (04:25–04:52) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-05-44.jpg]]

### Review, QA and the video

- Each builder calls a review agent; at most three review loops, then unfixed important bugs bubble up to the manager and, if needed, to him. Every change has code plus tests (failing test first) and a QA agent, a child of the builder that checks the proof; "this is cheap … spin up as many agents as you can as long as you're not holding up your merge queue". The tension is "pecking your PRs to death" versus getting them merged (05:05–06:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Code Review Agents]].
- Every builder records a video of the feature in use with tests passing (Devin's built-in testing gives green or red per case). The manager tells him a video is ready; he reads the summary and watches on a laptop: "this is the part where you want to cut corners. You got to watch the video … this is the part of the bottleneck you have to engage in as a product owner" (06:24–08:06) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Agent Verification]] and [[Human-in-the-Loop]].
- "If you're coding locally, stop … you're holding yourself back, you're holding your team back" (08:22) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]).

### Running it across a team

- Ten humans with ten manager agents (sometimes two each) whose sessions message each other to coordinate and unblock; "you should be allowing your sessions to talk to each other" (08:43–09:36) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]).
- A merge-queue manager agent takes "ready to merge" PRs and coordinates what agents would otherwise collide on, such as database migration numbers, on top of GitHub merge queues. Citing an OpenAI speaker: "set up the roles and then unhobble the model" (09:47–11:07) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]). See [[Merge Queue]], [[Agent Conflict Resolution]] and [[Capability Overhang]].

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-10-08.jpg]]

### How Untangle hires

- No pre-screens or video chats early, because they bias you ("you'll like their hobbies … it's all noise"); "all that matters is can they operate an agent". Candidates submit an unpaid 45-minute whole-screen recording of shipping a feature with agents on an app they maintain (11:07–12:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]).
- A ranking agent watches every video and transcript and stack-ranks them; the first time he overrode it, and "the person that was number one, I should have hired them". Candidates who mumble or don't think aloud are hard to read (12:24–13:24) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]).
- Top five get a paid, NDA-covered trial: a fixed fee for up to 16 hours on Untangle's codebase with a Devin seat, fully recorded (Loom), to get a real PR ready to merge; the agent recommends, he watched all 16 hours too; then a first call with the finalist (13:24–14:38) ([[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]).

![[raw/assets/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car/00-14-12.jpg]]

## Entities

- [[Cognition]]: Devin, the cloud agent Untangle uses for managers, builders, reviews, video tests and hiring trials.
- Untangle and Ryan Carson: no pages (single source).
- Plain mentions: Linear, GitHub merge queues, Loom, Cursor, X.

## Concepts

- [[Orchestration Engineering]] (manager and builder agents), [[Multi-Agent Systems]], [[Deterministic Agent Guardrails]] (scheduled check-ins), [[Code Review Agents]] (capped loops), [[Agent Verification]] (videos), [[Human-in-the-Loop]] ("ship it"), [[Merge Queue]] and [[Agent Conflict Resolution]] (merge manager), [[Capability Overhang]] ("unhobble").

## Notable Quotes

- "Managing people is like managing agents" (01:02).
- "You can't trust your manager agent to do this … it's not deterministic" (04:25).
- "You got to watch the video … this is the part of the bottleneck you have to engage in as a product owner" (07:16).
- "All that matters is can they operate an agent" (11:50).

## Transcript Corrections

- 02:10 and throughout "Devon" → "Devin" (title of the product; wiki page Cognition)
- 02:10 "We do all our engine in the cloud" → "all our engineering in the cloud" (context)
- 04:25 "your Android manager" → "your manager agent" (context)
- 05:05 "If they still have any important bugs that have been fixed after three" → "that haven't been fixed" (context)
- 05:44 "Dale" [?]: the engineer who set up QA; name unclear

## Open Questions

- No numbers on throughput, defects or review time; "we ship a lot of PRs at high quality" is self-reported.
- Concurrency limits: Carson runs about 20–25 builders per manager, limited by his attention; [[Harvey]]'s Joey Wang says laptop agents top out at five to ten, which is why both move to the cloud ([[2026-11-10 The Agents Were Fine Everything Around Them Broke]]).
- The hiring process (agent-ranked screen recordings, paid trials, no early calls) is a possible source for a future enterprise or org-design line; it is not compiled beyond this page.
