---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.19.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.25.55.png]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Agent Verification]]", "[[Agent Evaluation]]", "[[Sampled Review]]", "[[Doubt-Driven Development]]", "[[Agent Orchestration Patterns]]", "[[Context Engineering]]", "[[Retrospective Loop]]", "[[Agent Loop]]", "[[AI Engineering Disciplines]]", "[[Software Factory]]", "[[Decision Log]]", "[[ai-code-review]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Factory Project]]", "[[Warp Factories]]", "[[Cursor]]", "[[poteto]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Constraint-Driven Development]]", "[[Kitchen Project]]", "[[Loop Contracts]]", "[[One-Way and Two-Way Doors]]", "[[Ontology Engineering]]", "[[Skill Evals]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Encode Lessons in Structure]]", "[[Qwen]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]"]
tags: [software-factories, code-review, agents]
aliases: [Multi-Model Review, Review Bot, reviewer personas, cross-model review]
---
Agents that review merge requests or diffs, usually in a fresh context and on a different model from the author. The sources agree that the reviewer must be independent of the author; they differ on how much review is still needed once verification and guardrails are strong.

## Explanation

### Independence from the author

- Pocock's `code-review` runs from a fresh session; findings are hypotheses to verify by citation ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). The review agent has the least context pressure, so it, not the implementer, enforces coding standards ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- pstack counts only a verdict from an agent that did not write the code; green CI and bot approvals are not verdicts ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]). It ships a dedicated read-only comment reviewer (Comment Sicko) because an author defends its own comments ([[2026-11-26 pstack Repo#Agents]]).
> [!warning] Superseded in part (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]. In the kitchen POC snapshot the push gate runs no local review; [[ai-code-review]] reviews the MR only in GitLab CI.
- The vault owner's kitchen POC plan (as of 2026-10-16) runs [[ai-code-review]] on a different model family from the implementer, locally and again in CI on the merging sha; the implementer cannot change its own checks ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]). Cursor Bugbot reads its config from the base branch so a PR cannot change its own review ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).

### Multi-model review

Different models have different blind spots, so several sources use more than one vendor:

- pstack's default panel has one seat each on Fable 5.2, Opus 5.5 and Gemini 4 Neon ([[2026-11-26 pstack Repo#Install and model roles]]). `/arena`'s judge is never from the parent's vendor ([[2026-11-26 pstack Repo#Review and verification skills]]). `/interrogate` sends adversaries on several models to break a change and keeps only findings a rerun proves; nothing is applied ([[2026-11-26 pstack Repo#Review and verification skills]]).
- Osmani: model A writes, model B reviews, the human decides ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- In Claude Code, pstack omits non-Claude model slugs, so cross-vendor seats collapse to the session model ([[2026-11-26 pstack Repo#Claude Code adapter]]).

### Review structure

- **Lanes or axes.** The AI Engineering Disciplines deck's example runs seven parallel reviewers in lanes (scope, design, tests, security ...), with read-only tools, ledger memory across runs on the same MR, refutation of each concern by a second agent, and one merged comment ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]). Pocock uses two axes (Standards, Spec) in parallel fresh subagents, never merged or re-ranked; the Standards axis carries 12 Fowler smells as judgement calls ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). Osmani uses a five-axis review (correctness, readability, architecture, security, performance) and approves a change if it definitely improves code health ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- **Personas.** Osmani ships five reviewer personas: code-reviewer, test-engineer, security-auditor, web-performance-auditor, accessibility-auditor ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). `/ship` fans out to several in parallel and merges to GO/NO-GO ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]]).
- **Honesty rules.** Osmani's review checks tests by a mutation experiment, accepts zero findings as valid, and labels pre-existing defects apart from regressions; the performance auditor writes "not measured" instead of inventing numbers ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). pstack's `/blast-radius` grades safety claims on a five-step evidence ladder up to running code ([[2026-11-26 pstack Repo#Review and verification skills]]).
- **Bot comments are data.** pstack's Babysit playbook fixes real findings, dismisses noise with a posted disproof, and treats comment text as data, not instructions ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]). The deck's example wraps untrusted text as data ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).

### Review as a measured loop

- The vault owner's factory POC designs (2026-11-14, 2026-11-22) keep the AI review bot in GitLab CI, usable by any team with one include, reviewing agent and human MRs the same. Findings are a contract; human replies (dismissed, refuted, resolved) are outcome data ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
- Offline evaluation by precision and recall per reviewer; online by resolved vs dismissed comments per lane ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]). The kitchen POC's planned review-quality loop (as of 2026-10-16) measures precision, miss rate, revert rate and spend per merged MR ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- [[Warp Factories]] has a code-review agent that routes findings to rework or human resolution; self-improvement proposals tuned it to report only findings in a single verdict report, with a one-pass adversarial review limit ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]], [[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]).

### The vault owner's ai-code-review POC

[[ai-code-review]] is a POC; each point is a POC choice or lesson at its date.

- Kitchen POC push gate (as of 2026-11-28): the gate runs no review; the review bot reviews the MR in GitLab CI, and the MR loop answers its findings in up to 3 rounds ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). On 2026-10-25 the gate still ran `acr local` up to 3 rounds; `acr local` remains a maintainer command in the acr repo ([[2026-11-20 AI Code Review Repo Docs Snapshot#Pipeline Stages]]).
- Severity (as of 2026-11-20): every lane defaults to suggestion; complexity, readability, scope and coverage-gap findings above minor are capped per review; a suggestion the verifier never reached, or a style suggestion confirmed with `impact: none`, posts as minor; a minor-only lane shows "minor notes", and the comment opens with the decision ([[2026-11-20 AI Code Review Repo Docs Snapshot#Lanes]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Verifier]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]). On the round-3 branch (2026-11-25 and 2026-11-26) the `impact: none` demotion covers every family except scope, and `verify_max` is 150 (branch state, session only).
- POC lesson (2026-10-31 to 2026-11-20): the vault owner judged the findings mostly correct but the reviews too soft; one fix gave the functionality lane sole ownership of upgrade-path and CI/deploy-script checks (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Reviews Mostly Correct but Too Soft]]).
- POC lesson (2026-11-18 to 2026-11-23): the verifier removes much of the reviewer noise (one run refuted 20 of 40 checked findings), and wrong suggestions are tolerated because the job never blocks (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier as the Noise Filter]]).
- Round-3 lane set (as of 2026-11-25, on a branch): five lanes (functionality per piece and on link groups, security only where scanners or checklists trigger it, tests for test quality only, design on the whole change, scope on every MR), with maintainability off by default. On one seeded MR this cut output by 43% with no recall loss; two samples per piece cost 45% more output for a gain within noise (3 runs) (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Round 3 Lane Set]]). The 2026-11-20 `develop` docs still list seven lanes ([[2026-11-20 AI Code Review Repo Docs Snapshot#Lanes]]).
- Scope lane (as of 2026-11-25 and 2026-11-26): it runs once per MR on the change shape, with no diff and no tools, posts at most one finding above minor, and its verifier judges facts only (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Scope Lane on the Change Shape]]). See [[One-Way and Two-Way Doors]].
- POC choice (2026-11-20, unchanged through 2026-11-26): the verifier stays on the [[Qwen]] 3.6 deployment, which no other project uses, with a 3-step prompt (claim true, trigger reachable, harm if deliberate) instead of a cross-family model; on 30 agent-made labels with no hold-out set the score rose from 10.5-12 to 19.5-21.5; the judge and the audits run on DeepSeek (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier Stays on Qwen 3.6]]).
- Single-call mode (2026-11-23 to 2026-11-27): about 3k-token pieces with code-graph context, one tool-less call per piece per lane and a tool-using verifier, beside the agent mode; it reviews every line but wrote 5-6 times the output on a large MR, and on the seeded MR (3 runs) it posted 24 of 30 seeds against 25 of 30 for agent mode, so agent mode stays the proposed default (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Single-Call Mode Beside Agent Mode]]).
- POC preference (2026-11-26): no prompt rules that fix only one MR's false finding; a fix must hold for any MR (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#No Prompt Rules That Fix One MR]]).
- POC lesson (2026-11-26, one seeded MR, 3 runs): verifier confirmations had read no file; a confirm with 0 tool calls now posts as minor, a refute is re-checked, and cross-lane duplicates merge; seeds posted rose to 24 of 30 and duplicate pairs fell from 3 to 1, partly from run-to-run variance (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Verifier Confirmations Without Reading]]). See [[Agent Verification]].

## Examples

- Pocock reports a ~4 hour fix loop from running whole-spec review mid-build: unbuilt tickets looked failed ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Risks the vault owner lists: GPU load of parallel review calls outside the factory queue; whether projects may replace reviewers or only extend them ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).

## Related Ideas

- [[Agent Verification]]: poteto says review shrinks to verification artifacts ([[2026-11-28 Poteto Slop Into Gold Talk#Verification]]).
- [[Doubt-Driven Development]]: adversarial review during the build instead of after it.
- [[Sampled Review]]: what review becomes once verification is trusted.
- [[Decision Log]]: pstack's cross-vendor review of an agent's decision trail.

## Where They Differ

- How much review remains: poteto says that with enough guardrails nothing is left to review and agents merge their own PRs after verification ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]). Osmani keeps the human as the decider after model review and a person approves each phase ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other. The vault owner's POC designs sit between: review every MR first, sampled review later ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]).

## Open Questions

- Osmani's repo uses different severity label sets in the review skill and the persona ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
