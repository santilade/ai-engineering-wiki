---
type: source
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Kitchen Project]]", "[[Hermes]]", "[[OpenCode]]", "[[ai-code-review]]", "[[Claude Code]]", "[[Matt Pocock]]", "[[poteto]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Encode Lessons in Structure]]", "[[Agent Orchestration Patterns]]", "[[Inner Loop and Outer Loop]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[AI Engineering Disciplines]]", "[[Software Factory]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Agent Evaluation]]", "[[Agent Gateway]]", "[[Benny]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[Honcho]]", "[[LiteLLM]]", "[[Loop Contracts]]", "[[Ontology Engineering]]", "[[Pathfinder]]", "[[Project Readiness]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Decision Log]]", "[[Grilling]]", "[[Test-Driven Development]]", "[[Tracer Bullets]]", "[[Assistance vs Automation]]", "[[Warp Factories]]", "[[Factory Project]]", "[[TypeSafe AI]]", "[[Qwen]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]"]
tags: [software-factories, michelin-kitchen, operating-model, agent-orchestration, code-review, poc]
---
The vault owner's operating model and implementation plan for "AI Kitchen" at the review-every-MR stage (16 Oct 2026, revised 23 Oct 2026), the plan of the [[Kitchen Project]] proof of concept (POC). Every choice in it is a POC choice as of that date, not a final decision. In the plan, agents write the code; a human tech lead keeps three approval gates (plan, dispatch, merge). The setup is split into three tiers named after the [[Michelin Kitchen]] metaphor: chain (`kitchen` repository), restaurant (each project repo) and chef (each person's harness home) ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]).

## Summary

- Author: the vault owner (byline). It is a POC design for the owner's team: GitLab, Jira, Confluence, Grafana, LiteLLM, and the owner's own [[ai-code-review]] tool ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]).
- How it relates: it builds on both other sources and overrides them. Its references are [[2026-10-13 Michelin Kitchen Not Software Factory]] (the analogy it is named after), [[2026-10-13 Modern AI Engineering Workbook]] (takeaways and research), the Software Factories deck (phase 2 is this stage) and the AI Engineering Disciplines deck. "When a reference disagrees with it, this document wins" ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#References]]).
- As of 2026-10-16 the POC runs on [[Hermes]], but the plan treats the harness as a replaceable piece; [[OpenCode]] is the second supported harness ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]).

## Key Points

### Stages and gates

- The plan names three stages by how much agent output you review: (1) AI-assisted development; (2) review every MR (this stage); (3) sampled review per risk tier, with more than one project at once ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The stage]]).
- The machine proves the change works (App verifier) and reviews how it was written (Code reviewer); the human judges decisions, always on evidence ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The stage]]).
- The POC plans three gates. Gate 1, Plan approval (what gets built): read `plan.html`, approve requirements, acceptance criteria, test seams, risk estimate and slices. For a bug, you approve the reproduction and its draft Jira ticket. No verifier exists for intent, so it stays human ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The stage]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]. In the kitchen POC snapshot (2026-11-28), approvals are guard asks in the person's session, and there is no dispatch command, because the implement driver is gone.
- Gate 2, Dispatch approval (when): set slices' Jira tickets to "ready for development". This is the WIP limit; it is the closest to mechanical and the cheapest to turn into a rule later ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The stage]]).
- Gate 3, Merge approval (whether it ships): the first gate to move to sampled review, one risk tier at a time, once the review-quality loop shows it is safe. Sampled review is decided per gate and per tier, never globally ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The stage]]).

### Roles

| Role | Job | Runs as |
| --- | --- | --- |
| You (tech lead) | Own the three approvals and merge | — |
| Planner | Idea to plan via `grill-with-docs` or `pathfinder`, then `to-spec`; writes `plan.json` | Persistent session |
| Slice writer | Plan to slices sized to one implementer session, with blocking links (`to-slices`, jira CLI) | Persistent session |
| Bug reproducer | Reproduces a bug on develop, captures evidence, drafts the Jira ticket; stops before any fix | Headless worker |
| Dispatcher | Groups dispatched slices by plan, orders by blocking links, starts a Loop runner | Script |
| Loop runner | Runs the implementation loop, budgets, stuck detection, coordinator log, notifications | Script |
| Coordinator | Judgement for one slice group: briefs, splits, next step after failure; never writes code | Typed agent |
| Implementer | One slice, fresh context, own worktree, failing test then fix (Qwen 3.8 Flash Next or DeepSeek) | Headless worker |
| App verifier | Runs the real app, captures evidence (verify-\<app\> skill, driver CLI, feature map) | Headless worker |
| Code reviewer | Reviews the diff ([[ai-code-review]], `acr`) | Typed agent pipeline |
| Drift checker | Compares result with the plan per acceptance criterion | Typed agent |
| Risk scorer | Scores three risk axes for plan and MR | Script + typed agent |
| MR writer | MR description: Door, Blast radius, Risk score, Acceptance criteria, Evidence | Script + typed agent |
| Debt scanner | Logs tech debt needing judgement; fixes nothing | Script + typed agent |
| Transcript miner | Reads past sessions for corrections | Script + typed agent |
| Debt triager | Groups debt-log entries by root cause; proposes the highest-layer fix | You, later an agent |

([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Roles]])

- Hermes is not a role; it is where roles run ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Roles]]).
- Loops: feature intake, bug intake, implementation (inner loop), review-quality, guardrail and Confluence drift are defined; alert intake is next; merge queue, process-health sweep, hill-climbing, Slack/email intake and post-merge sampling are future ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Loops]]).
- Artifacts: approved plan folder, acceptance criterion (AC-1…), slice (S-1…), slice group, brief, coordinator log, MR description, debt log, stuck report. "Ticket" only ever means a Jira issue ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Artifacts]]).

### Four runtimes (the determinism gradient applied)

- The POC's rule (as of 2026-10-16): code does everything it can, a model gets only the judgement, in the least powerful runtime that can do the job. "Crons watch, models act" ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Where each part runs]]).
- Runtimes from most to least deterministic: Script (no model); Typed agent (a [[Pydantic AI|pydantic-ai]] agent with read-only tools, typed output, limits); Headless worker (a Hermes run with no human, fresh context, own worktree); Persistent session (your chat, with memory). Pick the first that can do the job ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Four runtimes]]).
- Why typed agents: the calling code does every write, so a model mistake never leaves half-written state; the schema rejects incomplete answers; limits are code; every call starts fresh ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Four runtimes]]).
- In the plan, team jobs (review-quality, Debt scanner, lint ratchets) run as GitLab scheduled pipelines; personal-flow jobs (Dispatcher, Loop runner, Transcript miner) run on the Hermes host ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Four runtimes]]).
- Hermes features the POC plans to use: persistent sessions and messaging gateway, `hermes -z` headless runs, the kanban board (worktree per card, `--max-runtime`, failure limit, idempotency key, `--model`, `hermes pause`), cron with `--no-agent` and `--monitor-script`, `hermes send`, Honcho memory (personal tier only), agent-created skills under a curator ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Hermes features this uses]]).
- In the plan, workers run behind one interface (brief in, schema-validated report out) with pluggable backends: plain subprocess first, Hermes kanban at scale, `opencode run` ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Hermes features this uses]]).

### Chain, restaurant, chef

- The POC splits the setup into three tiers (as of 2026-10-16). Chain = the versioned `kitchen` repository: the operating model, workflow contract, role skill templates, schemas, the `kitchen` Python package (typed agents, CLIs), harness adapters, `kitchen init`. Edited by the team, by MR ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Chain, restaurant, chef]]).
- Restaurant = each project repo: AGENTS.md, `.agents/skills/`, verify skill and feature map, lint rules and ratchets, one-way-door paths, approved plans, the pinned `kitchen` version. Chef = the harness home (`~/.hermes` or `~/.config/opencode`, plus `~/.config/kitchen`): config, SOUL.md, model routing, memory, personal skills, personal guard rules ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Chain, restaurant, chef]]).
- Precedence: project skills shadow local skills, which shadow external ones ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Chain, restaurant, chef]]).
- Replaceable harness: skills are plain `SKILL.md`; guards are pure functions in `kitchen.guards` with verdicts allow, ask or block, served by one `kitchen-guard` executable to every harness; scheduled jobs declared once as YAML and rendered per scheduler; skills call CLIs by name, never by path ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#The harness is replaceable]]).
- Versioning: procedures are copied into a project by `kitchen init`, not linked; `kitchen upgrade` shows the diff; code is pinned (`kitchen==1.x`); each project's `KITCHEN.md` states chain version and overrides, and is the handover document ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Versioning, so restaurants can diverge]]).
- Self-improvement at two speeds: the harness learns freely in the chef tier; shared rules change only by promotion through an MR, via the weekly Transcript miner ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Self-improvement, two speeds]]).
- Onboarding in five steps, under an hour: pick knives (harness), install the chain (`kitchen setup`, `kitchen doctor`), enter the restaurant (`kitchen doctor --project` runs the verify skill once), first plate (one low-tier ticket), their twist (promote personal skills by MR) ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Onboarding a team member]]).
- Identities: each person's own scoped token for local work, so every MR is attributable; one bot for CI only, which cannot merge. Nobody merges through an agent at this stage ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Identities and permissions]]).

### Foundations and vocabulary

- In the POC plan, every workflow declares a contract in `metadata.kitchen`: trigger, runtime, write policy (none, buffer, proposal, MR), buffer path, budget, exit predicate, evidence ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Foundations]]).
- Inner-loop conventions: gitflow with a hook blocking pushes to develop and main, merges and destructive git; `wt` worktree CLI (one per ticket); pre-commit and test templates, red before green, no tautological tests; architecture deferred until the guardrail loop produces rules ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Inner-loop conventions]]).
- The plan chooses two ontologies: the chain ontology for how we work, a project ontology (`docs/ontology.md`) for the domain, with Term, Meaning, Avoid and In code columns. No company-wide domain ontology; a markdown file, not a database (a vector store returns the closest match, not the definition); a graph store only past about 150 terms ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Shared vocabulary]]).
- Shared outer workflows include grill-with-docs or pathfinder then to-spec, Jira planning, proposal-only Jira maintenance, Confluence drift, Grafana debug-live and alert intake, `explain` (a click-through deck per change), MR-create, CI-watch, tech-debt scan and review-quality ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Shared outer workflows]]).

### Risk score

- The POC's planned risk score has three axes scored 1-3: Reversibility (door), Entanglement, Impact. Tier = the highest axis, not the sum; any 3 means full review; all 1s is the first candidate for sampled review ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Risk score]]).
- Entanglement is mechanical (GitNexus impact on the diff); reversibility mostly mechanical (path rules, flag check); impact needs one typed call that you confirm. A flag lowers reversibility only if turning it off really removes the change ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Risk score]]).

### Intake loops and plans

- Planned feature intake: idea in session, Planner, `plan.json` validated and rendered, Gate 1, slices to Jira, Gate 2. One plan per idea. The choice of grill-with-docs or pathfinder depends on session count, not project size ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Feature intake loop]]).
- pathfinder (adapted from Pocock's) plans and never builds: a map of path nodes typed grilling, research, prototype or task; the `plan` CLI tracks node state so the model never works out which nodes are open. Planning runs on a `plan/<slug>` branch where the guard blocks writes outside `.kitchen/`, the ontology and ADRs ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Feature intake loop]]).
- Plans are HTML for you and data for agents: `plan.json` (contract), optional `explanation.html` fragment that no agent reads, rendered `plan.html`, `approval.json` with the sha256 of `plan.json`. A changed plan no longer matches the hash and goes back to Gate 1. Criterion ids thread through slices, briefs, tests, drift check and MR ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Plan format]]).
- Bug intake: the Bug reproducer writes one command that fails on the bug and marks the suspected area as a hypothesis; it is called "reproducer", not "debugger", because it stops at the reproduction ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Bug intake loop]]).

### Implementation loop

- Planned sequence: Dispatcher, Loop runner per slice, Coordinator brief, Implementer, pre-commit and tests, App verifier, Code reviewer (different model family), push, CI, Drift checker, MR writer, `hermes send`, Gate 3 ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Implementation loop (inner loop)]]).
- Dispatcher: groups come from the plan; batch, do not fan out (related slices share one coordinator log); groups run in parallel unless their touched modules overlap; three levels of view ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Dispatcher]]).
- Planned rules: one slice per implementer; three independent checks, none by the implementer; a verdict covers one patch (`git patch-id`); the implementer cannot change its own checks; red then green; budgets (3 local review rounds, 2 CI rounds, wall-clock and spend caps) enforced by the Loop runner, not skills; stuck after two rounds with no new diff or the same check failing twice ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Rules]]).
- Implementer context: target about 100k tokens per slice in a ~260k window; compaction is a signal the slice was too big; the brief is a typed object with pstack's orchestrate fields GOAL, SCOPE, CONTEXT, ACCEPTANCE, VERIFY, TIMEBOX, FORBIDDEN, REPORT, STANDING ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Implementer context (non-frontier, ~260k, thinking models)]]).
- The coordinator log is the Coordinator's whole memory: `plan.md`, `slices.md`, append-only `decisions.md`, `questions.md`, `standing-instructions.md`. A decision is written before acting, and every step is idempotent ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Coordinator log (memory)]]).
- Context rules: fresh calls instead of long sessions; persistent sessions restart at half the window instead of compacting; pointers over pastes; after two failed corrections, a new implementer ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Context rules]]).

### Review-quality and guardrail loops

- Planned review-quality loop: a weekly pipeline classifies each ai-code-review finding as fixed, dismissed or contradicted; reports precision, miss rate, revert rate and spend per merged MR. Starting test for low-tier sampled review, borrowed from Pulumi: over the last 20 low-tier MRs, no major miss, under 10% of findings overridden, no revert ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Review-quality loop]]).
- Guardrail loop: "the quietest loop and the most important one". Inputs: known banned patterns (lint with a ratchet), Debt scanner, review misses, drift findings, reverts, Transcript miner. Fix at the highest layer: architecture, then types, lint or CI, then test, then convention, skill or docs ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Guardrail loop]]).
- Every failure carries a `layer::` label for one of the AI Engineering Disciplines layers; the inbox matters most; every new check must fail on a real past instance; the debt log lives in GitLab issues, not Jira ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Guardrail loop]]).

### Future, build order, skill matches

- Merge queue (future): once a tier is in sampled review, the Loop runner lands verified MRs bottom-up. Slack/email intake comes last, because an outer loop multiplies bad MRs until the inner loop is trusted ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Future vision (not built yet)]]).
- Planned build order: foundations in the `kitchen` repo (package, guards, `wt`, planning skills, pathfinder, `explain`, tech-debt scan, review-quality, Jira planning), then ai-code-review as the first project (`verify-acr`, worker interface, Loop runner), then guardrail loop, Confluence drift, alert intake, merge queue ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Build order]]).
- Skill matches read mattpocock/skills at `49dd158`, pstack at `f713f14` (v0.15.25), poteto/brainmaxxing and poteto/verification-skill-example. They are "ideas, not imports" ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Skill matches]]).
- Main borrowings: noodle's LLM-judgement/Go-mechanics split for the Loop runner; pstack orchestrate for the Coordinator; Pocock tdd for the Implementer; Pocock code-review's Spec axis for the Drift checker; Pocock pr plus pstack blast-radius for the MR writer and Risk scorer; pstack correct for the Debt triager; brainmaxxing ruminate for the Transcript miner ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Per role and loop]]).
- Clashes: to-tickets and to-spec mark work ready on their own; benny goes from reproduction to fix on its own; pstack orchestrate runs the coordinator as one long session. The kitchen POC chose dispatch approval for readiness and a fresh typed call for the Coordinator instead (as of 2026-10-16) ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Ideas that clash with our model]]).

### Decisions

The document's "Decisions taken" are kitchen POC choices as of 2026-10-16 (revised 2026-10-23):

- The POC chose [[Claude Code]] as not a target; the kitchen writes nothing for it ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Decisions taken]]).
- Model choice for the POC: Code reviewer on [[Qwen]] 3.6; Implementer a mix of Qwen 3.8 Flash Next and DeepSeek per slice ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Decisions taken]]).
- The POC's planning skills keep Pocock's names (grilling, domain-modeling, grill-with-docs, to-spec), rewritten for the kitchen with his MIT notice. Acceptance criteria replace user stories ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Decisions taken]]).
- The `kitchen` repository stays local for now. The POC accepted step 1, because onboarding from the README worked on one clean harness home (evidence from one try) ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Decisions taken]]).

## Entities

- [[Kitchen Project]]: the `kitchen` repository and Python package (chain tier).
- [[Hermes]], [[OpenCode]]: the two supported harnesses.
- [[ai-code-review]]: the owner's code-review tool, Code reviewer and first project.
- [[Matt Pocock]], [[Matt Pocock Skills]], [[poteto]], [[pstack]]: sources of borrowed skill ideas.
- [[Claude Code]]: explicitly not a target.

## Concepts

- [[Michelin Kitchen]], [[Michelin Kitchen|Chain Restaurant Chef Tiers]], [[Progressive Autonomy|Trust Ladder]], [[Sampled Review]], [[Sampled Review|Risk Score]], [[One-Way and Two-Way Doors]], [[Deterministic Agent Guardrails|Determinism Gradient]], [[Agent Verification|Verification Skill]], [[Encode Lessons in Structure]], [[Agent Orchestration Patterns|Coordinator Agent]], [[Inner Loop and Outer Loop]], [[Retrospective Loop|Transcript Mining]], [[Gardening Loops|Gardening]], [[Spec-Driven Development]], [[Context Engineering]], [[Code Review Agents]], [[Agent Skills]], [[Agent Loop]], [[AI Engineering Disciplines]], [[Software Factory]].

## Notable Quotes

- "Crons watch, models act." ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Where each part runs]])
- "Instant for the person, deliberate for the team. Nothing shared drifts without a review." ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Self-improvement, two speeds]])
- "Tier = the highest axis, not the sum." ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Risk score]])
- "A duration is not a finish condition." ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Rules]])

## Open Questions

- The document's own open questions: whether the Coordinator workspace on the Hermes host is backed up; starting thresholds for budgets and the sampled-review test; when the Debt triager becomes an agent ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Open questions]]).
- How the `kitchen` repository relates to the vault owner's Factory Project is not stated in this source.
- The stage numbering here (three stages, sampled review as stage 3) and the Software Factories deck's phases ("phase 2 is this stage") need to be matched against that deck ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#References]]).
