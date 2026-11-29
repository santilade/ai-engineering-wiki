---
name: schedule-slices
description: Give slices working-day start and end dates inside a window the person names, turning what they say ("X is off Thursday and Friday", "push those to next week") into jira schedule constraints. Use on a plan's breakdown before or after approval, or to re-schedule an Epic or Story already in Jira.
metadata:
  kitchen:
    trigger: a window for a plan's slices, or a re-schedule of an Epic or Story in Jira
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: the person accepts the split; plan.json carries the dates, or the Jira writes are applied
    status: jira status
    evidence: start and end in plan.json and the Gantt in plan.html; or the schedule log in kitchen's config home
    env: [JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# Schedule slices

**Target dates** show the order of work and the load per person per day.
They are never estimates or deadlines. `jira schedule` does the arithmetic;
your part is the person's context, turned into flags.

How it splits: a slice lasts S 1, M 2 or L 4 working days, Monday to
Friday; it starts the working day after its blockers end; each person's
slices per day stay within their capacity (their units divided by their
working days in the window, rounded up), counted per assignee. What does not
fit lands after the window with a warning.

Write any plan text or Jira comment by the `writing` skill. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## Environment

`jira` needs `JIRA_URL` and `JIRA_PERSONAL_TOKEN` (a Jira personal access
token). Tokens live in your harness's own environment: Hermes loads
them from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it was started
in. Kitchen never stores a token and reads none from
`~/.config/kitchen/.env`; `JIRA_URL` may sit there or in the
environment. When `jira` says one is not set, tell the person where it
goes; never ask them to paste a token, and never print, echo or `cat` one
(the guard blocks that).
When `kitchen doctor --project` reports them set, they are already in your
environment: run `jira` directly and never load a `.env` file yourself.

Read Jira through the `jira` CLI first: `jira status --slug <SLUG>` shows
each of a plan's issues (key, status, assignee, Target start and end,
summary, who last edited it), and `jira check` and `jira drift` cover the
project's facts and the work out of step. Send a direct HTTP GET with the
person's token only for what no `jira` subcommand shows (an issue's
description, say), and never write to Jira over HTTP.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## From words to flags

Work out real dates from today; never ask the person for a date you can
compute.

| The person says | Flag |
| --- | --- |
| "start Monday, two weeks" | `--from 2026-11-02 --weeks 2` (or `--to <day>`) |
| "Ana is off Thursday and Friday" | `--off ana:2026-11-05..2026-11-06` |
| "nobody picks up the open ones Monday" | `--off unassigned:2026-11-02` |
| "S3 can't start before the 9th" | `--not-before S3:2026-11-09` |
| "push those to next week" | `--not-before <each slice>:<next Monday>` |
| "slip S4 by two days" | `--push S4:2` |
| "that one is big" (a Jira ticket) | `--size AIH-912:L` |

A slice in `--not-before` and `--push` is its Jira key once the plan's
jira.json has one (`--push AIH-904:2`), else its slice id; the table names
slices the same way. The name in `--off` is the slice's `assignee` as written. Each flag
repeats. There is no holiday calendar: days off are only what the person
says. Ask once for anything you cannot place, such as whose day off it is.

## A plan's slices

1. Collect the window and the context. Read the slices' sizes, blockers
   and assignees in `plan.json`. When the plan already has slices in Jira
   (a `jira.json` sits next to it), run `jira status --slug <SLUG>` first:
   Jira says where work stands, the plan what is wanted. Schedule the
   remaining slices around Done and In Progress work (`--not-before` the
   day after it ends), say which of those slices' dates the new split would
   move, and remember that a Sub-task a teammate added (`not in plan`) still
   takes its assignee's time; ask the person how to count it.
2. `jira schedule --slug <SLUG> --from ... --weeks ... [constraints]`. It
   prints the table and writes `start` and `end` into `plan.json`; nothing
   goes to Jira.
3. Show the table and anything that spilled past the window. Adjust sizes
   or constraints with the person and run it again until they accept it.
4. `plan render --open`: the Gantt shows bars, Blocks arrows and the load
   row per person.
5. An approved plan turns stale: the person approves it again. When its
   slices are already in Jira, `jira sync --slug <SLUG>` then moves the
   dates: show the person its dry run verbatim and run `--apply` only on
   their explicit yes to it.

## An Epic or Story in Jira

1. Re-schedule from today unless the person says otherwise. Jira has no
   size field: every Jira ticket is M unless `--size KEY:S|M|L`, so propose sizes
   with a one-line reason each.
2. `jira schedule <KEY> --from ... --to ... [constraints]`: the dry run.
   Jira tickets In Progress, Done or Closed keep their dates; the Epic or Story
   named is never changed; a Story with Sub-tasks takes their span.
3. Iterate with the person, showing each dry run as it prints, until they
   say yes to the last one, then `jira schedule <KEY> ... --apply` with
   the same flags; the guard asks them
   once. Old and new dates go to the schedule log.

## Pitfalls

- Turning a preferred order into a blocker to force a sequence; use
  `--not-before` instead.
- Changing sizes to make a window fit without saying so.
- Presenting the dates as a commitment.
- Dropping earlier constraints on a re-run: every run takes the full set.
