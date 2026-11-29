---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Hermes TUI has no board (only web dashboard and desktop; terminal has list, stats,\
  \ watch; state in ~/.hermes/kanban.db); Pocock uses GitHub Issues plus sandcastle,\
  \ no board; poteto's noodle had a web kanban, replaced by per-agent chat; a kitchen\
  \ Textual board needs a new dependency and runner state that does not exist yet"
---
# Board views for agent work

## Question

What board views exist for watching agent work: does the Hermes TUI have the Kanban view the Hermes web UI has, what do Matt Pocock and poteto use or ship for tracking parallel agent work, and what would a Textual TUI over kitchen's state need?

## Answer

The Hermes TUI has no Kanban view: the board is a web-dashboard plugin (and a desktop-app page), while the TUI and CLI only print `hermes kanban list`/`stats` text and a `watch` event stream over `~/.hermes/kanban.db` (SQLite, readable by another tool). Matt Pocock uses GitHub Issues as the board (labels, assignee as claim, blocked-by edges, driven by `sandcastle`), and poteto built a kanban web UI for `noodle` and then replaced it with a chat-style channel view; terminal boards exist elsewhere (Backlog.md, claude-squad, agent-deck). A kitchen Textual TUI needs a new dependency, reads `plan map --json`, `jira.json`, `jira status --json`, `wt ls` and per-worktree `mr status --json`, lacks a source for running/stuck runner state, and must stay read-only. Findings: [research/14-board-views-for-agent-work.md](../research/14-board-views-for-agent-work.md).
