---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "implement CLI (mechanics, state, limits) plus implementation-loop skill in the person's\
  \ session as Coordinator, one implementer sub-agent per slice; replaces script runner,\
  \ typed Coordinator and Dispatcher for now"
---
# Architecture of the implementation loop

## Question

Script runner with a typed Coordinator and headless workers, as the operating model says, or a CLI for the mechanics with a coordinator skill in the person's session and harness sub-agents?

## Answer

Decided with the person, 2026-10-25.

- The implementation loop is a CLI plus a skill, as the MR loop is: the
  `implement` CLI does every mechanical step and holds the state per plan
  (dispatch check, order, base branches, worktrees, checks, attempts,
  limits, board data) and refuses what breaks a rule; the person's Hermes or
  OpenCode session, as Coordinator with the `implementation-loop` skill,
  makes the judgement calls and starts one implementer sub-agent per slice.
- The person dispatches first (the guard keeps `jira dispatch` theirs), then
  asks the session to implement the dispatched slices; `implement` refuses
  any slice not dispatched.
- The Coordinator keeps its context small: it reads `implement status` and
  the implementers' short reports, not their work. A closed or crashed
  session loses nothing; a new session with the skill continues from the
  CLI's state.
- This replaces, for now, the operating model's script runner, typed
  Coordinator and headless workers. A script with a typed agent can later
  take the session's place behind the same CLI. The Dispatcher role is
  retired: its work is `implement start` and `implement next`.
- Names, decided with the person: implementation loop, `implement`,
  `implementation-loop`, Coordinator, Implementer, Brief, Implementer
  report, Doubt, Attempt, Validations, Base branch, Slice kind, Slice state
  (written to the ontology on this branch).
