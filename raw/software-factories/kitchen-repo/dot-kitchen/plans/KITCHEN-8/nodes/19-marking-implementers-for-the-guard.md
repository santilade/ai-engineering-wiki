---
type: grilling
status: closed
blocked_by: [18]
claimed_by: ""
gist: "Implementers are separate processes from implement spawn (KITCHEN_ROLE=implementer,\
  \ the slice's worktree, hard timeout), waited on with implement wait; the guard\
  \ locks a building slice's worktree to its implementer so the Coordinator cannot\
  \ do the work; same harness and model as the session"
---
# Marking implementers for the guard

## Question

The guard sees a sub-agent's tool calls with the Coordinator's role, profile and working directory: how is an implementer marked so worker rules apply (no outward writes, its own worktree's branch checked), in Hermes and in OpenCode, and do implementers run as in-session sub-agents or as separate processes?

## Answer

Decided with the person, 2026-10-25.

- Implementers run as separate processes, not in-session sub-agents:
  `implement spawn <slice>` starts the implementer headless in the slice's
  worktree, with `KITCHEN_ROLE=implementer` and a hard timeout, and the
  Coordinator waits with `implement wait` (bounded and repeated, like `mr
  wait`; in Hermes it may wait in a background terminal with notify). The
  guard then sees the implementer's own role, directory and branch, so the
  worker rules apply as they are and its asks are blocks (one-shot runs).
- Worktree lock: while a slice is building in the implementation loop, the
  guard lets only that slice's implementer write in its worktree. The
  Coordinator cannot do the work itself; after a failure its only way on is
  another attempt, which `implement` counts. Slices built by hand are not in
  the loop, so their worktrees are never locked.
- What the Coordinator gets back is structured: the implementer report,
  `implement check` results, and the implementer's log to read on demand,
  which keeps its context small.
- Implementers use the same harness and model as the person's session: a
  Hermes session spawns Hermes implementers, an OpenCode session OpenCode
  ones; the harness can be overridden in config.
- Why not sub-agents (research 18): their tool calls reach the guard with
  the Coordinator's role and directory, so neither worker rules nor the lock
  could tell them apart, their limits are harness settings, and they end
  with the session.
