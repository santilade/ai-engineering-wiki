# Kitchen Factory: High-Level Decisions

Date: 2026-12-06. Status: proof of concept. No decision here is final.

This file records the decisions from the design conversation. It is not a wiki page.

## Identity

- Name: kitchen.
- Form: Python package with one `kitchen` binary and subcommands. Output is JSON.
- Version: new major version of the existing kitchen. Compatibility with the earlier version is not necessary; treat it as a new repository.
- Scope rule: everything that must survive a change of orchestrator is part of kitchen. Everything specific to Orca stays outside kitchen.

## Orchestrator

- Orca (stablyai) is the orchestrator. Its orchestration is experimental and can be replaced by a custom solution.
- Runs are local, in git worktrees. A remote Orca server in a sandbox is a possible later step.
- Orca has native Jira support (saved connections, issue linked to a worktree, `orca jira` CLI). It has no kanban that syncs to Jira. The Jira board is the board. Kitchen sets the Jira status itself.

## Harnesses

- Supported: Claude Code, Hermes, OpenCode.
- The user chooses the harness for each run. No harness is mandatory. Kitchen must be compatible with all three.
- Skills are harness-neutral (plain `SKILL.md`, no harness-specific features).
- Kitchen install configures skills and MCP servers only for the harnesses that are present.
- The user decides which models can see the code. Kitchen sets no limit.

## Layers

1. Project repository: lint, tests, OpenSpec, instruction files.
2. Inner loop: one change, from spec to merged merge request.
3. Outer loop: triggers that start inner loops without a human.

## Loop anatomy

- A loop is a CLI or script for the deterministic parts, plus a skill that tells the agent how to use it.
- The agent decides what to do. Code does the repetitive details. The agent does not build API calls.
- Shared skills, connectors and CLIs are usable from any session. Loops are automations on top of them.
- Each step of a loop can also be done by hand.

## Connectors

| Connector | Agent side | Script side | Skills |
|---|---|---|---|
| git | CLI | CLI | kitchen |
| GitLab | `glab` | `glab` or REST | kitchen |
| Jira | `mcp-atlassian` | `atlassian-python-api` | kitchen |
| Confluence | `mcp-atlassian` | `atlassian-python-api` | kitchen |
| Grafana | Grafana MCP | REST client | kitchen (thin) and vendor skills |

- MCP is the default for agent-side steps. An MCP belongs to the harness session, so scripts cannot call it. Scripts call REST directly through client modules in the kitchen package.
- Jira and Confluence are self-hosted, with personal access tokens enabled. Atlassian's own tools (TWG CLI, Remote MCP, `acli`) are for Cloud, so they are not used.
- `mcp-atlassian` (sooperset) is already in use in Hermes and OpenCode. The Hermes configuration has `JIRA_URL` only; the owner will add `CONFLUENCE_URL`.
- `mcp-atlassian` starts in read-only mode with a limited tool set until permissions are defined.
- Grafana vendor skills from `grafana/skills`: `loki`, `prometheus`, `tempo`, `promql`, `dashboarding`, `alerting-irm`. Kitchen declares them as pinned dependencies and does not copy them.

## Skills are practice, not tool manuals

- MCP tools are verbs (create issue, add link, update page). They carry no opinion on quality.
- Kitchen skills carry the practice: how to write a ticket, how to link tickets, where a page goes, how to document well.
- Rules that a script can check go in code (for example a ticket lint command). Rules that need judgement stay in the skill, with examples.
- Templates are files in the skill folder, loaded only when needed.
- Company documentation covers hierarchy and statuses but few practice rules. Kitchen defines defaults for the gaps (ticket template, link types, Definition of Ready and Done, labels). These are kitchen POC choices, not company policy. See `2026-12-06 Confluence Ticket Conventions Report.md`.

## Work model

- Jira is the queue and the status. The OpenSpec change in the repository is the behavior contract.
- Ticket hierarchy: Initiative, Epic, Story, Sub-task. Task is not used.
- One Story is one OpenSpec change and one merge request. Sub-tasks are the OpenSpec tasks inside that change.
- Commit format: Conventional Commits with the Jira key as scope, for example `feat(KEY-123): add route cache`.
- Branch format (documented company rule): `feature/<jira-key>-<short-desc>`, `bugfix/<jira-key>-<short-desc>`.
- The Jira key goes in the merge request title, which links the merge request to the ticket.

## Thinking skills and OpenSpec scope

- Grilling and wayfinding are included from the start. They are manual skills, not automated loops.
- `grill-with-docs` is the default in repositories. `grill-me` is for topics outside a repository.
- Skills are not bound to a ticket level. Wayfinder can run on a Story, and grilling can run on an Epic. The one fixed rule is: one Story is one OpenSpec change and one merge request.
- OpenSpec replaces Pocock's `to-spec` and `to-tickets`.
- OpenSpec covers the contract and its lifecycle (`propose`, `apply`, `verify`, `sync`, `archive`, and a CLI with JSON state). It does not cover the development method, proof by running, git, tickets or merge requests. Kitchen covers those.
- OpenSpec is the only router skill. No second router is installed.

## Where context lives: draft local, publish on approval

| Activity | Lives in | Published to |
|---|---|---|
| `grill-me` | session context only | nothing |
| `grill-with-docs` | local files | Jira tickets that carry the decisions, after approval |
| `wayfinder` | local files | Jira, after approval |
| spec (OpenSpec change) | repository, committed | merge request |

- Nothing reaches Jira before the human approves it.
- Wayfinder runs on a local markdown tracker, which the Pocock skill pack supports by configuration.
- Publishing to Jira is a deterministic script (working name `kitchen jira publish`). It creates the tickets and links from the approved local files.
- The Jira ticket holds what, why and the decisions. The OpenSpec change holds the behavior contract and links to the Story; it does not copy the ticket.
- After publishing, the local draft is history, not a source. It moves to an archive folder in the state directory.
- Local drafts live in a kitchen state directory outside the repository (for example `~/.kitchen/<repo>/`). They do not live in a worktree, because cleanup deletes it, and team repositories need no ignore entry.
- The glossary is local too. It can move to the repository later if it proves useful.

## Order of ticket and spec

1. Grilling or wayfinder, local.
2. The human approves. The Story is published to Jira.
3. The Story waits in the backlog with no spec.
4. Work starts: branch, then OpenSpec `propose`. The spec is written from the ticket.
5. The human approves the spec.
6. Implementation, in the same branch.
7. One merge request with the spec delta and the code together.

- The ticket comes first. The spec is the first step when work on the ticket starts, and a gate before any code.
- Reasons: a delta spec goes stale when its base changes; a spec needs a branch; tickets must stay cheap.
- A Story is ready when it has what, why, decisions and acceptance criteria, so that `propose` asks no new questions. If `propose` finds an open question, the Story goes back to grilling.
- Spec gate in practice: open the merge request as a draft with the spec only. `ai-code-review` skips draft merge requests.
- Exception, for rare use: a large or risky Epic can have a spec-only change that merges before the code Stories.

## Review

- Review is not a kitchen agent. The `ai-code-review` project does it as the last CI stage and posts one merge request comment.
- The inner loop must handle that comment: fix or dismiss each finding, then re-request the review.
- `ai-code-review` skips draft merge requests and merge requests that target `main` or `release`. The team uses gitflow, so kitchen merge requests target `develop`. The target branch is a setting for each repository, because some company repositories are trunk-based on `main`. The onboard loop warns when the target branch is one that `ai-code-review` skips.

## Versions

- First version: the complete inner loop, the onboard loop, the manual thinking skills (grilling, wayfinder) and the connector skills that the inner loop needs (`git`, `gitlab`, `jira`).
- Second version: outer loops, one at a time.

## Inner loop

Steps: spec, implement, verify, push, mr, close. Gates are not defined yet.

- The `mr` loop of the earlier kitchen is ported almost whole: the `mr` CLI over the GitLab REST API (`check`, `push`, `create`, `status`, `wait`, `logs`, `reply`, `resolve`, `rerequest`, `retry`, `ready`), the `address-review` skill, the budgets (3 review rounds, 2 CI-fix rounds), the stuck rules and the hand-off report.
- The loop makes sure that CI and the AI review pass before it asks the human for a review. `mr ready` adds the human as reviewer only then.
- Changes from the earlier version: commit subject `feat(KEY-123): ...`; the description is written from the OpenSpec change; no stacked slices; Jira status is set by script at fixed points; waits are harness-neutral.
- The branch merges `develop` in. It never rebases and never force-pushes.
- Two different "ready" moments: the merge request is a draft while it holds only the spec. After the spec approval and the implementation, it leaves draft with the bot as the only reviewer. After the bot passes, the human is added.
- OpenSpec `sync` and `archive` are file changes in the branch. They are the last commit before the bot's final round, so `develop` gets specs equal to behavior at merge.
- Each step runs in a fresh session. State is in files: OpenSpec `tasks.md` in the branch, review rounds on GitLab, status in Jira, and the remaining run state in `~/.kitchen/<repo>/<KEY>/`.
- Reused skills: OpenSpec `propose`, `apply`, `verify`; Pocock `tdd` (one test for each spec scenario, tests only at those seams) and `diagnosing-bugs` (when a gate fails twice on the same cause).

### Starting point

From old kitchen, `gitflow` stays in the starting set and `worktree` does not (decided on 2026-12-07).

The inner loop is not designed further on paper. The first version adapts existing skills, and real sessions show what to change.

| Source | Skills |
|---|---|
| OpenSpec | `propose`, `apply`, `verify`, `sync`, `archive` |
| Matt Pocock Skills | `grill-me`, `grill-with-docs`, `grilling`, `domain-modeling`, `wayfinder`, `tdd`, `diagnosing-bugs` |
| Earlier kitchen | `mr` CLI and `mr-loop`, `address-review`, `gitflow`, `architecture-explain`, Grafana skills |
| HumanLayer | `show-me` |
| Grafana | `loki`, `prometheus`, `tempo`, `promql`, `dashboarding`, `alerting-irm` |

## Review philosophy

Human review is the bottleneck. The aim is to reduce it to overview and supervision, not to remove it.

| Question | Answered by |
|---|---|
| Is the code correct? | pre-commit, lint, types, tests, AI review in CI |
| Is the function correct? | spec approved at the start, checked against the code at the end |
| Is the solution understandable? | merge request description (problem, solution) plus an explanation of architecture, data flow and solution idea |
| Is the design good, and is the risk acceptable? | the human, with the material above |

- Merge request description has four sections only: Problem, Solution, Evidence, Merge danger (Door and Blast radius). Text only; no diagrams or other visuals. Acceptance criteria stay in the Jira Story and the spec, not in the description.
- Explanation is a local skill on demand, not a step of the loop. When a solution is hard to understand, the human asks the local agent: it pulls the branch, generates an HTML page and renders it locally. Nothing is added to the merge request.
- The `architecture-explain` skill of the earlier kitchen is ported: an interactive page with flows on the project's own diagram, files touched and voice-over. Its voice-over uses the reading voice of the device, from inside the HTML page.
- The `explain-work` skill of the earlier kitchen is not ported. Dex Horthy's `show-me` skill (`humanlayer/skills`) replaces it as a vendor skill: compact visual forms (call stacks, file layouts, types and signatures, diagrams, diff syntax, HTML explainers) for one change or one topic. It is also usable before code, at the spec approval.

## Triggers and gates

- Triggers: manual only for now. The Orca scheduler is a possible later step.
- Human gates: the human approves the spec and merges the merge request. All other steps can run unattended.

## Onboard loop

- The onboard loop only shows the gaps between a repository and the kitchen baseline. It changes nothing. The user decides what to do with the report: tickets, merge requests, or nothing.
- A script detects what exists; it does not ask what it can read.

Baseline for a Python repository:

| Item | Source idea |
|---|---|
| One check command with tiers: fast, task, full | Addy Osmani, Orca |
| Strict lint, with messages that name the fix | poteto, Dex Horthy |
| Anti-slop rules for Python (candidate: the AST-grep rules of SlopCodeBench) | Dex Horthy |
| Type check | poteto |
| Import-boundary rules | poteto |
| Tests that the agent can run; an application that the agent can start | Dex Horthy |
| The same checks in pre-commit and in CI | Matt Pocock |
| Floor rules, plus a ratchet for violations that exist already | Addy Osmani |
| Secret scan | Addy Osmani |
| Code comment rules | poteto |
| Short instruction file (under 200 lines), with no rule that a check can enforce | several |
| OpenSpec initialized, with project context in `openspec/config.yaml` | decided |
| `ai-code-review` in CI, with a warning when the target branch is one it skips | decided |

- Anti-slop rule set for Python: the AST-grep rules of SlopCodeBench, with a ratchet (no new hits; existing hits stay on a list). Its two measures (rule hits per 1,000 lines plus clones; share of complexity in functions with cyclomatic complexity above 10) give the onboard report a slop score. The repository has the MIT license (checked on 2026-12-07).
- Code comment rule: almost all comments are banned in product code, after poteto. Docstrings on public interfaces stay. A script checks new comment lines in the diff.

### Tools per baseline item

Decided on 2026-12-07. Onboard checks the capability, not the brand: an equivalent tool that is already in the repository counts as present.

| Item | Default tool |
|---|---|
| One check command with tiers | A `check` entry in the project (Makefile, justfile or `pyproject.toml` scripts) with `fast`, `task`, `full` |
| Lint and format | Ruff, strict rule set |
| Anti-slop rules | ast-grep with the SlopCodeBench rules |
| Complexity share | Ruff rule `C901` at threshold 10, or radon |
| Type check | mypy in strict mode (pyright counts as equivalent) |
| Import boundaries | import-linter |
| Tests | pytest, with pytest-cov |
| Application start | A documented start command that the check can run |
| Pre-commit and CI | pre-commit, with the same hooks called from `.gitlab-ci.yml` |
| Ratchet | A baseline file of existing hits per rule; a kitchen script fails on a count that goes up |
| Secret scan | gitleaks in pre-commit (decided) |
| Comment rule | kitchen script on the diff |
| Instruction file | `AGENTS.md` under 200 lines (`CLAUDE.md` points at it) |
| OpenSpec | `openspec/` with `config.yaml` |
| Review bot | `ai-code-review` job in `.gitlab-ci.yml` |

### Verify

How a repository proves that a change works is decided by each project. Kitchen gives the place for it (the `full` tier of the check command and a per-repository verify skill) and no fixed content.

## Licenses

Checked on GitHub on 2026-12-07.

| Source | License |
|---|---|
| `mattpocock/skills` | MIT |
| `humanlayer/skills` | MIT |
| `SprocketLab/slop-code-bench` | MIT |
| `Fission-AI/OpenSpec` | MIT |
| `sooperset/mcp-atlassian` | MIT |
| `grafana/skills` | Apache-2.0 |

Copied or adapted files keep the license text and the copyright line of the source.

## Permissions

Two rules hold always, in every mode:

1. Agents never read `.env` files.
2. Agents do not share information of any kind online.

Everything else depends on the mode:

- Manual work (a person works with an agent): the user can do everything. Critical tool calls have an ask gate.
- Automatic loops: all gates and permissions apply here, and only here.
- Web search and page fetch are allowed. Outbound writes to hosts outside the company are not.

### Enforcement (decided on 2026-12-07)

- One guard hook checks each command, file read and MCP call before it runs. The rules are shared; the adapter for each harness is thin.
- `.env` rule: the guard refuses each read of a `.env*` file, with the read tool or with a shell command (`cat`, `grep`, `source`).
- Scripts take tokens from the process environment, which the harness sets. The agent never sees the value. A call that uses a token already present in the environment of the harness is acceptable.
- No sharing online: the guard refuses POST, PUT and uploads to hosts that are not on an allow list. The allow list holds the company GitLab, Jira, Confluence and Grafana. Paste sites, gists and public package publishing are refused.
- A hook cannot catch every case, so the skill text states both rules too.

### Ask gates in manual work

The harness shows the call and the person says yes or no. One yes can cover a batch.

- Force push and history rewrite.
- Push to `develop`, `main` or `release`.
- Merge of an MR.
- Jira and Confluence writes and deletes.
- Grafana writes (dashboards, alerts).
- Delete outside the worktree.
- Install of packages or tools outside the project environment.

### Write scope in automatic loops

The default is deny. This applies from the second version.

| Connector | Allowed | Never |
|---|---|---|
| git | Commit and push on its own `feature/` branch, through the push gate | Force push, protected branches |
| GitLab | Open and update its own MR, answer the threads of the review bot | Merge, approve, answer comments of people |
| Jira | Status moves at the fixed points, Sub-task sync, a comment on its own Story | Create Epics or Initiatives, delete, edit tickets of other people |
| Confluence | Read only | All writes |
| Grafana | Read only | All writes |
| Files | Its own worktree and `~/.kitchen/<repo>/<KEY>/` | All other paths |

## Target repositories

Work repositories, mostly Python: route optimization, synthqa, ai code review, secret detection, and the kitchen repository itself.

## Connector skills

Decided on 2026-12-07.

### `gitlab`

- MR title: `feat(KEY-123): ...`, with the Jira key.
- The MR targets `develop`. It opens as a draft at the start of work, with the OpenSpec proposal.
- The MR description has four sections only: Problem, Solution, Evidence, Merge danger.
- The mr loop makes CI and ai-code-review pass before a person is asked: at most 3 review rounds and 2 CI-fix rounds. Then `mr ready` adds the human reviewer.
- A finding of the review bot is either fixed or dismissed with `<ref>: <reason>`. The agent never dismisses a finding without a reason.
- The agent never merges an MR.

### `git`

- Gitflow. Branch name: `feature/<jira-key>-<short-desc>`. Commit format: `feat(KEY-123): ...`, one line.
- `develop` is merged into the branch. No rebase and no force push.
- No push to `develop`, `main` or `release`.

### `confluence`

- Two spaces: a public one (key `AHP`) and a private one (key `AIHUB`).
- Content that may be public is written once, in the public space. The private space gets a page at the same place in its tree that holds only the Include Page macro pointing at the public page (by space key and page title). Text is never copied between the spaces.
- Content that must stay internal is written in the private space only.
- A rename of a public page breaks the include, because the macro points at the title. The private page must be updated in the same step.
- State on 2026-12-07 (read-only check through Hermes): 25 of 29 public pages are mirrored this way. The convention is not written down in Confluence.
- Script part: a check that lists public pages with no private include page and include macros that point at a missing page.

### `grafana`

- The Grafana vendor skills are used as they are. No custom practice skill for now.
- An intake loop on Grafana data is a possible later addition.

### `jira`: Epic to Initiative

- An Epic is attached to its Initiative through the `Parent Link` field of Advanced Roadmaps. Issue links, labels and the `parent` field are never used for this.
- The issue REST API cannot set this field: it is absent from the create and edit metadata of the Epic. People set it by dragging the Epic under the Initiative in the Advanced Roadmaps plan.
- Advanced Roadmaps keeps the parent in the issue property `jpo-issue-properties` as `parent_id` (numeric id of the Initiative). Writing this property is the route for the script.
- Decided: the script writes `parent_id` in the property (read, merge, write, then read back `Parent Link`). If the write is refused, the fallback is the manual drag: publish prints the step and `kitchen jira lint` reports the Epic with no parent.
- Write test on 2026-12-07 (a new throwaway Epic under an Initiative, authorised by the person): the PUT of `{"parent_id":"<numeric id>"}` returned HTTP 201. `Parent Link` then showed the Initiative key and the JQL `"Parent Link" = <Initiative>` returned the Epic, with no delay. The issue changelog shows no entry for the change.
- The person confirmed on 2026-12-07 that the Epic shows correctly under the Initiative in the Advanced Roadmaps plan.
- Kitchen keeps no record of its own for this change; the empty changelog is accepted.
- Not verified: whether the value stays after a reindex or a later edit.

### `jira`: confirmed defaults

- Each OpenSpec task gets a Sub-task in Jira, made by script from `tasks.md` after the spec approval.
- A Bug is treated as a Story.
- No `kitchen` label on created tickets.
- Story anatomy: title as outcome, why, decisions with reasons, acceptance criteria, out of scope. No solution design in the ticket.
- Definition of Ready: parent Epic, why, decisions, acceptance criteria, out of scope, no open question. `kitchen jira lint <KEY>` checks it.
- Links: "blocks" for order, "relates to" for the same topic, "duplicates" for the same work. Parent and child relations use the hierarchy fields.
- Status moves at fixed points by script: Backlog at publish, In Progress when the spec starts, Done after merge. Blocked and On Hold are set by the person. The agent never moves status by its own judgement.

## Gates

Decided on 2026-12-07. In automatic loops the ready gate blocks.

- Spec gate: the person always approves the OpenSpec proposal before implementation starts. There is no risk level below which the approval is skipped.
- Verify gate: every spec scenario must have a test. A scenario without a test is a hard failure, not a warning.
- Time and token caps per step are left for later, with the automatic loops.
- Diff size: no limit. A warning is shown when an MR changes more than 500 lines against `develop`.
- Ready gate: a script checks the Story against the Definition of Ready before work starts. In manual work a failure is a warning only.
- Publish gate: the person approves the full ticket plan before anything is written to Jira.
- Push gate: the checks of the old kitchen push gate (project checks, branch rules, commit hygiene, never forced). Two added checks, the slop ratchet and new comment lines in product code, give a warning and do not fail the push. In manual work the person can skip the push gate.
- MR ready gate: a person is asked for review only after a green pipeline and the pass of the review bot on the head commit.
- Merge gate: the person merges. The agent never merges.
- Caps: 3 review rounds and 2 CI-fix rounds per MR, and the stuck stops of old kitchen (the same failure twice, a round with no new diff, a declined finding raised again). A loop never raises its own cap.

## Open points

- Outer loops (second version, order: retro, triage, incident, docs, gardening): not defined yet.
- `jira`: not verified that a `parent_id` written by API stays after a reindex.
- Outer loops are left for later by decision.
- The current "Loomis One" versions of the company Jira and CI/CD pages are not readable with the present account.
