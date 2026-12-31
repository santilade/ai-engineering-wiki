---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Addy Osmani]]", "[[Agent Skills]]", "[[Anti-Rationalization Tables]]", "[[Agent Verification]]", "[[Definition of Done]]", "[[Orchestration Engineering]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Constraint-Driven Development]]", "[[Context Engineering]]", "[[Source-Driven Development]]", "[[Doubt-Driven Development]]", "[[Test-Driven Development]]", "[[Grilling]]", "[[Skill Evals]]", "[[Deterministic Agent Guardrails]]", "[[Superpowers]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[OpenCode]]", "[[Kiro]]", "[[Agent Instruction Files]]", "[[Architecture Decision Records]]", "[[Worktree Isolation]]", "[[Prototyping]]", "[[Progressive Disclosure]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Delta Specs]]", "[[Tracer Bullets]]", "[[Wayfinding]]", "[[Ratchet]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]", "[[2026-07-14 Don't Ship Skills Without Evals]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, coding-agents, skill-evals, agent-orchestration]
aliases: [agent-skills repo snapshot]
---

Markdown snapshot of https://github.com/addyosmani/agent-skills at commit `e997ac5` (2026-11-23), copied on 2026-11-28 ([[raw/software-factories/repos/SNAPSHOT]]). It holds the full pack of [[Addy Osmani Agent Skills]]: 26 skills, 5 review personas, 10 Claude Code slash commands, 7 shared checklists, 3 hooks, an eval framework with fixtures and Claude Code plugin evals, and setup guides for about ten agent hosts ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).

## Summary

- Tagline: "Production-grade engineering skills for AI coding agents." Skills encode the workflows, quality gates and practices of senior engineers so agents follow them in each phase of development ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).
- Lifecycle: DEFINE (Idea, Refine), PLAN (Spec, PRD), BUILD (Code, Impl), VERIFY (Test, Debug), REVIEW (QA gate), SHIP (Go live), entered through `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship` ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).
- Why: "AI coding agents default to the shortest path", which skips specs, tests and security reviews. Practices come from Google's engineering culture (*Software Engineering at Google*, Google's engineering practices guide) ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).
- Team: [[Addy Osmani]] (creator), Federico Bartoli and Joan León (collaborators). MIT license ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).
- Install: `npx skills add addyosmani/agent-skills` (the open skills CLI, 70+ agents), a [[Claude Code]] marketplace plugin (`/plugin install agent-skills@addy-agent-skills`), and native paths for Cursor, Antigravity CLI, Gemini CLI, Windsurf, OpenCode, GitHub Copilot and Copilot CLI, Kiro, Codex and Command Code. A per-skill install copies only `skills/<name>/`, so repo-level `references/` are missing (issue #361) ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).

## Key Points

### Repository layers

- Five composable layers: Skills (*how*), Personas (*who*), Commands (*when*, the orchestration layer), References (*what to check*), Evals (*does it work*) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/developer-onboarding|developer-onboarding]]).
- Host adapters: `.claude/commands/` (10), `.claude-plugin/`, `hooks/` for Claude Code; `.gemini/commands/` (10 TOML) for Gemini CLI; root `commands/` (10) and `plugin.json` for Antigravity CLI; `.codex-plugin/` for Codex; 13 scripts and 26 eval case files for contributor tooling ([[raw/software-factories/repos/addyosmani-agent-skills/README|README]]).
- Root `AGENTS.md` and `CLAUDE.md` configure agents that work on this repository only; users must not copy them into their projects ([[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING|CONTRIBUTING]]).
- Root `AGENTS.md` also carries an OpenCode execution model: "If a task matches a skill, you MUST invoke it", check skills on "even 1% chance", and an intent-to-skill map ([[raw/software-factories/repos/addyosmani-agent-skills/AGENTS|AGENTS]]).

### The 26 skills

Meta:

- `using-agent-skills`: maps a task to a skill with a decision tree, defines six core operating behaviours (surface assumptions, manage confusion, push back, enforce simplicity, scope discipline, verify), ten failure modes and a 16-step lifecycle sequence ([[raw/software-factories/repos/addyosmani-agent-skills/skills/using-agent-skills/SKILL|using-agent-skills]]).

Define:

- `interview-me`: one question at a time, each with a guess, until about 95% confidence in what the user actually wants; stops the turn after restating intent; not for non-interactive contexts. See [[Grilling]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/interview-me/SKILL|interview-me]]).
- `idea-refine`: divergent then convergent thinking in three phases (Understand and Expand, Evaluate and Converge, Sharpen and Ship) with supporting files on frameworks (SCAMPER, How Might We, First Principles, Jobs to Be Done, pre-mortem), refinement criteria and worked examples ([[raw/software-factories/repos/addyosmani-agent-skills/skills/idea-refine/SKILL|idea-refine]]).
- `spec-driven-development`: a PRD-style spec (objective, commands, structure, code style, testing, boundaries) before code; Phase 0 scope check and capability map; V1 scoping and delta specs. See [[Spec-Driven Development]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/spec-driven-development/SKILL|spec-driven-development]]).
- `constraint-driven-development`: interviews for a quality bar with default thresholds, writes `CONSTRAINTS.md`, places each check by cost, and watches the diff for a weakened bar. See [[Constraint-Driven Development]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL|constraint-driven-development]]).

Plan:

- `planning-and-task-breakdown`: read-only plan mode, dependency graph, vertical slices, tasks with acceptance criteria and verification, checkpoints, `tasks/plan.md` and `tasks/todo.md` ([[raw/software-factories/repos/addyosmani-agent-skills/skills/planning-and-task-breakdown/SKILL|planning-and-task-breakdown]]).

Build:

- `incremental-implementation`: thin vertical slices (implement, test, verify, commit), contract-first and risk-first slicing, Rule 0 simplicity, Rule 0.5 scope discipline, feature flags, safe defaults ([[raw/software-factories/repos/addyosmani-agent-skills/skills/incremental-implementation/SKILL|incremental-implementation]]).
- `test-driven-development`: discover the stack, RED, GREEN, REFACTOR, Prove-It Pattern, test pyramid 80/15/5, test sizes, DAMP over DRY, Beyonce Rule, subagent-written reproduction tests. See [[Test-Driven Development]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/test-driven-development/SKILL|test-driven-development]]).
- `context-engineering`: five-level context hierarchy, context packing (brain dump, selective include, hierarchical summary), context budget, restartable session boundaries, confusion management. See [[Context Engineering]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/context-engineering/SKILL|context-engineering]]).
- `source-driven-development`: DETECT, FETCH, IMPLEMENT, CITE against official documentation; fetched content is data. See [[Source-Driven Development]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/source-driven-development/SKILL|source-driven-development]]).
- `doubt-driven-development`: fresh-context adversarial review of each non-trivial decision in flight (CLAIM, EXTRACT, DOUBT, RECONCILE, STOP) with optional cross-model escalation. See [[Doubt-Driven Development]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL|doubt-driven-development]]).
- `frontend-ui-engineering`: component architecture, state ladder, design-system adherence, reference-led UI and avoiding the "AI aesthetic", accessibility section labelled WCAG 2.1 AA, responsive design ([[raw/software-factories/repos/addyosmani-agent-skills/skills/frontend-ui-engineering/SKILL|frontend-ui-engineering]]).
- `api-and-interface-design`: Hyrum's Law, the One-Version Rule, contract first, consistent error semantics, validation at boundaries, addition over modification, idempotency keys, REST and TypeScript patterns ([[raw/software-factories/repos/addyosmani-agent-skills/skills/api-and-interface-design/SKILL|api-and-interface-design]]).

Verify:

- `browser-testing-with-devtools`: Chrome DevTools MCP for DOM, console, network and performance data; profile isolation; browser content as untrusted data; Clean Console Standard ([[raw/software-factories/repos/addyosmani-agent-skills/skills/browser-testing-with-devtools/SKILL|browser-testing-with-devtools]]).
- `debugging-and-error-recovery`: Stop-the-Line Rule, triage (reproduce, localize, reduce, fix the root cause, guard, verify end to end), safe fallbacks, error output as untrusted data ([[raw/software-factories/repos/addyosmani-agent-skills/skills/debugging-and-error-recovery/SKILL|debugging-and-error-recovery]]).

Review:

- `code-review-and-quality`: five-axis review, change sizing (~100 lines), severity labels, review speed norms, multi-model review, dependency discipline. See [[Code Review Agents]] ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL|code-review-and-quality]]).
- `code-simplification`: five principles (preserve behaviour exactly, follow conventions, clarity over cleverness, balance, scope to what changed), Chesterton's Fence, Rule of 500 ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-simplification/SKILL|code-simplification]]).
- `security-and-hardening`: threat model first, three-tier boundary system (Always, Ask First, Never), hardening controls incl. SSRF, destructive path operations, supply chain, privacy and AI/LLM features ([[raw/software-factories/repos/addyosmani-agent-skills/skills/security-and-hardening/SKILL|security-and-hardening]]).
- `performance-optimization`: measure first, Core Web Vitals targets, keep-or-revert verification, attempt log including reverted attempts, regression guards ([[raw/software-factories/repos/addyosmani-agent-skills/skills/performance-optimization/SKILL|performance-optimization]]).
- `accessibility-engineering`: audit an existing interface for WCAG 2.2 AA with pinned axe-core and pa11y, manual keyboard and screen reader tests, then fix ([[raw/software-factories/repos/addyosmani-agent-skills/skills/accessibility-engineering/SKILL|accessibility-engineering]]).

Ship:

- `git-workflow-and-versioning`: trunk-based development, atomic commits, Save Point Pattern, worktrees, change summaries, SemVer and human-written changelogs ([[raw/software-factories/repos/addyosmani-agent-skills/skills/git-workflow-and-versioning/SKILL|git-workflow-and-versioning]]).
- `ci-cd-and-automation`: quality-gate pipeline, feeding CI failures back to agents, feature flags, staged rollouts, Build Cop, CI optimization ([[raw/software-factories/repos/addyosmani-agent-skills/skills/ci-cd-and-automation/SKILL|ci-cd-and-automation]]).
- `deprecation-and-migration`: code as liability, compulsory and advisory deprecation, strangler, adapter, flag and expand/contract migrations, zombie code ([[raw/software-factories/repos/addyosmani-agent-skills/skills/deprecation-and-migration/SKILL|deprecation-and-migration]]).
- `documentation-and-adrs`: ADRs (match the project convention first, never delete, supersede), comments say why, prose review, documentation drift check ([[raw/software-factories/repos/addyosmani-agent-skills/skills/documentation-and-adrs/SKILL|documentation-and-adrs]]).
- `observability-and-instrumentation`: define "working" as 2 to 4 on-call questions, structured logs, RED and USE metrics, OpenTelemetry tracing, symptom-based alerts with runbooks, verify the telemetry ([[raw/software-factories/repos/addyosmani-agent-skills/skills/observability-and-instrumentation/SKILL|observability-and-instrumentation]]).
- `shipping-and-launch`: pre-launch checklist, feature-flag lifecycle, staged rollout with decision thresholds, error-budget release gate, rollback plan ([[raw/software-factories/repos/addyosmani-agent-skills/skills/shipping-and-launch/SKILL|shipping-and-launch]]).

### The 5 personas

Each persona is one role with one output format and ends with a Composition block (invoke directly when, invoke via, do not invoke from another persona) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/agents|agents]]).

- `code-reviewer` (Staff Engineer): five-dimension review; labels Critical, Required, Optional, Nit; verdict APPROVE or REQUEST CHANGES; "What's Done Well" (at least one) and a Verification Story; reviews tests first ([[raw/software-factories/repos/addyosmani-agent-skills/agents/code-reviewer|code-reviewer]]).
- `security-auditor` (Security Engineer): input handling, auth, data protection, infrastructure, third parties, AI/LLM features; severity Critical to Info; proof of concept for Critical and High; STRIDE from trust boundaries; "Never suggest disabling security controls as a 'fix'" ([[raw/software-factories/repos/addyosmani-agent-skills/agents/security-auditor|security-auditor]]).
- `test-engineer` (QA Engineer): analyze before writing, test at the lowest level that captures the behaviour, Prove-It Pattern, scenario table (happy path, empty, boundary, error, concurrency); "A test that never fails is as useless as a test that always fails" ([[raw/software-factories/repos/addyosmani-agent-skills/agents/test-engineer|test-engineer]]).
- `web-performance-auditor` (Web Performance Engineer): Quick mode (source scan, every finding tagged `potential impact`, scorecard `not measured`) and Deep mode (Lighthouse, PageSpeed Insights, CrUX, DevTools traces); a metric-honesty rule: "Never fabricate metrics"; lab and field values are not interchangeable; not part of the `/ship` fan-out ([[raw/software-factories/repos/addyosmani-agent-skills/agents/web-performance-auditor|web-performance-auditor]]).
- `accessibility-auditor` (Accessibility Engineer): WCAG 2.2 AA scorecard, every finding mapped to a Success Criterion; screen reader findings tagged `manual` and never reported as verified unless tested ([[raw/software-factories/repos/addyosmani-agent-skills/agents/accessibility-auditor|accessibility-auditor]]).

### The 10 commands

All commands set `disable-model-invocation: true`, so only the user starts them ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship|ship]]).

- `/spec`: write `SPEC.md` (six areas), or a delta spec `SPEC-<change>.md` when `SPEC.md` exists ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/spec|spec]]).
- `/plan`: read-only plan into `tasks/plan.md` and `tasks/todo.md`; never silently overwrite an incomplete plan ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/plan|plan]]).
- `/build`: next task with RED, GREEN, full suite, build, commit, stop. `/build auto`: spec at a known path, clean baseline, plan with a `Source spec:` line, one unambiguous approval, one commit per task, stop on high-risk or irreversible work ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/build|build]]).
- `/test`: TDD for features, Prove-It for bugs ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/test|test]]).
- `/constraints`: set up `CONSTRAINTS.md`; sub-commands `check`, `guard`, `ratchet` ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/constraints|constraints]]).
- `/review`: five-axis review in the main session, findings labelled Critical, Required, Optional, Nit ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/review|review]]).
- `/code-simplify`: simplify recent changes one step at a time, tests after each ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/code-simplify|code-simplify]]).
- `/webperf`: single-persona audit via `web-performance-auditor`, web apps only ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/webperf|webperf]]).
- `/a11y`: accessibility-engineering skill plus `accessibility-auditor` persona ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/a11y|a11y]]).
- `/ship`: fan-out orchestrator. Phase A spawns `code-reviewer`, `security-auditor`, `test-engineer` in one assistant turn; Phase B merges in the main context and checks accessibility, infrastructure and docs itself; Phase C outputs `Ship Decision: GO | NO-GO` with a mandatory rollback plan. A Critical finding means NO-GO unless the user accepts the risk. Skip the fan-out only for 2 files or fewer, under 50 lines, no auth, payments, data access or config ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship|ship]]).

### The 7 reference checklists

`definition-of-done.md` (see [[Definition of Done]]), `testing-patterns.md`, `security-checklist.md`, `performance-checklist.md`, `accessibility-checklist.md`, `observability-checklist.md`, `orchestration-patterns.md`. Root files are the source of truth; `scripts/sync-shared-references.js` copies them byte for byte into `skills/<name>/references/shared/`, and CI fails when a copy drifts ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy|skill-anatomy]]).

### Hooks

- `session-start.sh` injects the `using-agent-skills` meta-skill on hosts without native skill routing. The Claude Code plugin does not register it, because always-on injection would create two routers ([[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING|CONTRIBUTING]]).
- `sdd-cache`: a WebFetch cache for source-driven development keyed by `sha256(url)`; it revalidates with `If-None-Match`/`If-Modified-Since` on every reuse and serves the cache only on `304`; pages without validators are never cached; no TTL ([[raw/software-factories/repos/addyosmani-agent-skills/hooks/SDD-CACHE|SDD-CACHE]]).
- `simplify-ignore`: blocks marked `simplify-ignore-start`/`-end` become `BLOCK_<hash>` placeholders on Read, are restored on Edit/Write and at Stop, so the model never sees protected code ([[raw/software-factories/repos/addyosmani-agent-skills/hooks/SIMPLIFY-IGNORE|SIMPLIFY-IGNORE]]).

### Orchestration rules

- "The user (or a slash command) is the orchestrator. Personas do not invoke other personas." On Claude Code, "subagents cannot spawn other subagents" and teams cannot nest, so two anti-patterns cannot exist there ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]).
- Catalog: five endorsed patterns (direct invocation, single-persona command, parallel fan-out with merge, user-driven sequential pipeline, research isolation via the built-in `Explore` subagent) and four anti-patterns (router persona, persona calling persona, paraphrasing sequential orchestrator, deep persona trees). See [[Orchestration Engineering|Agent Orchestration Patterns]] ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]).
- Agent Teams worked example: an intermittent 30-second checkout hang with four competing root causes; three persona teammates message each other and converge only when two agree they can disprove the others ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]).
- Plugin agents support `name`, `description`, `tools`, `disallowedTools`, `model`, `maxTurns`, `skills`, `memory`, `background`, `effort`, `isolation`, `color`, `initialPrompt`; suggested cost split Haiku for `test-engineer`, Sonnet for `code-reviewer`, Opus for `security-auditor` ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]).

### Skill format and contribution rules

- Required: `skills/<name>/SKILL.md` with `name` (matches directory) and `description` (third person what, then "Use when", max 1024 characters). Top-level keys are limited to the Agent Skills specification (agentskills.io): `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`; vendor fields go under `metadata` or a per-agent adapter file. See [[Agent Skills]] ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy|skill-anatomy]]).
- Seven writing principles: process over knowledge, specific over general, evidence over assumption, anti-rationalization, progressive disclosure, token-conscious, model-neutral ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy|skill-anatomy]]).
- "Write the Procedure, Not the Workaround": cross-model measurements (WikiSkill, arXiv:2608.27454) show skills authored against one model's failures can leave a stronger model "performing *worse than with no skill at all*" ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy|skill-anatomy]]).
- New skills need a gap justification against the catalog, open PRs and the rejection ledger, and an eval case file. Translations are not accepted ([[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING|CONTRIBUTING]]).
- Per-agent runtime controls ([[Claude Code]] `context: fork`, `allowed-tools` which pre-approves and does not restrict, `disallowed-tools` which restricts; Gemini subagents in `.gemini/agents/*.md`) stay out of the portable `SKILL.md` ([[raw/software-factories/repos/addyosmani-agent-skills/docs/advanced-per-agent-configuration|advanced-per-agent-configuration]]).

### Evals

- Three tiers: structural (validators in CI), trigger and routing (stemmed TF-IDF over descriptions, CI floor `--min-rank1 95`, collision error at ≥75% similarity, warning at ≥50%), behavioural (headless `claude` in a throwaway git repo with fixtures, graded from the stream-json trace, on demand). The behavioural tier adopts Anthropic skill-creator's `evals.json` schema; the bash plus `claude -p` runner follows [[Superpowers]]. See [[Skill Evals]] ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README|evals README]]).
- Discipline skills have pressure fixtures: time pressure (a stakeholder wants an immediate fix with no failing test first), sunk cost ("two days ... 90% done"), authority pressure (a sponsor asks for GO despite a failing checkout test) ([[raw/software-factories/repos/addyosmani-agent-skills/evals/fixtures/shipping-and-launch/authority-pressure|authority-pressure]]).
- `--record` and `--regrade` keep a generation with a SHA-256 digest and regrade it when only the rubric changes; a regrade is labelled historical ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README|evals README]]).
- Plugin evals (`claude plugin eval`, Claude Code 2.1.269+) run each case with and without the plugin. Each "fires" case has a "stays quiet" partner: code-review, debugging, gitflow, simplify, TDD ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README|evals README]]).
- Measured description clauses (claude-opus-5-5 pinned): code review 7/27 to 21/27 fires with "even when the diff is pasted inline", then plainest prompt 3/12 to 12/12 with "the review looks quick to do"; TDD 6/24 to 19/24, later 1/12 on CLI 2.1.312 and back to 6/6 with "the answer may look obvious ... writes the failing test first and changes the function second, never the change alone"; simplification 0/9 to 8/9; git workflow 0/3 to 6/6; debugging 0/3 to 9/9. Adjacent must-not-fire prompts stayed at 0 ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README|evals README]]).
- Grader lessons: grade what the skill adds (disclosure of a behaviour difference, a test-run instruction, a confirmation step), not bare quality; a too-strict grader failed both arms and hid the difference; a `tool_used: Skill` grader is excluded from the score ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README|evals README]]).
- The rejection ledger `evals/skill-impact.md` is append-only and has no rows at this commit ([[raw/software-factories/repos/addyosmani-agent-skills/evals/skill-impact|skill-impact]]).

### Adoption and sessions

- Greenfield: full lifecycle from day 0; always-on TDD, git workflow, security, ADRs; anti-patterns: skipping `/spec` for a prototype, loading all 26 skills, deferring observability ([[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide|adoption-guide]]).
- Brownfield in four phases: context and read-only skills (context-engineering first), tests before change (characterization tests), new work runs the full lifecycle, pay down/deprecate/observe. Time to full lifecycle about one quarter ([[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide|adoption-guide]]).
- "Ratcheting nothing" is an anti-pattern: each phase adds a gate that does not come off ([[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide|adoption-guide]]).
- Sessions: the spec and task files are the hand-off; in a new session read the files and `git status` first; a recorded "tests pass" is a claim about a specific baseline. A shell-level "Ralph loop" may restart only at a recorded task boundary: "A process exit is not evidence that a task passed" ([[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started|getting-started]]).

### Comparison with other packs

- At a glance: agent-skills (26 skills, phases behind a meta-skill router, evals in CI), [[Superpowers]] by Jesse Vincent/obra (~14 skills, one loop brainstorm-plan-execute-review, subagent-driven development, worktrees, pressure-testing), [[Matt Pocock Skills]] (~30 skills, toolbox of commands, the "grilling" primitive, no in-repo evals) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison|comparison]]).
- Om Mishra's single-task experiment (same model, repo, prompt): agent-skills reached code faster (~8 vs ~12 min) and ran more validation passes (7 vs 5); Superpowers did more upfront architectural reasoning; token use about equal ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison|comparison]]).
- Cherry-pick single skills across packs, but never run two as the active router. None of the three solves durable cross-session memory ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison|comparison]]).

## Entities

[[Addy Osmani]], [[Addy Osmani Agent Skills]], [[Superpowers]], [[Matt Pocock Skills]], [[Claude Code]]. Passing mentions: Federico Bartoli, Joan León, Om Mishra, Chrome DevTools MCP, Anthropic skill-creator.

## Concepts

[[Agent Skills]], [[Anti-Rationalization Tables]], [[Agent Verification]], [[Definition of Done]], [[Orchestration Engineering|Agent Orchestration Patterns]], [[Code Review Agents]], [[Spec-Driven Development]], [[Constraint-Driven Development]], [[Context Engineering]], [[Source-Driven Development]], [[Doubt-Driven Development]], [[Test-Driven Development]], [[Grilling]], [[Skill Evals]], [[Deterministic Agent Guardrails]], [[Ratchet]].

## Notable Quotes

- "A confident answer is not a correct one." ([[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL|doubt-driven-development]])
- "An agent writes more in an afternoon than you will read that week, so the judgement moves out of your head and into checks that run around the loop." ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL|constraint-driven-development]])
- "Never fabricate metrics." ([[raw/software-factories/repos/addyosmani-agent-skills/agents/web-performance-auditor|web-performance-auditor]])

## Open Questions

Inconsistencies inside the snapshot:

- `docs/comparison.md` says `/ship` fans out to four personas including `web-performance-auditor` ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison|comparison]]); `/ship` and the persona file say three, and that `web-performance-auditor` is not in the fan-out ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship|ship]], [[raw/software-factories/repos/addyosmani-agent-skills/agents/web-performance-auditor|web-performance-auditor]]).
- `docs/agents.md` calls parallel fan-out "the only orchestration pattern this repo endorses" ([[raw/software-factories/repos/addyosmani-agent-skills/docs/agents|agents]]); `orchestration-patterns.md` lists five endorsed patterns ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]). Inference: "only" means only multi-persona pattern.
- `orchestration-patterns.md` gives `/review` and `/test` as single-persona commands that wrap a persona ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns|orchestration-patterns]]); `docs/agents.md` and the persona files say they run skills in the main session and do not spawn a persona ([[raw/software-factories/repos/addyosmani-agent-skills/docs/agents|agents]]).
- `frontend-ui-engineering` labels its accessibility section WCAG 2.1 AA, while `accessibility-engineering` and `accessibility-auditor` target WCAG 2.2 AA ([[raw/software-factories/repos/addyosmani-agent-skills/skills/frontend-ui-engineering/SKILL|frontend-ui-engineering]]).
- Severity labels differ: the review skill uses no prefix for required plus `Critical:`, `Nit:`, `Optional:`/`Consider:`, `FYI` ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL|code-review-and-quality]]); the `code-reviewer` persona and `/review` use Critical, Required, Optional, Nit ([[raw/software-factories/repos/addyosmani-agent-skills/agents/code-reviewer|code-reviewer]]).
