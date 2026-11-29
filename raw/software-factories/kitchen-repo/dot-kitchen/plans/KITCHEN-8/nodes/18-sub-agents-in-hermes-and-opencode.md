---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Hermes delegate_task: up to 10 in-process children, background from an interactive\
  \ session, JSON summaries, 250 iterations, no wall clock; OpenCode task: parallel\
  \ children, parent waits, agent steps unlimited; neither sets a child's directory\
  \ (workdir or absolute paths into a wt worktree); the guard sees child calls but\
  \ with the coordinator's role, profile and cwd"
---
# Sub-agents in Hermes and OpenCode

## Question

How do Hermes and OpenCode run sub-agents from a session: can each work in its own worktree, run in parallel, with which limits (turns, time, tokens), how do they report back, what context do they get, and does the kitchen guard see their tool calls with a worker role?

## Answer

Both run sub-agents in the session process: Hermes `delegate_task` runs up to 10 children in the background and returns one JSON summary message (250-iteration cap, no wall clock by default). OpenCode's `task` runs several children per message with the parent blocked (agent `steps`, unlimited by default) and returns the child's last text. Neither takes a working directory, so a child reaches its `wt new` worktree only through `workdir` or absolute paths (OpenCode also needs an `external_directory` allow). The kitchen guard sees every child call, but with the coordinator's role, profile and cwd/branch, so marking a child as `implementer` needs a guard or plugin change, or separate `hermes -p implementer` processes. See [research/18-sub-agents-in-hermes-and-opencode.md](../research/18-sub-agents-in-hermes-and-opencode.md).
