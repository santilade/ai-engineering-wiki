---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-39-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-11-10-60-of-our-data-prs-now-merge-with-no-human-review-chetas-jos]]"]
related: ["[[Progressive Autonomy]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Formal Verification]]", "[[Retrospective Loop]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[poteto]]", "[[pstack]]", "[[Dune Framework]]", "[[Matt Pocock Skills]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[Anti-Rationalization Tables]]", "[[Organic Architecture]]", "[[Human-in-the-Loop]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Don't Automate a Bad Loop]]", "[[Skill Evals]]", "[[LLM-as-Judge]]", "[[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-guardrails]
aliases: [Agent Trust Pyramid, Inverse Pyramid, Trust Graph, Trust Pyramid, Correction Layers, poteto pyramid, Potato Pyramid]
---

[[poteto]]'s (Lauren Tan) ordering of where to fix agent mistakes, from most durable to least: architecture and code first, then deterministic checks (types, lint, compilers, CI, tests), then verification, and prose rules, skills and human review last. Trust in agents comes from pushing each correction as high up this order as it will go.

## Explanation

### poteto's inverse pyramid (talk)

- Widest layers, deterministic: the code itself (API design, architecture, refactoring), then lint rules, type systems, compilers and tests; together they "constrain what agents can do and force them to do the right thing by default" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Next: runtime and formal verification, to find bugs, check properties and invariants, and check whether the agent understood the goals and intent ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Last: "a little bit of prose": rules, skills, AGENTS.md, "things that require judgment" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- "Whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

### The poteto pyramid v2 (stream, December 2026)

- poteto's slide is titled "how do i trust my agents more? the poteto pyramid" and has five layers, cheapest at the top: codebase (good API design, architecture, refactoring); static analysis (lints, types, compilers, tests, CI); verification (formal, runtime); prose (rules, skills, AGENTS.md); human review. A "cost" arrow points down ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- The first version "was missing one slice, which was verification" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Why the bottom is expensive: AGENTS.md and the descriptions of every skill are injected into each conversation, so unused rules and skills cost tokens for everyone in the repo; knowing whether a rule or skill helps needs evals, rerun for every model; and human review costs an engineer's hourly salary per PR ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Checks moved up into the codebase and CI cost no tokens, are always applied, and also catch coworkers who skip the right skill ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

![[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-39-24.jpg]]

### The workbook's four layers

- Layer 1, architecture and codebase (one directory per feature, one supported way per task, import boundaries): the shortcut becomes the correct path, because agents copy the nearest example ([[2026-10-13 Modern AI Engineering Workbook]]).
- Layer 2, types, lint, compilers, CI: deterministic checks whose error names the fix; "a check can fail; a sentence cannot" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Layer 3, rules, review bots (Bugbot) and skills: prose guidance that can be missed, ignored or compacted away ([[2026-10-13 Modern AI Engineering Workbook]]).
- Layer 4, style guides and human review: judgement calls; a bottleneck at volume; works only if a person reads every line ([[2026-10-13 Modern AI Engineering Workbook]]).
- Orthogonal: verification skills prove correctness end to end, not quality or performance; formal methods are named as an unexplored boundary ([[2026-10-13 Modern AI Engineering Workbook]]).
- The workbook calls the ladder "the spine" of its operating model: "throughput is downstream of trust" ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- [[pstack]] `/correct` executes the ladder: read commits, reverts, review comments and instruction files; group mistakes into classes (a class counts after two occurrences); fix at the highest level that works (1 architecture, 2 types then a lint or CI check whose error names the fix, 3 behaviour tests, 4 docs and agent rules last, because "Nothing fails when an agent skips a rule"); prove each new check fails on a real past mistake; keep a rule-to-enforcer table ([[2026-11-26 pstack Repository Snapshot]]; [[2026-10-13 Modern AI Engineering Workbook]]).
- Human review is not on the `/correct` list ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Dune Framework]] is the architecture layer in practice: one way to do things, a feature per directory, strict lint ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Pocock's `retro` reaches the same rule: a repo with no guardrail is itself a finding, and `CODING_STANDARDS.md` is for judgement calls only ([[2026-10-13 Modern AI Engineering Workbook]]).
- Anthropic's steering guidance agrees: facts in CLAUDE.md (under 200 lines), procedures in skills, must-never-happen guardrails in hooks, permissions or managed settings ([[2026-10-13 Modern AI Engineering Workbook]]).
- Robinhood's hybrid PR reviewer (Nov 2026) orders the same way: scripts for facts first, an agent for judgment, people for protected calls ([[2026-11-10 60 Percent of Our Data PRs Merge With No Human Review]]).

## Related Ideas

- [[Encode Lessons in Structure]] is the principle ("change the environment, not the prompt"); the Trust Ladder is the ranked list of where to encode. [[Deterministic Agent Guardrails]] are its upper layers.
- [[Progressive Autonomy]] is a different ladder: the steps by which a human grants an agent more freedom. The Michelin report uses "trust ladder" for that climb ([[2026-10-13 Michelin Kitchen Not Software Factory]]); the workbook and this wiki use it for the correction order.
- [[Retrospective Loop]] finds the lessons; the Trust Ladder decides where they go.
- [[Agent Verification]] and [[Formal Verification]] sit beside or inside the ladder depending on the source.

## Open Questions

- Name: "trust ladder" is a podcast's phrase; Tan's own wording appears to be "trust graph"; one transcript says "trust pyramid"; the talk source calls it an inverse pyramid ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Layer count: the workbook has four layers with verification orthogonal; one summary (super-board issue #227) splits rules and Bugbot (3) from skills (4) and puts style guides plus review at 5; poteto's talk puts verification inside the pyramid as its own layer between checks and prose ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- The Michelin report's "trust ladder" is a six-rung autonomy climb, not this correction order; see [[Progressive Autonomy]] ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Name, partly answered (2026-12-29): poteto's own slides title it "the poteto pyramid" (both versions shown on the December stream), and the stream's chapter list says "The poteto pyramid v2" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Layer count, partly answered (2026-12-29): poteto's v2 has five layers, with verification as its own layer between static analysis and prose, and human review as the last layer ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

