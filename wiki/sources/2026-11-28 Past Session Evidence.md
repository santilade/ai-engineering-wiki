---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: medium
status: current
sources: []
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[ai-code-review]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Code Review Agents]]", "[[Agent Evaluation]]", "[[Agent Verification]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Factory Benchmarks]]", "[[Progressive Autonomy]]", "[[Retrospective Loop]]", "[[One-Way and Two-Way Doors]]", "[[Encode Lessons in Structure]]", "[[LiteLLM]]", "[[Skill Evals]]", "[[Claude Code]]", "[[Hermes]]", "[[Agent Gateway]]", "[[Qwen]]"]
supersedes: []
superseded_by: []
tags: [software-factories, poc]
---
Conclusions from the vault owner's past Claude Code sessions (2026-10-29 to 2026-11-27) that later sessions or commits back. The vault owner has not reviewed them one by one. All of them are POC choices or POC lessons at their dates, in the [[ai-code-review]], [[Factory Project]] and [[Kitchen Project]] proofs of concept, not final decisions. Each section gives the dates, the claim and the evidence (session dates and commit ids; no raw file holds this evidence). The 2026-11-25 and 2026-11-26 ai-code-review items describe experiment branches that were not merged into `develop` at that date.

## Items

### Dispatch Gate Opens From Jira

- Dates: 2026-11-16, restated 2026-11-21.
- Claim: the factory POC plans to open the dispatch gate from Jira, where a person moves the tickets on the board, so dispatch stays where the tickets are. The dispatch route to `implement` is not built (`enabled: false`) as of 2026-11-22.
- Evidence: factory session of 2026-11-16 ("dispatch can be set with a status on Jira"); factory session of 2026-11-21 (once the ticket is in Jira, it is tracked and dispatched on the kanban). The docs snapshot has the `dispatch` gate and the disabled `tickets-to-implement` route but names no Jira status mechanism.

### Reviews Mostly Correct but Too Soft

- Dates: 2026-10-31 to 2026-11-20.
- Claim: the vault owner judged ai-code-review findings mostly correct but the reviews too soft. One fix gave the functionality lane sole ownership of the upgrade-path and CI/deploy-script checks. The 3-of-5 green-MR count comes from one retro.
- Evidence: ai-code-review sessions of 2026-11-20 ("the review is too soft"; "the reviews are still very soft"); the 2026-11-20 docs add the upgrade-path and CI/deploy-script checks to the functionality lane.

### Streamed Calls With Stall and Retry Policy

- Dates: decided 2026-11-18, ported to `develop` 2026-11-20, unchanged through 2026-11-26.
- Claim: ai-code-review streams every model call, cancels a call with no token for 180 s (2 repeats), retries an unreachable endpoint after 30 s, 2 min and 5 min, and turns off the client library's own retries.
- Evidence: ai-code-review session of 2026-11-20 (keep list, approved by the vault owner); commits 5cf0a8a and f027542 on `develop`; the retry module is the same on the 2026-11-26 experiment branch.

### Chunks Sized to the First 60 Percent of the Window

- Dates: 2026-11-18, restated 2026-11-20.
- Claim: POC preference: size ai-code-review chunks to stay in the first 50-60% of the context window, and let a run go past it rather than stop or hand off. The round-3 branch uses a much smaller target (14,000 tokens of diff per chunk).
- Evidence: ai-code-review sessions of 2026-11-18 and 2026-11-20 (the vault owner: aim for the first 60% of the window, but going over is better than quitting).

### Reviewers Stay on the Thinking Model

- Dates: 2026-11-18 to 2026-11-20.
- Claim: POC lesson: ai-code-review reviewers stay on the thinking model. The sticky no-thinking fallback gave shallow reads and loops; one no-thinking run was 3 min faster, but none of its 4 concerns held up.
- Evidence: ai-code-review session of 2026-11-20 (the vault owner agreed to go back); commit 39c94c1 reverts the no-thinking self-review. On the 2026-11-26 branch, reviewers run on the coding model, the verifier on the thinking model, and only the report step on no-thinking.

### Output Cap and Sampling Fix for Cut Runs

- Dates: 2026-11-23 and 2026-11-24, one MR.
- Claim: POC lesson: raising the ai-code-review output cap from 12k to 32k tokens halved the cut runs but doubled the review time, because the cut runs were loops caused by temperature 0.1. The [[Qwen]] model-card sampling (temperature 0.6, top_p 0.95, presence penalty 1.0) removed the token-limit cuts on the next small-diff runs.
- Evidence: ai-code-review session of 2026-11-23 and 2026-11-24; commits e909694 (cap 32000) and 8ba0d68 (sampling).

### Verifier as the Noise Filter

- Dates: 2026-11-18 to 2026-11-23.
- Claim: POC lesson: in ai-code-review the verifier removes much of the reviewer noise (one run refuted 20 of 40 checked findings); wrong suggestions are tolerated because the job never blocks; runnable proof in a sandbox was not built.
- Evidence: ai-code-review sessions of 2026-11-18 (suggestions, not blockers) and 2026-11-23 (the verifier does a great job at reducing the noise); the session plan notes list a Python sandbox for the verifier as an idea, not approved.

### Round 3 Lane Set

- Dates: 2026-11-25.
- Claim: on the round-3 branch, ai-code-review runs five lanes: functionality per piece and on link groups (also docs that contradict code), security only where scanners or checklists trigger it, tests for test quality only, design on the whole change and its links, and scope on every MR; maintainability is off by default. On one seeded MR this cut output by 43% with no recall loss; two samples per piece cost 45% more output for a gain within noise (3 runs).
- Evidence: commit 4c313ab "Round 3 review lanes"; session plan notes ("r3 against r0: output -43%"; "+45% output"); the two-samples commit 2fecb67 was not merged.

### Scope Lane on the Change Shape

- Dates: 2026-11-25 and 2026-11-26.
- Claim: the ai-code-review scope lane runs once per MR on the change shape (file rows with door kind and changed symbols, commit subjects, size class), with no diff and no tools, posts at most one finding above minor, and its verifier judges facts only. The vault owner keeps it because it teaches people to make smaller MRs.
- Evidence: round-3 branch scope definition; commit 57ebe16 (verifier judges scope findings on the facts of the change shape); session of 2026-11-25 (the vault owner: it teaches smaller MRs and combines with the one-way and two-way doors check).

### Recall Measured With Planted Bugs

- Dates: 2026-11-20 to 2026-11-25.
- Claim: POC lesson: ai-code-review recall is measured on planted-bug MRs (bugs hidden in a real feature of at least 1,500 lines, answer key kept outside the repo, 3 repeats, no prior review). On the first case, `develop` missed 4 of 9 bugs, and the diff-in-prompt branch missed 5 at about 1.7 times the review time.
- Evidence: ai-code-review sessions of 2026-11-20, 2026-11-23 and 2026-11-24; commits aaea50d (seeded eval) and c116ba5 (fresh review mode).

### Review Quality Is the Main KPI

- Dates: 2026-11-20, restated 2026-11-24.
- Claim: POC preference: for ai-code-review, review quality is the main KPI, the load on the self-hosted Qwen server is the constraint, and review time (about 30 min target) is the slack; a redesign is judged on misses and time together.
- Evidence: ai-code-review sessions of 2026-11-20 ("we cannot compromise quality"; time is where to give) and 2026-11-24 (the main KPI is the review quality).

### No New Projects Until Quality Improves

- Dates: 2026-11-17 and 2026-11-20.
- Claim: as of 2026-11-20 the ai-code-review POC onboards no new projects until review quality improves. A 2026-11-17 dashboard review judged capacity by per-model concurrency, speed per in-flight request, engine saturation and load failures (not share of traffic), found that acr emits no review metrics, and rated 1-2 small projects defensible and bulk onboarding unproven.
- Evidence: session of 2026-11-17 (acr emits zero metrics; the vault owner: share of model traffic is not a good capacity metric); ai-code-review session of 2026-11-20 (good shape before onboarding other projects). The 2026-11-26 branch has no metrics code.

### Verifier Stays on Qwen 3.6

- Dates: 2026-11-20, unchanged through 2026-11-26.
- Claim: POC choice: the ai-code-review verifier stays on the Qwen 3.6 deployment, which no other project uses, and got a 3-step prompt (claim true, trigger reachable, harm if deliberate) instead of a cross-family model. On 30 agent-made labels with no hold-out set, the score rose from 10.5-12 to 19.5-21.5. The judge and the audits run on DeepSeek.
- Evidence: ai-code-review session of 2026-11-20 (the vault owner: keep 3.6, improve the verifier prompt); commit 6c09e9c (3-step prompt); the 2026-11-26 branch settings still name the Qwen 3.6 thinking model for the verifier.

### Single-Call Mode Beside Agent Mode

- Dates: idea 2026-11-23, built 2026-11-24, measured 2026-11-25 and 2026-11-27.
- Claim: ai-code-review has a single-call mode (about 3k-token pieces with code-graph context, one tool-less call per piece per lane, a tool-using verifier) beside the agent mode. It reviews every line, but on a large MR it wrote 5-6 times the output, and on the seeded MR (3 runs) it posted 24 of 30 seeds against 25 of 30 for agent mode, so agent mode stays the proposed default.
- Evidence: commits 3002600 (single-call review mode) and ef2413a (review mode as a component input); sessions of 2026-11-25 (5-6 times more output) and 2026-11-27 (25/26 against 24/26 per run; agent mode proposed as default).

### Decode Is the Load

- Dates: 2026-10-29, restated 2026-11-25.
- Claim: POC lesson: on the self-hosted model server, decode (thinking output) is the load and input is cheap (one window: 96% prefix-cache hits and decode 94% of GPU time; in single-call review, 97% of output tokens were thinking), so trimming tools does not help. The kitchen POC runs `delegate_task` sub-agents on a no-thinking endpoint.
- Evidence: session of 2026-10-29 (cache hit rate 96%, decode 94%; the vault owner approved the separate no-thinking endpoint); ai-code-review session of 2026-11-25 (output is the expensive part).

### No Prompt Rules That Fix One MR

- Dates: 2026-11-26.
- Claim: POC preference: the vault owner rejects ai-code-review prompt rules that fix one MR's false finding; a fix must hold for any MR.
- Evidence: ai-code-review session of 2026-11-26 (the vault owner: a patch for one MR's review is noise); commit a417ce9 (a general tool-behaviour evidence rule instead); the session plan notes drop a sentence that fits one MR only.

### Verifier Confirmations Without Reading

- Dates: 2026-11-26, one seeded MR, 3 runs.
- Claim: POC lesson: ai-code-review verifier confirmations had read no file and confirmed false claims. A confirm with 0 tool calls now posts as minor, a refute is re-checked against its own reason, and cross-lane duplicates merge. Seeds posted rose to 24 of 30 and duplicate pairs fell from 3 to 1, partly from run-to-run variance.
- Evidence: commits 8bd71bb (demote findings confirmed without a tool call), a417ce9 (recheck refutes) and 815933d (merge one defect worded differently by two lanes); session of 2026-11-26 (every confirmed verdict had an empty read list).

### Claude Code Skill Reviews Hermes Sessions

- Dates: since 2026-11-03, used again 2026-11-18.
- Claim: the vault owner uses a [[Claude Code]] skill to review [[Hermes]] kitchen sessions and route each lesson to a layer. In its eval (3 cases, 1 run each, same model) it passed 96% of checks against 70% without the skill. Sessions on an older kitchen install are reviewed only when named.
- Evidence: ai-code-review sessions of 2026-11-03 and 2026-11-18 (review the Hermes session); the skill workspace benchmark (96% ± 6% against 70% ± 23%).

### Claude Code as Supervisor

- Dates: 2026-10-26 to 2026-11-20.
- Claim: in the vault owner's POC work, Claude Code acts as a supervisor: it reviews Hermes kitchen sessions on request and sends subagents to make the fixes, instead of acting as the harness that runs kitchen's loops.
- Evidence: kitchen session of 2026-11-03 (create a skill to review the kitchen sessions and see what went wrong); factory session of 2026-11-20 (delegate to subagents, you are the orchestrator).

### Claude Code Reads Jira Through Hermes

- Dates: 2026-10-24 to 2026-11-27.
- Claim: in the vault owner's POC work, Claude Code does not call Jira or Confluence itself; it asks Hermes (kitchen profile, headless one-shot run) to read them, and writes only when the vault owner authorizes each write.
- Evidence: kitchen session of 2026-11-17 (ask the kitchen profile in headless mode for the Jira hierarchy); ai-code-review session of 2026-11-27 (ask the kitchen profile to download the artifacts).

## Entities

- [[ai-code-review]], [[Factory Project]], [[Kitchen Project]], [[Claude Code]], [[Hermes]], [[LiteLLM]].

## Concepts

- [[Code Review Agents]], [[Agent Verification]], [[Agent Evaluation]], [[Harness Engineering]], [[Context Engineering]], [[Factory Benchmarks]], [[Progressive Autonomy]], [[Retrospective Loop]], [[One-Way and Two-Way Doors]], [[Encode Lessons in Structure]], [[Skill Evals]], [[Agent Gateway]].

## Open Questions

- No raw file holds this evidence; the vault owner has not reviewed the items one by one, so each one stays medium confidence at most.
