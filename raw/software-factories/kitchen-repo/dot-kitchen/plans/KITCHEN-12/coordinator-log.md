# KITCHEN-12 coordinator log

Slices of the approved plan, each finished by one implementer in its own
worktree and merged into `develop` with `--no-ff`. A slice's branch is
`feature/KITCHEN-12-S<n>-<name>`. Kitchen has no Jira block, so the slices
live here rather than in `plan.json`. The person asked for sub-agents rather
than the implementation loop, every wave in order without a stop.

## Slices

| Slice | ACs | Blocked by | Wave | Done |
|-------|-----|------------|------|------|
| S1 patterns: patterns record, kitchen standards, `quality patterns`, `patterns`/`patterns_off` in KITCHEN.md, doctor | AC-1, AC-2 | none | 1 | merged |
| S4 journal: signal journal, written by `implement` and `mr push` | AC-6 | none | 1 | merged |
| S2 design: plan.json version 2 (pattern per decision, alternatives, red flags), plan.html | AC-3, AC-4 | S1 | 2 | merged |
| S3 brief: briefs carry the named patterns entries | AC-5 | S1 | 2 | merged |
| S5 grandfathered: grandfathered breaks, kitchen ast checks, init hooks, doctor | AC-12, AC-13 | S1 | 2 | merged |
| S6 retro: `quality signals`, `lesson`, `retro`, bot ledgers | AC-7 | S4 | 2 | merged |
| S7 issues: GitLab issues, `quality retro apply`, guard ask | AC-8 | S6 | 3 | merged |
| S8 survey: measures, ranked-table page, `survey approve` | AC-9, AC-10 | S5, S7 | 4 | merged |
| S9 intake: `quality intake`, slice `closes`, Closes #n in `mr create` | AC-11 | S7 | 4 | merged |
| S10 skills: design check in to-spec, retro, architecture-survey, tech-debt-intake | AC-14 | S2, S6, S8, S9 | 5 | merged |

## Decisions

- Each wave's slices run in parallel; the coordinator merges a wave before
  starting the next and resolves conflicts in shared files (`pyproject.toml`
  scripts, the quality subcommand registry, the guard).
- S1 owns the `kitchen.quality` package and its CLI; S4 adds only the journal
  writer module to it, with the same `__init__.py`.

## Carried to later slices

- S1 owns `kitchen.quality.patterns.entries(root, config)` (kitchen standards
  first, then the project's record) that S2, S3 and S8 resolve names with;
  kitchen standards are package data next to the package.
- S4's `kitchen.quality.journal` imports only the standard library, held by
  an import contract that lists every sibling module.
- S2 makes `plan init` write version 2; version 1 plans validate as before.
- S3 adds `implement brief --decision N --pattern NAME`.
- S6 gives retro.md its own Markdown shape (jira drift's proposals file is
  JSON with no marks) and remembers rejected lessons in lessons.json.
- S7 owns `kitchen.quality.issues.upsert` (hidden key, updates an open issue,
  opens a new one when only a closed one has the key) and the guard asks on
  `quality retro apply` and `quality survey approve`.
- S8 keys findings `<kind>:<module>:<rule>`; S9 groups issues by those keys.

## Follow-ups

- S2: KITCHEN-3's approved plan already fails `plan validate` on the Avoid word "decision ticket"; the repository-plans test tolerates only ontology failures.
- S2: a decision whose pattern is "being replaced by" another entry is not flagged; could warn.
- S2: templates/plan/example.plan.json stays version 1 (S10 may add a v2 example).
- S7: updating a tech-debt issue replaces its title and description, losing a person's hand edits.
- S7: kitchen's own GitLab project is the constant `kitchen.quality.issues.KITCHEN_PROJECT`, empty until the person creates the project.
- S8/S9: import fan-in is computed twice (survey measure and intake); dedupe into one helper.
- S8: grandfathered findings use the module `*`, so the intake lists them
  ungrouped.
- S9: intake ranks groups by fan-in first, so lesson groups (fan-in 0) sort
  after any imported module.
- S10: poteto's pstack is credited without a licence; its licence is not
  recorded.
- The review bot change (plan block with decisions, patterns and
  alternatives; design and complexity declare plan; the conventions pointer
  to docs/patterns.md) is in ai-code-review, its own MR.
- Kitchen's own GitLab project: set `KITCHEN_PROJECT` once it exists.
