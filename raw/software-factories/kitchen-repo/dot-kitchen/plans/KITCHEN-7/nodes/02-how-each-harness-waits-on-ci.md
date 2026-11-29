---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Hermes: a background terminal with notify=true starts a new turn when it ends (foreground\
  \ calls cut at 420 s); OpenCode: no background shell, a bash call blocks for its\
  \ timeout (default 120 s) or an experimental background subagent reports back; outliving\
  \ the session needs cron or an outside script"
---
# How each harness waits on CI

## Question

How can a Hermes session and an OpenCode session wait for a pipeline or a review job without sleep-polling in the foreground, and get control back when it finishes?

## Answer

Hermes: a `terminal(background=true, notify=true)` process that exits on a terminal CI status fires one completion event that starts a new agent turn in the same session, so the agent ends its turn and resumes on completion; foreground calls are cut at 420 s by the generic tool deadline, and the process dies with the session unless `persist_on_release`. OpenCode 1.18.32 has no background shell or shell-completion notify: `bash` blocks for its `timeout` (default 120 s, no clamp found), so it waits with one long blocking call to a bounded wait command, or via the experimental background subagent (`OPENCODE_EXPERIMENTAL_BACKGROUND_SUBAGENTS`, off here) whose result is injected into the parent session. Waits that must outlive the session need an outside scheduler: Hermes cron `--no-agent`/`--monitor-script` (fresh session, 60 s tick) or an external script calling `opencode run --session <id>` / `prompt_async`.

Findings: [research/02-how-each-harness-waits-on-ci.md](../research/02-how-each-harness-waits-on-ci.md)
