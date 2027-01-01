---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]"]
related: ["[[Enterprise AI Adoption]]", "[[Ramp Inspect]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Factory Metrics]]", "[[Shadow AI]]", "[[2026-08-28 How to Get Your Org to Adopt Coding Agents]]"]
supersedes: []
superseded_by: []
tags: [enterprise, software-factories, org-design, coding-agents]
aliases: [How to Build an Agent That Builds the Culture, Zach Bruggeman Talk, Inspect Culture Talk]
---

A 14-minute AI Engineer Code Summit talk (posted 20 November 2026) by Zach Bruggeman, principal software engineer at Ramp, on the engineering culture that grew around [[Ramp Inspect]], Ramp's in-house, fully multiplayer background coding agent, which he says now writes and ships about 75% of Ramp's code (self-reported). He skips the plumbing and gives three lessons: build tools that kill information silos (one shared agent for the whole company, so improvements reach everyone and no mandate is needed); build trust by making work visible (every session public by default, each PR carrying its conversation, tool calls, screenshots and a verification recording); and think bigger together rather than as lone-wolf operators (the in-house Review Buddy reviewer came from two engineers who did not ask permission) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

Video: https://www.youtube.com/watch?v=MDI81OaZAD4

All numbers are Ramp's own, with no method; Inspect is now sold outside Ramp (inspect.com), so this is also a product talk.

## Key Points

### Inspect, briefly

- Started about a year earlier as a bet on an own coding agent with every session running remotely and fully multiplayer; it works from its own UI, Slack, Linear and other integrations, and now has design primitives, review agents and verification flows so "any builder" goes from prompt to shipping inside it (00:23–00:52) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Connected to all company integrations (telemetry, databases, other tools), so everyone starts with the same data and tools; "around 75% of all of Ramp's code" is now written and shipped by Inspect (self-reported, November 2026) (00:52–01:24) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]). See [[Factory Metrics]] for Ramp's other published figures.
- At the start of 2026 the novel part was technical (slide: "Sandboxes in under 5 seconds", "All the internal context, wired up", "Agents working multiplayer"); with those ideas widely adopted and Inspect on the market, "the technology isn't nearly the barrier that it once was". Technical detail is in Ramp's blog post "Why We Built Our Own Background Agent" (builders.ramp.com) and The Pragmatic Engineer's deep dive (01:24–02:06) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-01-24.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-01-50.jpg]]

### Lesson 1: build tools that kill information silos

- Setup cost multiplies: slides count 15 minutes of agent setup per engineer, 250 hours across 1,000 engineers (31 working days), 750 hours "every time the frontier moves" (a new model, a new technique), and 1,000 hours once you add that advances "never spread equally" (illustrative arithmetic, not measured) (02:18–02:52) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Uneven spread leads to "disparate outcomes across an organization"; an individual edge is not what a company needs "when you're trying to win". So when a pattern or tool helps everyone, push it to the whole organization at once (02:52–03:19) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- No mandate: people may tune their own setups, but Inspect is "always available as a very solid baseline", and "we've never needed to mandate usage of Inspect" because the baseline reduced the pull of personal setups (03:19–03:48) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]). Compare [[Shadow AI]] (what happens when the sanctioned path is worse).
- "One single Inspect for the whole company": nobody always knows the best way to work with agents, so ideas from anyone are folded into the shared agent, and most changes are invisible to users, who simply benefit (03:48–04:20) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-32.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-40.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-02-52.jpg]]

### Open sessions replace training

- Every Inspect session is public inside the company by default, so it is "easier to work in public than in private"; there are no "how to use AI" trainings, people learn by watching teammates in the channels they already use, and can ask Inspect to summarize a colleague's recent sessions (how they structure prompts, break down problems) (04:20–04:55) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- The same visibility steers the Inspect team: unexpected uses show which native primitives to build and where tools or data are missing, a "self-sustaining loop" (04:55–05:22) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-04-24.jpg]]

### Lesson 2: build trust through visible work

- Adopting agent-driven coding "has been a massive trust building exercise for every engineer this year"; better models help, but much of it is learning to trust what an agent builds, and trust is learned from other people. Instead of learning only from the few who speak on stage, build systems "that inherently share the knowledge of everyone" (05:22–06:20) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- "Every change shows its work": a PR reviewer does not get "the 400 line diff dropped over the wall" but the session as a living artifact: the conversation, the tools Inspect used, before and after screenshots, and a recording of the verification agent clicking through the app in the browser (06:20–07:04) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]). See [[Agent Verification]].

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-06-56.jpg]]

### The telemetry bug

- February 2026: an engineer reported a broken Inspect session; Bruggeman asked Inspect to look through the session's traces and Datadog logs, which had only just been instrumented ("Inspect was primarily built by front-end product engineers, so tracing is a little bit of a foreign concept") (07:05–07:30) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Inspect's first answer: the new instrumentation was causing the error (1,366 deadlock warnings in 24 hours, zero in the week before, starting about 37 seconds after the "add dd otlp" commit deployed). Nobody trusted anybody: the Inspect team doubted the robot, and the reporter said "whatever, I'll use Claude Code" (07:38–08:14) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Because it happened in public they kept prodding; asked to read the public otel-cf-workers library, Inspect found a concrete cause: its OTLP exporter calls `fetch()` but never reads or cancels the response body, matching Cloudflare's deadlock warning. "@Inspect patch it" produced a Bun patch that cancels the body, and no errors appeared after deploy (08:22–09:10) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- The point is not the fix: before Inspect the report would have become a ticket debugged in private ("Before: Bug reported → Filed a ticket → Debugged in private → It's fixed"); in public, the reporter joined in and proposed other work Inspect could power, and "in the span of an hour" a skeptical user became an engaged colleague, with no pressure to collaborate (09:14–10:09) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-07-38.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-08-36.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-08-52.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-09-14.jpg]]

### Lesson 3: think bigger together

- Against "the lone wolf operator": doing more alone with AI "can't be the endgame"; without collaborating and sharing, "this is all going to collapse in on itself" and builders will only consider themselves as the audience. Inspect has become part of the culture, with a face everyone at Ramp knows (10:16–11:39) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Review Buddy: Ramp rotated between off-the-shelf code review products without a good fit; two engineers saw that Inspect's automation triggers already fired on pull request open and built an in-house review agent on them, without asking permission, like Inspect's own side-project origin (11:39–12:36) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]). See [[Code Review Agents]].
- That push changed how the Inspect team saw its product, from "just being a coding agent" to the full cycle (slide: Prompt, Design, Code, Review, Verify, Ship); "if this push didn't happen naturally, I think it would have taken the Inspect team a lot longer to get there" (12:36–12:52) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).
- Call to action: ask everyone you work with "what have we been waiting to do that we haven't done yet?" and build it together; "you have access to the same models as everyone else" (12:52–13:45) ([[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]).

![[raw/assets/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman/00-12-40.jpg]]

## Entities

- [[Ramp Inspect]] (Ramp's coding agent, with Review Buddy). Ramp (no separate page; see Ramp Inspect). Zach Bruggeman (no page, first source featuring him). Datadog, Cloudflare Workers, Claude Code, Slack, Linear, The Pragmatic Engineer (plain mentions).

## Concepts

- [[Enterprise AI Adoption]] (shared tooling, no mandate, visible work), [[Agent Verification]] (verification recordings on every PR), [[Code Review Agents]] (Review Buddy built in house), [[Factory Metrics]] (the 75% figure), [[Shadow AI]] (the baseline that removes the pull to go around).

## Notable Quotes

- "We've never needed to mandate usage of Inspect because it existing as this baseline reduced the need for people to reach for their own setups all the time." (03:19)
- "It's actually easier to work in public than in private." (04:24)
- "Adopting agentic driven coding has been a massive trust building exercise for every engineer this year." (05:32)
- "The [OTel] library calls fetch, but it never reads or cancels the response body." (08:36)

## Transcript Corrections

- 08:36 "The hotel library" → "The OTel library" (slide: otel-cf-workers, OTLP exporter)
- 01:50 "Pragmatic Engineers deep dive" → The Pragmatic Engineer's deep dive (slide)
- 00:23 "whether that be an Inspect itself" → "in Inspect itself" (context)
- 07:05 "DataDog" → Datadog (slide: "add dd otlp"; context)

## Open Questions

- Ramp's share now has four published figures: ~30% of merged PRs by Inspect (Ona's slide, spring 2026), >50% of merged PRs from AI (Cooke, July 2026), "on the order of 75%" of code (Horthy), and here "around 75% of all of Ramp's code being written and shipped by Inspect" (Bruggeman, November 2026). The Horthy and Bruggeman figures agree; the PR figures are earlier and measure PRs, not code. None gives a method ([[Factory Metrics]]).
- "Written and shipped by Inspect": the talk does not say how much human review each Inspect PR gets, beyond reviewers seeing the session; compare Amp's no-review practice ([[2026-11-25 How 21 People Built a 100M Agent Company]]).
- "No mandate needed" is one company's report from the builders of the tool; there is no adoption rate by team or data on who still uses other agents (the reporter in the bug story reached for Claude Code).
- Colleagues' names are as heard ("Dylan Garcia", "Andrew", "Daniel and Pranjal", "Jason"); they are left out of the wiki body except as roles.
