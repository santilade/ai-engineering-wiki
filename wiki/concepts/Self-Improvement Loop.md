---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]"]
related: ["[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[Factory as Code]]", "[[Factory Benchmarks]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Software Factory]]", "[[Warp Factories]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Zach Lloyd]]", "[[Warp]]", "[[Offline Memory Consolidation]]", "[[Helios vs Warp Factories]]", "[[12-Factor Factories]]", "[[2026-06-15 Factory 2.0]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[Ben Holmes]]", "[[Warp Skill Doctor]]", "[[Dru Knox]]", "[[Tessl]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Continual Learning]]", "[[2026-10-06 Cooking with Codex]]", "[[Gabriel Chua]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]"]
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
- [[Ben Holmes]] (Warp, Oct 2026) breaks the loop into four steps ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]):
  - Collect every agent conversation in one place, with the transcript, the tool and MCP calls, and the outputs (diffs or the merged PR). Local harnesses keep them as JSONL files (`~/.claude/**/*.jsonl`, `~/.codex/*.jsonl`); in a factory they "kind of come for free" because all runs share one compute environment.
  - Score each conversation, usually when its PR merges, with markdown LLM-as-judge rubrics: redundant tests, verbosity, efficiency. All or a random sample.
  - Isolate failures: on a 24-hour cron, filter the day's graded conversations (say 200) to the failures (say 50) and hand their reports to a self-improvement agent with access to the skills repo and the codebase, told to "find commonalities".
  - Propose improvements as PRs to skills or factory config, then keep scoring to see whether the change moved the score.
- Why traces and not outcomes: "agents these days are very persistent and will work around whatever roadblock that they run into, and they won't tell you about it." Warp's out-of-date test-harness skills only showed up as runs about 2 minutes slower; the efficiency scorer exposed them ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Holmes contrasts scoring with memory and overnight "dreaming": similar introspection, but with memory "it's very invisible what the agent actually decided"; scores give a dashboard where a merged change shows up as an inflection ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Offline Memory Consolidation]].

## Examples

- The demo's Self-improvement page showed 13 of 51 proposed changes approved (25%); proposals include "Keep Go module files tidy after dependency changes", "Report only findings and unexamined dimensions in reviews" and "Let triage start research subagents" ([[2026-11-30 Warp Factories Talk]]).
- Worked example "Read matching repository skills before implementing": 37 failed runs where implementation skipped repository skills (missed changelog marker, full verify and visual-proof requirements) because step 3 named only AGENTS.md, WARP.md and CLAUDE.md; the fix extends step 3 to read matching repository skills before writing ([[2026-11-30 Warp Factories Talk]]).
- Skill loop (Warp, Sep 2026): factory agents run skills while observer agents watch how the skills are applied and improve them. Example: a code review agent leaves comments, senior engineers correct them, and an observer agent uses the corrections to improve the review agent for the next run ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- The slide pairs an inner loop `issue-triage/SKILL.md` (a triage agent classifies new issues) with an outer loop `improve-issue-triage/SKILL.md` (a skill updater reviews comments and the agent opens PRs with improvements to the skill) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). See [[Inner Loop and Outer Loop]].
- Inference: the Sep 2026 talk learns from human corrections, while the later demo learns from scorer failures; both end in a PR to the factory's own instructions ([[2026-11-30 Warp Factories Talk]]; [[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).
- [[Warp Skill Doctor]] is the one-off, single-player version: it grades local Claude Code or Codex conversations once and proposes skill edits, each backed by failed session IDs (new `push-to-pr` skill, rewritten triggers for `writing-tests` and `changelog`, port handling in `test-desktop-app`) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Merged in Warp's own factory: the triage skill was told to start research subagents, but the factory config did not let it spawn them, so it wasted tool calls trying; the self-improvement PR patched the config ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). The same item ("Let triage start research subagents") appears in Lloyd's demo inbox ([[2026-11-30 Warp Factories Talk]]).
- [[Dru Knox]]'s meta loop ([[Tessl]], July 2026) reads coding agent logs, PRs, the issue tracker and user feedback, finds mistakes that reached users or needed a human correction, and feeds fixes back into the inner and outer loops, for example updating the skill for adding a CLI feature after an agent mistake. He names it the hardest to staff because it is "fundamentally unplanned work" competing with shipping. Tessl Agent automates part of it: it mines PRs and issues for repeated work ("every week you do a hunt for flaky tests"), turns it into a skill and runs it on a GitHub Action ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Inner Loop and Outer Loop]].

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-24.jpg]]

- Single-player version without a scorer ([[Jason Liu]], July 2026): tell a skill "every time you run this skill, you're allowed to edit yourself. If you learn something new, you can edit the skill file", and correct it on every mistake; also "remember this for next time, update the skill for next time, update the [AGENTS.md] for next time" ([[2026-07-24 Setting Yourself Up for Success]]). Inference: unlike Warp's and Tessl's loops, no review or PR gates the edit.

- Skill promotion ([[Ignacio Martinez]], [[Oracle]], 2026): a workflow that took hours is stored in memory, then distilled into a better SKILL.md and the old version retired, so skills grow toward your tone and preferences; he frames it as continual learning in context space ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Continual Learning]]. Inference: unlike Warp's loop, the talk shows no scoring step before promotion.
- Ground truth from your own replies ([[Gabriel Chua]], June 2026): one automation drafts email replies; a second compares each draft with the reply you actually sent ("because that is the ground truth") and updates a markdown file of tips, so the drafting automation "can get better over time". A weekly automation reviews the week's threads for skills to improve, `AGENTS.md` additions and unused skills to remove ([[2026-10-06 Cooking with Codex]]).

- [[Uber]] (June 2026) collects three kinds of signal: session traces captured at the model gateway feed benchmarking and "self-improvement loop efforts"; traces, comments and continuous evals go back to skill authors in the skills marketplace; and maintenance-skill diffs that get comments and are landed or not are "good label data that we can use to improve the skill itself". Monthly, incident reviews become new maintenance skills ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

- Team-scale context fixes ([[Patrick Debois]], May 2026): scan agent logs for every time an agent says it is missing something, create that context once and distribute it, so "the impact of improvement is for everybody"; treat PR comments as feedback on the context that produced the PR instead of "arguing on the PR" ([[2026-05-03 Context Is the New Code]]).
- Owning the infrastructure ([[WorkOS]], July 2026): because WorkOS runs its own factory infrastructure it points agents at sessions to find gaps: skills to add because the agent made a mistake, and skills made obsolete by code changes since they were written. Slide: "Every run ships work and produces the next set of fixes: better verification, clearer guidelines, tighter paved paths, so the platform learns faster than the failures repeat" ([[2026-09-27 No That's Not a Software Factory]]).

## Related Ideas

- [[Retrospective Loop]] is the session-level, human-approved version: Pocock's `retro` and pstack's `/reflect` read one session or a batch of transcripts and propose changes. The Self-Improvement Loop differs in scope (all factory runs), input (scorer failures, not corrections in a transcript) and target (the factory definition, see [[Factory as Code]]). Pocock's factory retro task, which reads one merged PR in ten and proposes changes to the factory's own instructions as a PR, sits between the two ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Encode Lessons in Structure]] says where a lesson should land (structure over prose); Warp's example fix lands in a prompt step, which is prose.
- [[Error Analysis]] and [[Evaluation Engineering]] supply the method: cluster failures before fixing them.
- [[Factory Benchmarks]] test a proposed change by replaying past runs.

## Open Questions

- Only 25% of proposals were approved in the demo; the talk does not say why the rest were rejected ([[2026-11-30 Warp Factories Talk]]).
- Does an approved change help? Holmes' answer is to track scores over time and attribute inflections to merged changes, but his live dashboard failed and the chart was drawn by hand; no before/after numbers are shown ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Every run or a sample? Lloyd's scorers judge every run ([[2026-11-30 Warp Factories Talk]]); Holmes allows a random sample for token cost ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
