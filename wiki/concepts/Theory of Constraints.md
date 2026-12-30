---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/assets/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a/00-11-24.jpg]]"]
related: ["[[Laurie Voss]]", "[[Product Engineer]]", "[[Software Factory]]", "[[Code Review Agents]]", "[[Factory Metrics]]", "[[Concurrent Delivery]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Dex Horthy]]", "[[Patrick Debois]]", "[[Matt Pocock]]", "[[Sampled Review]]", "[[Encode Lessons in Structure]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review]
aliases: [The Bottleneck Moves, Bottleneck Moves, Goldratt, The Goal, Moving Bottleneck]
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

## Related Ideas

- [[Factory Metrics]]: the 741%-code vs 30%-releases gap is the bottleneck made visible; measure what ships, not what is written ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- [[Code Review Agents]] and [[Sampled Review]] are attempts to widen the review constraint.

## Open Questions

- Horthy says accept the review constraint for now (2 to 3 times faster); Voss expects review to be automated within about a year and the constraint to move on. Both are predictions, not measurements ([[2026-12-06 Why Software Factories Fail]]; [[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
