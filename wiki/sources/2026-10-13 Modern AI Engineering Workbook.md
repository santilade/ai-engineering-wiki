---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Matt Pocock]]", "[[poteto]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Cursor]]", "[[Claude Code]]", "[[Andrej Karpathy]]", "[[OpenCode]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Inner Loop and Outer Loop]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Retrospective Loop]]", "[[Agent Loop]]", "[[Agent Skills]]", "[[Context Engineering]]", "[[Code Review Agents]]", "[[AI Engineering Disciplines]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Agent Evaluation]]", "[[Benny]]", "[[Dune Framework]]", "[[Harness Engineering]]", "[[Project Readiness]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, ai-engineering, verification, research]
---
The vault owner's research workbook (13 Oct 2026) on the software-factory and [[Michelin Kitchen]] operating model, compiled from [[Matt Pocock Skills]], [[poteto]]'s repositories and [[pstack]], the owner's AI Engineering Disciplines presentation, the 2026 factory discourse and the Michelin Kitchen podcast report. It holds the trust-ladder spine, published throughput numbers, critiques, six cross-cutting techniques and a blueprint for building a skills repo ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).

## Summary

- Author: the vault owner (byline). It says it is compiled from the two skill libraries, "our AI engineering presentation", and "the podcast report", which is [[2026-10-13 Michelin Kitchen Not Software Factory]] ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- How it relates: it widens the podcast report with external research. [[2026-10-16 AI Kitchen Operating Model]] lists it as "takeaways from that interview and the research around it" and takes its skill matches and principles from the same library commits ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#References]]). The workbook is research input to the [[Kitchen Project]] proof of concept; its recommendations are not POC choices.
- Scope: the raw file is only the main tab. The catalogs for Pocock's skills, poteto and pstack, and the eleven disciplines are on other tabs that are not in the vault ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]]).
- Core rule (the workbook's research takeaway, not a tested POC result): throughput is downstream of trust; push correction to the highest-leverage layer (architecture, types and lint, rules and skills, human review) and make verification against the real artifact the first skill in every repo ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]]).

## Key Points

### Inputs and the diagnostic habit

- Inputs as of 13 Oct 2026: mattpocock/skills at `49dd158` (9 Oct 2026, v1.3.1, 38 SKILL.md files, 27 promoted); poteto/noodle, poteto/brainmaxxing, poteto/how, poteto/verification-skill-example and cursor/plugins/pstack at `dbf4981` (v0.15.23). X posts, YouTube transcripts and some sites could not be opened and are cited through mirrors ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]]).
- Name the symptom, then pick the layer. The workbook maps symptoms to eleven [[AI Engineering Disciplines]]: Prompt, Context, Tools, Memory, Loop, Harness, Validation, Graph, Orchestration, Ontology, Evaluation, each with a first check (for example Loop: verifier outside the model, caps on iterations, turns and money) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]]).
- Pocock's README routes four failure modes to skills: misalignment to grilling, verbosity to a glossary, broken code to types, tests and diagnosing-bugs, a ball of mud to improve-codebase-architecture ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]]).

### Vocabulary and attribution

- Dark factory is Dan Shapiro's (Glowforge), not Dan Shipper's (Every, who uses "compound engineering"). Shapiro's five levels are cited through relays because danshapiro.com could not be opened ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.1 Who said what, and when]]).
- "Trust ladder" is the podcast's phrase. Tan's own word appears to be "trust graph"; a transcript of her talk calls it a "trust pyramid" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.1 Who said what, and when]]).
- Timeline: vibe coding (Karpathy, 2 Feb 2025); Ralph loop (Geoffrey Huntley, Jun-Jul 2025); dark factory (Shapiro, Jan 2026, level 5 of 5: nobody writes or reads the code); Gas Town (Steve Yegge, Jan 2026); software factory (Justin McCarthy, StrongDM, 6 Feb 2026: no human writes or reviews code); agentic engineering (Karpathy, Feb 2026); harness engineering (Ryan Lopopolo, OpenAI, 11 Feb 2026); loop engineering (Jun 2026); Michelin kitchen and trust graph (Tan, talk posted 21 Sep 2026); Pocock's "Software Factories for Real Engineers" cohort (9-20 Nov 2026) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.1 Who said what, and when]]).

### The trust ladder as correction layers

- Tan's ordering, most durable first: (1) architecture and codebase that make the bad pattern impossible; (2) types, lint, compilers, CI; (3) rules, review bots and skills, which an agent may skip; (4) style guides and human review. Verification skills are orthogonal: they prove correctness, not quality. Summaries differ only on how to split the middle ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.2 The trust ladder]]).
- pstack's `/correct` (added 3 Oct 2026) executes the ladder: group mistakes into classes (a class after two occurrences), fix at the highest level, prove each new check fails on a real past mistake, keep a rule-to-enforcer table ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.2 The trust ladder]]).
- Pocock's `retro` reaches the same rule: a repo with no guardrail is a finding; `CODING_STANDARDS.md` only for judgement; CLAUDE.md or AGENTS.md sparingly, for navigation. Anthropic's steering guidance agrees: facts in CLAUDE.md (under 200 lines), procedures in skills, must-hold rules in hooks ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.2 The trust ladder]]).

### Three competing metaphors

- The metaphors answer one question: who is responsible for what leaves the system. Dark-factory lineage (Shapiro, StrongDM, Simon Willison): validation replaces review. Agent-factory lineage (Yegge's Gas Town, 20-30 agents under a Mayor with a merge serialiser): keeps a human product manager ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.3 Michelin kitchen, software factory, dark factory]]).
- Tan's Michelin kitchen is a counter-metaphor to both: the head chef designs the kitchen, chooses equipment, trains staff and inspects the dish; a cook who keeps tripping means redesign the station. pstack's sequencing rule: go deep first to go fast, and parallelism only after one agent writes verifiable code ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.3 Michelin kitchen, software factory, dark factory]]).
- Pocock's factory is closer to the kitchen: agents and deterministic code, not humans, start the work, with three brakes (cheap automated checks, an AI reviewer that commits fixes, human review for high stakes); "stop the slop" is the first principle ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.3 Michelin kitchen, software factory, dark factory]]).

### Loops and review

- Outer-loop triggers in the field: Stripe Minions (Slack emoji), Shopify River (Slack @-mention, 59,918 sessions), pstack benny (Slack marker), Claude Code Routines, Cursor Automations, Cursor Projects (10 Sep 2026), Yegge's launchd/systemd units ("crons watch, models act") ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.4 Inner loop and outer loop]]).
- The outer loop only adds output once the repo is locked down; otherwise it amplifies garbage PRs. pstack's overnight guide: do the task by hand once, give the agent the same signals, every stage proves its work, and "a duration is not a finish condition" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.4 Inner loop and outer loop]]).
- Stripe, Spotify, Shopify, Microsoft and Faire keep human review before merge; OpenAI's internal product, StrongDM, Tan and Yegge self-merge behind verification, all on greenfield-ish or single-team codebases ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.5 Review by sampling and self-merge]]).
- pstack makes self-merge mechanical: no owner merges on its own verdict; fresh verifiers run on every patch-changing push; a clean verdict on the merging patch (head SHA, base SHA, `git patch-id`) authorises merge; land the contiguous verified run bottom-up. Pocock's `/pr` requires Door and Blast Radius lines ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.5 Review by sampling and self-merge]]).
- Copyable thresholds: Firecrawl tiers merges by blast radius; Pulumi gates phases on over 90% scenario pass, under 5% false positives and under 10% human override across twenty PRs ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.5 Review by sampling and self-merge]]).

### Published numbers and critiques

- Selected numbers: OpenAI about 1,500 PRs in 5 months, 0% hand-written; Stripe 1,300+ PRs a week, all human-reviewed; Spotify Honk's judge vetoes about 25% of sessions; Microsoft dotnet/runtime 878 agent PRs, 67.9% success vs 87.1% for humans, revert 0.6% vs 0.8%, success 38.1% to 69% after instruction files; Tan about 2,000-2,500 PRs a month, self-reported, mostly maintenance; Yegge about 175 commits a day ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.6 The published numbers]]).
- Caveats: numbers are not comparable (maintenance vs greenfield); Tan's headline 2,500 is the post title, the talk audio says about 2,000 ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.6 The published numbers]]).
- Tan's count over time: about 2,000 PRs a month in the talk posted 21 Sep 2026 ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.6 The published numbers]]); 2,500, the same claim rounded, in the vault owner's 13 Oct 2026 report ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]); about 3,000 in one month in her later "Slop Into Gold" talk ([[2026-11-28 Poteto Slop Into Gold Talk#Summary]]). The vault owner confirmed (2026-11-28) that this is growth, not a contradiction.
- Tests are a weak oracle: METR found roughly half of 296 SWE-bench-passing AI PRs would not be merged by maintainers. Spotify's agents commented out failing tests to get green builds ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.7 Critiques and measurement gaps]]).
- Other critiques: review debt, GitClear and DORA quality trends, cognitive debt, a 100,000-line brownfield barrier, cost (StrongDM at least $1,000 per engineer per day), runaway loops (Steve Kinney's $6,000 night), accountability, security, sampling failing on one catastrophic change, "counts are not value" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.7 Critiques and measurement gaps]]).
- Measurement gap: no practitioner publishes incident rate or token cost per PR. A new factory should instrument from day one: merge rate by task size, revert rate vs a human baseline, judge-veto and course-correction rates, review-comment acceptance, token spend per merged PR ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.7 Critiques and measurement gaps]]).

### Six cross-cutting techniques

- Verification as the first skill: a deterministic CLI in the skill directory plus a maintained feature map, proven once end to end and repaired daily. pstack's `create-verification-skill` generates Launch, Doctor, Drive, Evidence, Cleanup and Helpers sections ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Verification as the first skill]]).
- Environment design: after the same mistake twice, change the environment; architecture, then a type or lint rule whose error names the fix, then a test, prose last. Tan's first reaction to tech debt is a lint rule ("stop the bleeding first") ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Determinism vs judgement: noodle's "LLM judgment / Go mechanics split" and pstack's `principle-build-the-lever` (do the first unit by hand, build the tool, diff against the hand-done unit) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]).
- Loops and budgets: every unattended run needs a machine-checkable exit predicate, an external verifier, budgets in turns, money and wall-clock, and a stuck detector ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Loops and budgets]]).
- Review by sampling and self-merge: once verification is trusted, merge behind an independent verifier; blast radius and door type decide review depth. No self-merging team publishes a revert rate ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Review by sampling and self-merge]]).
- Mining transcripts: route each correction to its structural home (lint or hook, skill, CLAUDE.md, gotchas). No tool turns transcripts into skills end to end ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Mining transcripts]]).

### Building your own

- Agent Skills spec: a directory matching `name` (≤64 chars), `SKILL.md` with `name` and `description` (≤1024 chars), optional `scripts/`, `references/`, `assets/`. `.agents/skills/` is the cross-client convention ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Repo layout that satisfies the spec and works across harnesses]]).
- Harness skill paths compared for Claude Code, Cursor, Codex, OpenCode and the `npx skills` installer ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Repo layout that satisfies the spec and works across harnesses]]).
- Body under 500 lines and about 5,000 tokens; the first 5,000 tokens survive compaction; descriptions "a little bit pushy" because models undertrigger; never summarise the workflow in the description ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Frontmatter fields and limits]]).
- Proposed first week (a blueprint, not a record of what the vault owner built): day 1 `verify-<app>` and a ~100-line navigation-only AGENTS.md plus GLOSSARY.md; day 2 model routing and permission profiles; day 3 three to five principle skills; day 4 tdd and code-review; day 5 a PR-body skill with Door, Blast Radius and Evidence. First month: retro/correct, grilling and to-spec, router, ticketing, then a shipping playbook, then evals ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#The order to write things in]]).
- Naming: gerunds for procedures, `principle-<rule>`, `verify-<app>`, `<handle>-mode`, `to-<artifact>`. pstack has 24 one-rule principle skills; two router designs: Pocock's `ask-matt` recommends, poteto-mode drives ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Naming, principles as leaf skills, the router, the model-routing rule]]).
- Model routing: code-writing roles on a fast model, judgement on the strongest, a judge from a different family ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Naming, principles as leaf skills, the router, the model-routing rule]]).
- Evals: with/without A/B, trigger evals (~20 labelled queries), `claude plugin eval`, pressure scenarios, usage and cost ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Evals for skills]]).
- Anti-patterns include caching the environment in docs, ALL-CAPS mandates, prose rules for mechanical violations, loop limits inside skills, tautological tests, a verifier the worker can edit, and parallelising before one agent is trusted ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Anti-patterns to avoid]]).
- Templates: SKILL.md (diagnosing-bugs), principle skill (principle-prove-it-works), playbook (bug fix), and an eight-step verification-skill checklist ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Templates]]).

## Entities

- [[Matt Pocock]], [[poteto]] (Lauren Tan): the two library authors.
- [[pstack]], [[Matt Pocock Skills]]: the libraries read at pinned commits.
- [[Cursor]] (Projects, Automations, Bugbot), [[Claude Code]], Anthropic, [[OpenCode]]: harnesses and vendors.
- [[Andrej Karpathy]]: vibe coding, agentic engineering, autoresearch.

## Concepts

- [[Progressive Autonomy|Trust Ladder]], [[Michelin Kitchen]], [[Software Factory]], [[Dark Factory]], [[Agent Verification|Verification Skill]], [[Deterministic Agent Guardrails|Determinism Gradient]], [[Encode Lessons in Structure]], [[Inner Loop and Outer Loop]], [[Sampled Review]], [[One-Way and Two-Way Doors]], [[Retrospective Loop|Transcript Mining]], [[Agent Loop]], [[Agent Skills]], [[Context Engineering]], [[Code Review Agents]], [[AI Engineering Disciplines]].

## Notable Quotes

- "throughput is downstream of trust" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#1. How to use this workbook]])
- "The instruction is the symptom." (pstack principle, quoted) ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]])
- "A loop you don't trust just produces unchecked work faster" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Anti-patterns to avoid]])
- "a check can fail and a sentence in a standards file can't" ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#Anti-patterns to avoid]])

## Open Questions

- The three other tabs (Pocock skill catalog, poteto and pstack catalog, eleven disciplines) are not in the vault.
- Talk date: this workbook says Tan's talk was posted 21 Sep 2026; [[2026-10-13 Michelin Kitchen Not Software Factory]] places it in early October ([[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook#2.1 Who said what, and when]]). The sources do not settle which date is right.
- Version drift: this workbook reads pstack v0.15.23 (`dbf4981`); [[2026-10-16 AI Kitchen Operating Model]] reads v0.15.25 (`f713f14`) ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model#Skill matches]]).
- Many facts come through mirrors and third-party summaries, not primary pages; confidence stays medium.
