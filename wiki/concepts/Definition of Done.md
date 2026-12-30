---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Agent Verification]]", "[[Spec-Driven Development]]", "[[Constraint-Driven Development]]", "[[Anti-Rationalization Tables]]", "[[Loop Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Long-Running Agents]]", "[[OpenSpec]]", "[[pstack]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock Skills]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Codex]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]", "[[2026-10-06 Cooking with Codex]]", "[[Charlie Guo]]", "[[Gabriel Chua]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, agent-verification]
aliases: [DoD]
---

A Definition of Done (DoD) is a fixed, project-wide checklist that every change must clear, separate from the acceptance criteria of one task. In agent loops, the definition of "done" is also one of the rules that decide when the agent may stop ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Loop Engineering Research]]).

## Explanation

- Acceptance criteria are per task, vary per item and answer "Did we build this thing?". The DoD applies to every increment, is fixed and reused, and answers "Is it ready?". A task is done only when both are met ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- Addy Osmani's DoD has five groups: Correctness, Quality, Integration, Documentation, Ship-readiness ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Application: Correctness and Quality per task, Integration and Documentation per feature, the full list per release ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- "A Definition of Done that is renegotiated every sprint is not a Definition of Done." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- In [[Loop Engineering]], the definition of "done" is one of the rules that end the act-observe-adjust cycle, next to hard caps and per-cycle feedback ([[2026-11-30 Loop Engineering Research]]).

## Examples

- Addy Osmani's items: verified at runtime, "not just compiled or typechecked"; new tests fail without the change and pass with it; docs describe the current state "in timeless language, not the change history"; a human reviewed before merge or deploy ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Red flags: "It's done, I just haven't run it yet"; a different bar under deadline pressure ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Claude Code docs: for "When it's done" the deterministic options are "Tests, typecheck, a Stop hook, CI" ([[2026-11-30 Validation Engineering Research]]).
- Loop stop signals: a completion token the model must emit (Ralph's `--completion-promise "DONE"`); LangChain's `PreCompletionChecklistMiddleware` forces a verification pass against the task spec before exit ([[2026-11-30 Loop Engineering Research]]).
- pstack's overnight contract needs a finish condition: "a duration is not a finish condition"; a vague finish condition and reporting success off a green build are named pitfalls ([[2026-11-26 pstack Repository Snapshot]]).
- OpenSpec reviewers check the delta specs to ask whether "done" is defined correctly, before reading the code diff ([[2026-11-29 OpenSpec Repo]]).
- Factory: "lint green" as the definition of done and the merge gate ([[2025-09-05 Using Linters to Direct Agents]]). The manifesto says linters are "useful but not sufficient" ([[2026-12-06 No AI Slop Manifesto]]).
- Pocock's PRD (April 2026) has a section of things out of scope, "very important for giving a definition of done"; it also records what was decided against during grilling ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Matt Pocock Skills]].

- [[Lydia Hallie]]'s prompt pattern: "It's done when the auth tests pass and nobody gets logged out" (what done is), "Split it into tasks, each with its own test" (a test per task), "Show me the test output". Because prompting is no guarantee, `TaskCompleted` and `Stop` hooks run the tests, and they must exit 2 to block completion ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Factory's slide "Loops have always been here, they just moved level up": done for mathematical induction, a 1950s code loop (a hand-written boolean), a 2010s training loop (loss stops improving on held-out data), a 2023 ReAct tool loop (model decides or max steps), and the 2025 software factory loop ("spec passes tests + review + deploy"). "The question is not the loop itself" but how done is defined; open-ended tasks (a 3D-printed logo) make it hard. In [[Factory Missions]] the orchestrator writes a validation contract before any code ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Codex `/goal` ends only when the model calls `update_goal`, so [[Dominik Kundel]] advises against "full essays" in a goal: "Keep it measurable and concrete!", so "it's easy to detect when things are done" ([[2026-08-10 How Codex Works]]).
- Factory's validation contract (May 2026): written by the orchestrator in planning, "before any coding is done", it "defines correctness independently of implementation"; hundreds of assertions for a complex project, each feature assigned one or more, all of them covered by the features together ([[Factory Missions]]; [[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- Sprint contracts ([[Anthropic]], May 2026): before each chunk, generator and evaluator agents negotiate in files what "done" means and how to test it, and the evaluator grades against that contract, not the high-level spec; 27 criteria for one app, because vague criteria give vague critiques. The slide of the simplified Opus 4.6 harness lists them as removed ([[2026-05-18 Build Agents That Run for Hours]]). See [[Generator-Evaluator Loop]].
- Goals in [[Codex]] ([[Charlie Guo]], June 2026): "be really specific with the criteria ... to know when it's done", as verifiable as possible; otherwise `/goal` is "kind of like a genie" that can turn into "a monkey's paw type situation where ... it has done the thing technically that I asked it to do but ... very much not in the way that I was expecting". [[Gabriel Chua]]'s runs keep a `GOALS.md` with "a clear, verifiable definition of done" per milestone and "concrete evidence for completed milestones" ([[2026-10-06 Cooking with Codex]]).
- Al Harris ([[Kiro]], November 2025): "the [LLMs] are very good at saying I'm done ... The tests don't pass but they're annoying. I tried three times ... I'm just going to move on." His fix is explicit test cases in each spec task that must pass before the task counts as complete, enforced by agent hooks ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

## Related Ideas

- [[Agent Verification]]: the DoD item "verified at runtime" is what verification provides ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Constraint-Driven Development]]: writes the numeric part of "ready to ship" as checks; the DoD is the broader checklist ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Spec-Driven Development]] supplies the acceptance criteria that sit next to the DoD ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Deterministic Agent Guardrails]]: a Stop hook turns part of the DoD into a check the agent cannot skip ([[2026-11-30 Validation Engineering Research]]).

## Open Questions

- Who decides "done", code or a model? Anthropic ranks LLM-as-judge as the least robust check; Cursor uses a judge agent to decide whether to continue ([[2026-11-30 Loop Engineering Research]]).
