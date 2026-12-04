---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Addy Osmani]]", "[[Agent Skills]]", "[[Superpowers]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Claude Code]]", "[[Skill Evals]]", "[[Orchestration Engineering]]", "[[Anti-Rationalization Tables]]", "[[Definition of Done]]", "[[Spec-Driven Development]]", "[[Constraint-Driven Development]]", "[[Doubt-Driven Development]]", "[[Source-Driven Development]]", "[[Context Engineering]]", "[[Test-Driven Development]]", "[[Grilling]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Progressive Autonomy]]", "[[Progressive Disclosure]]", "[[Tracer Bullets]]", "[[Architecture Decision Records]]", "[[Kiro]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[OpenCode]]", "[[Codex]]", "[[Cursor]]", "[[Worktree Isolation]]", "[[Prototyping]]", "[[Delta Specs]]", "[[Ratchet]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, coding-agents]
aliases: [addyosmani/agent-skills, Addy's Agent Skills]
---

Open-source pack of SKILL.md workflow skills, reviewer personas, slash commands, shared checklists, hooks and an in-repo eval framework that encodes a senior engineer's lifecycle (Define, Plan, Build, Verify, Review, Ship) for coding agents ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Its starting claim: agents take the shortest path and skip specs, tests and security reviews, so skills must force a senior engineer's discipline ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Details

### Structure

- URL `https://github.com/addyosmani/agent-skills`; the snapshot is commit e997ac5 (2026-11-23); an earlier article covers commit 8c99fa3 (2026-11-18) ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- Five layers: Skills (how), Personas (who), Commands (when), References (what to check), Evals (does it work) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- 26 skills: 25 lifecycle skills plus the meta-skill `using-agent-skills` ([[2026-11-23 Addy Osmani Agent Skills Repo]]):
  - Define: interview-me, idea-refine, spec-driven-development, constraint-driven-development.
  - Plan: planning-and-task-breakdown.
  - Build: incremental-implementation, test-driven-development, context-engineering, source-driven-development, doubt-driven-development, frontend-ui-engineering, api-and-interface-design.
  - Verify: browser-testing-with-devtools, debugging-and-error-recovery.
  - Review: code-review-and-quality, code-simplification, security-and-hardening, performance-optimization, accessibility-engineering.
  - Ship: git-workflow-and-versioning, ci-cd-and-automation, deprecation-and-migration, documentation-and-adrs, observability-and-instrumentation, shipping-and-launch.
- Five personas: code-reviewer, security-auditor, test-engineer, web-performance-auditor, accessibility-auditor ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Ten commands: `/spec`, `/plan`, `/build` (with `/build auto`), `/test`, `/constraints`, `/review`, `/code-simplify`, `/webperf`, `/a11y`, `/ship`; all set `disable-model-invocation: true`, so only the user invokes them ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Seven reference checklists (definition-of-done, testing-patterns, security, performance, accessibility, observability, orchestration-patterns); a script copies the root files byte for byte into each skill's `references/shared/` and CI checks for drift ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Three hooks: session-start (injects the meta-skill on hosts without native routing; the Claude Code plugin does not register it, to avoid two routers), sdd-cache (a WebFetch cache that revalidates with ETag or Last-Modified on every reuse, no TTL), simplify-ignore (hides marked blocks from the model as `BLOCK_<hash>` placeholders) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### Key workflows

- `/build auto` needs a spec at a known path, a clean tree, a plan with a `Source spec:` line and one unambiguous approval (hedged answers are not approval); it commits once per task and stops on failures and on high-risk or irreversible work ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- `/ship` runs three personas (code-reviewer, security-auditor, test-engineer) in parallel in one assistant turn, merges in the main context and outputs `Ship Decision: GO | NO-GO` with a mandatory rollback plan; a Critical finding means NO-GO unless the user accepts it; the fan-out is skipped only for changes of at most 2 files, under 50 lines, with no auth, payments, data or config ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The build stage does one thin vertical slice at a time (implement, test, verify, commit) ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- If only three skills: spec-driven-development, test-driven-development, code-review-and-quality ([[2026-11-18 Agent Skills Philosophies and Tips]]).

### Philosophy and patterns

- Eleven core philosophies: process not prose, anti-rationalization, verification not optional, six operating behaviours, the person is the orchestrator, definition of done versus acceptance criteria, progressive disclosure, files carry the work, write the procedure not the workaround, measure the skills, [[Ratchet|ratchet]] ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Repeated patterns across skills: capitalised labelled blocks (ASSUMPTIONS I'M MAKING, CONFUSION, MISSING REQUIREMENT, CONFLICT DETECTED, UNVERIFIED, NOTICED BUT NOT TOUCHING), named laws, numbers instead of adjectives, bounded loops, hard turn stops, explicit non-goals, a guess with a default, no silent actions, external content treated as data, never weakening a gate ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Every skill has an [[Anti-Rationalization Tables|anti-rationalization table]] ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### Install and adoption

- Installs with `npx skills add addyosmani/agent-skills` (70+ agents) or native integrations for [[Claude Code]] (marketplace plugin), [[Cursor]], Antigravity CLI, Gemini CLI, Windsurf, [[OpenCode]], GitHub Copilot, [[Kiro]], [[Codex]] and Command Code; per-skill installs lose the repo-level references (issue #361) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Adoption guide: greenfield projects use the full lifecycle from day 0; brownfield projects go through four phases (context and read-only skills, characterization tests before change, full lifecycle for new work, pay down) and reach the full lifecycle in about one quarter ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The talk summarises this as a gradual, verification-first rollout, not all skills at once ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

### How others describe it

- The talk calls it "the most traditional to the software development life cycle": its question is "did we follow the whole process?"; reach for it on a team shipping to production that wants a predictable process ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- It is the only one of the three packs in the talk that covers CI/CD, observability, deprecation and shipping, and the most team-friendly and portable ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Relationships

- Created by [[Addy Osmani]] ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The repo's own comparison places it as full-lifecycle with a human checkpoint per phase and catalog-wide evals, against [[Superpowers]] (one strict loop) and [[Matt Pocock Skills]] (a toolbox of focused commands); it says none of the three solves durable cross-session memory, and advises never running two packs as the active router ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Om Mishra's single-task experiment against Superpowers: agent-skills reached code faster (~8 vs ~12 minutes) and ran more validation passes (7 vs 5) with about equal token use ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Its behavioural eval runner follows Superpowers' pattern of bash plus `claude -p` plus fixtures plus a grader ([[2026-11-23 Addy Osmani Agent Skills Repo]]); see [[Skill Evals]].
- Skills cover [[Spec-Driven Development]], [[Constraint-Driven Development]], [[Doubt-Driven Development]], [[Source-Driven Development]], [[Test-Driven Development]], [[Context Engineering]], [[Grilling]] (as interview-me), [[Code Review Agents]] (personas), [[Definition of Done]] and [[Architecture Decision Records]] (documentation-and-adrs) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The talk compares it with [[pstack]] and [[Matt Pocock Skills]] ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Open Questions

- Counts disagree. The repo snapshot (commit e997ac5) has 26 skills and five personas, including accessibility-auditor and a "code-reviewer" ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The talk says 25 skills and four personas: staff engineer, test engineer, security auditor, web performance auditor ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Inference: the talk may count only the 25 lifecycle skills and describe an earlier version without the accessibility persona.
