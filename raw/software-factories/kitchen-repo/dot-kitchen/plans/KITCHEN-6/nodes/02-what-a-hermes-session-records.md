---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "state.db sessions and messages hold cwd, git, tool calls; read-only safe but internal;\
  \ hermes sessions export is the stable interface"
---
# What a Hermes session records

## Question

What does Hermes keep about a session (messages, tool calls, cwd, git branch, timestamps) that a drift check could read as evidence of work done on a project, where is it stored, and how stable is that store?

## Answer

Hermes keeps sessions in `~/.hermes/state.db` (SQLite, WAL): the `sessions`
table has cwd, git branch and repo root, title, source and timestamps; the
`messages` table has every message with its tool calls and arguments. A
read-only connection is safe while Hermes runs, but the schema is internal
and versioned (v31). The stable interface is `hermes sessions list` and
`hermes sessions export` (filters by cwd, branch, date). Findings:
[research/02-what-a-hermes-session-records.md](../research/02-what-a-hermes-session-records.md).
