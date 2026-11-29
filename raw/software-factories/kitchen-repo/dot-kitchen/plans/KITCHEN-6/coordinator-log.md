# KITCHEN-6 coordinator log

Slices of the approved plan, each finished by one implementer in its own
worktree and merged into `develop` with `--no-ff`. A slice's branch is
`feature/KITCHEN-6-<slice>`.

## Slices

| Slice | ACs | Blocked by | Wave | Done |
|-------|-----|------------|------|------|
| S1 breakdown: plan.json kind, jira block, tickets, batch stories; validate, render (list and Gantt), staleness | AC-1, AC-2, AC-3, AC-4, AC-5 | none | 1 | merged 876700e |
| S2 jira-base: jira program, Jira client, instance and project facts, fake Jira seam, `jira check`, missing-config errors, guard rules | AC-17, AC-18, AC-21 | none | 1 | merged 1a05015 |
| S3 create: ticket renderer, `jira create` and `jira sync`, jira.json | AC-8 to AC-14 | S1, S2 | 2 | merged 6aad573 |
| S4 schedule: scheduler, `jira schedule` on a plan and on a Jira Story or Epic | AC-6, AC-7 | S1, S2 | 2 | merged b550299 |
| S5 dispatch: `jira dispatch` and `jira start` | AC-15, AC-16 | S3 | 3 | merged 8a78ab4 |
| S6 drift: `jira drift` and `jira apply` | AC-19, AC-20 | S3 | 3 | merged f8f0a61 |
| S7 skills: ticket writer, batch from notes, schedule and drift skills, README and ontology | none (implementation decision on skills) | S3, S4, S5, S6 | 4 | merged aade0ad |

## Decisions

- Each wave's slices run in parallel; the coordinator merges a wave before
  starting the next and resolves conflicts in shared files (`pyproject.toml`
  scripts, `kitchen/jira/cli.py` subcommands, the fake Jira in tests).
- S2 owns the fake Jira server and the `jira` subcommand registry; later
  slices extend both.

## Follow-ups

Found while the slices ran; each is its own branch merged into `develop`.

- story-span (`feature/KITCHEN-6-story-span`, merged c13febf): `jira
  schedule` on an Epic gives a Story with Sub-tasks their span, no load of
  its own, and passes its blockers to them.
- start-assigns (`feature/KITCHEN-6-start-assigns`, merged 049135c): `jira
  start` assigns the dispatched Sub-task to the token's owner before moving
  it to In Progress.
- no-rules-link (`fix/KITCHEN-6-no-rules-link`): tickets carry no shared
  rules line. Decided with the person: the Confluence rules page says how
  to create and manage tickets, not what finishing one means, so it is not
  an acceptance criterion. AC-10's wording still names the link; `jira
  check` keeps reading the page.
- jira-truth (`feature/KITCHEN-6-jira-truth`): Jira is the source of truth.
  Decided with the person: `jira.json` keeps only what Jira cannot hold,
  the S-n and T-n to key translation, dispatches, starts and Target date
  writes with old values; summaries, descriptions, assignees, links and
  dates are read from Jira. `jira create` and `jira sync` decide what is
  missing or changed from Jira; sync leaves a ticket whose text a teammate
  last changed (Jira's change history, author not the token's owner) as is
  unless `--overwrite`, and `jira drift` reports it as `edited-in-jira`.
  New read-only `jira status` for the planning skills. Supersedes the
  unmerged `feature/KITCHEN-6-sync-keeps-edits`.
- pathfinder-slices (`refactor/pathfinder-slices`): one planning vocabulary.
  Decided with the person: the wayfinder map is the pathfinder map, and the
  breakdown unit is a Slice (S-n) in `slices`, with batch Stories as ST-n;
  "ticket" means only a Jira ticket. The skills are `pathfinder`,
  `to-slices` and `schedule-slices`; `jira.json` is version 3 with
  `slices`, and `kitchen setup` removes the retired skill copies and links.
  The ontology adds Answer, Plan decision, Testing decision, Exclusion,
  Open question, Locked decision and Jira ticket. Approved records keep
  their words.
