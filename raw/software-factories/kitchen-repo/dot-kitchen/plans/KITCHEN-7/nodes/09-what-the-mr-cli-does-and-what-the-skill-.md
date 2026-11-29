---
type: grilling
status: closed
blocked_by: [1, 2]
claimed_by: ""
gist: "mr CLI does mechanical steps and budgets from GitLab; skills do judgement; short\
  \ repeatable wait; GitLab facts like Jira"
---
# What the mr CLI does and what the skill does

## Question

Which steps of the push gate and the MR loop are mechanical enough for an mr CLI (push through the gate, create, wait, job logs, reply, re-request, resolve, request review) and which stay judgement in the skills?

## Answer

Decided with the person, 2026-10-25.

- The `mr` CLI does the mechanical steps and the checks done in code; the
  skills do the judgement: triage, fixes, decline wording, the order of
  steps (re-request before push) and the stop decision.
- Commands:
  - `mr push`: the push gate. Runs tests, pre-commit, branch rules, commit
    hygiene and `acr local`, prints the results, and pushes only when they
    pass. Fixing failures is the skill's job.
  - `mr create`: title with the Jira key, description rendered from data,
    the person assigned, squash and remove-branch set, the bot as reviewer.
    The guard asks here, once per loop.
  - `mr status`: pipeline and jobs, the bot's verdict on the head commit,
    open bot threads, comments from people.
  - `mr wait`: blocks until the pipeline or a job finishes, or a timeout.
  - `mr logs <job>`: a failed job's log, trimmed to the failure.
  - `mr reply <thread>`: posts a reply into a thread.
  - `mr rerequest`: re-requests the bot, keeping other reviewers.
  - `mr retry <job>`: retries a job.
  - `mr resolve <thread>`: resolves a thread; refuses one a person started
    or replied in.
  - `mr ready`: adds the person as reviewer.
- Budgets are enforced by the CLI, counted from GitLab with no local state:
  `mr status` counts review rounds (bot reviews per head commit) and CI-fix
  rounds (pipelines); `mr push` and `mr rerequest` refuse past the budget
  (3 review rounds, 2 CI-fix rounds, 3 retries per gate check) and print the
  stuck reason.
- Waiting: `mr wait --timeout N` (default 100 s) returns "finished" or
  "still running" and the skill repeats it. In Hermes the skill may run it
  in a background terminal with notify for long waits. One command works in
  both harnesses.
- GitLab facts follow the Jira shape: `~/.config/kitchen/gitlab/<instance>.yaml`
  holds the URL, bot user and review job name; KITCHEN.md overrides per
  project; the token comes from the environment; `mr check` verifies the
  facts read-only.
