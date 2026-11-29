---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Guard ask never reaches a person headless: hermes -z (YOLO) likely auto-approves\
  \ it, hermes chat -q and kanban deny it, OpenCode run turns it into a tool error;\
  \ block holds everywhere. hermes -z: --skills, -m, --usage-file, no worktree or\
  \ hard timeout; opencode run: -m, --dir, --format json, no worktree/skills/timeout;\
  \ kanban has worktrees, max-runtime, failure limit, idempotency key, untried here"
---
# How headless workers run

## Question

How do hermes -z and opencode run behave as headless workers: worktree, skills and model flags, exit status, timeouts, output and report files, cost, and do the kitchen guard and its ask decisions work with no person present?

## Answer

Both run headless and neither hangs on the kitchen guard. `block` is enforced in both, but `ask` never reaches a person: it is effectively auto-approved under `hermes -z` (YOLO), denied at once under `hermes chat -q` and kanban workers, and turned into a tool error by the OpenCode plugin (whose `permission.ask` hook OpenCode 1.18.32 never fires). `-z` has `--skills`, `-m`, `--usage-file` (cost JSON) and exit codes 0/1/2/130, but ignores `--worktree` and has no hard timeout. `opencode run` has `-m`, `--dir`, `--format json` (per-step cost) and exit codes 0/1, and no worktree, skills or runtime flag. Hermes kanban provides worktree workspaces, `--max-runtime`, a failure limit of 2 and `--idempotency-key` in source, but none has been tried here. Findings: [research/02-how-headless-workers-run.md](../research/02-how-headless-workers-run.md).
