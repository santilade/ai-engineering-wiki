---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]"]
related: ["[[AI Slop]]", "[[Code Review Agents]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Decision Log]]", "[[Spec-Driven Development]]", "[[Cognitive Debt]]", "[[Generator-Evaluator Loop]]", "[[Human-in-the-Loop]]", "[[Factory Metrics]]", "[[Merge Queue]]", "[[2026-12-04 Should This Merge]]", "[[2026-07-31 Fighting Slop With Slop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, slop, verification, guardrails]
---

A 23-minute talk by Ankit Jain (Aviator) at AI Engineer Code Summit (10 November 2026; posted 4 December 2026). Aviator's nine engineers went from about 100 to about 400 merged PRs a week, which broke diff review. After three failed fixes (an AI reviewer, specs, a pre-PR self-review skill) the team moved review from diffs to intent, acceptance criteria, invariants, decisions and evidence, in six steps: argue, capture, codify, prove, debate, own. He sells a product built on this ("so be suspicious of me") but says all of it can be done without it ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). Video: https://www.youtube.com/watch?v=Hs6nyeN5-bw

## Key Points

### The year they went 4×

- Nov 2025 → Nov 2026: PRs merged per week 102 → 409, nine engineers both years, every PR still reviewed by a human; the code went from "humans, AI-assisted" to "AI-generated, human-assisted" (00:59) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-00-58.jpg]]

### Three attempts that did not fix review

- **AI reviewer**: most comments came from bots and were nice-to-haves, though it found bugs; once it ran, human comments were mostly "not about bugs or correctness. It's about decisions" (01:28–02:10) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Code Review Agents]].
- **Write the specs** (Jan 2026): review the spec, not the diff. Specs "got written, then went stale"; nobody could spot drift once they stopped reading code, and reviewers went back to diffs. "The intent was written down. Nothing checked it." Not fixing a broken spec is "a waterfall model" (02:10–02:49, 09:34–10:20) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Spec-Driven Development]].
- **Self-review skill** (Mar 2026): every author's agent reviews its own change before the PR, run by hooks and given codebase context; it found better issues than the bot, but people still read diffs, and its findings "got lost with the sessions" (02:49–03:51) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-02-42.jpg]]

### Why we review code

- A 2013 Microsoft study: 44% of developers said they review to find bugs, but only 14% of review comments were about bugs. "Code review is for knowledge sharing": building the team's mental model (03:56–04:36) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Cognitive Debt]].
- "But we were never good at it" (slide): defect detection falls off after 400 lines and attention after 60 minutes (a 2006 study), while Aviator's median AI-generated PR is 640 lines. "The diff was a bad place to review": one reviewer, reading once, from memory; it shows what changed, never why (04:36–05:26) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-05-04.jpg]]

- In one PR's 14 review threads (about half from the bot), eight were bug threads with one real bug, three were rules already repeated in the past, and two were real decisions. Two kinds of review comment: quality (correct? standards?) and decisions (a developer's opinion); "if you automate the entire review you miss the decision part entirely" (05:40–06:43) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).

### The six steps

- **Argue**: the self-review skill now argues with the author's agent, ideally on a different model; the coding agent's goal is to hold its ground, the review agent's to find defects, "and every disagreement is written down", including outcomes such as "accepted risk, won't fix" (agents otherwise try to fix everything) or "follow up in a separate fix" (08:08–09:34) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Generator-Evaluator Loop]].
- **Capture**: replace the spec with **intent** (why the change) and **acceptance criteria** (how it should behave), concepts borrowed from BDD that work "for a single line change and ... a 1,000 line feature". Both already live in agent sessions: intent is the ticket or first prompt, and each time the agent stops for a decision you are stating acceptance criteria; "today we throw these away" (09:34–11:18) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-11-10.jpg]]

- **Codify**: mine past review comments, classify which can become rules, and merge similar ones. Slide: 11,400 review comments mined → 212 candidate rules → 64 invariants approved, from one scan. An invariant has a rule, a scope, "verified by", provenance (e.g. "mined from 23 review threads across 17 PRs") and an owner ("if you don't have an owner for a rule, this rule will become stale"). An agent then turns a rule into a deterministic check, runs it in shadow mode next to the model's judgment, and promotes it: 19 of 64 invariants now run as rules (e.g. an ast-grep rule that every outbound `requests` call has a timeout), 0.3 s per check instead of about 70 s, the same verdict every run. "Every comment your team repeats is a guardrail you haven't written" (11:18–14:00) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-12-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-13-48.jpg]]

- **Prove**: each acceptance criterion becomes a plan; a preview environment spins up from the PR and an agent drives it and captures evidence: screenshots and DOM snapshots for what the user sees, recorded requests and responses for API contracts, network requests and DB state for side effects, ast-grep matches for code rules, test runs and traces for behavior over time (14:00–15:07) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-14-48.jpg]]

- **Debate**: decisions come from building with the agent (some it asks, some it just makes), from agents arguing, and from failed verification forcing a different implementation. Reviewers skim what is settled, settle what agents could not, reopen calls they would make differently, and "have a discussion with the author". Decisions outlive a PR: review them weekly per feature, feed them back to agents as tribal knowledge, track follow-ups, and turn them into better rules (15:07–18:15) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[Decision Log]] and [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-16-16.jpg]]

- **Own**: models cannot own mistakes; authors "don't even know what's written" anymore, so the team owns the guardrails, rules and verification instead of each line, and keeps its understanding of the system; losing it creates "context debt" (18:15–19:48) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).

### Results and rollout

- A year later (Aviator-reported): 4× changes; median time to merge 3.4 hours instead of 2.1 days (one PR open five days now takes about two and a half hours); fewer review threads, as discussion moved to decisions; fewer reverts; better auditability from captured evidence (19:48–21:40) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).
- First 90 days: month one is double work (review code and rules), month two the rules settle, by month three intent and evidence are worth more than diffs. Start tomorrow: "mine your last 1,000 review comments, take the top 20 out of those and write them as checks" in CI (21:40–22:25) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]).
- "Stop reading diffs. Read these instead": intent (why the change exists), acceptance criteria (how you'll know it's done), invariants (the guardrails it can't break), decisions (the opinions and trade-offs), evidence (proof that it works). "You can outsource your thinking, you can't outsource your understanding" (22:25–23:16) ([[raw/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-12-04-fighting-slop-ankit-jain-aviator/00-22-54.jpg]]

## Entities

- Aviator and Ankit Jain: no pages (Aviator is also named as a merge-queue tool on Patrick Debois's slide; see [[Merge Queue]]).

## Concepts

- [[AI Slop]], [[Code Review Agents]] (bots find bugs, humans discuss decisions), [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]] (comments → invariants → ast-grep), [[Agent Verification]] (evidence per criterion), [[Decision Log]] (decisions outlive PRs), [[Spec-Driven Development]] (specs went stale), [[Cognitive Debt]] ("context debt"), [[Generator-Evaluator Loop]] (agents argue), [[Human-in-the-Loop]], [[Factory Metrics]].

## Notable Quotes

- "Every comment your team repeats is a guardrail you haven't written" (13:48).
- "If you automate the entire review you miss the decision part entirely" (06:40).
- "You can outsource your thinking, you can't outsource your understanding" (23:10).

## Transcript Corrections

- 04:22 "white coding" → "vibe coding" (context)
- 11:50, 22:25 "invariance" → "invariants" (slides)
- 13:28 "AST grep" → "ast-grep" (slide)
- 15:07 "dot factories" → "dark factories" (Inference: context)
- 15:07 "interact successions" → "interactive sessions" (context)
- 18:15 "gearing factors" [?]: role of reviewers as code owners; unclear
- 22:25 "stop reading the def" → "diff" (slide)

## Open Questions

- Numbers differ between speech and slides: "200 candidates" spoken vs 212 on the slide, "over 600 lines" vs 640; the slide figures are used here.
- Specs: Aviator abandoned spec review because specs went stale ([[Spec-Driven Development]] proponents keep living specs); Jain's intent and acceptance criteria are captured from sessions instead of written up front.
- All results are Aviator-reported, from one nine-person team.
