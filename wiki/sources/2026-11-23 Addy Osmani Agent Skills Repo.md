---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/CLAUDE]]", "[[raw/software-factories/repos/addyosmani-agent-skills/AGENTS]]", "[[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/advanced-per-agent-configuration]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/developer-onboarding]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/cursor-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/antigravity-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/copilot-cli-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/codex-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/gemini-cli-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/windsurf-setup]]", "[[raw/software-factories/repos/addyosmani-agent-skills/docs/other-hosts]]", "[[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns]]", "[[raw/software-factories/repos/addyosmani-agent-skills/references/definition-of-done]]", "[[raw/software-factories/repos/addyosmani-agent-skills/agents/code-reviewer]]", "[[raw/software-factories/repos/addyosmani-agent-skills/agents/test-engineer]]", "[[raw/software-factories/repos/addyosmani-agent-skills/agents/web-performance-auditor]]", "[[raw/software-factories/repos/addyosmani-agent-skills/hooks/SDD-CACHE]]", "[[raw/software-factories/repos/addyosmani-agent-skills/hooks/SIMPLIFY-IGNORE]]", "[[raw/software-factories/repos/addyosmani-agent-skills/evals/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/evals/skill-impact]]", "[[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/build]]", "[[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship]]", "[[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/spec]]", "[[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/constraints]]", "[[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/review]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/using-agent-skills/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/spec-driven-development/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/context-engineering/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/interview-me/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/planning-and-task-breakdown/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/incremental-implementation/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/test-driven-development/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/code-simplification/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/debugging-and-error-recovery/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/security-and-hardening/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/ci-cd-and-automation/SKILL]]", "[[raw/software-factories/repos/addyosmani-agent-skills/skills/source-driven-development/SKILL]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Addy Osmani]]", "[[Agent Skills]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Code Review Agents]]", "[[Agent Loop]]", "[[Software Factory]]", "[[Constraint-Driven Development]]", "[[Doubt-Driven Development]]", "[[Skill Evals]]", "[[Anti-Rationalization Tables]]", "[[Agent Orchestration Patterns]]", "[[Test-Driven Development]]", "[[Claude Code]]", "[[Cursor]]", "[[Matt Pocock Skills]]", "[[Superpowers]]", "[[Harness Engineering]]", "[[OpenCode]]", "[[Skill Libraries Compared]]"]
supersedes: ["[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]"]
superseded_by: []
tags: [software-factories, agent-skills, coding-agents, sdlc-workflow, skill-evals]
---
Markdown snapshot of github.com/addyosmani/agent-skills at commit e997ac5 (2026-11-23): 26 portable `SKILL.md` workflows that walk a coding agent through the full product lifecycle (Define, Plan, Build, Verify, Review, Ship). The pack adds 10 slash commands, 5 reviewer personas, 7 shared checklists, Claude Code hooks, a three-tier eval framework, and adapters for about ten agent hosts ([[raw/software-factories/repos/SNAPSHOT]], [[raw/software-factories/repos/addyosmani-agent-skills/README]]).

## Summary

[[Addy Osmani Agent Skills]] packages "production-grade engineering skills for AI coding agents". The skills encode senior-engineer workflows, quality gates and Google engineering practices, so agents follow them in every phase ([[raw/software-factories/repos/addyosmani-agent-skills/README]]). Each skill is a process with steps, a table of "rationalizations" (excuses with rebuttals), red flags and evidence-based verification. The repo is unusual because it measures its own skills with evals in CI. It also gives strict rules for multi-agent orchestration: the user or a slash command orchestrates, and personas never call personas ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]]).

## Key Points

### Philosophy and design choices

- The problem statement: AI coding agents "default to the shortest path" and skip specs, tests, security reviews and other reliability practices. Skills give them structured workflows that enforce senior-engineer discipline ([[raw/software-factories/repos/addyosmani-agent-skills/README]]).
- The skills borrow from Google engineering culture (*Software Engineering at Google* and Google's eng-practices guide): Hyrum's Law, the Beyonce Rule, the test pyramid, change sizing, review speed norms, Chesterton's Fence, trunk-based development, Shift Left, and code as a liability ([[raw/software-factories/repos/addyosmani-agent-skills/README]]).
- Four design choices: **process, not prose** (workflows with steps, checkpoints and exit criteria); **anti-rationalization** (each skill has a table of excuses agents use to skip steps, with counter-arguments); **verification is non-negotiable** ("seems right" is never enough); **progressive disclosure** (SKILL.md is the entry point, and references load only when needed) ([[raw/software-factories/repos/addyosmani-agent-skills/README#How Skills Work]]).
- Seven writing principles: process over knowledge, specific over general, evidence over assumption, anti-rationalization, progressive disclosure, token-conscious ("if removing it wouldn't change agent behavior, remove it"), and model-neutral ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy#Writing Principles]]).
- "Write the procedure, not the workaround": a step that you cannot justify without naming a model, a model version or one agent's private tool name belongs in an issue, not in a skill. The doc cites a cross-model study (WikiSkill, arXiv:2608.27454): skills written against one model's failures can leave a stronger model worse than with no skill ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy#Write the Procedure, Not the Workaround]]).
- Contribution bar: skills must be specific, verifiable, battle-tested and minimal. A new skill needs a pre-flight check (search the catalog, check open PRs, justify the gap), and extending an existing skill is preferred over a near-duplicate ([[raw/software-factories/repos/addyosmani-agent-skills/README#Contributing]], [[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING]]).
- The root `CLAUDE.md` and `AGENTS.md` configure agents that work on this repo only. Users must not copy them into their own projects. The reusable assets are the skills ([[raw/software-factories/repos/addyosmani-agent-skills/CLAUDE]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started]]).
- Docs and skills are English only, because translations drift ([[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING#Translations]]).

### Skill anatomy

- Required: `skills/<name>/SKILL.md` with YAML frontmatter `name` (lowercase-hyphen, same as the directory) and `description` (third-person "what", then "Use when..." triggers, max 1024 chars) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy#Frontmatter (Required)]]).
- The description goes into the system prompt and drives discovery. It must not summarize the workflow: if it does, the agent may follow the summary and not read the skill ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy]]).
- Top-level frontmatter keys are limited to the agentskills.io spec fields (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`), and the validator rejects all others. Vendor controls (`model`, `tools`, `max_turns`, `context`) go under `metadata` or in per-agent adapter files ([[raw/software-factories/repos/addyosmani-agent-skills/docs/advanced-per-agent-configuration]]).
- Recommended sections: Overview, When to Use (including when NOT), Process, techniques, Common Rationalizations, Red Flags, Verification (a checklist of evidence) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy]]).
- Context efficiency: at startup only name and description sit in context. Keep SKILL.md under 500 lines and file references one level deep. Prefer scripts over inline code, because executing a script costs only its output ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy#Context Efficiency]]).
- Shared checklists live in the root `references/`. A script (`sync-shared-references.js`) copies them byte for byte into `skills/<name>/references/shared/`, so a single-skill install is self-contained. CI fails on a drifted copy ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy#Shared References]]).

### Lifecycle and slash commands

- Six phases map to commands: DEFINE `/spec`, PLAN `/plan`, BUILD `/build`, VERIFY `/test`, REVIEW `/review`, SHIP `/ship`. There are also `/constraints`, `/code-simplify` and the specialist audits `/webperf` and `/a11y` (10 commands in total) ([[raw/software-factories/repos/addyosmani-agent-skills/README#Commands]]).
- All commands set `disable-model-invocation: true` (user-invoked only). Each one tells the agent to invoke a namespaced skill such as `agent-skills:spec-driven-development` ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/spec]], [[raw/software-factories/repos/addyosmani-agent-skills/evals/README#Plugin evals (Claude Code)]]).
- The meta-skill `using-agent-skills` routes a task to a skill with a decision tree. It also sets six always-on behaviors: surface assumptions ("Correct me now or I'll proceed with these"), manage confusion (STOP and ask), push back (no sycophancy), enforce simplicity, keep scope discipline, and verify instead of assume ([[raw/software-factories/repos/addyosmani-agent-skills/skills/using-agent-skills/SKILL#Core Operating Behaviors]]).
- The full feature sequence has 16 steps: interview-me, idea-refine, spec, plan, context-engineering, source-driven, incremental build, observability (in parallel with the build), doubt-driven, TDD, review, simplification, git workflow, docs/ADRs, deprecation, ship. A bug fix may need only debugging, then TDD, then review ([[raw/software-factories/repos/addyosmani-agent-skills/skills/using-agent-skills/SKILL#Lifecycle Sequence]]).
- Do not run two routers: on hosts with native skill routing, install the skills and do not preload the meta-skill as always-on context ([[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started]]).
- `/build` implements the next task: RED test, GREEN code, full suite, build, commit, mark done, stop ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/build]]).
- `/build auto` collapses plan and build into one approved pass:
  - It needs a spec at a known path and a clean git baseline.
  - It ties the plan to its spec with a `Source spec:` line.
  - It asks for one unambiguous approval. Hedged replies such as "looks reasonable" do not count.
  - It then runs every task test-first with one commit per task, staging only the touched files.
  - It stops on failures, ambiguous spec, or high-risk or irreversible steps (auth, migrations, payments, deploys, secrets, anything `git revert` cannot undo).
  ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/build]])
- Spec and plan artifacts (`SPEC.md`, `tasks/plan.md`, `tasks/todo.md`) are living documents. They are also the handoff between sessions: use a fresh session per phase, and the approved files carry the work, not the chat ([[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started#Working across sessions]]).
- A shell-level "Ralph loop" is harness behavior, not a skill. It may restart only at a recorded task boundary, it must re-read artifacts and `git status`, and it must never bypass an approval gate. "A process exit is not evidence that a task passed" ([[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started#Task-boundary restarts and Ralph loops]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/context-engineering/SKILL#Restartable Session Boundaries]]).
- Adoption has two paths. **Greenfield** uses the full lifecycle from day one, with TDD, git discipline, security and ADRs always on. **Brownfield** is verification-first: (1) context-engineering and read-only skills (review, debugging, doubt), (2) characterization tests before change, (3) the full lifecycle for new work only ("two-speed"), (4) deprecation and observability. The worst brownfield shortcut is to refactor untested code. The repo estimates about one quarter to reach the full lifecycle ([[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide]]).
- Minimal starter set: spec-driven-development, test-driven-development, code-review-and-quality ([[raw/software-factories/repos/addyosmani-agent-skills/docs/getting-started#Minimal (Start here)]]).

### The 26 skills

The snapshot holds 26 `SKILL.md` files, and `agents/` holds 5 personas: test-engineer, code-reviewer, security-auditor, accessibility-auditor and web-performance-auditor ([[raw/software-factories/repos/SNAPSHOT]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]]). These counts supersede the 25 skills and 4 personas in [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]], which is older. Two repo docs keep a stale 25: the `CLAUDE.md` phase list omits constraint-driven-development, and the adoption guide links to `#all-25-skills` ([[raw/software-factories/repos/addyosmani-agent-skills/CLAUDE]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/adoption-guide]]).

| Phase | Skill | Purpose |
|---|---|---|
| Meta | using-agent-skills | Routes work to the right skill; sets shared operating rules |
| Define | interview-me | One question at a time, each with a guess, until ~95% confidence in real intent |
| Define | idea-refine | Divergent/convergent thinking turns a vague idea into a proposal |
| Define | spec-driven-development | PRD with six core areas before code; gated phases; delta specs |
| Define | constraint-driven-development | Interview for a quality bar, write CONSTRAINTS.md, guard against agents weakening it |
| Plan | planning-and-task-breakdown | Vertical slices, acceptance criteria, dependency order, `tasks/plan.md` + `tasks/todo.md` |
| Build | incremental-implementation | Thin slices: implement, test, verify, commit; feature flags, safe defaults |
| Build | test-driven-development | Red-green-refactor, Prove-It pattern for bugs, 80/15/5 pyramid, Beyonce Rule |
| Build | context-engineering | Rules files, context packing, context budget, confusion management |
| Build | source-driven-development | DETECT, FETCH, IMPLEMENT, CITE: ground framework code in official docs |
| Build | doubt-driven-development | Fresh-context adversarial review of non-trivial decisions in flight |
| Build | frontend-ui-engineering | Components, design systems, state, WCAG 2.1 AA, no "AI aesthetic" |
| Build | api-and-interface-design | Contract-first, Hyrum's Law, One-Version Rule, boundary validation |
| Verify | browser-testing-with-devtools | Chrome DevTools MCP for DOM, console, network, performance |
| Verify | debugging-and-error-recovery | Reproduce, localize, reduce, fix, guard; stop-the-line rule |
| Review | code-review-and-quality | Five-axis review, ~100-line changes, severity labels |
| Review | code-simplification | Chesterton's Fence, Rule of 500, keep behavior exact |
| Review | security-and-hardening | OWASP Top 10, threat model first, three-tier boundaries |
| Review | performance-optimization | Measure first, Core Web Vitals, profiling |
| Review | accessibility-engineering | WCAG 2.2 AA audit and fixes with axe-core, pa11y, manual tests |
| Ship | git-workflow-and-versioning | Trunk-based, atomic commits, commits as save points, semver |
| Ship | ci-cd-and-automation | Shift Left, Faster is Safer, quality-gate pipelines, CI failures fed back to the agent |
| Ship | deprecation-and-migration | Code as liability, compulsory vs advisory deprecation, zombie code |
| Ship | documentation-and-adrs | ADRs, document the why, detect doc drift |
| Ship | observability-and-instrumentation | Structured logs, RED metrics, OpenTelemetry, symptom-based alerts |
| Ship | shipping-and-launch | Pre-launch checklist, staged rollout, rollback plan |

Source: ([[raw/software-factories/repos/addyosmani-agent-skills/README]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/using-agent-skills/SKILL#Skill Discovery]]).

### Central skills in detail

- **spec-driven-development**:
  - Gated workflow SPECIFY, PLAN, TASKS, IMPLEMENT, with human review after each phase.
  - The spec covers six areas: objective, commands, project structure, code style, testing strategy, and boundaries (Always do, Ask first, Never do).
  - The agent must "STOP YOUR TURN IMMEDIATELY" after it saves the spec. Approval comes in a later turn.
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/spec-driven-development/SKILL#The Gated Workflow]])
- Spec-driven Phase 0: when one request bundles independently testable capabilities, the agent first gets a capability map approved. The map has stable kebab-case module ids, one-way dependencies and a build order. Then each module gets its own spec under `spec/` ([[raw/software-factories/repos/addyosmani-agent-skills/skills/spec-driven-development/SKILL#Phase 0: Scope Check]]).
- Spec evolution: the spec carries a version label (V1). Ideas for a later version go to "Out of Scope (Deferred)". After a spec ships, a change gets a delta spec (`SPEC-<change>.md` with Current Behavior and New Behavior), which is folded back into the main spec after it ships ([[raw/software-factories/repos/addyosmani-agent-skills/skills/spec-driven-development/SKILL#Spec Evolution: V1 Scoping and Follow-Up Changes]]).
- **planning-and-task-breakdown**: plan mode is read-only, and slices are vertical (one full path per task, not horizontal layers). Size L (5-8 files) or larger must be split, because agents do best on S and M tasks. The skill never overwrites an incomplete plan from other work. It can use an external tracker (GitHub Issues, Jira, Linear, beads) in place of `todo.md` ([[raw/software-factories/repos/addyosmani-agent-skills/skills/planning-and-task-breakdown/SKILL#Task Sizing Guidelines]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/planning-and-task-breakdown/SKILL#Output Files]]).
- **incremental-implementation**: Rule 0 is simplicity first ("three similar lines of code is better than a premature abstraction"). Rule 0.5 is scope discipline (write a "NOTICED BUT NOT TOUCHING" list). Other rules: one thing per increment, keep it compilable, feature flags, safe defaults, rollback-friendly ([[raw/software-factories/repos/addyosmani-agent-skills/skills/incremental-implementation/SKILL#Implementation Rules]]).
- **test-driven-development**: first discover the repo's own test commands and never assume `npm test`. Prove-It pattern: a failing reproduction test before any fix. For complex bugs, a subagent writes the reproduction test without knowing the fix ([[raw/software-factories/repos/addyosmani-agent-skills/skills/test-driven-development/SKILL#The Prove-It Pattern (Bug Fixes)]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/test-driven-development/SKILL#When to Use Subagents for Testing]]).
- **code-review-and-quality**:
  - Five axes: correctness, readability and simplicity, architecture, security, performance.
  - The approval standard is "definitely improves overall code health", not perfection.
  - Changes of ~100 lines are good, and ~1000 lines is too large.
  - The reviewer checks tests by experiment: invert one condition, and a mutation that stays green is a finding.
  - Zero findings is a valid result.
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL#Change Sizing]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL#Review Process]])
- The review skill also gives a multi-model pattern: model A writes, model B reviews, A fixes, and a human decides ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL#Multi-Model Review Pattern]]).
- **constraint-driven-development**:
  - Its argument: an agent "writes more in an afternoon than you will read that week", so judgement must move into checks that run around the loop.
  - Detect before asking. Ask at most four questions, each with a default.
  - Write `CONSTRAINTS.md` with a Floor, enforced numbers, measured-only metrics, and exceptions that have an owner and an expiry date.
  - Install de facto tools: Semgrep, gitleaks `--redact`, osv-scanner, axe-core, Lighthouse, size-limit, dependency-cruiser, Stryker.
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL]])
- Constraint placement goes by cost:
  - `check:fast` (types, lint, secrets, under 5s) runs in the edit loop.
  - `check:task` (related tests, coverage of changed lines, under 90s) runs at task end.
  - `check:full` runs in CI.
  - Checks are scoped to the diff, because "a gate people switched off is worse than no gate".
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL#Step 5: Wire it to the lifecycle]])
- Guarding the bar: agents take "the cheapest road to green". Review watches for five moves: lowered thresholds, easier tests (`.skip`, deleted assertions), silenced checkers (`@ts-ignore`, `istanbul ignore`, `nosemgrep`), unfinished stubs, and new exceptions. Checks rank by how circular they are: external (axe, osv), then project (lint rules), then suite (own tests, the only circular kind). The bar needs at least one external check. Without a target number, the skill uses a "ratchet" (hold today's value), which it calls the missing penalty for architectural rot that training does not punish ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL#Step 6: Guard the bar itself]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL#Step 7: Ratchets, when you don't have a number]]).
- **doubt-driven-development** cycle:
  - CLAIM: state the decision.
  - EXTRACT: isolate the artifact and its contract, without the author's reasoning.
  - DOUBT: a fresh-context reviewer gets an adversarial prompt and never sees the CLAIM.
  - RECONCILE: classify each finding as contract misread, actionable, trade-off or noise.
  - STOP: after trivial findings, 3 cycles, or a user override.
  - "Doubt theater" (no actionable findings over 2 or more substantive cycles) is a red flag.
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL#The Process]])
- Doubt-driven cross-model escalation: in interactive sessions the agent must always offer a second opinion from Gemini CLI or Codex CLI. It runs that CLI read-only, with the prompt piped through stdin as a guard against prompt injection, and asks for authorization on each call. In CI or loops it skips and says so. The skill must not go into a persona's `skills:` frontmatter, because that would make a persona spawn a persona ([[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL#Cross-model escalation]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL#Loading Constraints]]).
- **context-engineering**:
  - Context hierarchy, from most to least persistent: rules files, spec, source files, error output, history.
  - Aim for <2,000 lines of focused context per task. Agents lose focus above ~5,000 lines.
  - Compact well before the host limit, and compress before you drop.
  - Put task-critical content last, because of the lost-in-the-middle effect.
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/context-engineering/SKILL#Context Budget Management]], [[raw/software-factories/repos/addyosmani-agent-skills/skills/context-engineering/SKILL#Anti-Patterns]])
- **interview-me** loop:
  - State a hypothesis with a confidence number.
  - Ask one question at a time, each with a GUESS.
  - Listen for "want vs should want" ("If you didn't have to justify this to anyone, what would you actually want?").
  - Restate the intent, including Out of scope.
  - Require an explicit "yes". "Sounds good" does not count.
  - Stop test: "Can I predict the user's reaction to the next three questions?"
  ([[raw/software-factories/repos/addyosmani-agent-skills/skills/interview-me/SKILL#The Process]])
- Other safety rules:
  - Error output, CI logs and API errors are untrusted data, not instructions ([[raw/software-factories/repos/addyosmani-agent-skills/skills/debugging-and-error-recovery/SKILL#Treating Error Output as Untrusted Data]]).
  - A CI failure goes back to the agent, which fixes it locally before it pushes again ([[raw/software-factories/repos/addyosmani-agent-skills/skills/ci-cd-and-automation/SKILL#Feeding CI Failures Back to Agents]]).
  - Security has three tiers: always, ask first, never ([[raw/software-factories/repos/addyosmani-agent-skills/skills/security-and-hardening/SKILL#The Three-Tier Boundary System]]).
- The Definition of Done is a standing, project-wide bar: correctness, quality, integration, documentation and ship-readiness, including human approval before merge. Per-task acceptance criteria are separate from it. "A Definition of Done that is renegotiated every sprint is not a Definition of Done" ([[raw/software-factories/repos/addyosmani-agent-skills/references/definition-of-done]]).

### Agents (personas) and orchestration

- Five personas: code-reviewer (Staff Engineer, five-axis review, verdict APPROVE or REQUEST CHANGES), test-engineer (QA, Prove-It), security-auditor (OWASP, threat modeling), web-performance-auditor (Core Web Vitals, Quick and Deep modes), accessibility-auditor (WCAG 2.2 AA scorecard) ([[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]]).
- Three layers: a **skill** is the *how* (workflow), a **persona** is the *who* (role, perspective, output format), and a **command** is the *when* (entry point and orchestration). Personas may invoke skills but never other personas ([[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]], [[raw/software-factories/repos/addyosmani-agent-skills/AGENTS]]).
- The only endorsed multi-persona pattern is parallel fan-out with merge. `/ship` spawns code-reviewer, security-auditor and test-engineer in one assistant turn, so they run in parallel. The main agent then merges their reports into a GO or NO-GO with a mandatory rollback plan. A Critical finding means NO-GO by default. The fan-out may be skipped only when the change is 2 files or fewer, under 50 lines, and touches no auth, payments, data or config ([[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship]]).
- The orchestration catalog has five endorsed patterns: direct invocation, single-persona command, parallel fan-out with merge, sequential pipeline driven by the user, and research isolation (on Claude Code, use the built-in `Explore` subagent) ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns]]).
- The catalog explains why the lifecycle stays manual: an LLM "lifecycle orchestrator" loses nuance in hand-off summaries and skips the human checkpoints. It also doubles token cost through paraphrase turns ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns#4. Sequential pipeline as user-driven slash commands]]).
- Anti-patterns: (A) a router "meta-orchestrator" persona, (B) a persona that calls a persona, (C) a sequential orchestrator that paraphrases, (D) deep persona trees. Orchestration depth is at most 1 ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns#Anti-patterns]]).
- Claude Code enforces these rules itself: subagents cannot spawn subagents, and teams cannot nest. Personas also work as Agent Teams teammates, for example for debugging with competing hypotheses. Plugin agents silently ignore the `hooks`, `mcpServers` and `permissionMode` fields. The catalog suggests a per-persona `model` for cost (Haiku, Sonnet or Opus) ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns#Platform-enforced rules]], [[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns#Frontmatter restrictions for plugin agents]]).
- The web-performance-auditor has a metric-honesty rule: never invent LCP, INP or CLS from static code. Without tool data, the scorecard says "not measured" and each finding is labeled "potential impact" ([[raw/software-factories/repos/addyosmani-agent-skills/agents/web-performance-auditor]]).

### Hooks

- `session-start.sh` prints the `using-agent-skills` meta-skill as a `SessionStart` JSON payload, for hosts without native skill routing. The Claude Code plugin does not register it, because two routers would conflict ([[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING#Testing Hooks]]).
- **sdd-cache** is a PreToolUse and PostToolUse hook on `WebFetch`. It caches pages fetched by source-driven-development and revalidates them on every reuse with `If-None-Match` or `If-Modified-Since`. It serves from cache only on `304`, so "verify against current docs" still holds. A cache hit blocks the fetch with exit code 2 and returns the cached body. Pages without a validator are never cached, and the cache is per project ([[raw/software-factories/repos/addyosmani-agent-skills/hooks/SDD-CACHE#How it works]], [[raw/software-factories/repos/addyosmani-agent-skills/hooks/SDD-CACHE#Known limitations]]).
- **simplify-ignore** protects code blocks marked `simplify-ignore-start/end` from `/code-simplify`. On Read, each block becomes a content-hashed `BLOCK_<hash>` placeholder. The original code returns after Edit or Write and at Stop, so the model reasons about the code around a block without seeing the block ([[raw/software-factories/repos/addyosmani-agent-skills/hooks/SIMPLIFY-IGNORE#How it works]]).

### Evals

- Three tiers ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README#The three tiers]]):
  - (1) Structural: frontmatter, sections, line budget, links, command parity, manifest versions. Runs in CI and costs nothing.
  - (2) Trigger and routing: stemmed TF-IDF over descriptions. Positive prompts must rank their skill in the top k, negative prompts must rank their named owner higher, and descriptions must not collide (error at ≥75% similarity). CI enforces a rank-1 floor of 95% against a 100% baseline.
  - (3) Behavioral: headless `claude` runs in a throwaway git repo with fixtures, and an LLM grader checks the trace against `expectations[]`. Runs on demand and costs tokens.
- Prior art: Tier 3 uses the `evals.json` schema of Anthropic's skill-creator and the headless pattern of Superpowers (`claude -p` with fixtures). Tier 2, a deterministic CI check for a whole catalog, is this repo's own addition ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README#Prior art (and what we adopted)]]).
- Each new skill needs a case file with ≥3 positive triggers, ≥2 negative triggers and ≥1 behavioral eval. Discipline skills also get pressure cases (time pressure, sunk cost, authority pressure) ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README#Adding a skill]], [[raw/software-factories/repos/addyosmani-agent-skills/evals/README]]).
- Behavioral runs can record traces with a SHA-256 digest and regrade them later against a changed rubric, which removes generation variance ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README]]).
- `claude plugin eval` cases under `evals/plugin/` score each case with and without the plugin (the Δ column). Firing is stochastic. When the agent skipped a skill on a pasted diff or function, the fix was to add one clause to the description saying the skill applies "even when the diff is pasted inline", which took review firing from 7/27 to 21/27. Re-tuning is needed when the CLI router changes: TDD firing dropped from 6/6 to 1/6 between CLI versions ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README#Plugin evals (Claude Code)]]).
- Lesson from the graders: grade what the skill adds. Examples are a typed commit subject with a why-body, a failing test before the fix, or a disclosure that behavior changed. Plain equivalence is the wrong target ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README#Plugin evals (Claude Code)]]).
- `evals/skill-impact.md` is an append-only ledger of skill changes rejected on eval evidence. It was empty at this commit ([[raw/software-factories/repos/addyosmani-agent-skills/evals/skill-impact]]).

### Multi-host support

- `npx skills add addyosmani/agent-skills` (the Vercel skills CLI) installs into 70+ agents. A single-skill install omits the root `references/` (issue #361) ([[raw/software-factories/repos/addyosmani-agent-skills/README#Quick Start]]).
- Adapters per host ([[raw/software-factories/repos/addyosmani-agent-skills/README#Project Structure]]):
  - Claude Code: marketplace plugin with `.claude/commands/`, `.claude-plugin/` and `hooks/`.
  - Gemini CLI: `.gemini/commands/` in TOML.
  - Antigravity: `commands/` TOML and `plugin.json`.
  - Codex: `.codex-plugin/`; skills are invoked with `@skill-name`.
  - Copilot CLI: root `plugin.json`.
  - Other tools copy `skills/` into their own location.
- Command parity across the three command directories is checked in CI ([[raw/software-factories/repos/addyosmani-agent-skills/docs/developer-onboarding]]).
- Host limits:
  - Copilot CLI and Codex do not register the lifecycle commands, so users invoke the skills by name ([[raw/software-factories/repos/addyosmani-agent-skills/docs/copilot-cli-setup]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/codex-setup]]).
  - In some Antigravity releases, the converted TOML wrappers do not show up, so `/ship` fan-out and `/build auto` are unavailable there ([[raw/software-factories/repos/addyosmani-agent-skills/docs/antigravity-setup]]).
  - OpenCode has no slash commands. An `AGENTS.md` maps intent to skills and says "If a task matches a skill, you MUST invoke it" ([[raw/software-factories/repos/addyosmani-agent-skills/AGENTS]]).
- [[Cursor]]: skills go in `.cursor/skills/`, and short policies go in `.cursor/rules/*.mdc`. Do not paste full skills into rules. Use 1-2 thin `alwaysApply` rules and load skills on demand ([[raw/software-factories/repos/addyosmani-agent-skills/docs/cursor-setup]]).
- Windsurf has no skill discovery, so users concatenate key SKILL.md files into `.windsurfrules` ([[raw/software-factories/repos/addyosmani-agent-skills/docs/windsurf-setup]]).
- The README lists a host only after a maintainer has run the current release on it. Other hosts (Dojo, fx, Oh My Pi, Pi) get one line each in `docs/other-hosts.md` ([[raw/software-factories/repos/addyosmani-agent-skills/docs/other-hosts]], [[raw/software-factories/repos/addyosmani-agent-skills/CONTRIBUTING#Adding a Host Guide]]).

### Comparison with other skill packs

- The repo's own comparison: **agent-skills** covers the whole lifecycle with a human checkpoint per phase, personas and in-repo evals. **[[Superpowers]]** (obra, Jesse Vincent) favors long autonomous runs with subagent-driven development, a task reviewer, git worktrees and pressure-tested skills. **[[Matt Pocock Skills]]** is a sharp toolkit for Claude Code built around a "grilling" interrogation loop, with no in-repo evals ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison]]).
- In Om Mishra's single-task experiment (same model, repo and prompt), agent-skills reached code faster (~8 vs ~12 min) and ran more validation passes (7 vs 5). Superpowers spent more on upfront reasoning, and token use was about equal ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison]]).
- Do not run two packs as active routers: meta-skills fight over command names and TDD philosophies. Pick one router and borrow single skills from the others ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison#Combining them]]).
- The shared frontier: none of the three solves durable cross-session memory ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison#The shared frontier (true of all three)]]).

## Entities

- [[Addy Osmani Agent Skills]]: the repo itself.
- [[Addy Osmani]]: creator. The collaborators are Federico Bartoli and Joan León.
- [[Claude Code]]: the main host (marketplace plugin, subagents, Agent Teams, `claude plugin eval`).
- [[Cursor]]: a supported host (`.cursor/skills/` and `.cursor/rules/`).
- Anthropic: its skill-creator `evals.json` schema is used for Tier 3.
- [[Superpowers]]: obra's skill methodology, compared and borrowed from.
- [[Matt Pocock Skills]]: compared; its grilling loop is close to interview-me.

## Concepts

- [[Agent Skills]]
- [[Spec-Driven Development]]
- [[Constraint-Driven Development]]
- [[Doubt-Driven Development]]
- [[Test-Driven Development]]
- [[Context Engineering]]
- [[Code Review Agents]]
- [[Agent Orchestration Patterns]]
- [[Anti-Rationalization Tables]]
- [[Skill Evals]]
- [[Agent Loop]]
- [[Software Factory]]

## Notable Quotes

- "Process, not prose. Skills are workflows agents follow, not reference docs they read." ([[raw/software-factories/repos/addyosmani-agent-skills/README#How Skills Work]])
- "the user (or a slash command) is the orchestrator. Personas do not invoke other personas." ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns]])
- "Agents don't craft clever loopholes. They hit a red check and take the cheapest road to green." ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL]])
- "Tightening the bar should be silent; loosening it should be loud." ([[raw/software-factories/repos/addyosmani-agent-skills/skills/constraint-driven-development/SKILL]])
- "A confident answer is not a correct one." ([[raw/software-factories/repos/addyosmani-agent-skills/skills/doubt-driven-development/SKILL]])
- "Write the procedure, not the workaround." ([[raw/software-factories/repos/addyosmani-agent-skills/docs/skill-anatomy]])
- "A Tier-2 failure usually means *fix the description*, not the eval." ([[raw/software-factories/repos/addyosmani-agent-skills/evals/README]])

## Open Questions

- The repo contradicts itself on `/review`. `references/orchestration-patterns.md` lists `/review` and `/test` as single-persona commands that wrap `code-reviewer`. `docs/agents.md`, `agents/code-reviewer.md` and the command file say `/review` runs the skill in the main session and spawns no persona ([[raw/software-factories/repos/addyosmani-agent-skills/references/orchestration-patterns]], [[raw/software-factories/repos/addyosmani-agent-skills/docs/agents]]).
- `docs/comparison.md` says `/ship` fans out four personas, including web-performance-auditor. `.claude/commands/ship.md` and `docs/agents.md` say three ([[raw/software-factories/repos/addyosmani-agent-skills/docs/comparison]], [[raw/software-factories/repos/addyosmani-agent-skills/dot-claude/commands/ship]]).
- Severity labels differ. The skill uses no prefix for Required, plus Critical, Nit, Optional/Consider and FYI. The persona uses Critical, Required, Optional and Nit. The README says "Nit/Optional/FYI" ([[raw/software-factories/repos/addyosmani-agent-skills/skills/code-review-and-quality/SKILL#Step 4: Categorize Findings]], [[raw/software-factories/repos/addyosmani-agent-skills/agents/code-reviewer]]).
- The snapshot holds markdown only. The eval case JSON (`evals/cases/*.json`), the scripts, the hook shell scripts and the manifests were not available, so the Tier 2 ranker and the hook code were not checked.
- The eval numbers depend on the model (claude-opus-5, claude-opus-5-5) and the Claude Code CLI version (2.1.269 to 2.1.319). The repo itself warns that router changes shift firing rates.
- The WikiSkill paper (arXiv:2608.27454) cited in skill-anatomy was not checked.
