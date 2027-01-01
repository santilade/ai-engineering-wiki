---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-05-27-the-ai-skill-i-rely-on-daily-priscila-andre-de-oliveira-sent]]", "[[raw/software-factories/ai-engineer/2026-04-18-the-friction-is-your-judgment-armin-ronacher-cristina-poncel]]"]
related: ["[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Pi Coding Agent]]", "[[Software Atelier]]", "[[Code Mode]]", "[[Durable Execution]]", "[[Factory Metrics]]", "[[Software Factory]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Codex]]", "[[AI Slop]]", "[[Bash Is All You Need]]", "[[Bitter Lesson]]", "[[Disposable vs Durable Software]]", "[[Formal Verification]]", "[[Harness Engineering]]", "[[Human-in-the-Loop]]", "[[Long-Running Agents]]", "[[Michelin Kitchen]]", "[[Reward Hacking]]", "[[Theory of Constraints]]", "[[2026-05-27 Comprehend First Code Later]]", "[[2026-04-18 The Friction Is Your Judgment]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness]
aliases: [Armin, mitsuhiko, "@mitsuhiko"]
---

Armin Ronacher is CTO of Earendil, the company that builds the [[Pi Coding Agent]] ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Details

- Talk "Build the Workshop Before the Software Factory" (slide title "The Software Atelier"), AI Engineer Code Summit, posted 22 Nov 2026: Pi's core harness stayed the same for a year while models made it far more capable; human attention did not grow, so build a workshop for excellent software before a factory for more of it ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Software Atelier]].
- Publishes his own Pi session data, March to November 2026: corrections per 100 prompts fell from 8.5 (GPT-5.3 Codex) to 3.9 (Opus 5.5); P90 agent run time per task rose from about 2.5 to 14+ minutes; agent-hours per day rose to 43.7 h in early November while his prompts per day stayed flat; 141 repositories started, 10 to 15 kept alive ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Factory Metrics]].
- Prefers few dependencies and writing more code yourself; likes Rust and memory-safe, faster native software; argues for open file formats and standards over agent-built divergent clones ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- No longer reads the code in many cases; instead prompts the agent for an executive summary and a typeset HTML page before verification ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Online: https://x.com/mitsuhiko ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Quoted by Brendan O'Leary ([[Kilo Code]], April 2026) as "the creator of Flask": "We are no longer just using machines, we are now working with them" (slide); O'Leary says Ronacher gained "more than 30% of time in his day" because he knows what to hand off and what to keep. No source for the figure is shown ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Quoted by Priscila Andre de Oliveira (Sentry, May 2026) from his post "The Final Bottleneck": "When more and more people tell me they no longer know what code is in their own codebase, I feel like something is very wrong here"; she introduces him as the creator of Flask and a former Sentry engineer ([[2026-05-27 Comprehend First Code Later]]).
- Talk "The Friction Is Your Judgment" with Cristina Poncela Cubeiro (Earendil), AI Engineer Europe, April 2026: against "ship without friction"; make the codebase agent-legible with lint-enforced rules, and route database migrations, new dependencies and permission changes to a human. Introduces himself there as creator of Flask, ten years at Sentry (left April 2025), and co-founder of Earendil (October 2025) ([[2026-04-18 The Friction Is Your Judgment]]).

## Relationships

- CTO of Earendil, maker of the [[Pi Coding Agent]] ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Earendil's harness direction: [[Durable Execution|durable agents]] that suspend and resume, and [[Code Mode]] with classifier models ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- See also: [[Codex]], [[AI Slop]], [[Bash Is All You Need]], [[Bitter Lesson]], [[Disposable vs Durable Software]], [[Formal Verification]], [[Harness Engineering]], [[Human-in-the-Loop]], [[Long-Running Agents]], [[Michelin Kitchen]], [[Reward Hacking]], [[Theory of Constraints]].
- His April 2026 stance (slow down, reinsert judgment at specific changes) and his November 2026 one (often no longer reads the code, asks for summaries) are both in the wiki; see the Open Questions of [[2026-04-18 The Friction Is Your Judgment]].
