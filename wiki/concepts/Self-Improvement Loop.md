---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]"]
related: ["[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[Factory as Code]]", "[[Factory Benchmarks]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Software Factory]]", "[[Warp Factories]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Zach Lloyd]]", "[[Warp]]", "[[Offline Memory Consolidation]]", "[[Helios vs Warp Factories]]", "[[12-Factor Factories]]", "[[2026-06-15 Factory 2.0]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals]
aliases: [Self-Improvement, Automatic Observer Loop]
---

In [[Warp Factories]], agents aggregate the failures that scorers find across many runs, look for patterns, and propose changes to the factory definition as pull requests, so the failure mode does not recur. A human approves or rejects each proposal.

## Explanation

- "Loops ... sound complicated, they're not that complicated": agents improve by observing what they do and where they fail; self-improvement is one of the four components of an effective factory ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- Agents look at failure modes, aggregate them, look for patterns and suggest a PR to the factory definition; Warp calls this "closing the loop" ([[2026-11-30 Warp Factories Talk]]).
- The failures come from scorers: agents that judge every run with LLM-as-judge, which Warp calls online evals ([[2026-11-30 Warp Factories Talk]]).
- Layer 04 (Improvement) of Warp's stack names it the "automatic observer loop", next to metrics, scorers and benchmarks ([[2026-11-30 Warp Factories Talk]]).

## Examples

- The demo's Self-improvement page showed 13 of 51 proposed changes approved (25%); proposals include "Keep Go module files tidy after dependency changes", "Report only findings and unexamined dimensions in reviews" and "Let triage start research subagents" ([[2026-11-30 Warp Factories Talk]]).
- Worked example "Read matching repository skills before implementing": 37 failed runs where implementation skipped repository skills (missed changelog marker, full verify and visual-proof requirements) because step 3 named only AGENTS.md, WARP.md and CLAUDE.md; the fix extends step 3 to read matching repository skills before writing ([[2026-11-30 Warp Factories Talk]]).
- Skill loop (Warp, Sep 2026): factory agents run skills while observer agents watch how the skills are applied and improve them. Example: a code review agent leaves comments, senior engineers correct them, and an observer agent uses the corrections to improve the review agent for the next run ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- The slide pairs an inner loop `issue-triage/SKILL.md` (a triage agent classifies new issues) with an outer loop `improve-issue-triage/SKILL.md` (a skill updater reviews comments and the agent opens PRs with improvements to the skill) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Inner Loop and Outer Loop]].
- Inference: the Sep 2026 talk learns from human corrections, while the later demo learns from scorer failures; both end in a PR to the factory's own instructions ([[2026-11-30 Warp Factories Talk]]; [[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Related Ideas

- [[Retrospective Loop]] is the session-level, human-approved version: Pocock's `retro` and pstack's `/reflect` read one session or a batch of transcripts and propose changes. The Self-Improvement Loop differs in scope (all factory runs), input (scorer failures, not corrections in a transcript) and target (the factory definition, see [[Factory as Code]]). Pocock's factory retro task, which reads one merged PR in ten and proposes changes to the factory's own instructions as a PR, sits between the two ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Encode Lessons in Structure]] says where a lesson should land (structure over prose); Warp's example fix lands in a prompt step, which is prose.
- [[Error Analysis]] and [[Evaluation Engineering]] supply the method: cluster failures before fixing them.
- [[Factory Benchmarks]] test a proposed change by replaying past runs.

## Open Questions

- Only 25% of proposals were approved in the demo; the talk does not say why the rest were rejected ([[2026-11-30 Warp Factories Talk]]).
