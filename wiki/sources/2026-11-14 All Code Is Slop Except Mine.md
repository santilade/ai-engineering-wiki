---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-00-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-01-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-02-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-04-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-05-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-06-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-07-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-09-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-10-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-11-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-12-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-13-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-10.jpg]]"]
related: ["[[poteto]]", "[[pstack]]", "[[Grok Bot]]", "[[Dune Framework]]", "[[Cursor]]", "[[Cindy Sridharan]]", "[[TLA+]]", "[[Software Factory]]", "[[Trust Ladder]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Organic Architecture]]", "[[Agent Verification]]", "[[Feature Map]]", "[[Formal Verification]]", "[[AI Slop]]", "[[Inner Loop and Outer Loop]]", "[[Dark Factory]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[Factory Metrics]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[Ratchet]]", "[[Helios vs Warp Factories]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Bombadil]]", "[[Property-Based Testing]]", "[[Jediah Katz]]", "[[SpaceX AI]]", "[[Michelin Kitchen]]", "[[Don't Automate a Bad Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, formal-verification, lint-rules, agent-trust, coding-agents]
aliases: [2026-11-30 poteto Talk Turning Slop Into Gold, poteto Talk Turning Slop Into Gold, "All Code Is Slop (Except Mine)", Turning Slop Into Gold]
---

A 17-minute talk by [[poteto]] (Lauren Tan, Principal Engineer on [[Grok Bot]] at SpaceXSI) at AI Engineer Code Summit, published 14 Nov 2026, on how to "turn slop into gold": keep or raise code quality while shipping thousands of agent-written pull requests, by investing in deterministic checks and verification before automating ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]). Video: https://www.youtube.com/watch?v=O_zcc6Xl12g

## Summary

- Sources: the video capture (auto-captions, 31 frames) and the earlier pasted transcript with two slide screenshots; the video frames show both screenshot slides as well ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]; [[raw/software-factories/poteto/transcript.txt]]).
- Title slide: "all code is slop", "poteto (aka lauren tan), Grok Bot @ SpaceXSI"; lower third "Lauren Tan / Principal Engineer / SpaceX" (00:24) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Date: published 14 Nov 2026. [[Dex Horthy]]'s Code Summit talk, given around 12 Nov, refers to "Lauren ... yesterday" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). Inference: delivered around 11 Nov 2026. The numbers "last month" are October 2026 (slides 00:44, 13:32).

## Key Points

### Thesis

- poteto shipped 3,000 pull requests to production in the previous month (00:44). The slide "i shipped 3,000 PRs to prod last month" shows their monthly count: Mar 68, Apr 254, May 352, Jun 685, Jul 1,113, Aug 2,401, Sep 2,732, Oct 3,127 (10,732 total). It took six months to reach the point of shipping thousands of PRs, "a lot of them in my sleep" (01:32–01:46) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-00-44.jpg]]

- Before agents, only outliers ("coding machines", such as Bret Taylor rewriting Google Maps in a weekend) shipped high volume; with agents "anyone can now be a coding machine" (00:54–00:58; slide "quality & quantity: everyone can be a coding machine; the new meta is shipping fast without compromising on quality") ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- "The meta of being a software engineer is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity" (00:58) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Some call this a [[Software Factory]]; poteto frames it as trust: "Not blind trust but investing in your agents environment so you can trust that your agents are going to do the right thing" (01:23–01:32) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide: trust plotted against number of agents (1, 2 to 5, 5 to 10, 10 to 20, hundreds, thousands), a rising curve toward a "frontier" (01:26); slide "help agents write good code": the low-trust loop (agent writes slop code, human verifies it, issues found; "most people get stuck here") and the high-trust loop (agent writes good code, agent verifies it; "you want to be here") (01:56) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-01-26.jpg]]

### The inverse pyramid of agent environment investment

- Slide "how do i trust my agents more? the poteto pyramid", with a "cost" arrow pointing down (02:06). The inverse pyramid ranks where to spend effort, from the widest layer down (02:03–02:48) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]):
  - Codebase (good API design, architecture, refactoring) and static analysis (lint rules, types, compilers, tests, CI), both deterministic. Together they "constrain what agents can do and force them to do the right thing by default".
  - Verification, runtime and formal: finds bugs, checks properties and invariants, and checks whether the agent understood the goals and intent.
  - Prose (rules, skills, AGENTS.md), "things that require judgment", and human review at the tip.
- See [[Trust Ladder|Agent Trust Pyramid]].
- "Whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible" (03:10) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-02-06.jpg]]

### The codebase as a garden

- Slide "code is memory": the codebase is one of the largest inputs to agents, so input quality matters (03:00) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- In 2024 poteto reviewed about three colleague PRs a day at work; "today, that number is more like 300"; every engineer is now "a team of hundreds or even thousands of agents" and code arrives like a continuous, organic stream (03:27–03:50) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- The constraints and guardrails are "the concrete foundations that the new code that your agents write grow around"; the engineer's job "is kind of becoming like gardening" (04:10, slide "Organic Architecture") ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Workarounds, anti-patterns, deprecated code and tech debt get copied by the next agent "since it looks like the established pattern", like weeds that spread, so the codebase must be kept "as pristine as possible so that agents are always copying the good stuff". Slide: "each copy makes the next copy more likely", one workaround growing into "the pattern" (04:30–04:51) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- See [[Organic Architecture]].

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-04-50.jpg]]

### Examples from Dune and Grok Bot

- [[Dune Framework]] is a client framework the team built for [[Grok Bot]] to implement organic architecture, "kind of like Next.js for Electron apps"; its interest is the constraints and lint rules that encode lessons from building desktop apps. Slide "dune: a framework for agents": app framework (navigation, rendering, IPC) plus "one folder per feature", "strict import bans" and "no comments in code" (05:00–05:04) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-05-04.jpg]]

- Lesson: "anything that requires nuance to use well often leads to slop" (slide: "nuance tends to lead to slop; just design better APIs"). React's `useEffect` is banned in product code and allowed only inside some Dune APIs, so the problem is "categorically eliminated" from code review (05:33–06:02) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide "directory structure is a form of context": agents in [[Cursor]] (an Electron app) often imported main-thread code into the renderer, causing long tasks and jank. Dune apps have two top-level directories, `electron-renderer/` and `electron-main/` ("not even types" cross between them; shared types live in `shared/`), and a dependency-graph analyzer plus lint rules forbid imports between them. The same slide shows a side project, tibo.dog, whose `src/sim/tick.ts` "runs every tick" with "no allocations" (06:10–06:32) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-06-32.jpg]]

- Slide "stop agents from writing unsolicited markdown": agents use markdown (docs, comments, rules, skills) to write justifications for not doing the right thing, and over-rotate on a small correction, treating it as a hard rule forever (06:56–07:04) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide "quick fixes considered harmful": in Cursor, agents used imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as quick fixes over an architecture clash between VS Code's imperative style and React's declarative style. On 9 Sep one `setTimeout(() => release(id), 0)` "fixes a flicker" (agent: "it would be a larger change"); by 3 Oct it was copied into a shared module; by 17 Oct there were 183 timers. The timers caused major garbage collection and jank, and agents wrote code comments justifying each quick fix (07:22–08:20) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-07-22.jpg]]

- Slide "comments are liabilities": in Grok Bot the team banned "99% of comments" because they go stale, humans do not read them, they give agents an escape hatch, and they are not enforceable. The comment count fell from 65,824 (31 Jul) to 1,227 ("today"); "also see /no-comments in pstack: github.com/cursor/plugins" (08:20–08:54) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-08-26.jpg]]

- Grok Bot and Dune lint rules give helpful error messages that tell the agent to fix the root cause rather than patch around it (08:54) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- General principle: "every time we correct our agents, it turns into one of these deterministic checks or we think about how to categorically eliminate that problem in the code"; done enough, "there's nothing left to review" and agents can merge most of their own pull requests (09:12–09:30). Slide "whenever you correct your agent: lint against it or categorically eliminate the problem": the lint rule count rose from 7 to 167 between 1 Jul and 1 Nov 2026 (7, 17, 38, 90, 139, 149, 157, 167) (09:30) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]). See [[Encode Lessons in Structure]], [[Deterministic Agent Guardrails]] and [[Ratchet]].

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-09-30.jpg]]

### Verification

- Slide "verification is the most important step" (09:52). Code review "has now really shrunk into looking at verification artifacts instead": videos, screenshots, diagrams, formal verification (09:42–09:52) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Runtime verification means giving the agent a way to run the code and use the debugging tools humans use, such as the Chrome DevTools Protocol (10:06) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Runtime verification skills include a [[Feature Map]]: "kind of like a site map of all of the features that are available in your application from the user's point of view", which gives agents and humans a shared vocabulary ("the thingy in the left sidebar") (10:20) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- The skills use custom CLIs so agents reuse the same CLI and driver every time, which cuts token use and is testable. Slide "runtime verification": feature map (what features exist, how users reach it, what proves it works) + CLI ("drive the real app": `app aria-click --accessible-name "Settings"`, `app snapshot`, `app screenshot proof.png`) = "agent checks its own work"; "also see /create-verification-skill in pstack" (10:37–10:40) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-10-40.jpg]]

- [[Formal Verification]]: the team uses [[TLA+]] to model-check major user flows such as notifications across devices and platforms, and Lean to prove algorithms, for example that a custom virtualization library has no flickering or jitter; it has "found quite a few bugs" but is "certainly not a silver bullet" (10:52–11:18). Slide: "TLA+ model: model state machines and check that all states are correctly handled"; "Lean proof: check implementation for bugs"; "also see /create-formal-verification-skill in pstack" (11:34) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- The team started property-based testing of UIs with a library called [[Bombadil]], which has caught a few UI bugs (11:35) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]). See [[Property-Based Testing]].

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-11-34.jpg]]

- [[Cindy Sridharan]] tweeted on 15 May 2026 that "multiple AI generated PRs with subtle bugs got merged that required several additional days and a lot of manual verification to fix"; on 5 Nov 2026 Sridharan wrote that revisiting those tweets "is funny, because I don't run into any of these problems now at all": "What was missing in my setup 6 months ago was the verification process I now use" (11:54–12:04, slides). Sridharan says 70% of their daily tokens now go to verification; poteto says most of their own tokens also go to verification (12:05) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide (redrawn from a tweet by Cindy Sridharan, @copyconstruct, dated Nov 5, 2026) lists testing techniques by stage (12:44, slide) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]; [[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]):
  - Pre-production: unit, functional, component, fuzz, property-based, formal verification, static analysis, mutation, coverage, benchmark, contract, lint, acceptance, regression, smoke, usability, UI/UX, penetration tests, threat modeling, performance tests.
  - Deploy: integration tests, tap compare, load tests, shadowing, config tests, soak tests.
  - Release: canarying, monitoring, traffic shaping, feature flagging, exception tracking.
  - Post release: teeing, profiling, logs/events, chaos testing, monitoring, A/B tests, tracing, dynamic exploration, real user monitoring, auditing, oncall experience.
  - Tweet text: "this is what I necessarily require to trust agent generated code. It's not optional anymore, imo."

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-12-44.jpg]]

- None of these techniques are new; they were "prohibitively expensive" before, and agents cut the cost, so "we are entering a golden age of software testing and verification" (12:24–12:44) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- poteto made a `/statechart` skill in [[pstack]] ("potato stack") that visualizes state machines from the user's point of view, easier to review alongside videos and screenshots (12:56) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide: a dark statechart titled `/statechart` with the URL github.com/cursor/plugins/tree/main/pstack, with 11 numbered bugs listed below it (for example "A slow load froze the landing with no line on screen (#943)"), apparently from a "tibo.dog story mode" app (12:56) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]; [[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]).

### Results claimed for the Grok Bot team

- Slide "grok bot team merged 11k PRs in oct": Jun 809, Jul 1,784, Aug 4,203, Sep 5,648, Oct 10,926 (23,370 total) (13:32) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-13-32.jpg]]

- Slide "desktop app releases a month": Aug ("from the launch") 7, Sep 19, Oct 15 (41 total); median time between releases 44, 25 and 28 hours. Spoken: "we cut a new stable version about once a day" (13:46) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Slide "everyone is more productive": people with at least one PR per month rose from 15 (Jun) to 48, 95 (launch on 11 Aug), 163 and 227 (Oct). In October: 1 person with 1,000+ PRs and 22 with 100 to 999 ("core"), 77 with 10 to 99 ("casual"), 78 with 2 to 9 and 49 with one PR ("drive by") (14:10) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-10.jpg]]

- Slide "revert rate" (% of commits reverted): Jun 0.98%, Jul 0.61%, Aug 0.47%, Sep 0.48%, Oct 0.47%. Spoken: lower "on a relative basis and is steady at about half a percent" (14:14) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-14.jpg]]

- Slide "velocity without compromise", May against "now": startup faster (cold launch 2,304 → 1,395 ms, relaunch 1,348 → 829 ms, first paint 2,268 → 1,379 ms, each −39%), typing faster (short chat median 3.8 → 2.8 ms; long chat median 8.4 → 2.9 ms and p90 9.7 → 3.4 ms, −65%), opening settings −18% and a warm long chat −38%, switching to a short chat −44% and back to a long chat −40%. Some measures got worse: opening a cold long chat +8%, resizing the window 3.0 → 6.9 ms (+130%), idle memory 488 → 545 MiB (+12%), idle CPU 0.40% → 0.80% (+100%), JS+CSS at startup 2.0 → 7.7 MB (+285%). Footer: "there is a ceiling, but electron apps can be decently fast (i am however toying with the idea of a rust rewrite)" (14:36, slide) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Spoken: performance "has improved on multiple dimensions compared to when we launched"; startup, typing, opening new chats and switching chats got faster, although Grok Bot is still an Electron app (14:36–15:02) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-14-36.jpg]]

### Advice and the outer loop

- Slide "should i build a software factory?* (*aka should i automate writing, shipping, deploying code?)" (15:38). Before building one: when you correct the agent, improve the codebase first; start with a lint rule that blocks new occurrences of an anti-pattern, then clean up the old ones; make the verification story strong (15:11–15:33) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- "If your inner coding loop produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem" (15:38). Slide "don't automate a bad loop": low trust ("most people get stuck here"), high trust ("after the poteto pyramid"), and "factory" (an "automated trigger" feeding the high-trust loop; "trust enables scale"); "improve your loop before automating!" (16:02) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]). See [[Inner Loop and Outer Loop]] and [[Don't Automate a Bad Loop]].

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-02.jpg]]

- Grok Bot is pitched as a way to build the outer loop: connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents (16:10). Slide "grok bot as your outer loop": triggers "feedback on X, linear ticket created, new slack msg, cron/schedule, datadog/sentry alert, etc." start a "shared Team Bot that everyone on your team can use", around the inner loop (agent writes good code, agent verifies it, issues found); link x.ai/bot (16:10) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).

![[raw/assets/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi/00-16-10.jpg]]

- Example: on each new release Grok Bot starts a Cursor project that fuzzes the whole build by using the app like a real user, opens a fix PR for each bug, and auto-merges it, because "most product code that we land no longer really requires deep human review" (16:18–16:44) ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]). Inference: this is close to the [[Dark Factory]] idea of code that ships without human review.

## Entities

- [[poteto]]: speaker ("My name is Potato, also known as Lauren"); Principal Engineer.
- [[Grok Bot]]: the product poteto works on; launched 11 Aug 2026 (slide 14:10).
- [[SpaceX AI]]: the employer, written "SpaceXSI" on the title slide and in the video title.
- [[Dune Framework]]: the team's Electron client framework.
- [[Cursor]]: source of the timer and import anti-pattern examples; host of Cursor projects and cloud agents.
- [[pstack]]: poteto's plugin, home of `/statechart`, `/no-comments`, `/create-verification-skill` and `/create-formal-verification-skill`.
- [[Cindy Sridharan]]: author of the verification tweets and chart.
- [[TLA+]] and [[Bombadil]]: model checker for user flows and UI property-based testing library.
- Passing mentions: Bret Taylor, Lean, Chrome DevTools Protocol, React `useEffect`, VS Code, Next.js, Electron, tibo.dog, Linear, Slack, Datadog, Sentry.

## Concepts

- [[Software Factory]], [[Trust Ladder|Agent Trust Pyramid]], [[Deterministic Agent Guardrails]], [[Encode Lessons in Structure]], [[Organic Architecture]], [[Agent Verification]], [[Feature Map]], [[Formal Verification]], [[Property-Based Testing]], [[AI Slop]], [[Inner Loop and Outer Loop]], [[Don't Automate a Bad Loop]], [[Dark Factory]], [[Ratchet]].

## Notable Quotes

- "I think of it as all about trust." (01:26)
- "Anything that requires nuance to use well often leads to slop." (05:04)
- "At some point you'll realize there's nothing left to review." (09:30)
- "We are entering a golden age of software testing and verification." (12:44)
- "When you have solid foundations and good organic architecture, you can turn slop into gold." (16:44)

## Transcript Corrections

- 00:01, 17:09 "Potato" → "poteto" (slide 00:24 "poteto (aka lauren tan)"; VOCABULARY.md).
- 00:01 "Grokbot", 05:00 "Graph Bot", 06:28 "Gulp bot", 08:20 "Grabot", 13:32 "Growth Bot", 14:36 "Graph Bot" → "Grok Bot" (slides 13:32 "grok bot team", 16:10 "grok bot as your outer loop").
- 00:01 "SpaceX SI" → "SpaceXSI" (slide 00:24 "Grok Bot @ SpaceXSI"; video title). Not a mishearing of "SpaceX AI".
- 00:58 "Brett Taylor" → "Bret Taylor" (context: rewrote Google Maps).
- 06:28 "Dunanaps" → "Dune apps" (Inference: context, slide 06:32 "Dune").
- 10:52 "TLA Plus" → "TLA+" (slide 11:34); "a lean" → "Lean" (slide 11:34).
- 11:51 "Cindy" → "Cindy Sridharan" (slide 11:54).
- 12:56 "state chart" → "`/statechart`" (slide 12:56); "P stack, potato stack" → "pstack" (slide 12:56, [[pstack]]).
- 15:38 "runtime informal verification" → "runtime and formal verification" (context; pyramid slide 02:06).
- 16:10 "cursor, cloud agents" → "Cursor cloud agents" (context).

## Open Questions

- Partly answered: the transcript's "SpaceX SI" is the speaker's own spelling "SpaceXSI" (title slide), and the lower third says "SpaceX"; how SpaceXSI relates to "SpaceX AI" and "SpaceX Super Intelligence" in other talks is not stated ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]; [[2026-10-19 Is the Agent Harness Dead]]). See [[SpaceX AI]].
- The talk says poteto works on Grok Bot, while the pstack README (commit of 2026-11-26) says the skills are used "to ship high quality code at Cursor"; the relation between Grok Bot and Cursor is not stated in the talk. pstack's `/make-bot-ui` sends Grok Bot webhooks to `api2.cursor.sh`, which suggests Grok Bot runs on Cursor infrastructure (Inference) ([[2026-11-26 pstack Repository Snapshot]]).
- The PR and revert numbers are self-reported. The slide defines the revert rate as "% of commits reverted"; "relative basis" is not explained ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- "Performance has improved": the slide shows faster startup, typing and switching, but higher memory, idle CPU, startup bundle size and window-resize time since May ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
- Resolved: title "All Code Is Slop (Except Mine)", venue AI Engineer Code Summit, published 14 Nov 2026 ([[raw/software-factories/ai-engineer/2026-11-14-all-code-is-slop-except-mine-lauren-tan-spacexsi]]).
