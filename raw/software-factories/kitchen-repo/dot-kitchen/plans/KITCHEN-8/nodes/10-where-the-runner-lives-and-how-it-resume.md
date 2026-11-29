---
type: grilling
status: closed
blocked_by: [2]
claimed_by: ""
gist: "State in <git-common-dir>/kitchen/implement/<slug>/ (state.json, events.jsonl, per-attempt\
  \ brief, report, log); implementers run detached under their own 60-min timer and\
  \ outlive the session; implement status reconciles on resume; one Coordinator per\
  \ plan, other plans in parallel; a new session takes a plan over only after asking the person"
---
# Where the implement state lives and how a session resumes

## Question

Where does `implement` keep a plan's state (file, location, shape), how does a new session resume a plan's implementation loop after a closed or crashed session without starting work twice, and what happens to implementers running when the session ends?

## Answer

Decided with the person, 2026-10-25.

- `implement` keeps a plan's state in `<git-common-dir>/kitchen/implement/<slug>/`,
  shared by the main checkout and every worktree, never committed:

      state.json      slices: state, branch, worktree, base; attempts;
                      accepted doubts; open questions
      events.jsonl    one line per change, read by the board and notices
      S-1/1/brief.md
      S-1/1/report.json
      S-1/1/output.log

- `implement spawn` starts implementers detached, each under its own
  60-minute kill timer, so they finish when the session closes or crashes;
  their reports wait in the state for the next session.
- A new session picks the loop up with `implement status`, which reconciles:
  running implementers are left alone, finished ones with a report are
  triaged, dead ones without a report count as an invalid attempt (Budgets
  and stuck slices, 08) with the branch's work kept, and waiting questions
  are asked again.
- One Coordinator per plan: `implement` refuses a second session driving the
  same plan, while sessions on other plans run in parallel. Reading the state
  (`implement status`) always works. The session that drives a plan holds it
  until it ends, however long it waits on the person; a new session asks the
  person before taking the plan over (`--take-over`), after a crash or a
  closed session.
