---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/assets/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a/00-11-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-04-38.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-15-44.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-04-16.jpg]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Laurie Voss]]", "[[Product Engineer]]", "[[Software Factory]]", "[[Code Review Agents]]", "[[Factory Metrics]]", "[[Concurrent Delivery]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Dex Horthy]]", "[[Patrick Debois]]", "[[Matt Pocock]]", "[[Sampled Review]]", "[[Encode Lessons in Structure]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[Clare Liguori]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Software Atelier]]", "[[2026-07-06 Field Guide to Fable]]", "[[Finding Your Unknowns]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-09-30 The State of AI in Software Development]]", "[[Justin Reock]]", "[[DX]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review]
aliases: [The Bottleneck Moves, Bottleneck Moves, Goldratt, Eliyahu Goldratt, The Goal, Moving Bottleneck]
---

Eliyahu Goldratt's theory of constraints ("The Goal", 1984, a novel about running a factory): every system has one bottleneck, speeding up anything else does not help, and fixing the bottleneck only moves it. Several sources in the wiki apply it to agent coding: agents sped up writing code, so the constraint moved to review and beyond ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Explanation

- [[Laurie Voss]]'s two lessons from Goldratt: we sped up the code and not the review, so delivery barely moved (eight times more code, 30% faster shipping); and "when you fix the bottleneck, it doesn't go away, it just moves" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- His predicted sequence, as "What agents eat, and in what order": writing code (collapsed), reviewing and maintaining code (going soon, about 12 months of real progress), shipping to production and scaling, then security (5 to 10 years), and "possibly safe": deciding what to build, defining "good", making it delightful ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- What moves a bottleneck is writing knowledge down: anything verifiable cheaply can be trained against (Cognition's "mergeable" benchmark then SWE-2; Cursor Bugbot's 44,000 learned rules), so "the moment the maintainer takes knowledge out of their brain and puts it somewhere written down that a model can train on, the bottleneck moves again". Voss bets the last constraint, knowing what customers need, stays human ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Product Engineer]].

![[raw/assets/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a/00-11-24.jpg]]

## Examples

- [[Dex Horthy]]'s essay ends with a section titled "A theory of constraints": "For now we're stuck reading the code"; teams aiming for 10 to 100 times faster could accept the constraint and go 2 to 3 times faster, safely ([[2026-12-06 Why Software Factories Fail]]).
- [[Patrick Debois]]: when the factory turns on, the pipeline (rebases, CI runs) and the PR queue become the new bottleneck; "Parallel agents do not add reviewers. They add queue." He closes with "The bottleneck always moves." ([[2026-12-14 Multiplayer Software Factories]]). See [[Concurrent Delivery]].
- [[Matt Pocock]]'s talk on "the PR bottleneck" treats human review as the constraint and layers automated checks and review in front of it so human review gets faster ([[2026-09-26 Fixing the PR Bottleneck]]).
- [[Clare Liguori]] (AWS, June 2026): at Amazon the new bottleneck is "the speed of decision-making". When code takes one to two months, a two-month decision to build and a two-month launch approval become "the long pole"; frontier teams often "spend more time making decisions than they do writing code", so decide fast, especially when the decision is reversible ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[One-Way and Two-Way Doors]].
- [[Armin Ronacher]] (November 2026): models got better, "the human did not". "Human attention is limited, and we do not have more humans"; "starting got fast, finishing and maintaining did not". He avoids the word bottleneck ("we are the thing that paces what they can do"). His prompts per day stayed flat for nine months while his agent-hours per day rose about sevenfold ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Software Atelier]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-04-38.jpg]]
- [[Thariq Shihipar]] (July 2026): "Fable is bottlenecked by my ability to match the map and the territory — to find my unknowns." With a capable model, the constraint is the human's specification of decisions, not the model ([[2026-07-06 Field Guide to Fable]]). See [[Finding Your Unknowns]].
- Factory's [[Tereza Tížková]] (Sep 2026): enterprises spend over 50% of every workday on internal alignment (meetings, alignments, decks, politics); a "Coordination Tax Curve" shows productive time falling from about 90% at 10 employees to about 30% at 100,000+. She expects agents to take that overhead (no source shown for the chart) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- [[Luke Alvoeiro]] (Factory, May 2026): "The bottleneck in software engineering nowadays is not intelligence. It's now limited by human attention." An engineer with 50 features in the backlog drives only a few per day because each needs their attention and review; his answer is to let a system run for days ([[Factory Missions]]), claiming 10 → 30 concurrent workstreams for a team of five ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Justin Reock]] ([[DX]], World's Fair 2026): "Code generation was never the bottleneck in the first place"; perfect instant code would touch "maybe 14 to 16% of the overall value stream". DX's data puts meeting-heavy days, interruptions and build and test waits ahead of or near AI time savings in annualized developer time, which is why median PR throughput rose only 7.7% and "nobody hit 2x". Citing Goldratt: an hour saved on something that isn't the bottleneck is worthless; "find the bottleneck and fix the bottleneck", across the whole SDLC, not only coding ([[2026-09-30 The State of AI in Software Development]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-state-of-ai-in-software-development-data-from-400-orgs-j/00-15-44.jpg]]

- [[Laurie Voss]] (World's Fair 2026, the same day's posting as Reock): "Generation is no longer the bottleneck"; developers with autonomous agents wrote +741% code but shipped +30%, and the study's authors call review the bottleneck. Reviewing harder can't widen it: past 400 lines in a sitting reviewers stop finding defects, so one 10,000-line agent PR is three to four working days of review ([[2026-09-30 The Death of the Code Review]]). Inference: Reock says generation never was the bottleneck, Voss that it no longer is; both place the constraint downstream of writing code.

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-04-16.jpg]]

## Related Ideas

- [[Factory Metrics]]: the 741%-code vs 30%-releases gap is the bottleneck made visible; measure what ships, not what is written ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- [[Code Review Agents]] and [[Sampled Review]] are attempts to widen the review constraint.

## Open Questions

- Horthy says accept the review constraint for now (2 to 3 times faster); Voss expects review to be automated within about a year and the constraint to move on. Both are predictions, not measurements ([[2026-12-06 Why Software Factories Fail]]; [[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Where does the constraint go next? Voss and Debois point at review and the merge pipeline; Liguori at decisions to build and launch approvals ([[2026-08-28 From AI-Assisted to AI-Native]]). Inference: these may be sequential stages of the same move, not rival claims.
- Reock adds non-AI friction (meetings, interruptions, build waits) as the constraint that already outweighs AI savings, before review is even reached ([[2026-09-30 The State of AI in Software Development]]).
- Ronacher adds a fourth candidate: human attention itself, including the attention needed to maintain projects once started, and the load on external systems (GitHub, npm, third-party websites) that were "never taxed" ([[2026-11-22 Build the Workshop Before the Software Factory]]).
