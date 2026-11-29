# Jira

`jira` turns approved plans into Jira issues and keeps them in step. It talks
to Jira's REST API with your personal token; no model sits between the plan
and the requests. Commands that write are dry runs unless given `--apply`,
and the guard asks you once for each `--apply`.

```bash
jira check               # facts vs live Jira and the team's rules page; read-only
jira status              # where a plan's issues stand in Jira now; read-only
jira create | sync | schedule | start | apply [--apply]
jira drift               # work and Jira tickets out of step; read-only
```

Four skills drive it from a Hermes or OpenCode session:

- `to-slices` runs after `to-spec`: it walks you through the numbered
  breakdown (title, blockers, what each slice delivers, a proposed size S,
  M or L), proposes the Epic, and writes `jira.epic` and `slices` into
  `plan.json` once you say go, so `plan approve` covers both. After approval
  it runs `jira create`, dry run first;
- `batch-from-notes` turns notes into a batch (several Stories with their
  slices and owners) through the same walkthrough;
- `schedule-slices` turns what you say ("Ana is off Thursday and Friday",
  "push those to next week") into `jira schedule` flags;
- `drift-check` runs `jira drift`, drafts a proposals file and runs `jira
  apply` on it after your one approval.

The path for a plan: `to-spec`, `to-slices`, `plan approve`, `plan
publish`, `jira create --apply`, then `wt new` and `jira start --apply`
for the slices whose work starts.

`jira create` takes an approved plan (`--slug` or `--dir` as in `plan`) and
makes one Story under the plan's Epic and one Sub-task per slice (a
one-slice plan is a Story alone; a batch makes one Story per entry of
`stories`), every issue with the initiative label and starting in `Backlog`.
Blockers come first, Blocks links in a second pass, then Target dates.
Its dry run starts with the tree it would make, then each write with its
full description:

```
Epic AIH-1116 (existing)
└─ Story [new]  Fetch and analyze archived review runs  (project AIH, label review-loop)
   ├─ Sub-task S1 [new]  Archive fetched review runs  (project AIH, label review-loop; blocks S2)
   └─ Sub-task S2 [new]  Analyze the archive  (project AIH, label review-loop; blocked by S1)
```

The skills show you that output as it is and wait for your yes before
`--apply`, every time, whatever was said earlier.

Plan ids are dashless: acceptance criteria `AC1`, `AC2`, slices `S1`, `S2`;
a Story has no id, only its summary and key. Jira links anything shaped
like `AC-1` to an issue of a project AC, so every summary and description
kitchen writes spells the plan's ids dashless. A plan written with `AC-1`
and `S-1` keeps them: every command takes either spelling for the same id,
and `jira sync` on such a plan only rewrites the descriptions.

Jira is the source of truth for where work stands. `jira.json`, next to
`plan.json`, holds only what Jira cannot: the translation of the Stories and the slice ids (Sn) to
Jira keys and the history Jira does not keep (each `jira
start`, and each Target date write with the value it replaced). Summaries,
descriptions, assignees, links, statuses and dates are read from Jira every
time. Each key is saved right after its create, so a failed run keeps what
it made, and a second run reads Jira to make only what is missing: issues
with no key, Blocks links neither issue shows, dates that differ from the
plan.

`jira sync` on a re-approved plan reads every recorded issue and prints
what differs from the plan, then creates the issues of new slices, updates changed ones,
adds links and moves dates; removed slices are listed for you to close by
hand. An issue whose summary or description was last changed in Jira by
someone other than you (the token's owner, from its change history) is
never overwritten: sync lists it as `edited` and leaves its text as is
unless you name it with `--overwrite Sn` (or the Story's key); its links and dates are still
synced. Nothing deletes an issue. Jira tickets link to the plan folder on
`develop` of the `origin` remote; without a remote they carry no link.

`jira status [--slug S] [--json]` prints each Story and slice of a plan as
Jira has it now: key, status, assignee, Target start and end, last update,
and `edited by <author> <date>` when a teammate changed its text. It also
lists Sub-tasks under the plan's Stories that the plan does not know (`not
in plan`) and plan slices with no issue yet (`not created`). It sends only
GETs; the planning skills read it before changing a plan that is in Jira.

`jira schedule` splits a window into working-day dates. Without a key it
schedules the plan's slices and writes `start` and `end` into plan.json
(nothing goes to Jira; an approved plan needs approving again). With an Epic
or Story key it proposes Target start and end for its Stories and Sub-tasks
(a Story with Sub-tasks gets their span and carries no load of its own),
keeps Jira tickets In Progress, Done or Closed as they are and never touches the
Epic or Story named; `--apply` writes the changed ones and logs old and new
dates in `~/.config/kitchen/jira/schedule-log.jsonl`.

```bash
jira schedule --from 2026-11-02 --weeks 2 --off alice:2026-11-05..2026-11-06 \
  --not-before S3:2026-11-09 --push S4:2
jira schedule AIH-900 --from 2026-11-02 --to 2026-11-27 --size AIH-912:L [--apply]
```

A slice lasts S 1, M 2 or L 4 working days, starts the working day after
its blockers end, and each person's slices per day stay within their
capacity: their units divided by their working days in the window, rounded
up. What does not fit lands after the window with a warning.

`jira start <S-id or key>...` takes one or more slices
of an approved, not stale plan, checks them all before writing, then assigns
each issue to you (the token's owner) unless it is already yours and moves it
to In Progress. It also moves the slice's Story and the plan's Epic to In
Progress when they are in a To Do status. It does not change their assignee.
It adds no comment: the MR shows on the ticket through
GitLab's Jira integration and the key in the MR title. No jira command sets Done,
Blocked or ON HOLD: those stay your decisions.

`jira drift` reads every initiative's repositories (`initiatives` in the
facts, local paths; a repository's own KITCHEN.md `jira.initiative` moves
it), their git history on every branch, your Hermes sessions
(`hermes sessions export`), the plans' `jira.json` and the issues they name,
since the last `jira apply --apply` (else 14 days, or `--days N`). It prints
one line per finding: `unticketed-work`, `no-update`, `stale-in-progress`
(7 days), `thin-description` (under 80 characters), `merged-not-done`,
`record-mismatch` (a key in a `jira.json` that Jira does not have),
`edited-in-jira` (a plan's Jira ticket whose text a teammate changed in Jira,
yours to merge into the plan or to `jira sync --overwrite`) and
`unmapped-repo`, skipping `drift_ignore`; `--json`
prints them for the session that drafts a proposals file. It writes nothing.
`jira apply proposals.json` prints the creates, transitions and comments in
it and lists anything else for you (a move to Done, Blocked or ON HOLD
included); `--apply` makes them in order and records the run in
`~/.config/kitchen/jira/drift-state.json`.

```bash
jira drift [--days 30] [--json]
jira apply proposals.json [--apply]
```

Every command needs three things and stops with one line naming what is
missing:

- instance facts: `~/.config/kitchen/jira/<instance>.yaml`, one per Jira
  instance (field ids, issue types, the Blocks link type, transitions, the
  Target dates property, the rules page). Start from
  `src/kitchen/core/templates/jira/example.yaml`. The project's `.kitchen/KITCHEN.md`
  names the instance and adds the project facts under `jira:` (`project`,
  `initiative`, `label`, `epic`); any instance fact set there overrides the
  file. Without `jira.instance`, `KITCHEN_JIRA_INSTANCE` or the only file in
  that folder is used;
- `JIRA_URL`, from the environment or `~/.config/kitchen/.env`;
- `JIRA_PERSONAL_TOKEN`, from the process environment only. Tokens are
  yours, not kitchen's: keep them where your harness keeps its environment
  (Hermes `~/.hermes/profiles/kitchen/.env`, OpenCode's environment). A token in
  `~/.config/kitchen/.env` is ignored;
- for the rules page, `CONFLUENCE_URL` (environment or kitchen's env file)
  and `CONFLUENCE_PERSONAL_TOKEN` (environment only); `jira check` skips the
  page without them.
