---
type: grilling
status: closed
blocked_by: [4, 7]
claimed_by: ""
gist: "Window from the plan or a schedule command, shaped by the person's context; Blocks\
  \ order, S/M/L sizes, per-person daily capacity; working days; Target dates through\
  \ jpo-issue-properties, logged in jira.json; Gantt in plan.html"
---
# Timelines

## Question

When the person gives a window for an Epic or Story (for example 'one month from now', 'one week starting next week'), how does kitchen split it into start and end dates for the nested Stories and Sub-tasks, using blocking order and what can run in parallel, and which Jira fields carry those dates? Dates are for ordering and workload view, not estimates or deadlines.

## Answer

Decided with the person, 2026-10-24. Research: `research/03-jira-date-fields.md`,
`research/04-target-date-write-test.md`,
`research/05-target-dates-through-the-issue-property.md`.

- Dates show order of work and load per day or week. They are never
  estimates or deadlines.
- Window: the person gives it while reviewing the plan (written on the plan
  and split onto its slices in `plan.json`), or later with a kitchen schedule
  command on existing Jira Stories or Epics. The person's context always
  shapes the split, on the first schedule and on every re-schedule: pushes,
  holidays, priorities ("assignee X is off Thursday and Friday").
- Split: Blocks order first. Each slice carries a size, S/M/L = 1/2/4 units,
  proposed by the agent with a one-line reason and adjusted by the person.
  Tickets with no blocker between them may overlap, as long as each person's
  summed size per day stays within their capacity (total size divided by the
  working days in the window). Tickets assigned to different people are
  scheduled against each person's own load.
- Working days, Monday to Friday. No holiday calendar beyond what the person
  says.
- Only the tickets of the given Epic or Story are considered; the person
  picks the window with other initiatives in mind. The Epic's own dates are
  never edited.
- Re-schedule: re-split from today with the person's context.
- Jira: Target start and Target end (`customfield_11702` / `customfield_11703`)
  are not on the AIH edit screens, so the issue edit API rejects them. Kitchen
  writes them through the issue property `jpo-issue-properties`
  (`{"baseline_start": "<ms>", "baseline_end": "<ms>"}`, UTC midnight); PUT
  sets, PUT `{}` clears. One approval, then `--apply`, like the other writes.
- Jira keeps no history of property writes, so kitchen records every write
  (ticket, old and new dates) in `jira.json`. The path is undocumented: the
  instance check (decision 06) reads the property on one issue and warns if
  its shape no longer matches the fields.
- View: `plan render` adds a working-day Gantt to `plan.html`, one bar per
  slice, Blocks arrows, and a load row per person per day. The map widget is
  unchanged.
