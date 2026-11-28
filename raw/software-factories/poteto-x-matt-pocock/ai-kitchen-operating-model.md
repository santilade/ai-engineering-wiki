# AI Kitchen: the review-every-MR stage

*Operating model. Oct 16, 2026, revised Oct 23, 2026 · Santiago Parladé Adeva*

Runs on Hermes today, but Hermes is a replaceable piece, like pydantic-ai.
Everything shared lives in three tiers (see "Chain, restaurant, chef"): the
`kitchen` repository holds the team's standards and tooling, each project
repo holds its own procedures, and the harness home holds one person's
setup. Nothing shared depends on the harness.

## References

This document is the implementation plan and holds the current decisions.
When a reference disagrees with it, this document wins.

| Reference | What it is for |
| --- | --- |
| `michelin-kitchen.md` | Matt Pocock's interview with poteto: the kitchen analogy this model is named after. |
| `ai-engineering-workbook.md` | Takeaways from that interview and the research around it. |
| Software Factories deck (claude.ai/artifact/CgV2RnXwHaKUkrPhs5oBEi) | How the kitchen evolves by phase; phase 2, the stage described here, is the goal. |
| AI Engineering Disciplines deck (claude.ai/artifact/PFGx2buqagfFk1C81Tnpxi) | Good practice for any AI project, layer by layer: prompt, context, tools, memory, loop, harness, validation, graph, orchestration, ontology, evaluation. |

## The stage

Three stages, named by how much of the agents' output you review:

1. **AI-assisted development.** You drive every step and write the code with
   AI help: chat, completions, an agent in your editor working while you
   watch.
2. **Review every MR (this stage).** Agents write the code. You approve every
   plan, choose what gets dispatched and review every MR before it merges.
3. **Sampled review.** Agents write and land code; you review a sample, per
   risk tier, and can run more than one project at once.

The machine proves the change works (App verifier) and reviews how it was
written (Code reviewer); you judge decisions. Three human approvals, one
question each, always judged on evidence, never reconstructed:

- **Gate 1, Plan approval: what gets built.** For a feature you read
  `plan.html` and approve the requirements, acceptance criteria, agreed test
  seams, the risk estimate and the slices, all in one go. For a bug
  you approve the reproduction and its draft Jira ticket. No verifier exists for
  intent, so this gate stays human.
- **Gate 2, Dispatch approval: when it gets built.** You set slices' Jira tickets to
  "ready for development" and the Dispatcher starts them. This is your WIP
  limit: every slice you dispatch becomes an MR you will review, so dispatch
  only what you can review at merge approval. Trust test for later: this
  gate is closest to mechanical (dependencies done, priority order), so it is
  the cheapest one to turn into a rule.
- **Gate 3, Merge approval: whether it ships.** You review every MR before
  merge, with the evidence in the MR description. This is the gate that moves
  to sampled review first, one risk tier at a time, once the review-quality
  loop shows it is safe.

Sampled review is decided per gate and per risk tier, never globally.

## Names

Names say what each part does. "Implemented by" keeps the real tool names.
"Runs as" is one of the four runtimes in "Where each part runs".

### Roles

| Name | Job | Implemented by | Runs as | Scope |
| --- | --- | --- | --- | --- |
| You (tech lead) | Own the three approvals and merge | — | — | — |
| Planner | Turns an idea into a plan: requirements, acceptance criteria, test seams, risk estimate | `grill-with-docs` then `to-spec` for work that fits one session; `pathfinder` (a map of path nodes) then `to-spec` for bigger efforts; `to-spec` alone when the deciding is done. All write the same `plan.json` | Persistent session; pathfinder research nodes as delegated subagents | Shared |
| Slice writer | Turns a plan into its slices, each sized to one implementer session, with blocking links | to-slices, then the jira CLI | Persistent session | Shared |
| Bug reproducer | Reproduces a reported bug on develop, captures evidence, drafts the Jira ticket. Stops before any fix | Bug reproducer skill + App verifier driver | Headless worker | Shared role |
| Dispatcher | Picks up dispatched slices, groups them by plan, orders them by blocking links, starts one Loop runner per group | Script | Script | Shared |
| Loop runner | Runs the implementation loop step by step: calls each role, enforces budgets, detects stuck slices, records verdicts, writes the coordinator log, notifies you; one implementer per slice | Script, same shape as ai-code-review | Script | Shared |
| Coordinator | Makes the judgement calls of one slice group: writes a brief per slice, splits a slice only when it turns out too big for one session, decides the next step after a failure. Never writes code | Coordinator skill | Typed agent | Shared role |
| Implementer | Implements one slice from the plan's breakdown. Fresh context, own worktree, failing test then fix | Implementer skill (Qwen 3.8 Flash Next or DeepSeek via LiteLLM) | Headless worker | Shared role |
| App verifier | Runs the real app and captures evidence that the change works | verify-\<app\> skill + driver CLI + feature map | Headless worker; scripted scenarios run as Script | Per project |
| Code reviewer | Reads the diff and reviews how the change was written | ai-code-review (`acr`) | Typed agent pipeline | Shared tool, per-project standards |
| Drift checker | Compares the result with the approved plan, per acceptance criterion | Drift checker skill | Typed agent | Shared |
| Risk scorer | Scores the three risk axes for a plan estimate and for each MR | CI script + one typed call for impact | Script + typed agent | Shared, per-project path rules |
| MR writer | Writes the MR description: Door, Blast radius, Risk score, Acceptance criteria, Evidence | MR template rendered by a script; a typed agent writes the summary | Script + typed agent | Shared |
| Debt scanner | Scans the codebase for tech debt that needs judgement, logs it, fixes nothing | Scheduled job | Script + typed agent | Shared role, per-project config |
| Transcript miner | Reads past agent sessions for places you had to correct the agent | Scheduled job | Script + typed agent | Shared |
| Debt triager | Reads the debt log, groups entries by root cause, proposes the fix at the highest layer | You, later an agent | Persistent session, later typed agent | Per project |

Hermes is not in this table because it is not a role. It is where roles
run: persistent sessions, headless workers, cron, the kanban board and
messages to you.

### Loops

| Name | What it does | Status |
| --- | --- | --- |
| Feature intake loop | Idea to approved plan and its slices | Defined |
| Bug intake loop | Bug report to reproduction to Jira ticket | Defined |
| Implementation loop | Inner loop: dispatch approval to MR ready for merge approval | Defined |
| Review-quality loop | Measures the Code reviewer and merge approval across all teams | Defined (data exists, automation missing) |
| Guardrail loop | Turns repeated mistakes and tech debt into guardrails: lint rules, types, architecture | Defined |
| Confluence drift loop | Weekly comparison of a project's Confluence pages with its README and ARCHITECTURE.md; proposed edits go to a buffer for approval | Defined (see Foundations) |
| Alert intake loop | Monitoring alerts become reproductions and Jira tickets | Next up |
| Merge queue | The Loop runner lands verified MRs in dependency order, once self-merge is earned for a risk tier | Future |
| Process-health sweep | Scheduled check for failed jobs, stale Jira tickets, missing Jira fields, orphan links, CI/CD drift. The jira-daily-brief cron is a partial version | Future |
| Hill-climbing loop | Improves one metric against a rubric until it stops improving | Future |
| Slack/email intake loop | Connectors that turn Slack and email messages into intake | Future |
| Post-merge sampling loop | Review a sample of merged MRs, revert or fix, add the missing guardrail | Future (exit of this stage) |

### Artifacts

| Name | What it is |
| --- | --- |
| Approved plan | A plan folder: `plan.json` (the contract agents read), `plan.html` (what you read at plan approval), `approval.json` (who approved which version) |
| Acceptance criterion | One checkable requirement with a stable id (AC-1, AC-2…) that slices, briefs, tests, the Drift checker and the MR description refer to |
| Slice | One vertical, demoable piece of a plan's breakdown (S-1, S-2…) that one implementer finishes in one fresh window; becomes a Jira Sub-task, or the Story in a one-slice plan. The Coordinator splits a slice only when it turns out too big for one session |
| Slice group | The dispatched slices of one approved plan, sharing one coordinator log; a bug is a group of one |
| Jira ticket | Any Jira issue; the only meaning of "ticket" here |
| Brief | The typed instructions for one slice: GOAL, SCOPE, CONTEXT, ACCEPTANCE, VERIFY, TIMEBOX, FORBIDDEN, REPORT, STANDING |
| Coordinator log | On-disk memory of a slice group: slices, decisions, open questions, standing instructions |
| MR description | Door, Blast radius, Risk score, Acceptance criteria, Evidence |
| Debt log | GitLab issues per project: one inbox plus one tracker per known debt class |
| Feedback form | What teams report about ai-code-review |
| Stuck report | What was tried, last failing output, link to the coordinator log |

## Where each part runs

The rule from the determinism gradient: code does everything it can, and a
model gets only the judgement, in the least powerful runtime that can do the
job. Crons watch, models act.

### Four runtimes

From most to least deterministic:

| Runtime | What it is | Use when | Examples |
| --- | --- | --- | --- |
| Script | Plain code, no model: a CI job, a Hermes cron with `--no-agent`, a step of the Loop runner | The work is mechanical | Dispatcher, Loop runner, budgets, risk axes, Jira ticket creation, notifications |
| Typed agent | A pydantic-ai agent called from code: read-only tools, typed output checked by code, tool-call, request and time limits. The same pattern as ai-code-review | Judgement with a typed answer and no file changes | Code reviewer, Coordinator, Drift checker |
| Headless worker | A Hermes run with no human in it: a kanban task or `hermes -z`, fresh context, own worktree, skills preloaded, model pinned | Judgement that has to edit files or drive the app | Implementer, App verifier, Bug reproducer |
| Persistent session | Your Hermes chat session (CLI, TUI or messaging gateway), with memory | Judgement that needs your answers while it works | Planner, Slice writer |

Pick the first one that can do the job:

1. Can code do it? **Script.**
2. Does it need judgement but change nothing? **Typed agent.** The calling
   code does every write.
3. Does it need to edit files or run the app? **Headless worker.**
4. Does it need your answers while it works? **Persistent session.**

Why a typed agent wherever one is enough:

- The calling code does every write (log entries, GitLab comments, Jira
  changes), so a model mistake never leaves half-written state.
- The output schema rejects incomplete answers. A brief with a missing field
  fails validation and goes back to the model; no prompt has to remember the
  rule.
- Limits are code, as in ai-code-review's `Budget` and `UsageLimits`.
- Every call starts fresh from files, so no context piles up between calls.

A headless worker is used only when the job has to change files or drive the
app. It always gets a fresh context and its own worktree, and it reports
through a file that the Loop runner validates against a schema.

The persistent session is the front door for you: you start plans there,
report bugs there and ask what is stuck. Work that does not need you leaves
the session as a headless worker task, so the session's context stays small.

Team assets and personal work run in different places. Jobs whose output
belongs to a team (the review-quality loop, Debt scanner, lint ratchets) run
as scheduled GitLab pipelines, so they live with the code and every team can
see them. Jobs about your own flow of work (Dispatcher, Loop runner,
Transcript miner, alert intake) run on the Hermes host.

### Each part

| Part | Runs as | Started by | Model does | Code does |
| --- | --- | --- | --- | --- |
| Planner | Persistent session | You | Grills you; writes requirements, acceptance criteria, test seams, impact estimate | Checks `plan.json` against the schema; Risk scorer estimates entanglement and reversibility from the touched modules; renders `plan.html` |
| Slice writer | Persistent session | Planner finished | Drafts slices as data inside `plan.json` | Creates the Jira tickets after plan approval, with blocking links and a link to the plan |
| Bug reproducer | Headless worker, worktree on develop | Your session, when you report a bug | Follows the report, judges what it sees, notes the suspected area | Driver CLI, evidence capture, bug plan folder, Jira ticket creation after approval |
| Dispatcher | Script: Hermes cron `--no-agent` polling Jira, or a Jira webhook | A slice's Jira ticket set to "ready for development" | — | Checks the approval, groups, orders, caps concurrency, starts the Loop runner |
| Loop runner | Script on the Hermes host | Dispatcher | — | Sequences the loop; budgets; stuck detector; patch-id records; coordinator log; `hermes send` |
| Coordinator | Typed agent, read-only tools including GitNexus, strongest model | Loop runner, at each decision point | Writes a brief per slice, splits a slice that turns out too big, picks the next step after a failure | Validates each brief; writes the log |
| Implementer | Headless worker, own worktree | Loop runner, per slice | Failing test, then fix | — |
| pre-commit and tests | Script | Loop runner | — | Pass or fail |
| App verifier | Headless worker in the slice's worktree; scripted scenarios as Script | Loop runner, after tests pass | Judges evidence against the acceptance criteria; explores new behaviour | Driver CLI; feature-map scenarios; rejects the step if any tracked file changed |
| Code reviewer | Typed agent pipeline (ai-code-review) | Loop runner (`acr local`) before push; CI on the merging sha | Reviewer lanes and the verifier | Collect, validate, merge, ledger, publish; the Loop runner applies its pass threshold to `results/findings.json` |
| Drift checker | Typed agent | Loop runner, after CI | Per acceptance criterion: met, partial, missing; plus work outside the plan | Checks every criterion id has a test or an evidence link |
| Risk scorer | Script + typed agent, in CI | MR pipeline | Proposes impact | Entanglement from GitNexus, reversibility from path rules and the flag check |
| MR writer | Script + typed agent | Loop runner | Summary paragraph | Renders the template from data: risk score, criteria, evidence links, guard-file flags |
| Review-quality loop | Script + typed agent, scheduled pipeline in the ai-code-review project | Weekly | Tells a dismissal from a contradiction, from the reply text | Reads ledgers, threads, feedback form and reverts; writes the report |
| Debt scanner | Script + typed agent, scheduled pipeline per project | Nightly | Finds debt in the hot spots | Picks hot spots from git log; fingerprints findings; writes the inbox issue |
| Transcript miner | Script + typed agent, Hermes cron | Weekly | Classifies each correction and routes the lesson | Pulls candidate corrections from the Hermes session store; writes them to the inbox |
| Debt triager | You in a persistent session; later a typed agent | Every few days | Groups entries by root cause | Regenerates tracker hit tables |
| Alert intake (next up) | Hermes cron with `--monitor-script` | A new alert | Decides whether it is a bug; starts a Bug reproducer | Polls alerts; the agent runs only when the output changes |
| Notifications | Script (`hermes send`) | Loop runner events | — | MR ready, stuck report, questions waiting on you |

### Hermes features this uses

- **Persistent sessions and the messaging gateway:** Planner, Slice writer,
  bug reports, notifications.
- **Headless runs:** `hermes -z` (one-shot, prints only the final answer)
  with `--worktree`, `--skills` and `-m`.
- **Kanban board**, the recommended way to launch headless workers, because
  its features match rules already in this plan:
  - `--workspace worktree` with `--project`: own worktree per worker, on a
    deterministic branch.
  - `--max-runtime`: the wall-clock budget. The worker is stopped and
    re-queued.
  - Failure limit (default 2 consecutive failures, then blocked): backs the
    stuck detector.
  - `--idempotency-key` set to the Jira key and slice number: an event that
    fires twice cannot start the same work twice.
  - `--model`: pins a role to a model, such as a different family for a
    check.
  - `hermes pause`: stops all cron and kanban dispatch at once.

  Decision: the Loop runner starts workers through one interface, a brief
  in and a schema-validated report file out, with pluggable backends. The
  first backend is a plain subprocess (`wt new` plus `hermes -z` or
  `opencode run`), so the interface is shaped by the contract rather than by
  one harness. Kanban is the second backend and the one used at scale: it
  owns the worker lifecycle (ready, running, review, blocked, done), Jira
  stays the human source of truth, and the Dispatcher mirrors dispatched
  slices onto the board. A spike proves the four features above before
  the Loop runner relies on them.
- **Memory and Honcho:** personal tier only. Hermes writes to Honcho on
  its own as it works, from every session and every run; the person never
  does. Honcho is the retro's inbox: each conclusion is a lead the retro
  confirms in its session and the person accepts or rejects, and an
  acted-on lead is deleted so the agent stops steering by it. A lesson
  lives in one file by what it is about: the project's own files for the
  code, the work and its words (AGENTS.md, KITCHEN.md, the ontology, an
  ADR, the ticket); kitchen by MR for a skill, a CLI or the guard; the
  profile's MEMORY.md for this machine; USER.md for how the person works,
  in their words. A one-time request is saved nowhere. Worker runs keep
  memory on, each role as its own Honcho peer, so what Honcho learns about
  an implementer never lands on the person's card.
- **Agent-created skills and the curator:** new skills the agent writes land
  in `~/.hermes/skills/`; the curator tracks, archives and reviews only
  those. Project and external skill directories are repo-owned and never
  auto-edited. `skills.create_dir` stays at its default, so the agent never
  writes shared rules without review. See "Self-improvement, two speeds".
- **Cron:** `--no-agent --script` runs a script on a schedule with no model;
  `--monitor-script` runs a cheap script every tick and starts the agent
  only when its output changes.
- **`hermes send`:** messages to you from scripts and CI.

## Chain, restaurant, chef

A chain of restaurants shares one recipe book and one set of food-safety
rules. Each restaurant has its own layout, its own ovens and its own
procedures, written down so a new owner can run it and adapt it. Each chef
carries their own knives. The setup mirrors that in three tiers.

| Tier | Where | Holds | Who edits |
| --- | --- | --- | --- |
| Chain standards | The `kitchen` repository, versioned | This operating model; the workflow contract; skill templates for every role; schemas (`plan.json`, brief, MR description, risk rubric); the `kitchen` Python package with the typed agents and CLIs; per-harness adapters; the `kitchen init` scaffold | The team, by MR |
| Restaurant | Each project repository | `AGENTS.md`; `.agents/skills/` with the project's procedures; the verify skill, driver and feature map; lint rules and ratchets; one-way-door paths; approved plans; the pinned `kitchen` version | The project's owners. A new owner edits in place |
| Chef | The harness home: `~/.hermes` or `~/.config/opencode`, plus `~/.config/kitchen` | Harness config, SOUL.md, model routing, hook wiring, memory, personal skills and personal guard rules | Each person, privately |

Precedence inside a project follows the tiers: project skills shadow local
skills, which shadow external ones. House rules win inside the house; a
personal twist changes how you drive, not what the restaurant requires.

### The harness is replaceable

The kitchen supports two harnesses, Hermes and OpenCode, and either must be
swappable with minimal effort, the same way pydantic-ai is one implementation of the typed agent.
What that forces:

- **Skills are plain `SKILL.md`** in the agentskills shape. Chain and project
  skills carry no harness-specific frontmatter; a `metadata.hermes` block
  belongs only to chef-tier skills.
- **Project layout is cross-tool.** `.agents/skills/` and `AGENTS.md` are
  read by both harnesses as they are; no harness-specific copies or links.
- **Guards are pure functions** in the package (`kitchen.guards`: destructive
  git, pushes to protected branches, merges, Atlassian writes, edits to check
  files). Every verdict is one of three levels: allow, ask (a person
  confirms) or block. One executable, `kitchen-guard`, serves every harness:
  Hermes shell hooks pipe JSON on stdin, and OpenCode loads a small plugin that calls the same executable. Owners
  extend the policy with `guard_rules` in `KITCHEN.md` (project) or
  `~/.config/kitchen/guard.yaml` (personal): a glob on tool, command or
  path plus a decision; project rules first, then personal, then built-in.
- **Scheduled jobs are declared once** as YAML in the chain (name, schedule,
  command, workdir) and rendered per scheduler: `hermes cron create`, a
  systemd timer, or a GitLab schedule. Anything whose output belongs to a
  team runs as a GitLab scheduled pipeline, so no personal harness is in the
  path: review-quality, Debt scanner, Confluence drift.
- **Workers run behind one interface:** brief in, report file out, validated
  against a schema. Backends: plain subprocess, Hermes kanban, `opencode run`.
- **Chat-only roles** (grill-with-docs, pathfinder, to-spec) are skills and portable by
  construction.
- **Skills call CLIs by name, never by path,** and stay thin: when to run,
  which command, what to judge in its output.

### Versioning, so restaurants can diverge

- Procedures are copied into a project by `kitchen init`, not linked. The
  owner adapts them freely. `kitchen upgrade` shows the diff against the
  current templates and the owner picks what to take.
- Code is pinned (`kitchen==1.x`), the same way consumers pin ai-code-review.
  Behaviour changes arrive by version bump, never by surprise.
- Every project carries a `KITCHEN.md` stating the chain version it follows,
  which procedures it overrode and why. That file is the handover document
  when a restaurant changes owner.

### Self-improvement, two speeds

The harness's own learning (agent-created skills, memory, Honcho's model of
the person) stays in the chef tier and keeps working as it does out of the
box. Shared rules never change by themselves. Lessons move up by promotion,
which is the guardrail loop applied to process:

1. The agent saves a skill or a memory entry in the chef tier. Fast, cheap,
   automatic.
2. The weekly Transcript miner reads the agent-created skills and the
   corrections in past sessions.
3. A durable lesson about one project goes to that repo's `.agents/skills/`
   or `AGENTS.md` by MR. A lesson about how everyone works goes to `kitchen`
   by MR. A personal quirk stays where it is.
4. The curator archives what never got used.

Instant for the person, deliberate for the team. Nothing shared drifts
without a review.

### Onboarding a team member

Five steps, under an hour. Onboarding is the test of whether the chain is
really shareable: if a step needs the owner's machine or memory, the tiers
are leaking.

1. **Pick knives.** Install the harness of choice: Hermes or OpenCode.
   Their machine, their config, their memory. Nothing of the owner's is
   needed.
2. **Install the chain.** `uv tool install kitchen`, then `kitchen setup`.
   Setup is a wizard for the steps only a human can do: create a GitLab
   token, a Jira token and a LiteLLM key, and put them in `.env`. It then
   wires the chef tier for the detected harness: skill directory or symlink,
   hook entries pointing at the guard adapters, worker profiles, cron jobs
   rendered for this host. It ends with `kitchen doctor`: every adapter
   answers, every guard blocks a test command.
3. **Enter the restaurant.** Clone the project and run
   `kitchen doctor --project`. The harness asks once to trust the project's
   skills. They read two files: `AGENTS.md` for how the kitchen is laid out
   and `KITCHEN.md` for the chain version, what was overridden and why.
   Doctor runs the project's verify skill once end to end, so the app is
   proven to launch on their machine before any work starts. A failure here
   is an environment problem, not theirs.
4. **First plate.** The owner hands them one low-tier Jira ticket already at
   ready for development. They run the inner loop like everyone else:
   worktree, implement, verify, Code reviewer, MR with Door, risk score and
   evidence. The owner reviews at merge approval. The same checks apply
   whether a person or an agent wrote the code, so the first MR teaches the
   standard without a lecture.
5. **Their twist.** After a week, their own skills have accumulated in their
   chef tier. Anything worth sharing goes through promotion: an MR to the
   project or to `kitchen`, reviewed like code.

What they never touch: anyone else's harness home, memory, Honcho profile or
credentials.

Steps 1 and 2 happen once per person; steps 3 to 5 happen once per project.
Someone already working in another restaurant joins a new one with a clone
and `kitchen doctor --project`. Because their chef tier predates the project,
doctor reports three things for this case and nothing else:

- **Chain version drift.** Their installed `kitchen` is older than the
  version `KITCHEN.md` pins. Copied procedures always match the repo; only
  CLI behaviour can differ, so doctor asks for the upgrade.
- **Missing credential scope.** The project needs a token or scope they do
  not have (another Jira project, a Grafana read token, an extra GitLab
  group). Doctor compares the project's requirements in `KITCHEN.md` with
  their `.env` and names the gap.
- **Shadowed skills.** A personal skill with the same name as a project
  skill is shadowed inside this repo. That is the intended precedence;
  doctor says so, so the change in behaviour is not a surprise.

No reinstall, no rewiring, no new tokens unless the project demands one.

### Identities and permissions

Two kinds of identity, chosen by where the work runs.

- **A person's own identity for everything local.** The inner loop on a
  developer's machine pushes branches and opens MRs with that person's
  token, scoped to branches and MRs only. Every branch and MR is
  attributable to a person, even when an agent did the typing. The guard
  adapters, not the token scope, block pushes to protected branches and
  merges, so the token can stay simple.
- **One shared bot identity for CI only.** Scheduled pipelines, the Code
  reviewer's CI run, the review-quality loop and the Debt scanner run as the
  bot. The bot can post notes, push branches and open MRs; it cannot merge
  and holds no secrets beyond its own token.
- Nobody merges through an agent at this stage. Merge approval is a person
  clicking merge with their own account.

Per-person tokens live in that person's chef tier (`.env`), issued by
`kitchen setup` and checked by `kitchen doctor`. Rotating or revoking one
person's access never touches the bot or anyone else.

### What each tier holds in detail

**Chain (the `kitchen` repository and package)**

- This operating model: gates, roles, loops, names, runtimes.
- Loop runner and Dispatcher.
- Plan schema (`plan.json`), the plan renderer and its HTML template.
- Skills for the roles: Planner, Slice writer, Bug reproducer, Coordinator,
  Implementer, Drift checker, MR writer, Transcript miner.
- Worker profiles per role: skills, model, toolsets, rendered per harness.
- The App verifier generator: one skill that interviews a project and creates
  its verify-\<app\> skill and feature map.
- ai-code-review stays its own repository, consumed by teams; `kitchen`
  depends on it and carries its default rules.
- Review-quality loop: one loop across all teams and projects.
- Risk score rubric and the MR description template.
- Budget and stuck-detection defaults, and which model runs each role.
- Coordinator log format and the context rules.
- Identity and permissions policy: per-person tokens for local work, one
  bot for CI, protected branches, deny rules for destructive git, no secrets
  in worktrees.
- `kitchen setup` and `kitchen doctor`: the onboarding wizard and the health
  check for the chef tier and for a project.
- Debt log format and the guardrail-loop procedure.

**Restaurant (lives in each project repo)**

- Approved plans for the project's work.
- App verifier: verify-\<app\> skill, driver CLI and feature map. The driver
  depends on the app: HTTP or CLI fixtures plus DB checks for a backend,
  a browser for a frontend.
- Lint rules, ratchet baselines and the list of known banned patterns.
- Debt log issues (in the project's GitLab) and the Debt scanner schedule.
- AGENTS.md with navigation pointers, the check and test commands,
  pre-commit config.
- Coding standards the Code reviewer reads for this project.
- One-way-door paths (migrations, payments, auth, data deletion) and the
  feature-flag mechanism.
- Code graph for entanglement scoring (GitNexus index of the repo).
- Slice-size calibration, since repo size changes what fits a window.
- `KITCHEN.md`: chain version, overridden procedures and why.
- The canonical architecture map (`docs/architecture.mmd` or `.drawio`): the
  picture every explanation of a change is cut from, so reviewers see the
  system they know with the change highlighted.

**Chef (the harness home, private)**

- Harness config, model routing per role, permission profiles.
- SOUL.md, MEMORY.md, USER.md, Honcho.
- Hook wiring: the config entries that point at the chain's guard adapters,
  and `~/.config/kitchen/guard.yaml` for personal ask and block rules.
- Personal skills, including everything the agent creates on its own.
- Cron jobs rendered from the chain's declarations for this host.

## Foundations

Shared workflows that every project uses and that need no project-specific
verifier. They are built first, so the loops above have conventions, guards
and adapters to stand on. Each one is a skill template in the `kitchen`
repository, with the mechanical part in the package as a CLI the skill calls
by name.

Every workflow declares the same contract in its SKILL.md frontmatter, under
a harness-neutral `metadata.kitchen` block: trigger, runtime (one of the
four above), write policy (none, buffer, proposal, MR), buffer path, budget
in turns and minutes, exit predicate, and the evidence it leaves behind.

### Inner-loop conventions

| Workflow | What it fixes | Mechanism |
| --- | --- | --- |
| gitflow | Branch names from the Jira key, one-line commit messages, MRs target `develop`, releases tag from `develop` to `main` | Skill plus a `pre_tool_call` hook that blocks pushes to `develop` and `main`, merges, `reset --hard`, `clean -f` and `branch -D`. The bot can push branches and open MRs only |
| worktree | One worktree per ticket, created and removed by script, on a deterministic branch | `wt new <key>`, `wt rm <key>`, `wt ls`; the kanban workspace root points at the worktree root, so a card and a worktree are the same thing |
| pre-commit and testing | One pre-commit config and one test layout per language; red before green; no tautological tests | Templates per language; the `tdd` skill; a hook denies the implementer profile writes to test fixtures, lint config, review config and CI files |
| architecture | One way to do things per repo | Deferred until the guardrail loop produces the first rules. Until then: an ARCHITECTURE.md per repo and at most two principle skills |

### Shared vocabulary

Two ontologies, split by kind of word, not by scope.

| Level | Holds | Lives in | Changes by |
| --- | --- | --- | --- |
| Chain | How we work: restaurant, chef, slice, plan, Door, Risk score, Coordinator log | The `kitchen` repository, generated from "Names" above and installed with the skills | MR to `kitchen` |
| Project | The project's domain: Customer, Order, Finding, Contract addendum | `docs/ontology.md` in the project, named by `ontology` in `KITCHEN.md` | The project's own MRs |

There is no company-wide domain ontology. The same word can mean different
things in two projects ("Customer" in contract management is not "Customer"
in a billing tool), so each project's ontology is authoritative for that
project. When a term is shared, the second project points to the first
project's ontology instead of redefining it. If several projects end up
pointing at the same terms, those terms move up to the chain then, not
before.

The project ontology is one Markdown file with a fixed shape:

```markdown
# Ontology

## Terms

| Term | Meaning | Avoid | In code |
| --- | --- | --- | --- |
| Customer | A company with a signed contract | client, account, user | `Customer` |
| Order | One pickup or delivery a Customer requests | job, request | `Order` |

## Relations

- [[Customer]] has many [[Order]]
- [[Ticket]] is about one [[Order]]

## Not ours

- Contract: see contract-management `docs/ontology.md`
```

- **Avoid** is the column that does the work. `explain validate` flags
  avoided words in the claim and captions, as it already flags component
  names that are not on the canonical map. The guardrail loop can later lint
  class and table names against **In code**.
- **Relations** use a fixed grammar (`X has many Y`, `X is about one Y`) with
  `[[links]]`. A script can turn them into a graph, or into an entity diagram
  for the explain deck's data shapes slide, and opening `docs/` as an
  Obsidian vault gives the graph view with no extra tooling.
- **Nobody fills it in up front.** `kitchen init` writes an empty template
  and `kitchen doctor --project` checks the file exists. Terms are added when
  a plan or grill session settles an ambiguity, in the same MR as the work.
- **A file, not a database.** A project ontology is a few dozen terms that
  must enter an agent's context whole, change by reviewed diff, and be
  parsed by checks. A vector store (Milvus) returns the closest match, not
  the definition, which is the confusion the ontology exists to prevent. A
  graph store is worth it past roughly 150 terms or when agents need
  multi-hop queries; Graphify can be built from the Relations lines then.
  A product's own ontology (contract management's policy relations in
  Neo4j) is product data and stays in the product.

### Shared outer workflows

| Workflow | Runs as | Trigger | Writes | Exit |
| --- | --- | --- | --- | --- |
| grill-with-docs, then to-spec | Persistent session | An idea that fits one implementer session | The ontology and ADRs while grilling; then `.kitchen/plans/<ticket>/plan.json` and `plan.html` | You run `plan approve`; the guard keeps agents from approving |
| pathfinder, then to-spec | Persistent session, one path node per session; research nodes as delegated subagents | An idea too big for one session, with the way unclear | A map of path nodes (grilling, research, prototype, task) with blocking links; when it clears, `to-spec` writes `plan.json` | No open path nodes; you run `plan approve` |
| Jira planning | Persistent session, then a script | An approved plan | Jira tickets with blocking links and a link to the plan | Jira tickets exist; you set them to ready for development |
| Jira maintenance | Weekly cron | Schedule | A proposal list only; cron never writes to Jira, the Atlassian write guard enforces it | Report delivered |
| Confluence read | On demand from any session | A question that a page answers | Nothing | — |
| Confluence drift | Weekly cron, one run per project | Schedule | Diffs between the page and the repo's README and ARCHITECTURE.md, appended to a buffer | Report delivered; you approve any page edit |
| Grafana debug-live | Persistent session, read-only token | You, during an incident | Nothing | — |
| Grafana dashboards | Persistent session | You | Dashboard JSON for review | Built last; judgement work, not a loop |
| Grafana alert intake | Cron with `--monitor-script` | A new alert | Starts a Bug reproducer task | See the alert intake loop |
| explain-work plus `explain` | Skill at the end of a Jira ticket's work; script renders | Code passes pre-commit, tests and the code reviewer | `.kitchen/explain/<slug>/explain.json` and a local click-through deck: claim from the plan, the change on the canonical map, flow, data shapes, file tree, code stops, decisions, scope and blast radius, one question | `explain validate` passes and the deck renders |
| GitLab MR-create | Script plus one typed call | The Loop runner, or you | The MR description from data: Door, Blast radius, Risk score, Acceptance criteria, Evidence, and a `Plan:` line with the plan's path and approved hash. A separate loop from the explanation | MR open |
| GitLab CI-watch | `/loop` inside a session, or a cron `--monitor-script` | A pipeline you care about | Nothing | Pipeline finished |
| Tech-debt scan | Nightly cron with `--workdir` per repo | Schedule | Findings appended to the debt inbox; fixes nothing | Inbox updated |
| Review-quality | Weekly cron | Schedule | A scorecard per lane: precision, override rate, silent-run rate, reverts, spend per merged MR | Scorecard delivered |

## Risk score

Every approved plan carries an estimate and every MR description carries the
actual score. It decides how closely you review an MR now, and which MRs can
move to sampled review later. Three axes, each scored 1 to 3:

| Axis | 1 | 2 | 3 |
| --- | --- | --- | --- |
| Reversibility (door) | Behind a feature flag, and flag off fully removes the new path; no schema or data change | Plain git revert undoes it; no data change | One-way: migration, data mutation or deletion, external API contract, auth, payments |
| Entanglement | One module, few callers of the changed code | Several modules or shared code | Core or shared paths, many callers, cross-service |
| Impact | Internal or dev-only | User-facing, not critical | Money, data, auth, critical path or many users |

Tier = the highest axis, not the sum. Any 3 means full review. All 1s is the
low tier, the first candidate for sampled review.

How the Risk scorer computes each axis, following the determinism gradient:

- Entanglement is mechanical. A CI script scores it from files and modules
  touched and from the callers of changed symbols (GitNexus impact analysis
  on the diff). For a plan estimate it uses the plan's touched modules.
- Reversibility is mostly mechanical. Path rules flag migrations and
  one-way paths, and the script checks whether the change sits behind a flag.
- Impact needs judgement. One typed call proposes it and you confirm it at
  merge approval. Per-project path rules give it a floor.

A feature flag lowers the reversibility score only when turning it off really
removes the change. A flagged feature that also ships a migration or
refactors shared code outside the flag is not reversible by the flag.

## Intake loops

### Feature intake loop

```
idea, in your Hermes session
  → Planner, one of three entry points:
      fits one session:       grill-with-docs → to-spec
      too big, way unclear:   pathfinder → (map clears) → to-spec
      deciding already done:  to-spec
  → to-spec writes plan.json: problem, acceptance criteria with ids,
      test seams, decisions, touched modules, risk estimate
  → script: plan validate, renders plan.html
  → Gate 1, Plan approval: you read plan.html and run plan approve;
      the script writes approval.json
  → Jira loop: the approved plan's slices become Jira tickets with
      blocking links
  → Gate 2, Dispatch approval → implementation loop
```

One plan per idea, however many slices it becomes. A simple task is
usually one slice; a cleared pathfinder map is one plan that `to-slices`
cuts into several.

**grill-with-docs or pathfinder.** The test is session count, not project
size. If the deciding fits one conversation, grill-with-docs. If it needs
several sessions, pathfinder. When pathfinder's opening breadth-first grill
finds nothing unclear, it stops and sends you to grill-with-docs.

**pathfinder** (adapted from Matt Pocock's). It plans and never builds. The
map holds the destination, a one-line index of decisions so far (each
linking to its node), what is not yet specified, and what is out of
scope. Each path node is one question, typed by how it is resolved:

| Type | Who | Resolved by |
| --- | --- | --- |
| grilling | You, live | `grilling` + `domain-modeling` |
| research | Agent alone | `research` subagent, run in parallel when the map is charted; findings as a cited markdown file |
| prototype | You, live | `prototype`: throwaway code on its own `wt` branch; you pick the variant, never the agent |
| task | Either | Manual work that blocks a decision (access, a look at the data). Never product code |

One node per session, research excepted. A node is open when it is
unresolved, unblocked and unclaimed; open, claimed, blocked, closed and
out-of-scope are its states. Keep each map to a bounded destination and
prototype early: a map charted far ahead goes stale.

The map lives next to the plan it leads to: `.kitchen/plans/<slug>/map.md`,
one file per node under `nodes/`, research findings under `research/`.
The `plan` CLI keeps the books (`plan map`, `plan nodes`,
`plan node new|claim|close|out-of-scope`), so the model never works out
which nodes are open itself, and `plan map --json` is the shape other views read.
Prototypes live on `prototype/<slug>-<name>` branches that are never merged.

**Planning branch.** All planning runs on `plan/<slug>` (ADR 0001 in the
kitchen repository). There the guard blocks writes outside `.kitchen/`, the
ontology and `docs/adr/`, so "plan, don't do" does not depend on the agent
reading its own notes. After you approve, `plan publish` merges the branch
into develop with a merge commit and pushes it; agents still cannot merge or
push develop through git.

The acceptance criteria and test seams are what make the rest of the system
work: they become each slice's exit check and the reference for the drift
check.

### Plan format

Plans are HTML for you and data for the agents, from one source.

```
.kitchen/plans/<plan-id>/
  plan.json         the contract: requirements, acceptance criteria (AC-1…),
                    test seams, touched modules, risk estimate, open
                    questions; checked against a shared schema
  explanation.html  optional fragment the Planner writes: diagrams, flows,
                    options considered
  plan.html         rendered by a script from plan.json and the fragment
  approval.json     approver, date, sha256 of plan.json
```

- **Agents read `plan.json`, you read `plan.html`.** The renderer is a
  script, so the two never disagree.
- **The free part cannot change the contract.** Diagrams and explanations go
  in the fragment, and no downstream agent reads it.
- **Decision first, background last.** `plan.html` shows, top to bottom:
  open questions (any open question blocks approval), the risk estimate per
  axis, acceptance criteria, test seams, then the Planner's explanation.
- **One self-contained file.** Inline CSS, diagrams as inline SVG, no
  scripts, no external requests, so it opens offline. These are the rules of
  the Hermes html-artifacts skill, and its present template is a starting
  point for the renderer.
- **Approval covers one version.** `approval.json` holds the hash of
  `plan.json`. If the plan changes after approval, the hash no longer
  matches, the Dispatcher will not start its slices, and the plan goes back
  to Gate 1. This is the same idea as patch-id for verdicts.
- **Criterion ids are the thread through everything.** Slices list the ids
  they cover, briefs and test names carry them, the Drift checker reports per
  id, and the MR description lists them.
- **A bug uses the same folder.** The reproduction, its evidence and the
  suspected area take the place of the requirements, and one acceptance
  criterion says the reproduction no longer fails.

### Bug intake loop

```
you report a bug in your Hermes session
  → the session starts a Bug reproducer task (headless worker,
      worktree on develop)
  → Bug reproducer: follows the report, drives the app with the
      App verifier's driver CLI, captures evidence, writes one command
      that fails on the bug, notes the suspected area as a hypothesis
  → script: bug plan folder with the draft Jira ticket, renders plan.html
  → Gate 1, Plan approval: you approve the reproduction
  → script: creates the Jira ticket
  → Gate 2, Dispatch approval → implementation loop
```

The reproduction confirms the bug is on develop, not in your setup or data.
It travels with the Jira ticket and becomes the failing test the implementer
writes first. The fix is verified on the same surface as the reproduction.

If the Bug reproducer cannot reproduce the bug within its budget, it reports
what it tried and asks you for the missing details in your session; nothing
reaches Gate 1.

Why "Bug reproducer" and not "Debugger": debugging means finding the cause
and fixing it. This role stops at a confirmed reproduction, so plan approval
still decides whether and how to fix, and the implementer's failing test
comes from evidence rather than from a guess. The suspected area is marked
as a hypothesis: it feeds the risk estimate, and nobody treats it as the
diagnosis.

### Alert intake loop (next up)

A Hermes cron with `--monitor-script`: a script polls the observability stack
(Grafana Alloy, Prometheus, alerts) every tick, and the agent runs only when
a new alert appears. It decides whether the alert is a bug and, if so,
starts a Bug reproducer task, which joins the bug intake loop. Blocked on PAT
approval; the PAT should be read-only.

## Implementation loop (inner loop)

Started by dispatch approval. The Loop runner sequences every step; a model
is called only where the step says so.

```
Gate 2, Dispatch approval (slices' Jira tickets set to "ready for development")
  → Dispatcher (script): checks the approval, groups by plan, orders by
      blocking links, starts or extends the group's Loop runner
  → Loop runner (script), per slice in dependency order:
      → Coordinator (typed agent): one brief for the slice; splits it
          only when it turns out too big for one session
      → per slice:
          → Implementer (headless worker, own worktree): failing test,
              then fix
          → script: pre-commit, tests
          → App verifier (headless worker): runs the app, captures evidence
          → Code reviewer (acr local, different model family)
          → after a failure: Coordinator picks the next step: corrected
              brief, a split into smaller slices, or a question for you
      → push, open the MR
      → CI: pre-commit, tests, Code reviewer on the merging sha
      → Drift checker (typed agent): per acceptance criterion
      → MR writer (script + typed agent): fills the MR description
      → hermes send: MR ready
  → Gate 3, Merge approval: you review and merge
```

### Dispatcher

No manual grouping and no model: the Slice writer already recorded which
plan each slice belongs to and which slices block which, so the Dispatcher
only reads that data.

- **Groups come from the plan.** The dispatched slices of one approved plan
  form one slice group with one coordinator log. A bug is a group of
  one.
- **Batch, don't fan out.** Related slices share a coordinator log, so the
  bigger problem stays visible across slices. One agent per slice loses
  that thread.
- **Order comes from blocking links.** A slice starts when its blockers are
  merged.
- **Groups run in parallel unless they overlap.** When two groups' plans list
  the same touched modules, the later group waits until the earlier one is
  merged.
- **Your dispatches are the WIP limit.** The Dispatcher starts everything you
  dispatch. Its only cap is a concurrency number for compute and LiteLLM
  rate limits; groups over the cap wait in Jira priority order.
- **Approved plans only.** It checks `approval.json` against `plan.json`
  before starting a group.
- **Three levels of view.** The Dispatcher sees all dispatched slices, the
  Coordinator one group, the Implementer one slice.

### Rules

- **One coordinator log per slice group.** The Coordinator is called fresh
  at each decision point and reads the plan and the log. It never writes
  code.
- **One slice per implementer.** Every slice gets a fresh implementer; no
  window carries more than one slice.
- **Three independent checks, none by the implementer.** The App verifier
  proves it works, the Code reviewer reviews the code, the Drift checker
  compares it with the approved plan. The local Code reviewer run is a fresh
  agent; the CI run on the merging sha is the authoritative one.
- **Different model family for the Code reviewer.** A Qwen reviewer on Qwen
  code shares its blind spots. The Code reviewer runs on Qwen 3.6; the
  Implementer runs on Qwen 3.8 Flash Next or DeepSeek, chosen per slice by
  the Loop runner and recorded in the coordinator log. A DeepSeek slice gets
  a cross-family review. A Qwen slice gets a same-family review from an
  older generation, which is weaker; the review-quality loop compares miss
  rates for the two and decides whether Qwen slices need DeepSeek review or
  more DeepSeek implementation.
- **A verdict covers one patch.** The Loop runner records the sha and
  `git patch-id` each check passed on. After a rebase, an old verdict counts
  only if the patch-id still matches.
- **The implementer cannot change its own checks.** ai-code-review reads
  reviewer overlays from the target branch
  (`.gitlab/cicd/automatic-code-review/agents/`); confirm the conventions
  file and the local run do the same. MRs that touch tests, lint config,
  review config or pre-commit config get flagged in the MR description.
- **Red, then green.** The failing test is committed before the fix, so the
  history shows red then green. No tautological tests; the Code reviewer
  looks for them.
- **Budgets, enforced by the Loop runner, not by skills.** Starting values,
  to tune with review-quality data:
  - at most 3 local Code reviewer rounds per slice;
  - at most 2 CI rounds per MR;
  - a wall-clock limit and a LiteLLM spend cap per slice.
- **Stuck detector, in the Loop runner.** A slice is stuck after two rounds
  with no new diff, or when the same check fails twice. A stuck slice's Jira ticket moves
  to Blocked with a stuck report, and `hermes send` tells you. A duration is
  not a finish condition.
- **The bot cannot merge.** Protected develop branch; the bot account can
  push branches and open MRs only. Deny rules for destructive git; no
  secrets in worktrees. Jira ticket and alert text is untrusted input to an agent
  with repo access.
- **When you reject an MR.** Your comments go to the Loop runner, and the
  Coordinator turns them into a new slice. You tag the miss for the
  review-quality loop, and if it is a repeat it goes to the debt log.
- **Merge policy.** You merge every MR at this stage. Self-merge behind
  verification belongs to a later stage, earned per risk tier.

### Implementer context (non-frontier, ~260k, thinking models)

The constraint: Qwen and DeepSeek models via LiteLLM, ~260k context, and thinking models
burn context on reasoning. Size the work to fit the window instead of
fighting it.

- **Target about 100k tokens per slice.** Compaction at threshold 0.5 fires
  near 130k, so 100k leaves headroom for reasoning. Proxies the Coordinator
  can estimate: files touched, lines changed, number of modules.
- **Compaction is a signal.** Compression stays on as a backstop. If an
  implementer compacts, the slice was too big; the Loop runner logs it and
  the Coordinator splits it.
- **State on disk.** The implementer commits progress to its worktree, so a
  fresh window continues from files, not from inherited context.
- **Brief = slice intent + pointers.** File paths, named data shapes and the
  slice's success check. Never the whole plan; the coordinator log holds the
  big picture. The brief is a typed object with the fields from pstack's
  orchestrate brief: GOAL, SCOPE, CONTEXT, ACCEPTANCE (the criterion ids),
  VERIFY, TIMEBOX, FORBIDDEN, REPORT, STANDING. A brief with a missing field
  fails validation and is never sent.

### Coordinator log (memory)

The Coordinator keeps no session. The Loop runner calls it fresh at each
decision point with the approved plan and the log, and writes its typed
answer into the log. The log is its whole memory: one folder per slice
group, on the Hermes host next to the Loop runner, outside the product repo.

| File | Holds | Who writes |
| --- | --- | --- |
| `plan.md` | A link to the plan folder and the approved hash | Loop runner at group start; read-only after |
| `slices.md` | One row per slice: brief, status, result summary, evidence link, review outcome, compaction yes/no | Loop runner, from the plan's breakdown, the Coordinator's splits and each step's result |
| `decisions.md` | Append-only: decision, reason, date | Loop runner, from the Coordinator's decisions |
| `questions.md` | What is waiting on you | Loop runner; each new question is also sent with `hermes send` |
| `standing-instructions.md` | Instructions you have given more than once; pasted word for word into every brief | Coordinator proposes one when it sees you repeat an instruction; Loop runner adds it |

Rules: a decision is written to the log before the Loop runner acts on it,
and every Loop runner step is idempotent, so a crash at any point restarts
from the log. The Coordinator runs on the strongest model available, because
its job is judgement.

### Context rules

- **Fresh calls instead of long sessions.** The Coordinator, the Drift
  checker and every other typed agent start fresh on each call and read
  files. Only persistent sessions accumulate context.
- **Persistent sessions restart instead of compacting.** When a Planner
  session reaches half its window, it saves the draft `plan.json`, and a
  fresh session continues from it.
- **Summaries and evidence, not diffs.** The Coordinator reads slice
  summaries and App verifier evidence. Reading diffs is the Code reviewer's
  job.
- **Pointers over pastes.** Link files and lines; do not paste their content
  into briefs or the log.
- **One group per coordinator log.** No unrelated work in it.
- **Two failed corrections, new implementer.** The Loop runner counts. After
  two failed corrections on a slice, the Coordinator writes a corrected brief
  and the Loop runner starts a fresh implementer instead of correcting a
  third time in the same window.
- **The Drift checker gets only the plan and the MR.** It reads `plan.json`
  from disk and never sees the coordinator log.
- **Log size is a signal.** If the log no longer fits comfortably in one
  Coordinator call, the group was too big; split it at plan approval next
  time.

### Code reviewer in the loop

ai-code-review already has the local mode: `acr local <repo>` reviews the
current branch against the merge base with the target branch and writes
`results/` under the repository, with the comment in `results/comment.md`
instead of posting it. The Loop runner reads `results/findings.json` and
applies its own pass threshold (for example, no open concern), so the
threshold lives in the Loop runner's config, not in acr.

What is left:

- publish `acr` as a package, and pin the same version in CI and in the Loop
  runner;
- confirm the local run reads the same overlays and conventions from the
  target branch as CI;
- keep `results/` out of the implementer's commits (gitignored in the
  worktree);
- read the plan as review context: the approved plan is already on the
  target branch, so acr finds it from the MR's `Plan:` line and adds its
  problem, acceptance criteria and out-of-scope list to the context it
  gathers. The reviewer can then flag work outside the plan or a criterion
  with no test, and the hash shows whether the plan changed after approval.

The local run is the same full review as CI, with no lighter mode, to avoid
back-and-forth with the CI reviewer.

## Review-quality loop

Shared: it covers every team that uses ai-code-review, including teams that
develop mostly by hand. A scheduled pipeline in the ai-code-review project
runs it weekly. Most of the data already exists: ai-code-review keeps a
ledger of every finding in its review comment, where a resolved finding has
been checked against the code and a dismissal must cite a real reply. The
GitLab threads and the feedback form fill in the rest. The gap is running it
as a loop.

```
weekly (scheduled pipeline)
  → for each merged MR, read the final ledger and classify every finding:
      fixed        ledger status resolved
      dismissed    ledger status dismissed; the reply says not worth fixing
      contradicted ledger status dismissed; the reply says the finding is
                   wrong (one typed call over the reply text)
  → add feedback-form answers and misses you tagged at merge approval
  → add reverts
  → report per team, per project, per rule, per risk tier
```

What it produces:

- **Precision**: fixed findings divided by all findings, plus dismiss and
  contradict rates. Clusters of dismissed or contradicted findings become
  changes to the Code reviewer's rules, proven on recorded cases with
  `acr eval replay` before they ship.
- **Miss rate**: problems you found at merge approval that the Code reviewer
  did not. Repeats go to the debt log.
- **Revert rate** and **spend per merged MR** (LiteLLM spend tags per
  slice).
- **Evidence for sampled review.** Starting test for the low tier, borrowed
  from Pulumi's gates: over the last 20 low-tier MRs, no major miss, under
  10% of findings overridden by you, no revert. Then review a sample of
  low-tier MRs and audit the first ones closely. High-tier MRs keep full
  review.

## Guardrail loop

When agents keep making the same mistake, change the codebase so the mistake
cannot happen, instead of correcting each agent. One loop with several
inputs, one log, and fixes applied at the highest layer that works. It is the
quietest loop and the most important one: every guardrail constrains every
future implementer, which is what makes sampled review safe.

Inputs:

- **Known banned patterns.** These are exact and machine-checkable, so they
  become lint rules straight away, with a ratchet baseline: no new hits are
  allowed, and the count of old hits only goes down. They do not go to the
  debt log; the lint rule is the fix ("stop the bleeding first").
- **Debt scanner.** A nightly scheduled pipeline per project. A script picks
  hot spots from git log, a typed agent reads them with read-only tools and
  returns typed findings for debt that needs judgement (foot-guns,
  performance smells, patterns nobody has named yet), and a script
  fingerprints them and writes the inbox. It fixes nothing. Candidate: reuse
  ai-code-review's reviewer, validate and verify stages over hot-spot files
  instead of a diff.
- **Misses at merge approval and repeated Code reviewer findings** (from
  the review-quality loop).
- **Drift-check findings.**
- **Reverts.**
- **Transcript miner.** A weekly Hermes cron. A script pulls candidate
  corrections from the Hermes session store (places you corrected the agent
  or had to step in), and a typed agent classifies each one by layer and
  routes the lesson. You already do this by hand (the markdown-fence correction became
  USER.md and skill rules).

```
inputs
  → debt log (GitLab issues in the project)
      inbox issue: unclassified findings
      one tracker per known debt class
  → Debt triager, every few days: read the inbox, group entries with the
      same root cause, promote a group to a tracker
  → per class, decide whether to fix now
  → fix at the highest layer: architecture → types / lint / CI check → test
      → convention / skill / docs (prose last)
  → one guardrail MR through the implementation loop and merge approval;
      the log entries are its justification
```

Rules:

- **Tag every failure with its layer.** Each debt log entry and each
  Transcript miner finding carries one scoped label for the discipline it
  belongs to (`layer::prompt`, `layer::context`, `layer::tools`,
  `layer::memory`, `layer::loop`, `layer::harness`, `layer::validation`,
  `layer::graph`, `layer::orchestration`, `layer::ontology`), chosen by
  symptom as in the AI Engineering Disciplines deck: right content in the
  wrong format is prompt; a made-up fact it should have known is context;
  the wrong tool or a misused one is tools; asking again every session is
  memory; running forever or quitting early is loop; doing something it
  should not have been able to do is harness; a bad result reaching you
  unnoticed is validation; one step juggling too many jobs is graph; agents
  undoing each other's work is orchestration; two parts using one word for
  different things is ontology. The label says which file the fix belongs
  in, and a cluster on one label shows which layer is weakest.
- **The inbox matters most.** Trackers per known class can only sort what you
  already know about. The point of logging before fixing is to notice that
  several different-looking findings share one root cause, often one layer
  up from where they appear. That only happens if unclassified findings have
  somewhere to go.
- **Every new check must fail on a real past instance.** Otherwise there is
  no proof it catches anything.
- **Old hits get a codemod or the ratchet**, not one patch per hit.
- **Tracker hygiene, by script.** The tracker description holds the current
  hit table, regenerated on each scan; comments are only for new hits. A
  hit's fingerprint is pattern + file + normalised snippet hash, so it
  survives line shifts. Links are permalinks at the scanned sha.
- **GitLab issues, not Jira.** Jira is for product work (features and bugs
  that become MRs and involve the product team). The debt log is a dev-only
  buffer for guardrail changes that never involve the product team.

## Future vision (not built yet)

### Merge queue

Now: you merge at merge approval, in dependency order. Your merge order is
the serialiser, and GitLab MR dependencies enforce it where needed. A slice
waits until its blockers are merged.

Later, once at least one risk tier is in sampled review: the Loop runner
lands verified MRs of that tier itself, in dependency order, bottom-up, and
only the contiguous verified run. Stacked MRs (a slice building on its
blocker's open branch, with the patch-id rule deciding which verdicts survive
the rebase) come with it, so dependent slices stop waiting for your merges.
Merge ordering only matters once agents merge.

### Other future loops

- **Alert intake loop.** See intake loops; next up.
- **Process-health sweep.** Scheduled check of process health: failed jobs,
  stale Jira tickets, drift from the CI/CD standard. A Hermes cron with
  `--monitor-script`, so the agent runs only when something changed. A
  sibling of the guardrail loop that watches the process, not the code. The
  jira-daily-brief cron is a partial version. CI failures belong here.
- **Hill-climbing loop.** Pick one measurable target (a metric, route-opt
  performance) and let an agent iterate against a rubric until it stops
  improving. It improves something that exists rather than producing new
  work.
- **Slack/email intake loop.** Agents watch Slack and email, triage, and feed
  intake. Last to build: an outer loop only multiplies bad MRs until the
  implementation loop is trusted.
- **Post-merge sampling loop.** The exit of this stage. After merge, read the
  commit history, revert or fix, and add the missing guardrail. Starts with
  the low risk tier when the review-quality test passes.

## Build order

Foundations first, because they need no project-specific verifier and every
later piece stands on them. Then the first project, ai-code-review, from
verification outward. Adapters for Jira, Confluence, Grafana and GitLab
already exist and are not listed.

**Foundations (shared, in the `kitchen` repository)**

1. `kitchen` repository and package: the workflow contract template;
   `kitchen init` writing `AGENTS.md`, `.agents/skills/` and `KITCHEN.md`
   into a project; gitflow skill; `kitchen.guards` with the Hermes hook and
   the OpenCode plugin; `wt` worktree CLI; pre-commit and test
   templates per language. `kitchen setup` does the chef-tier wiring
   (external skill directory for Hermes, skill links for OpenCode, hook and
   plugin entries, tokens) and `kitchen doctor` checks it, with `--project` for a
   checkout. `kitchen init` also writes the empty `docs/ontology.md` and the
   `ontology` key, and `doctor --project` checks both. Step 1 is done when a
   second person can onboard from the written steps alone.
2. Planning skills, adapted from Matt Pocock's and keeping his names:
   `grilling`, `domain-modeling` (writes the ontology and ADRs in
   `docs/adr/`), `grill-with-docs` (the two together) and `to-spec`
   (writes `plan.json`). The `plan` CLI comes with them: `init`,
   `validate` (criteria tied to test seams, risk scored, map labels,
   ontology words, no file paths in decisions), `render` (`plan.html`),
   `approve` (people only, recording the hash of `plan.json`) and `status`.
3. `pathfinder`, adapted from Matt Pocock's, with the `research` and
   `prototype` skills it schedules: a map of path nodes for efforts
   bigger than one session, handing off to `to-spec` when it clears.
   `plan map --json` is the stable shape every view reads. Then a map view in
   each TUI, installed by `kitchen setup` over one shared core: a Hermes
   widget (`$HERMES_HOME/tui-widgets/`) in the right pane and an OpenCode TUI
   plugin (listed in `tui.json`) in the session sidebar. In both, the graph
   opens a path node's card on click (type, state, blockers, question and
   answer), and a `/map` overlay drives the same view from the keyboard. The
   same views later carry Loop runner status, questions waiting on you and
   plans waiting for approval.
4. explain-work skill and `explain` (built first, since it is what the
   person reads before anything else): a click-through deck, one offline
   HTML file, rendered from `explain.json`. Claim and contrast written from
   the plan (`plan_ref`, position in it), the change lit in steps on the
   project's canonical map (`architecture_map` in `KITCHEN.md`, Mermaid or
   draw.io), the changed flow, data shapes, the file tree, code stops with
   a why per focus, evidence, at most three decisions, scope and blast
   radius with GitNexus impact, and one question for the reviewer. Local
   only. MR-create is its own step: the MR description template (Door,
   Blast radius, Risk score, Acceptance criteria, Evidence); bot cannot
   merge; confirm the Code reviewer reads its config from the target
   branch.
5. Tech-debt scan as the first cron: nightly, per repo, appends to the debt
   inbox, fixes nothing. It proves the cron, `--workdir` and buffer pattern
   on something with no blast radius.
6. Review-quality loop as a weekly cron over ai-code-review job artifacts,
   ledgers and the feedback form.
7. Jira planning: an approved plan's slices to Jira tickets with blocking links; Jira
   maintenance as a weekly proposal-only cron.

**First project: ai-code-review**

8. `verify-acr`: run `acr local` against one golden MR fixture and assert
   the output shape and stable ledger ids. Separate from the review-quality
   loop, which measures quality; this one proves the tool still works.
9. Worker interface with the plain subprocess backend first: brief in,
   report file out, one hand-written slice, `wt new` plus `hermes -z` or
   `opencode run`. Then the kanban backend and its spike: worktree per card,
   `--max-runtime`, failure limit, idempotency key, `hermes pause`.
10. Loop runner and Dispatcher end to end on real slices, with the
    Coordinator as a typed agent, the coordinator log and budgets. Dispatcher
    trigger is a cron polling Jira with `--monitor-script`. Calibrate slice
    size.
11. App verifier generator (shared) and the first per-project verifier for a
    second project with a real UI or API. Wire it into the Bug reproducer and
    the slice exit check.

**Then**

12. Guardrail loop: known patterns to lint with ratchets, debt inbox
    triage, Transcript miner.
13. Confluence drift loop.
14. Alert intake loop from Grafana, read-only token.
15. Merge queue, once sampled review has started on one tier.

## Skill matches

These are ideas, not imports. Each one gets rewritten into our own templates
and roles: a skill is only words, so take what fits and rewrite the rest
(Michelin "Skills philosophy: your own knives"). The table names the idea
each skill contributes, whatever harness or forge it was written for.

Read: mattpocock/skills at `49dd158` (9 Oct 2026); cursor/plugins pstack at
`f713f14` (v0.15.25); poteto/brainmaxxing at `ec4d8e4`;
poteto/verification-skill-example at `d5abe70`. Paths are relative to
Pocock's `skills/`, pstack's `pstack/` and brainmaxxing's `.agents/skills/`.

### Per role and loop

| Ours | Matt Pocock | poteto / pstack | Idea to take |
| --- | --- | --- | --- |
| Planner | `engineering/grill-with-docs` (calls `productivity/grilling`, `engineering/domain-modeling`); `engineering/to-spec` (test seams, "highest seam possible") | `skills/poteto-mode/playbooks/multi-phase-plan.md`; `skills/architect`; `playbooks/prototype.md` | pathfinder schedules grilling, research and prototype, then hands off to to-spec. Add an acceptance-criteria section and the risk estimate; to-spec has neither |
| Plan format (`plan.html`) | `engineering/improve-codebase-architecture` writes its report as one HTML file with diagrams, outside the repo; `productivity/teach` writes lessons as self-contained HTML | `skills/poteto-mode/scripts/check-plan.mjs`: a script rejects a plan missing required blocks (Depends on, Files, Verify unit/live/perf, Review gate, Merge) | Render `plan.html` from data; check-plan's required blocks as the starting point for the `plan.json` schema |
| Plan approval | grilling: "Do not act on it until the user confirms" | multi-phase-plan stops until the operator says go | Borrow the stop; add an approval record |
| Slice writer | `engineering/to-tickets`: vertical slices "sized to fit in a single fresh context window", blocking edges, acceptance criteria per ticket | `playbooks/orchestrate.md` § The brief | to-tickets into kitchen's `to-slices`, minus its automatic `ready-for-agent` label. pstack brief fields as the typed brief |
| Bug reproducer, bug intake loop | `engineering/triage`: issue states, reproduce, agent brief, `.out-of-scope/` memory of past rejections; `engineering/diagnosing-bugs` Phase 1: one command that goes red on the bug | `automations/benny`: triage-issue-reports, then reproduce-and-fix-issues waits for the triage marker and reproduces twice on the real UI | benny's two-step marker flow, stopping after the reproduction for plan approval (benny itself goes on to a fix after a 10-minute rejection window). diagnosing-bugs Phase 1 for the red command, with the fix left to the implementer |
| App verifier | — | `skills/create-verification-skill`, `skills/maintain-verification-skill`, verify-atlas example | pstack generator as the shared App verifier generator; daily upkeep |
| Dispatcher, Loop runner | `engineering/implement-spec` (ready frontier, worktrees, context pointers) | noodle: a Go loop advances stages with no LLM between them ("LLM judgment / Go mechanics split"); `skills/poteto-mode/scripts/orch/orch.ts`: a store CLI with frontier, verdicts, open gates, standing lines and inbox | noodle's split is the Loop runner's design; orch.ts's store as the model for the coordinator log; implement-spec's frontier as the Dispatcher's ready set |
| Coordinator | `in-progress/chief-of-staff` | `orchestrate.md`: coordinator "never authors or edits code", on-disk store, retries by failure mode, abandons a unit after two retries; `session-pickup.md`, `pause-safely.md` | pstack orchestrate's judgement calls, made as fresh typed calls; its retry-by-failure-mode as the Coordinator's after-failure choices |
| Implementer | `engineering/tdd`: red before green, one seam per cycle, tests only at agreed seams | `agents/poteto-agent.md`; `bug-fix.md` step 5 | Pocock tdd, with seams taken from the approved plan instead of asking the user |
| Code reviewer | `engineering/code-review` Standards axis, with a 12-smell baseline | `skills/interrogate` rubric; `poteto-mode/references/bugbot-triage.md` | Keep ai-code-review. Borrow the smell baseline into its rules; bugbot-triage for how the implementer handles findings |
| Drift checker | `engineering/code-review` Spec axis: missing or partial requirements, scope creep, wrong implementation, quoting the spec line | No dedicated skill; brainmaxxing `review` checks scope only | Pocock's Spec axis pointed at `plan.json`, per criterion id, on every MR |
| MR writer, Risk scorer | `engineering/pr`: Evidence, Door, Blast Radius | `playbooks/opening-a-pr.md`; `skills/blast-radius` (proves the safety claim by running code) | Pocock pr plus the Risk score and the guard-file flag; blast-radius for the proof |
| Debt scanner | `engineering/improve-codebase-architecture` (hot spots from git log) | `agents/comment-sicko.md` (read-only reporter); `architect/references/design-red-flags.md` | comment-sicko's read-only reporter stance; design-red-flags as the first debt classes; git-log hot spots to decide where to scan first |
| Transcript miner | `engineering/retro` (one session at a time) | brainmaxxing `ruminate` (past transcripts in batches, frequency filter, quotes you); pstack `reflect` | ruminate's batches across many sessions with a frequency filter, plus retro's categories for routing each lesson |
| Debt triager | retro's routing (mechanical to lint or CI, judgement to coding standards) | `skills/correct`: a class after two occurrences, fix order, proof on a past mistake, rule-to-enforcer table, exceptions need reason, expiry and approval | pstack correct, fed by the debt log; its fixes go through the implementation loop, not straight in |
| Review-quality loop | None | None. `bugbot-triage.md` learned-pattern format (Skip when, Do not skip when, confidence); `playbooks/eval.md` | Build it. Use the bugbot-triage format for dismissed and contradicted clusters, eval.md for blinded tests of Code reviewer rule changes |
| Implementation loop | implement-spec; `ask-matt/PHASE-BOUNDARIES.md` | `autopilot-stack.md` (the operator lands the stack); `shipping.md` (verdict from an agent that did not write the code, patch-id); `babysit.md` (conflicts, threads, CI, one retry) | autopilot-stack is this stage's playbook: owners build, a non-author verifies, the operator lands |
| Context rules | PHASE-BOUNDARIES: Continue, /clear, /handoff, subagent, /compact last; ~150k smart zone | `principle-guard-the-context-window`; orchestrate: "Never resume-chain a brief. Respawn fresh" | Both feed the context rules |
| Coordinator log | `productivity/handoff` (pointers, not copies; temp dir only) | `show-me-your-work` (append-only decision log); `session-pickup`; `recall`; brainmaxxing hooks | show-me-your-work + session-pickup shape the coordinator log |
| Merge queue (future) | implement-spec frontier + merger | orchestrate § Stack safety; shipping lands the contiguous verified run bottom-up | Stack safety and bottom-up landing of the contiguous verified run |
| Hill-climbing loop (future) | None | `playbooks/hillclimb.md`; `skills/benchmark-checklist` | Frozen harness; one change, one measurement, keep or revert; stop at target plus a minimum number of attempts |
| Process-health sweep (future) | triage "show what needs attention" | None | triage's oldest-first attention list, widened to failed jobs and stale Jira tickets |
| Alert and Slack/email intake loops (future) | `in-progress/loop-me`: designs a loop as Trigger, Checkpoint, Push right, Brief | benny (Slack only); `why`'s Datadog and Sentry source guides | loop-me to design them |
| Post-merge sampling loop (future) | pr's Door | `show-me-your-work` audit ("auditing decisions, not re-reading the whole night", ends with an Attention section) | show-me-your-work as your morning audit |

### pstack principles worth loading into role skills

- `principle-prove-it-works`: check the real artifact, never a report of it
  (App verifier, Drift checker).
- `principle-build-the-lever`: do the first unit by hand, then build the
  tool and diff it against the hand-done unit (App verifier scenarios, Loop
  runner steps).
- `principle-sequence-verifiable-units`: every unit ends in a check, failing
  test first (Slice writer, Implementer).
- `principle-test-behavior-not-implementation`: a test must fail when the
  behaviour breaks and survive an internals change (test seams).
- `principle-fix-root-causes`: check for the pattern, not only the instance
  (bug intake loop).
- `principle-encode-lessons-in-structure`: "The instruction is the symptom"
  (Debt triager).
- `principle-separate-before-serializing-shared-state`: one writer per file
  or branch (coordinator log, worktrees).
- `principle-make-operations-idempotent`: a rerun after a crash ends in the
  same state (Dispatcher, Loop runner).
- `principle-guard-the-context-window` (context rules).
- `principle-attack-the-premise`: after two failed fixes on one premise,
  test the premise (stuck detector).
- `principle-explain-the-number` (review-quality loop).

### Ideas that clash with our model

Worth knowing when rewriting, because the source ideas assume fewer human
gates than we keep:

- to-tickets and to-spec mark work ready on their own; for us readiness is
  dispatch approval.
- benny moves from reproduction to fix on its own; for us the reproduction
  waits for plan approval.
- `principle-never-block-on-the-human` holds only for reversible work
  between gates.
- pstack's tdd is softer than our red-first rule ("Prefer no new test over a
  bad test").
- pstack's orchestrate runs the coordinator as one long session; here the
  Loop runner holds the sequence and the Coordinator is a fresh typed call
  per decision.

### Thin inspiration (mostly ours to design)

Neither library has these, but each has a seed:

| Ours | Seed |
| --- | --- |
| Review-quality loop | bugbot-triage's learned patterns with confidence; eval.md's blinded judge; `principle-explain-the-number` |
| Risk score | Pocock pr's Door and Blast Radius; pstack blast-radius proving the safety claim by running code |
| Debt log | Pocock triage's `.out-of-scope/` memory of past rejections, so repeats are recognised |
| Gates as ticket states | Pocock triage's states (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix) |
| Sampled review by tier | show-me-your-work's audit; orchestrate's retro watcher for reverts |
| Alert intake loop | `runtime-forensics.md`; why's Datadog and Sentry source guides; loop-me to design the trigger |
| Budgets | orchestrate's TIMEBOX and "stop spawning at ~70% of budget"; brainmaxxing `cost-aware-delegation`; noodle's "failed 2+ times, deschedule or split" |

### Also worth adopting

- Pocock `misc/git-guardrails-claude-code`: a pre-tool hook that blocks
  `git push`, `reset --hard`, `clean -f` and `branch -D`; fits the
  implementer's deny rules.
- Pocock `productivity/writing-for-agents`: the guide to use when writing
  each role's skill.
- Pocock `engineering/wizard`: a generated script that walks a human through
  steps only they can do (secrets, PATs, dashboards).
- brainmaxxing hooks: SessionStart injects the memory index and PostToolUse
  rebuilds it, so memory upkeep costs no model calls.

## Decisions taken

- Two harnesses are supported: Hermes and OpenCode. Claude Code is not a
  target; the kitchen writes nothing for it.
- The harness is replaceable. Nothing in the chain or restaurant tiers
  depends on Hermes; harness-specific wiring lives in the chef tier behind
  thin adapters (hooks, cron rendering, worker backend).
- Three tiers: chain (`kitchen` repository and package), restaurant (each
  project repo), chef (the harness home). Procedures are copied into
  projects and versioned; code is pinned.
- Headless workers run behind one interface with pluggable backends. The
  plain subprocess backend comes first; Hermes kanban is the backend used at
  scale and the spike in the build order confirms its mechanics.
- The Dispatcher trigger is a cron polling Jira with a monitor script, so
  the agent runs only when a Jira ticket changes state. A Jira webhook can
  replace the poll later without changing the Dispatcher.
- Jobs whose output belongs to a team run as GitLab scheduled pipelines, not
  in anyone's harness.
- The debt log lives in GitLab issues, not Jira.
- Self-improvement runs at two speeds: the harness learns freely in the chef
  tier; shared rules change only by promotion through an MR. Memory and
  Honcho stay personal; facts about a repo live in that repo.
- The Planner has three entry points: grill-with-docs then to-spec for one
  session, pathfinder then to-spec for multi-session efforts, to-spec alone
  when the deciding is done. All write the same `plan.json`; the Jira loop
  takes it from there.
- Identities: a person's own token for local work, one shared bot for CI
  only. No agent merges.
- Vocabulary has two levels: the chain ontology for how we work, a project
  ontology (`docs/ontology.md`) for the domain. No company-wide domain
  ontology; shared terms are referenced, not copied. Markdown, not a
  database.
- Every guardrail-loop finding is tagged with the layer it belongs to, so
  fixes land in the right file and the weakest layer shows up in counts.
- Kitchen work products live under one `.kitchen/` folder at the project
  root, so the root stays uncrowded: `.kitchen/plans/<ticket>/` and
  `.kitchen/explain/<ticket>/`. They are committed, so a plan and its
  explanation travel with the branch; only rendered output (`plan.html`,
  `explain/*/out/`) is ignored, by `.kitchen/.gitignore`, which `kitchen
  init` and `explain init` write.
- The `kitchen` repository stays local for now; no remote until it is
  shared. Step 1 is accepted: onboarding from the README worked on a clean
  harness home.
- Models: Code reviewer on Qwen 3.6, Implementer on a mix of Qwen 3.8 Flash
  Next and DeepSeek, per slice. Review-quality data decides the mix.
- The planning skills keep Matt Pocock's names (grilling, domain-modeling,
  grill-with-docs, to-spec) and are rewritten for the kitchen, with his MIT
  notice shipped alongside. Acceptance criteria replace user stories; one
  plan per idea, cut into slices by `to-slices`; ADRs follow his three-condition test.
- Onboarding is a product of the chain: `kitchen setup` and `kitchen doctor`
  ship in build order step 1, and step 1 is accepted only when a second
  person can onboard unaided.

## Open questions

- Coordinator workspace on the Hermes host: confirm it is backed up.
- Starting thresholds for budgets and the sampled-review test, to tune with
  review-quality data.
- When the Debt triager becomes an agent instead of you.
