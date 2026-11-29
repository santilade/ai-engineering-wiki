# KITCHEN-8 coordinator log

Slices of the approved plan, each finished by one implementer in its own
worktree and merged into `develop` with `--no-ff`. A slice's branch is
`feature/KITCHEN-8-<slice>`. Kitchen has no Jira block, so the slices live
here rather than in `plan.json`.

## Slices

| Slice | ACs | Blocked by | Wave | Done |
|-------|-----|------------|------|------|
| S1 schema: slice `kind`, non-code ACs need evidence, plan.html marks non-code slices, the plan record file, `plan slice done --evidence` | AC-13 | none | 1 || merged |
| S4 jira-start: `jira start` drops `--mr` and the comment and needs no dispatch; the gitflow skill runs it at work start | AC-14 | none | 1 || merged |
| S5 mr-blockers: `mr create` refuses a slice whose blocker is not merged into develop | AC-15 | none | 1 || merged |
| S6 map-worktrees: `plan map` and `/map` scan every worktree, tagged by branch; `plan publish` works from a worktree | AC-16 | none | 1 || merged |
| S2 implement-base: `implement` package, state in the git common dir, `events.jsonl`, `implement dispatch` (jira.json or plan record; `jira dispatch` removed), `status` and `--json`, refusals | AC-1, AC-2, AC-3 | S1 | 2 || merged |
| S7 start: `next` (order, machine-wide limit), `prepare` (wt branch, base merge, standing brief), `brief`, `spawn` and `wait` (detached, 60-minute timer, session id), stub harness for tests | AC-4, AC-5, AC-6 | S2 | 3 || merged |
| S3 guard: implementer role rules, worktree lock read from the implement state | AC-12 | S2 | 3 || merged |
| S8 finish: `report` (schema and facts), `check` (push gate without pushing or the review bot), stuck rules, `built` | AC-7, AC-8, AC-10 | S7 | 4 || merged |
| S10 board: `implement board --json`, Hermes `/board` widget, building by hand | AC-17 | S2, S6 | 4 || merged |
| S9 resume: `answer` (resume the harness session, else a new attempt), one session per plan, `--take-over`, `status` reconciles | AC-9, AC-11 | S8 | 5 || merged |
| S11 skills: `implementation-loop` skill shipped by setup | AC-18 | S7, S8, S9 | 6 || merged |

## Decisions

- Each wave's slices run in parallel; the coordinator merges a wave before
  starting the next and resolves conflicts in shared files (`pyproject.toml`
  scripts, the implement subcommand registry, the widgets).
- S1 owns the plan record module that S2's `implement dispatch` writes to.
- S2 owns the implement state format; S3's lock, S7 and S10 read it.
- S7 owns the stub `hermes` and `opencode` commands that later slices' tests
  reuse.
- S8 reuses the push gate's steps from `mr push`, without pushing and without
  the review bot.

## Carried to later slices

- S7: `wt` lowercases slugs and keys a worktree by the ticket key alone, so it
  cannot make `feature/<plan key>-S<n>-<slug>`; add a slice id to `wt` that
  keeps a capital `S<n>` and gives each slice its own worktree folder. `mr
  create`'s blocker check (S5) matches the capital `S<n>` only.
- S2: write dispatches with `kitchen.plan.record` (`load`, `add_dispatch`,
  `save`); `record.is_done` tells a non-code blocker done in a plan without
  Jira; `schema.slice_kind` gives a slice's kind. File-tool writes to
  `plan-record.json` are blocked by the guard, so dispatch writes it from the
  CLI.
- S3: extend `check_plan`, `PLAN_VALUE_OPTIONS` and the `plan-record` write
  block in the guard; add `implement dispatch` as the person's.
- S10: reuse `pathfinder.locate` for the worktree scan; `plan map --json`
  with several maps is `{"version": 3, "maps": [{slug, title, branch,
  plan_dir, destination, nodes}]}`.
- S7: S2's start gate (`kitchen.implement.gate.refusal`) counts a code
  blocker as built only when its stored state is `built`. Manual work is a
  first-class path, so S7 extends it: a code blocker whose branch is merged
  into develop counts as built (reuse `kitchen.mr.blockers`), and `prepare`
  and `spawn` refuse a slice already building or built. State changes go
  through `kitchen.implement.state.change(where, slug, apply)`; the plan and
  state are read through `kitchen.implement.view.load`.
- S3: the guard's import contract lists `kitchen.implement`; the worktree
  lock reads `kitchen.implement.state` (standard library only) through an
  `ignore_imports` exception.
- S8: a slice stays `building` after an attempt ends; `wait` returns 0 for a
  building slice whose last attempt ended and the Coordinator runs `check`.
  Attempts carry `exit_code` and `model`; events so far: `dispatched`,
  `prepared`, `spawned`, `started`, `session`, `ended`, `stuck`, `spawn
  failed`. Paths come from `kitchen.implement.files` (report:
  `<state>/S-n/<n>/report.json`). The guard lets an implementer run only
  `implement report` and `implement status`.
- S9: `spawn` refuses `stuck` and `waiting` slices, so `answer` needs its own
  path; resume goes through `kitchen.implement.harness` (`command`, `choose`)
  with Hermes `--resume` or OpenCode `--session`. `wait` reports an attempt
  whose supervisor died without an end as `died` without writing it; the
  reconcile in `status` records it. The guard does not lock `waiting` slices.
- S9: after `check` sets `waiting`, the attempt keeps its number and
  `result: question`; `answer` resumes that attempt and `check` runs on it
  again, reading `S-n/<n>/report.json`. `check` records a died supervisor as
  `ended`/`died`; `report.attempt_of` and `report.new_commits` are reusable.
  `implement check`'s branch rules need `origin` (as `mr push`); fall back to
  the local target branch when the repository has no `origin`, for
  `implement check` only. The board counts a blocker in review as finished
  while the start gate needs it built or merged: make the board follow the
  gate.
- S11: the skill tells the Coordinator: start every session with
  `implement status`, run `implement check` for each `died` or `ended, run
  implement check` line and ask the person again for each waiting question
  (then `implement answer`); after `answer`, `wait` then `check` as for any
  attempt; the first loop-changing command takes the plan (`holds`); when
  another session holds it, ask the person and only with their approval run
  `implement take-over`; `dispatch` stays the person's.

## Follow-ups

- The quality loop, as its own pathfinder map after KITCHEN-8: kitchen has
  the checks (import-linter, ruff, mypy, GitNexus) but nothing that designs
  before building or learns from repeated mistakes. Pocock and poteto fix a
  repeated mistake at the highest layer that works: architecture, then types,
  lint and CI, then skills and rules, then human review (workbook,
  `~/projects/ai-engineering-workbook.md`, "Environment design"). Three parts
  to chart: design checks in planning (deep modules on `to-spec`'s
  implementation decisions, as Pocock's `codebase-design` and poteto's
  `architect`); a retro that groups review-bot findings, declined findings,
  stuck reports and reverts into classes and turns any class seen twice into
  a lint or import rule (Pocock's `retro`, poteto's `correct`); a periodic
  architecture survey with a report for the person (Pocock's
  `improve-codebase-architecture`).
- The guard reads a command's first words, so wrapped calls such as `uv run
  implement dispatch` or `python -m kitchen.implement.cli dispatch` pass, as
  `uv run plan approve` does. Catch the wrapped forms of the person's
  commands.
- Hermes implementers run with `--accept-hooks` so the kitchen guard runs
  without a TTY; it also approves any other new hook in the person's Hermes
  config. `kitchen setup` could pre-approve the kitchen hook instead.
- Not verified live: that `HERMES_SESSION_*` and `OPENCODE*` reach the
  Coordinator's shell, whether `hermes -z` writes its usage file when stopped
  on timeout, and OpenCode's `run --format json` event shape at runtime.
- Not verified live: that `hermes -z` with `--resume <id>` resumes the
  session, what either harness does with an unknown session id (the resume
  probe expects a quick non-zero exit), and whether OpenCode exports a
  session id (`OPENCODE_SESSION_ID` is a guess; the holder falls back to the
  `opencode` process).
- The README and the `mr-loop` skill still say "judgement", an Avoid word in
  the ontology (its term is Verdict).
