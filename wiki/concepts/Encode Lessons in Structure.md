---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/mattpocock-skills/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Deterministic Agent Guardrails]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Progressive Autonomy]]", "[[Project Readiness]]", "[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[Agent Skills]]", "[[Dune Framework]]", "[[pstack]]", "[[poteto]]", "[[Matt Pocock]]", "[[Kitchen Project]]", "[[Factory Project]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Deep Modules]]", "[[Michelin Kitchen]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Code Review Agents]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]"]
tags: [software-factories, guardrails, agents, self-improvement]
aliases: [environment design, fix the kitchen not the cook, guardrail loop, observe then constrain, the instruction is the symptom]
---
When agents repeat a mistake, change the environment (architecture, types, lint, CI) so the mistake cannot happen, instead of correcting the agent in prose. All sources rank the fixes the same way: structure first, mechanical checks next, written rules last.

## Explanation

### The environment is the job

- The engineer's job becomes the environment: one way to do things, repeated mistakes turned into constraints, the easy path made the right path; type narrowing is the model ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).
- The same environment makes a new human hire productive on day one ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).
- The [[Dune Framework]] (restrictive lint, one feature per directory, a registry that crawls for features) was born from Grok Bot's eight god files of more than 10,000 lines each ([[2026-10-13 Michelin Kitchen Not Software Factory#The environment is the new job]]).

### The order of fixes

Every source gives nearly the same order:

| Source | Order |
|---|---|
| Workbook (poteto, Pocock) | architecture; type or lint rule whose error names the fix; test; prose last; "stop the bleeding first" ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]) |
| Trust ladder as correction layers | architecture/codebase; types, lint, compilers, CI; rules, review bots, skills; style guides and human review ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]) |
| pstack `/correct` | architecture, types/lint, tests, docs last, because nothing fails when an agent skips a doc rule ([[2026-11-26 pstack Repo#Self-improvement]]) |
| Vault owner's factory POC designs (2026-11-14, 2026-11-22) | check, then tool, then skill or document, since a check costs no context ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]], [[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]); project effort order: code structure, fixed checks, verification, text last ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]) |

pstack's `/correct` executes the ladder: it acts on a mistake class after two occurrences, picks the highest-level fix, and proves each new check fails on a past mistake ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]).

### The guardrail loop

- The vault owner's kitchen POC operating model (2026-10-16) calls its guardrail loop the "quietest and most important" loop. Inputs: banned patterns (lint with a ratchet), the Debt scanner, review misses, drift findings, reverts and the Transcript miner. It fixes at the highest layer, every new check must fail on a real past instance, and findings are tagged with their layer ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).
- Pocock's `retro` closes the loop the same way: mechanical mistakes become checks ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- pstack ships the principle as a skill named encode-lessons-in-structure; the kitchen POC (2026-10-16) loads it into its role skills ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- Kitchen POC guardrail ladder (as of 2026-10-25): architecture (import contract or refactor), check (ruff rule, type, small ast rule printing Violation, Fix and Why), test, then text. A permanent test replays the real past mistake; the text rule is removed in the same MR as its check; existing violations sit in `.kitchen/grandfathered.yaml`, whose counts only go down; a pattern switch is an ADR, one migration plan, then the old pattern forbidden ([[2026-11-28 Confirmed Past Session Conclusions#Guardrail Ladder]]).
- Kitchen POC patterns record (as of 2026-10-25): public standards live in tools and reviewers, kitchen standards ship in the package and every project inherits them, and the project patterns file holds only the project's own patterns (task, one supported way, best example, not, enforced by, why, status), changed only by approved MRs ([[2026-11-28 Confirmed Past Session Conclusions#Patterns Record in Three Layers]]).
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]. The 2026-11-28 snapshot shows `kitchen_cli` > `loops` > `core`, still enforced by import-linter. Both layerings are POC states at their dates; neither is wrong.
- Kitchen POC layers (as of 2026-11-01): cockpit > guard > loops > clients > core, enforced by import-linter, so "loops never import each other" is a check, not a text rule ([[2026-11-28 Confirmed Past Session Conclusions#Layered Kitchen With Import Contracts]]).
- POC lesson (kitchen, 2026-10-28): a skill rule did not stop invented Jira keys, so kitchen added a `commit-msg` hook, a key check in `plan publish` and MR-title keys taken only from the branch's plan or branch name. The rule applies forward from a recorded start date and never forces rewrites of pushed history ([[2026-11-28 Kitchen Repo Docs Snapshot#Project Onboarding]]). See [[Deterministic Agent Guardrails]].
- POC preference (ai-code-review, 2026-11-26): the vault owner rejects prompt rules that fix one MR's false finding; a fix must hold for any MR (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#No Prompt Rules That Fix One MR]]). See [[Code Review Agents]].

## Examples

- Microsoft's agent success went from 38.1% to 69% after instruction files, firewall rules and build commands ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]]).
- A prepared project, in the vault owner's factory POC (as of 2026-11-22): one way to do each thing, a lint rule per known bad pattern, lint messages that explain the fix, few comments; "agents copy what they see" ([[2026-11-22 Factory Project Docs Snapshot#Policy, verification and project readiness]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: what the loop produces.
- [[Retrospective Loop]]: where the lessons come from.
- [[Progressive Autonomy]]: rung 4 of the trust ladder is "constrain the environment" ([[2026-10-13 Michelin Kitchen Not Software Factory#Action checklist (by rung)]]).

## Open Questions

- Summaries disagree on how to split the middle correction layers (where rules, review bots and skills sit) ([[2026-10-13 Modern AI Engineering Workbook#The trust ladder as correction layers]]).
