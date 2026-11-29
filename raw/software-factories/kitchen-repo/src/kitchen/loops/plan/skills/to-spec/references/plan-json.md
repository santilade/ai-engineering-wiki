# plan.json, field by field

`plan init` writes the skeleton under `.kitchen/plans/<slug>/`. The plan is
committed with the branch; `plan.html` is rendered and ignored.

| Field | Type | Meaning |
| --- | --- | --- |
| `version` | 1 or 2 | Required. `plan init` writes 2; a version 1 plan keeps validating as it is. |
| `ticket`, `title` | string | The work's own Jira ticket key, else the slug; the change as an order. Never the Epic or initiative: `jira create` makes the Story under the Epic and records its key in `jira.json`, and `plan validate` refuses a `ticket` equal to either. |
| `problem`, `solution` | string | One or two sentences each, from the user's side. |
| `acceptance_criteria[]` | `{id, behaviour, seam}` | `ACn`; an observable behaviour; the name of the test seam that proves it; empty for an AC only in non-code slices, proven by evidence. |
| `test_seams[]` | `{name, where, new, why}` | Where a test proves the change from outside; `new` when it does not exist yet. Prefer one. |
| `implementation_decisions[]` | `{decision, pattern, alternatives?}` | Modules, interfaces, schema and API changes. No file paths. Version 1: plain strings. See Design below. |
| `red_flags[]` | string | Version 2, optional. The design check's red flags, advice shown in `plan.html`; they never block. |
| `testing_decisions` | `{good_test, modules, prior_art}` | What a good test is here, modules tested, tests to copy. |
| `touched_modules[]` | string | Canonical map component ids or labels. |
| `risk.reversibility`, `.entanglement`, `.impact` | `{score, why}` | 1 to 3 each, by the Risk score table; the tier is the highest. |
| `out_of_scope[]` | string | Required, may be empty. |
| `open_questions[]` | string | Anything unsettled. Approval refuses while any remain. |
| `adrs[]` | path | Decision records written for this plan. |
| `notes` | string | Anything else worth keeping. |
| `kind` | `"plan"` or `"batch"` | Optional, `plan` by default. See Batch below. |
| `jira` | `{epic}` | Optional. The Epic's Jira key the slices land under, such as `AIH-123`. |
| `slices[]` | slice | Optional Jira breakdown, written by `to-slices` after this skill. |

A slice is `{id, title, build, acs, blocked_by, size, kind?, branch?, assignee?, start?, end?, closes?}`:
`id` is `S1`, `S2`, ... unique in the plan; `build` is what to build;
`acs` lists plan `ACn` ids; `blocked_by` lists slice ids; `size` is `S`,
`M` or `L` (1, 2 and 4 units of load); `kind` is `code` (the default when
left out), `release`, `docs` or `other`; `branch` is the short name the
slice's branch carries after its key, a kebab-case slug of a few words of at
most 40 characters (`record-component-version`; left out, the title names
it); `assignee` is a Jira user (left out
means unassigned); `start` and `end` are working days, `YYYY-MM-DD`, given
together; `closes` lists the numbers of the tech-debt issues the slice's MR
closes, and `mr create` writes `Closes #n` for each. With slices, `plan validate` fails when a plan AC is in no slice,
a slice names an AC the plan does not have, `blocked_by` names an unknown
slice or makes a cycle, `kind` is anything else, or `branch` is not such a
slug; it warns when one slice
carries more than 3 ACs.
`plan.html` lists the slices and, when every slice has dates, draws a
working-day Gantt with a load row per person.

### Design

In version 2 each implementation decision is an object:

```json
{"decision": "Event gains an attempt count, default 0",
 "pattern": "new",
 "alternatives": {"designs": ["An attempt count on the Event", "A retry table keyed by event id"],
                  "why": "The count travels with the Event through the Queue; a table needs its own cleanup"}}
```

`pattern` is the name of an entry in force (`quality patterns --list`:
kitchen standards, then the project's patterns record) or `"new"`.
`alternatives` is the decision's Alternatives considered: `designs` lists
two or more structurally different designs, `why` says why one won. `plan
validate` fails a decision with no pattern, a pattern that is not in force,
and a `new` pattern without alternatives; a decision that adds a module or
changes a public interface carries alternatives too, by the design check.
`plan.html` shows each decision's pattern, its alternatives and the
`red_flags`.

### Slices a person does

Only a `code` slice changes code. A `release`, `docs` or
`other` slice is a person's work (a release to the POC environment, a
documentation page, an access request), and `plan.html` marks it with its
kind, such as "docs, done by a person", in the list and the Gantt.

An AC that is only in non-code slices is proven by evidence, not a test: its
`seam` may be empty (`""`), and a seam it does name must still be one of
`test_seams`. An AC in any code slice keeps its seam. The person gives the
evidence (a link, a POC URL, the document page) when marking the slice done.

A code slice blocked by a non-code slice is ready once that slice is done:

- With Jira (a `jira.json` next to the plan), when its Jira issue is Done.
- Without Jira, after `plan slice done Sn --evidence <link>` on the
  approved plan. It refuses a code slice, an unknown slice, a missing
  evidence, an unapproved or stale plan and a plan with `jira.json`. Like
  `plan approve`, it is the person's decision: the guard asks them when an
  agent runs it and blocks agents in a guarded role.

### plan-record.json

The plan record sits next to `plan.json` in a plan without Jira and is
committed with the plan. It holds what the approved `plan.json` cannot
without going stale: the done marks of non-code slices. Entries are
appended; `plan.json` is never edited.

```json
{"done": [{"at": "2026-10-25T10:00:00+00:00", "by": "Ana", "email": "ana@example.com",
           "slice": "S3", "evidence": "https://wiki.example.com/release-notes"}]}
```

`by` and `email` are the person's git `user.name` and `user.email`. A plan
with Jira reads done from Jira.

## Batch

A batch (`"kind": "batch"`) is a set of Jira Stories drafted from notes
by `batch-from-notes`. It needs `version`, `ticket`, `title`, `problem`,
`solution` and `out_of_scope`, and has no `acceptance_criteria`, `test_seams`, `touched_modules`, `risk` or
plan-level `slices`. Instead it holds `stories[]`, each `{title, context,
assignee?, acceptance_criteria?, slices}`: a Story's criteria are `{id,
behaviour}`, its slices' `acs` name them, and every one of them is in some
slice of that Story. Slice ids are unique across the batch, so `blocked_by`
may name a slice in another Story.

Next to it: `explanation.html` (optional fragment, for the person only),
`plan.html` (rendered), `approval.json` (written by `plan approve`: approver,
time, sha256 of `plan.json`). A plan edited after approval shows as stale
until it is approved again.
