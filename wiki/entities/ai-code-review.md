---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/ai-code-review-repo/README]]", "[[raw/software-factories/ai-code-review-repo/ARCHITECTURE]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Kitchen Project]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Factory Project]]", "[[Deterministic Agent Guardrails]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Agent Evaluation]]", "[[LiteLLM]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Progressive Autonomy]]", "[[Ontology Engineering]]", "[[Agent Verification]]", "[[Factory Benchmarks]]", "[[Retrospective Loop]]", "[[OpenCode]]", "[[Qwen]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]"]
tags: [software-factories, poc, tool, code-review]
aliases: [acr, automatic code review]
---
The vault owner's team code-review tool, a proof of concept (POC): a typed [[Pydantic AI|pydantic-ai]] agent pipeline whose choices are not final. In the kitchen POC plan (2026-10-16) it serves as the Code reviewer in the [[Kitchen Project]] and is the first project the kitchen runs on ([[2026-10-16 AI Kitchen Operating Model#Summary]], [[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).

## Details

- Typed agent pipeline with Budget and UsageLimits; the kitchen POC plan (2026-10-16) uses this pattern for all typed agents ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]. The kitchen POC has no implementation loop, and its push gate runs no local review; ai-code-review runs only as the CI review job.
- In the kitchen POC's planned implementation loop (as of 2026-10-16), `acr local` reviews the branch and writes `results/findings.json`; the Loop runner, not the reviewer, applies the pass threshold ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- POC choice (as of 2026-10-16): runs on a different model family from the implementer ([[Qwen]] 3.6 for review); the implementer cannot change its own checks ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]], [[2026-10-16 AI Kitchen Operating Model#Decisions]]). See [[Code Review Agents]].
- Keeps a ledger of findings. The kitchen POC plan (2026-10-16) has a weekly review-quality loop that classifies each finding as fixed, dismissed or contradicted and reports precision, miss rate, revert rate and spend per merged MR; this is the starting test for low-tier [[Sampled Review]] ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- Lives in its own repo and is first in the kitchen POC build order (as of 2026-10-16) (`verify-acr`, worker interface, Loop runner) ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- Kitchen POC CI standard (as of 2026-11-10): team repos share one pipeline skeleton (quality, test, review, release); the ai-code-review component runs last and reads the test artifacts, and kitchen's skills and project templates ship the standard ([[2026-11-28 Confirmed Past Session Conclusions#Review Stage Runs Last in the CI Standard]]).
- Survey evidence (2026-10-29 to 2026-10-31): the first kitchen POC architecture survey ran on this repository and gave 19 findings; the vault owner approved 8 (coupling, an import cycle, several ways to do one thing, contracts). This is one survey run on one repository ([[2026-11-28 Confirmed Past Session Conclusions#Survey Lessons on ai-code-review]]).


### Docs snapshot and later sessions (2026-11-20 to 2026-11-27)

The [[2026-11-20 AI Code Review Repo Docs Snapshot]] records `develop` at 2026-11-20; later points come from sessions and branches. Each one is a POC choice or lesson at its date.

- Packaging (as of 2026-11-20): ai-code-review ships as one GitLab CI component job; a kitchen plan or ontology on the target branch adds context, and a project without kitchen is reviewed without it ([[2026-11-20 AI Code Review Repo Docs Snapshot#Purpose]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Collect Stage]]).
- Kitchen POC push gate (as of 2026-11-28): the gate runs no review; the bot reviews the MR in GitLab CI, and the kitchen MR loop answers its findings in up to 3 rounds ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). `acr local` stays a maintainer command ([[2026-11-20 AI Code Review Repo Docs Snapshot#Pipeline Stages]]).
- Improvement loop (as of 2026-11-20): it archives CI review artifacts with a code snapshot at head, renders a window report, runs a blind audit and a verifier audit plus a heavier-model judge, and drafts eval cases that a person reviews ([[2026-11-20 AI Code Review Repo Docs Snapshot#Improvement Loop]]). The run counts of one 2026-11-03 session (44 runs, 142 findings, 0 verified, 16 refactors) are in that session only.
- Code graph (as of 2026-11-20): the collect stage uses tree-sitter to sort call sites and compare base and head signatures, with universal-ctags or regex for definitions and ripgrep for references; reviewers and the verifier get these facts, and no agent has a structural-search tool ([[2026-11-20 AI Code Review Repo Docs Snapshot#Collect Stage]]).
- Relay branch (2026-11-20): `develop` took only the promotion cap, the decision line, the size note, the tree-sitter code graph and quote repair, with no relay, notes or context cutting ([[2026-11-20 AI Code Review Repo Docs Snapshot#Verifier]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Collect Stage]]). See [[Context Engineering]].
- Size note (as of 2026-11-20): a change gets a size note from 400 added lines (large above 1,000 added lines or 50 files) ([[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]). The vault owner's preference of 2026-11-18 is that such thresholds come from real data or research, never a guess (session only).
- Writing (as of 2026-11-20): posted text follows ASD-STE100, and the style check logs warnings and never changes a finding ([[2026-11-20 AI Code Review Repo Docs Snapshot#Shared Reviewer Rules]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Pipeline Stages]]).
- Conventions (as of 2026-11-27): the team conventions file is read from the target branch into every reviewer prompt as "Team conventions" ([[2026-11-20 AI Code Review Repo Docs Snapshot#CI Integration]]), but the posted comment does not show that it was used; a visible signal was recorded as an improvement after a consumer asked (session of 2026-11-27).
- Thinking model (2026-11-18 to 2026-11-20): reviewers stay on the thinking model; one no-thinking run was 3 min faster, but none of its 4 concerns held up (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Reviewers Stay on the Thinking Model]]).
- Output cap and sampling (2026-11-23 and 2026-11-24, one MR): a 32k cap halved the cut runs but doubled review time; Qwen model-card sampling removed the token-limit cuts on the next small-diff runs (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Output Cap and Sampling Fix for Cut Runs]]).
- KPI (2026-11-20, restated 2026-11-24): review quality is the main KPI, load on the self-hosted Qwen server is the constraint, and review time (about 30 min target) is the slack (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Review Quality Is the Main KPI]]).
- Onboarding (as of 2026-11-20): no new projects until review quality improves; acr emits no review metrics, and a 2026-11-17 review rated 1-2 small projects defensible and bulk onboarding unproven (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#No New Projects Until Quality Improves]]).
- Single-call mode (2026-11-23 to 2026-11-27): built beside agent mode; agent mode stays the proposed default (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Single-Call Mode Beside Agent Mode]]). See [[Code Review Agents]].

## Relationships

- Code reviewer role of the [[Kitchen Project]] POC.
- Inference: the "AI review bot" that the [[Factory Project]] keeps in GitLab CI, treated as a factory loop whose findings are a contract and whose human replies are outcome data, is probably this tool; the factory documents do not name it ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]], [[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]).
