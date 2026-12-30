---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]"]
related: ["[[OpenSpec]]", "[[Spec-Driven Development]]", "[[Delta Specs]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[Context Engineering]]", "[[Spec Kit]]", "[[Kiro]]", "[[Superpowers]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Test-Driven Development]]", "[[Architecture Decision Records]]", "[[Reward Hacking]]", "[[Harness Engineering]]", "[[Definition of Done]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, agent-skills, coding-agents, brownfield]
aliases: [OpenSpec Repo Snapshot]
---

Snapshot of the documentation and skill files of the Fission-AI/OpenSpec repository (commit bf31e0b, 2026-11-29, package version 2.2.0). [[OpenSpec]] is an MIT-licensed, tool-agnostic [[Spec-Driven Development]] framework: a CLI plus a set of installed [[Agent Skills]] that make a human and a coding agent agree on behavior in plain-Markdown specs before code is written, then fold each change back into the specs when it ships ([[raw/software-factories/repos/fission-ai-openspec/SNAPSHOT]], [[raw/software-factories/repos/fission-ai-openspec/README]]).

## Snapshot Scope

- Copied: `README.md`, the older `docs/` tree, the `docs-lab/` tree that the live docs site at openspec.dev/docs now builds from, and `skills/` (the `SKILL.md` files OpenSpec installs into AI tools) ([[raw/software-factories/repos/fission-ai-openspec/SNAPSHOT]]).
- Left out: contributor `AGENTS.md` files, changelog, the project's own `openspec/` tree, source code and tests ([[raw/software-factories/repos/fission-ai-openspec/SNAPSHOT]]).
- Many `docs-lab/` pages are still skeletons (headings plus an HTML comment brief); the older `docs/` tree is fuller and is the fact source for the rewrite ([[raw/software-factories/repos/fission-ai-openspec/SNAPSHOT]], [[raw/software-factories/repos/fission-ai-openspec/docs-lab/README]]).

## Key Points

### Philosophy and pitch

- The stated philosophy is "fluid not rigid, iterative not waterfall, easy not complex, built for brownfield not just greenfield, scalable from personal projects to enterprises" ([[raw/software-factories/repos/fission-ai-openspec/README]]).
- The problem it addresses: coding agents are unpredictable when requirements live only in chat history; OpenSpec adds a lightweight spec layer so human and agent agree on what to build before code exists ([[raw/software-factories/repos/fission-ai-openspec/README]]).
- The FAQ one-liner: "A lightweight layer that gets you and your AI coding assistant to agree on what to build, in writing, before any code is written." It adds: "AI assistants are confident even when they're wrong" ([[raw/software-factories/repos/fission-ai-openspec/docs/faq]]).
- The maintainers' own notes call the "shared, reviewable plan before code" pitch too weak "in the day and age of plan mode". They want to sell keeping larger features on track and aligned: teams, git-native artifacts, intended behavior matching implemented behavior, correctness and coherence ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/Notes]]).
- The notes cite control theory as inspiration: a system measures its current state, compares it to a desired goal, and adjusts its actions to reduce the difference ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/Notes]]).
- Usage notes: works best with high-reasoning models (the README names Codex 5.5 and Opus 4.7 for both planning and implementation) and benefits from a clean context window; clear context before implementation ([[raw/software-factories/repos/fission-ai-openspec/README]]).

### The model: specs, changes, artifacts

- `openspec/specs/` is the source of truth for how the system behaves now; `openspec/changes/<name>/` holds proposed modifications, one folder per change ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- Five ideas: specs are the truth; a change is one unit of work; [[Delta Specs]] describe what is changing, "not the whole world"; artifacts build on each other; archiving folds the change back into the truth ([[raw/software-factories/repos/fission-ai-openspec/docs/overview]]).
- A spec holds requirements (`### Requirement:`, with RFC 2119 keywords SHALL/MUST/SHOULD/MAY) and scenarios (`#### Scenario:`, GIVEN/WHEN/THEN) ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- A spec is a behavior contract, not an implementation plan. Keep class names, library choices and step-by-step plans out of it. Test: "If implementation can change without changing externally visible behavior, it likely does not belong in the spec" ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- "Progressive rigor": a lite spec by default (short behavior-first requirements, scope, non-goals, a few acceptance checks); a full spec only for cross-team, API, migration, security or high-ambiguity changes ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- A change folder holds `proposal.md` (why, scope), delta specs under `specs/`, `design.md` (how), `tasks.md` (checklist) and optional `.openspec.yaml` metadata ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- Task best practices: hierarchical numbering, tasks small enough for one session, state how each task is verified, and land each group's tests and documentation inside that group, not in a final catch-up group ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- Archive merges ADDED (append), MODIFIED (replace), REMOVED (delete) sections into the main specs and moves the folder to `changes/archive/YYYY-MM-DD-<name>/`, keeping proposal, design and tasks as an audit trail ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- Brownfield adoption: "You do not document your whole codebase to start. You write specs only for what you're about to change." Specs start nearly empty and accumulate change by change ([[raw/software-factories/repos/fission-ai-openspec/docs/existing-projects]]).

### Schemas: dependencies are enablers, not gates

- A schema (`schema.yaml`) declares artifacts, the files each generates and what each requires. The default `spec-driven` schema is proposal → (specs, design) → tasks → apply ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]], [[raw/software-factories/repos/fission-ai-openspec/docs-lab/reference/schemas/spec-driven/index]]).
- An artifact graph engine does a topological sort, detects state from the filesystem (BLOCKED → READY → DONE) and generates rich instructions from templates plus context ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).
- "Dependencies are enablers, not gates": they show what can be created, not what must come next; design can be skipped, and `skip_specs: true` skips specs ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]], [[raw/software-factories/repos/fission-ai-openspec/docs-lab/reference/schemas/spec-driven/index]]).
- OPSX ("actions, not phases") replaced a legacy phase-locked workflow whose instructions were hardcoded in TypeScript. Now teams edit `schema.yaml` and `templates/*.md` with instant effect ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).
- Custom schemas come from `openspec schema init` or `schema fork`; lookup order is project, then user data dir, then package ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/reference/schemas/schema-yaml]]).
- Community schemas live in their own repos: `intent-driven` (ADRs), `superpowers-bridge` (joins OpenSpec governance with [[Superpowers]] execution skills and adds a `retrospective` artifact), `nanopm` (PM-first), `e2e-runbooks`, `anvil` (TDD plus an adversarial fresh-context review step that emits a `VERDICT:` line; OpenSpec only checks that artifacts exist, so the gate must be enforced in CI or a hook), `ml-research`, `epic-driven` ([[raw/software-factories/repos/fission-ai-openspec/docs/customization]]).

### Project config and context injection

- `openspec/config.yaml` sets `schema`, `context` (prepended to every artifact's instructions inside `<context>` tags, 50KB limit) and per-artifact `rules` (inside `<rules>` tags, after context, before the template) ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).
- Schema precedence: CLI flag, then change metadata, then project config, then default `spec-driven` ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).
- Other languages: set them in `context`, but keep structural headings and SHALL/MUST keywords in English because validation relies on them ([[raw/software-factories/repos/fission-ai-openspec/docs/multi-language]]).

### Workflows (skills)

- Since 2.0 every workflow is an installed skill (`openspec-propose`, invoked as `/openspec-propose`, or `$openspec-propose` in Codex); 1.x `/opsx:*` command files are removed; one copy lives in `.agents/skills/` with links for tools that need their own folder ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/help/upgrade-to-2]]).
- 2.1 moved to Vercel's `skills` installer and global skill installation; the upgrade guide recommends global for most teams ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/help/upgrade-to-2-1]]).
- The `core` profile installs six workflows: explore, propose, apply, update, sync, archive. Six optional ones: new, continue, ff (fast-forward), verify, bulk-archive, onboard. Every profile also gets the `openspec` router skill ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/customize/profiles]]).
- The `openspec` router skill maps user intent to one skill per row of a table, runs several skills in order when asked, and drops OpenSpec entirely when the project has no OpenSpec root and the user did not ask for it ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec/SKILL]]).
- `openspec-explore` is "a stance, not a workflow": a thinking partner that may read code but must never write code, asks one focused question at a time, follows decision dependencies, and keeps decisions in the conversation, not in files ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-explore/SKILL]]).
- `openspec-propose` asks before creating a change when ambiguity would materially affect scope, behavior, compatibility or acceptance criteria; it records minor assumptions in the artifacts ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-propose/SKILL]]).
- `openspec-apply-change` guardrails: read context files first, pause on ambiguity or errors ("don't guess"), keep changes scoped per task, never silently narrow or defer specified behavior, and only check a task off when its behavior is fully implemented ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-apply-change/SKILL]]).
- `openspec-verify-change` reports three dimensions (Completeness, Correctness, Coherence) with CRITICAL, WARNING and SUGGESTION issues. Verification is advisory; a skipped check must be shown as "Not verified" and never scored as passing; a REMOVED requirement inverts the check (the behavior must be gone) ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-verify-change/SKILL]]).
- `openspec-bulk-archive-change` detects two or more changes that touch the same capability path and resolves the conflict "agentically" by searching the codebase for which change is actually implemented ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-bulk-archive-change/SKILL]]).
- Update vs new change: update when intent is the same and overlap is over 50%; start new when intent changed, scope exploded, or the original can finish on its own. "Update preserves context. New change provides clarity" ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).

### Review, teams and git

- Two review moments: review the plan after propose (before any code), and review the code after apply with verify. "Catching a wrong turn in a one-paragraph plan is nearly free" ([[raw/software-factories/repos/fission-ai-openspec/docs/reviewing-changes]]).
- Reviewer order: proposal (right problem?), delta specs (is "done" defined correctly?), then code diff ([[raw/software-factories/repos/fission-ai-openspec/docs/team-workflow]]).
- OpenSpec never touches git: it never commits, branches, pushes or pulls. One change maps to one branch and one PR that carries both the spec delta and the code ([[raw/software-factories/repos/fission-ai-openspec/docs/team-workflow]]).
- Verify evidence: a checked task or an agent's summary alone does not prove a test passed; record scenario, check, result and tested version; archiving does not enforce checks, so enforce them in CI ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/guides/review-the-plan]]).
- Hand edits to code are reconciled before archive: make the spec honest about what the code does, because archive makes specs the truth of record ([[raw/software-factories/repos/fission-ai-openspec/docs/editing-changes]]).

### Stores and worksets (beta)

- A store moves `openspec/` into its own git repo shared by several code repos, for cross-repo features or one spec serving Android, iOS and web clients ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/multi-repo/stores]]).
- Three setups: repo-local (default), store-only, store-optional ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/multi-repo/stores]]).
- A workset is a local, named list of folders opened in one editor window so an agent can read the store's specs and the repo's code in one session; opening in Claude Code or Codex terminals is temporarily disabled ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/multi-repo/worksets]]).

### CLI as agent engine

- The CLI is "the engine" and the skills are "the steering wheel"; this split is why OpenSpec works with 30+ tools ([[raw/software-factories/repos/fission-ai-openspec/docs/how-commands-work]]).
- Agent-compatible commands (`list`, `show`, `validate`, `status`, `instructions`, `new change`, `store`, `workset`) take `--json`; the agent contract promises one JSON document per invocation on stdout, prose on stderr, a shared diagnostic envelope (severity, code, message, target, fix) and fixed exit codes ([[raw/software-factories/repos/fission-ai-openspec/docs/agent-contract]], [[raw/software-factories/repos/fission-ai-openspec/docs/cli]]).
- `status --json` lists artifacts in dependency order, "so the first `ready` entry is the artifact to write next" ([[raw/software-factories/repos/fission-ai-openspec/docs/agent-contract]]).
- Telemetry: command names and version only; off in CI; opt out with `OPENSPEC_TELEMETRY=0` or `DO_NOT_TRACK=1` ([[raw/software-factories/repos/fission-ai-openspec/README]]).

## Entities

- [[OpenSpec]]: the framework; by Fission AI, MIT licensed ([[raw/software-factories/repos/fission-ai-openspec/README]]).
- [[Spec Kit]]: GitHub's spec framework; OpenSpec calls it "thorough but heavyweight", with rigid phase gates, lots of Markdown and Python setup ([[raw/software-factories/repos/fission-ai-openspec/README]]).
- [[Kiro]]: AWS IDE; OpenSpec says it locks users into its IDE and limits them to Claude models ([[raw/software-factories/repos/fission-ai-openspec/README]]); 2.0 retires Amazon Q Developer support and points users to Kiro ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/help/upgrade-to-2]]).
- [[Superpowers]] and [[Matt Pocock Skills]]: the maintainers' notes say explore "serves a similar purpose" to these newer entrants ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/Notes]]).
- [[Claude Code]], [[Codex]], [[Cursor]]: three of the 30+ supported tools; Claude Code gets a link in `.claude/skills/`, Cursor and Codex read `.agents/skills/` directly ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/reference/supported-tools]]).

## Concepts

- [[Spec-Driven Development]]: OpenSpec's core method ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- [[Delta Specs]]: ADDED/MODIFIED/REMOVED (and RENAMED) sections that make it brownfield-first ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]]).
- [[Agent Skills]]: delivery mechanism since 2.0 ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/help/upgrade-to-2]]).
- [[Agent Verification]]: the verify skill and the evidence record ([[raw/software-factories/repos/fission-ai-openspec/skills/openspec-verify-change/SKILL]]).
- [[Context Engineering]]: `config.yaml` context and rules injection, context hygiene ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]]).
- [[Test-Driven Development]]: scenarios written to become tests; the `anvil` community schema adds TDD discipline ([[raw/software-factories/repos/fission-ai-openspec/docs/writing-specs]], [[raw/software-factories/repos/fission-ai-openspec/docs/customization]]).

## Notable Quotes

- "Dependencies are enablers, not gates." ([[raw/software-factories/repos/fission-ai-openspec/docs/concepts]])
- "Update preserves context. New change provides clarity." ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]])
- "The key insight: work isn't linear. OPSX stops pretending it is." ([[raw/software-factories/repos/fission-ai-openspec/docs/opsx]])
- "A checked task or an agent's summary alone does not prove the test passed." ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/guides/review-the-plan]])

## Open Questions

- The older `docs/` tree still teaches `/opsx:*` slash commands, while `docs-lab/` says 2.0 removed command files in favor of `openspec-*` skills ([[raw/software-factories/repos/fission-ai-openspec/docs/how-commands-work]], [[raw/software-factories/repos/fission-ai-openspec/docs-lab/help/upgrade-to-2]]). Treat `docs-lab/` as current.
- The maintainers' notes list a planned "spec drift agent" and a dashboard, and ask how to serve product managers; none is documented yet ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/Notes]]).
- The notes record that installed skills can go stale against current templates, so config injection reaches the CLI but not the agent until `openspec update` runs ([[raw/software-factories/repos/fission-ai-openspec/docs-lab/Notes]]).
