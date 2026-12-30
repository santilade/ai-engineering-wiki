---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]"]
related: ["[[Spec-Driven Development]]", "[[Delta Specs]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[Context Engineering]]", "[[Spec Kit]]", "[[Kiro]]", "[[Superpowers]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Architecture Decision Records]]", "[[2026-11-29 OpenSpec Repo]]", "[[Test-Driven Development]]", "[[Harness Engineering]]", "[[Definition of Done]]", "[[Spec Frameworks Compared]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents]
aliases: [Fission-AI OpenSpec, OPSX, openspec]
---

Open-source (MIT) [[Spec-Driven Development]] framework by Fission AI: an `openspec` CLI plus installed agent skills that make the human and the coding agent agree on behavior in plain-Markdown specs before code, then merge each change back into the specs ([[2026-11-29 OpenSpec Repo]]). It works with 30+ coding tools ([[2026-11-29 OpenSpec Repo]]).

## Details

### Package

- Snapshot commit bf31e0b (2026-11-29), version 2.2.0, MIT license, npm package `@fission-ai/openspec` (needs Node.js 22.20.0+), also Homebrew and a curl install script ([[2026-11-29 OpenSpec Repo]]).
- Philosophy: "fluid not rigid, iterative not waterfall, easy not complex, built for brownfield not just greenfield, scalable from personal projects to enterprises" ([[2026-11-29 OpenSpec Repo]]).
- Anonymous telemetry of command names and version only; off in CI; `OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1` opts out ([[2026-11-29 OpenSpec Repo]]).

### Layout and workflow

- `openspec/specs/` is the source of truth for current behavior; `openspec/changes/<name>/` holds one proposed change (proposal.md, [[Delta Specs|delta specs]] under `specs/`, design.md, tasks.md, optional `.openspec.yaml`); archive moves it to `changes/archive/YYYY-MM-DD-<name>/` ([[2026-11-29 OpenSpec Repo]]).
- Default schema `spec-driven`: proposal, then specs and design (either order), then tasks, then apply; design can be skipped; `skip_specs: true` skips specs ([[2026-11-29 OpenSpec Repo]]).
- OPSX ("actions, not phases") is the current workflow; the legacy workflow was phase-locked with prompts hardcoded in TypeScript, while teams now edit `schema.yaml` and `templates/*.md` and see the effect at once ([[2026-11-29 OpenSpec Repo]]).
- An artifact graph engine sorts artifacts topologically, detects state from the filesystem (BLOCKED, READY, DONE) and builds instructions from templates plus project context ([[2026-11-29 OpenSpec Repo]]).
- `openspec/config.yaml` injects `context` (inside `<context>` tags, 50KB limit) into every artifact instruction and per-artifact `rules` (inside `<rules>` tags) ([[2026-11-29 OpenSpec Repo]]); see [[Context Engineering]].

### Skills and CLI

- Since 2.0 all workflows ship as [[Agent Skills|skills]]: the `core` profile is explore, propose, apply, update, sync, archive; optional skills are new, continue, ff, verify, bulk-archive, onboard; an `openspec` router skill sits on top ([[2026-11-29 OpenSpec Repo]]).
- 2.1 adopted Vercel's `skills` installer and global skill installation as the recommended default; `--scope project` keeps skills in `.agents/skills/` ([[2026-11-29 OpenSpec Repo]]).
- The CLI is "the engine" and skills are "the steering wheel"; agent-facing commands (`status`, `instructions`, `list`, `show`, `validate`, `new change`) emit one JSON document per call with a shared diagnostic envelope and fixed exit codes ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec never touches git (no commit, branch, push or pull); the convention is one change per branch and one PR carrying spec delta and code together ([[2026-11-29 OpenSpec Repo]]).
- Stores (beta) put `openspec/` in its own repo shared by several code repos; worksets open store and code repos in one editor window so the agent sees both ([[2026-11-29 OpenSpec Repo]]).
- Recommends high-reasoning models (the README names Codex 5.5 and Opus 4.7) and clearing context before implementation ([[2026-11-29 OpenSpec Repo]]).
- Community schemas: intent-driven ([[Architecture Decision Records|ADRs]]), superpowers-bridge, nanopm (PM-first), e2e-runbooks, anvil (TDD plus adversarial fresh-context review with a VERDICT line), ml-research, epic-driven ([[2026-11-29 OpenSpec Repo]]).

### Maintainers' view

- The "shared plan before code" pitch is weak now that tools have plan mode; the real value is keeping larger features aligned across teams and matching intended to implemented behavior, framed as a control-theory loop; planned items include a "spec drift agent" and a dashboard ([[2026-11-29 OpenSpec Repo]]).

## Relationships

- Self-comparison: [[Spec Kit]] is "thorough but heavyweight" with rigid phase gates; [[Kiro]] locks users into its IDE and Claude models; "vs. nothing" means vague prompts ([[2026-11-29 OpenSpec Repo]]).
- The maintainers say the explore skill serves a purpose similar to [[Superpowers]] and [[Matt Pocock Skills]]; the choice between them is UX and preference ([[2026-11-29 OpenSpec Repo]]).
- Its verify skill is a form of [[Agent Verification]] against the spec ([[2026-11-29 OpenSpec Repo]]).
- Supported tools include [[Claude Code]], [[Codex]] and [[Cursor]] ([[2026-11-29 OpenSpec Repo]]).

## Open Questions

- OpenSpec's claim that [[Kiro]] is "limited to Claude models": Kiro's November 2025 preview build also listed "AGI Nova Beta 1M" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
