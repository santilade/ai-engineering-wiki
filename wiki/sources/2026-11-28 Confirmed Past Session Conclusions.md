---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: []
related: ["[[Kitchen Project]]", "[[Factory Project]]", "[[ai-code-review]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Progressive Autonomy]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Honcho]]", "[[Hermes]]", "[[Context Engineering]]", "[[Pathfinder]]", "[[Grilling]]", "[[Agent Orchestration Patterns]]", "[[Ontology Engineering]]", "[[Ubiquitous Language]]", "[[Gardening Loops]]", "[[Open WebUI]]", "[[OpenCode]]", "[[Inner Loop and Outer Loop]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]"]
supersedes: ["[[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]", "[[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]", "[[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]]", "[[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]", "[[Factory Project#Architecture (Stage 3 design)]]", "[[Open WebUI#Details]]"]
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]"]
tags: [software-factories, poc]
---
On 2026-11-28 the vault owner confirmed in chat 15 conclusions drawn from their past Claude Code sessions dated 2026-10-23 to 2026-11-22. All items are POC choices in the vault owner's proofs of concept ([[Kitchen Project]], [[Factory Project]], [[ai-code-review]]), not final decisions. There is no raw file: the items come from the review checklist the checklist (deleted 2026-11-29), which holds the session evidence.

## Items

### Scoped Expiring Grants
- Date: 2026-11-01.
- POC choice: the kitchen POC lets unattended runs use person-written grant files in `.kitchen/grants/` (a scope plus an expiry of at most 7 days) that turn guard asks into allow. A grant never waives a block, a plan approval or a grant write, agent roles cannot use grants, and each waived ask is logged for the retro.
- Owner's words: "maybe we can have a yolo mode".
- Checklist id: K09.

### Layered Kitchen With Import Contracts
> [!warning] Superseded (2026-11-28): see [[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]. The 2026-11-28 snapshot shows `kitchen_cli` > `loops` > `core`. Both layerings are POC states at their dates; neither is wrong.
- Date: 2026-11-01 (refined 2026-11-02).
- POC choice: the kitchen POC is layered cockpit > guard > loops > clients > core, and import-linter enforces the layers. Loops never import each other. Core holds file formats and pure derivations (stdlib only, no network). Clients (Jira, GitLab, git) are shared by many use-case loops. The guard stays one central rules table with a verdict for every subcommand. There are no Jira or GitLab ports until a second tracker exists.
- Owner's words: "it might make sense that a single client is used by more than one loop, so loops are usecase focus".
- Checklist id: K01.

### Plain Kitchen Files Not a Database
- Date: 2026-11-01.
- POC choice: the kitchen POC keeps loop state as plain committed files in `.kitchen/` (JSON for machine facts, markdown for human facts, one writer per file). It declined SQLite because the guard protects files by path and plans are reviewed as git diffs, and it declined Obsidian as a store (a viewer at most). Full hexagonal ports were also declined.
- Owner's words: "ok not obsidian lets keep it just a .kitchen/ dir".
- Checklist id: part of K02.

### Memory Store Roles
- Date: 2026-11-03.
- POC choice: the kitchen POC gives each memory store one role. Project files (AGENTS.md, KITCHEN.md, ontology, ADRs, ticket) hold codebase facts. MEMORY.md holds machine facts. USER.md holds the person's standing ways of working. [[Honcho]] is an inbox that only [[Hermes]] writes.
- Owner's words: "we need to define the role of hermes mermory vs honcho vs project".
- Checklist id: part of K15.

### One Pathfinder Node at a Time
- Date: 2026-10-25.
- POC choice: in the kitchen POC's [[Pathfinder]] sessions, the agent closes one node and then waits for the person before it opens the next. It asks [[Grilling]] rounds through the harness's ask (question) tool.
- Owner's words: "I had some questions and this interrupted".
- Checklist id: part of K30.

### Grilling Round 1 Asks Scope
- Date: 2026-11-03.
- POC choice: in the kitchen POC, grilling round 1 always asks what the change applies to and what it leaves alone. The reason is one real planning session: grilling settled ten decisions but missed what the change must not touch, and the person caught it after the plan was written. On the same day the vault owner restated that grilling uses the harness question tool by default, with prose only on request.
- Owner's words: "normally I want them with the quesiton tool".
- Checklist id: part of K30.

### Review Stage Runs Last in the CI Standard
- Date: 2026-11-10.
- POC choice: in the kitchen POC, team repos share one pipeline skeleton (quality, test, review, release). The [[ai-code-review]] component runs last and reads the test artifacts. Kitchen's gitflow, push-gate and mr-loop skills and the project templates ship this standard (MR targets and branch bases by type).
- Owner's words: "ok now I want you to update [the templates] and the current kitchen repo to follow these".
- Checklist id: R03.

### Read-only Board Overlay
- Date: 2026-10-25.
- POC choice: the kitchen POC got a read-only `/board` Hermes overlay over all plans and worktrees, with `implement status` as the text view. Research before the choice found no board in the Hermes TUI, Matt Pocock using GitHub Issues as his board, and poteto replacing a web kanban with one chat channel per agent.
- Owner's words: "I would like some kind of kanban view, does hermes TUI have the kanban view like in web?".
- Checklist id: no item of its own; it appears in the history line of K06.

### Patterns Record in Three Layers
- Date: 2026-10-25.
- POC choice: in the kitchen POC, public standards live in tools and reviewers, kitchen standards ship in the kitchen package and every project inherits them (switch-off only with a reason), and the project patterns file holds only the project's own patterns. Each entry has task, one supported way, best example, not, enforced by, why and status. The file changes only by approved MRs.
- Owner's words: "so architecture.md the current code, and patterns.md is the gidebook for future developments?".
- Checklist id: part of K36.

### Guardrail Ladder
- Date: 2026-10-25.
- POC choice: the kitchen POC orders guardrail levels as architecture (import contract or refactor), check (ruff rule, type, or a small ast rule that prints Violation, Fix and Why), test, then text. A permanent test replays the real past mistake. The text rule is removed in the same MR as its check. Existing violations sit in `.kitchen/grandfathered.yaml`, whose counts can only go down. A pattern switch is an ADR, one migration plan, then the old pattern forbidden.
- Owner's words: "yes, go on with node 10" (the vault owner closed the nodes on research-led answers).
- Checklist id: K39.

### Ontology Upkeep in the Loops
- Date: 2026-10-30 to 2026-10-31.
- POC choice: in the kitchen POC, implementers report new terms and add the ontology row in the same commit, `implement check` warns on new public classes missing from the ontology, checks list stale "In code" references, and reviews put settled names on the same MR. An Avoid word stays only if it almost always means the project's own thing.
- Owner's words: "how is the ontology maintained? does the implement loop handle this?".
- Checklist id: K43.

### Survey Lessons on ai-code-review
- Date: 2026-10-29 to 2026-10-31.
- POC choice and evidence: the first kitchen POC architecture survey ran on [[ai-code-review]] and gave 19 findings; the vault owner approved 8 (coupling, an import cycle, several ways to do one thing, contracts). Fan-in hubs were judged noise, and long functions in eval fixture repos were survey errors. In response, tech-debt issues lead with a one-paragraph summary, and the survey gained fixture excludes, evidence re-checks, new/resolved diffs, the `artifact-contract` and `fake-drift` kinds, and an issue list command. This is evidence from one survey run on one repository.
- Owner's words: "issue descriptions are more a log than a description, it would be nice to add a one paragraph description".
- Checklist id: part of K41.

### Fixed Worker Pool With Job Slots
- Date: 2026-11-18 (after discussion on 2026-11-14 and 2026-11-16).
- POC choice: the factory POC runner is 2-3 fixed workers pulling from a queue, each with 4-8 job slots (slots only for loops without a shell), with hybrid local workers later for runs a person follows (pathfinder, retro). No pod-per-run fallback. The reason: the infra team provides pods through a strict process, so a service that spawns pods is hard to get approved; a small fixed pool is easier to manage but creates queues, and slots cut the queues without more pods. One big worker with many jobs was rejected for blast radius, no per-job limits and weak isolation.
- This is the current POC choice, not a final answer: on 2026-11-21 the vault owner still listed "runners and resources" as unsure, and the team guide marks "worker group or one pod for each run" as a decide-early item.
- Owner's words: "it is hard to manage by infra team, easiest is to have a limited ammount of workers, but that creates queues".
- Checklist id: F02.

### Own React Chat Not Open WebUI
- Dates: 2026-11-17 and 2026-11-19.
- POC choice: the factory POC has its own chat inside the dashboard (page context, one login, factory tools) instead of embedded [[Open WebUI]] or [[OpenCode]] web. On 2026-11-17 the plain-JS dashboard was rewritten in React because the good chat libraries (assistant-ui, CopilotKit) are React-only and the repository was not yet pushed. On 2026-11-19 the factory POC kept its own chat and copies ideas from Open WebUI and OpenCode a few times a year, because the value is in the factory parts (gateway tools, durable approvals, widgets, evidence, trace) and OpenCode's updates mostly target coding.
- Owner's words: "should we rewrite the whole dashboard in react? we are in time for changues like this".
- Checklist id: F19.

### Bug Intake Flow
- Date: 2026-11-22.
- POC choice: in the factory POC a bug goes triage, diagnose (failing test, root cause, class, options), decide (a gate unless it is a local defect), then an MR or the feature flow. The reported Jira issue is the work item, and a root-cause or product follow-up gets its own linked issue.
- Owner's words: "sometimes a bug should not be fixed right away, maybe it needs understanding of the bigger root cause, maybe it is a prodcut decission".
- Checklist id: F28.

## Entities

[[Kitchen Project]], [[Factory Project]], [[ai-code-review]], [[Hermes]], [[Honcho]], [[Open WebUI]], [[OpenCode]].

## Concepts

[[Progressive Autonomy]], [[Deterministic Agent Guardrails]], [[Encode Lessons in Structure]], [[Context Engineering]], [[Pathfinder]], [[Grilling]], [[Agent Orchestration Patterns]], [[Ontology Engineering]], [[Ubiquitous Language]], [[Gardening Loops]], [[Inner Loop and Outer Loop]].

## Open Questions

- Runner shape: the fixed worker pool is the factory POC's current choice (as of 2026-11-18), but "one pod per run vs fixed worker pool" stays open as the long-term question on [[Factory Project]] and [[2026-11-14 Stage 3 Factory Design]].
