# Merge requests

`mr` takes a finished branch to your review on GitLab. It talks to GitLab's
REST API (v4) with your token and does the mechanical steps; two skills do
the judgement around it.

```bash
mr check                 # facts and token vs live GitLab; read-only
mr push [--dry-run] [--small]  # the push gate, then a plain git push; --small: your small change, no bot re-request
mr context               # what the MR's Problem and Solution are written from; read-only
mr create --title "..." --problem "..." --solution "..." --change "..." --change "..." \
  [--review-notes "..."] [--draft] [--small] [--dry-run]   # --small: no bot reviewer, a Review bot line in the description
mr status [--json]       # pipeline, jobs, the bot's verdict, threads, comments, rounds; read-only
mr wait [--job NAME] [--timeout 100]   # exit 0 passed, 1 failed, 3 still running, 4 nothing to wait for
mr logs <job>            # the failed part of a job's trace; read-only
mr reply <thread> --body "..." | --body-file FILE
mr resolve <thread>      # only threads the bot started and no person replied in
mr rerequest [--extra-round]  # re-request the review bot, keeping every other reviewer; --extra-round: one round past the limit, asks you
mr retry <job>           # one job of the MR's head pipeline
mr ready                 # add you as reviewer, keeping the bot
```

**The push gate** (`mr push`, skill `push-gate`) is the only way commits
leave the machine. In order, one line each, stopping at the first failure:
the project's checks (`gitlab.checks` in `.kitchen/KITCHEN.md`, for kitchen the
tests and pre-commit), branch rules (not protected, named by gitflow, not
behind `origin/develop`: merge it in, never rebase), commit hygiene on
the branch's own commits (a stacked slice's blockers' branches left out:
one-line messages, no AI attribution, no line that looks like a secret,
and on a branch with a task key every subject led by it as `KEY-123:
Subject`, with `fix:` commands for the unpushed commits that lack it; a
merge commit stops the fold unless nothing of the branch is on origin),
and a `warn  data:` line per folder that adds over 300 lines of data
files (`gitlab.data_paths` names the data folders). The review bot
reviews the MR in CI. The gate pushes only when the checks pass, never forced;
with an open MR and new commits it re-requests the review bot just before
the push. A check
that failed on 3 runs, or an MR whose 2 CI-fix rounds are spent, makes it
refuse with the stuck reason. Local counts live in `<git dir>/kitchen/`;
rounds on the MR are counted from GitLab.

**The MR loop** (skill `mr-loop`) runs when you ask for it, and your asking
approves every write it makes on that MR; the guard asks you once, at `mr
create`. The agent pushes through the gate, opens the MR (title led by the
task's Jira key, which kitchen resolves from the branch's plan or the branch
name, never from the epic; description rendered from data: Problem and
Solution written from the plan for a reviewer who has not read it (required
when a plan names the branch), what changed, How to review when something
stands out, Door, Blast radius, Risk score, Acceptance criteria, Evidence; ready unless you ask for a
draft, since the bot does not review drafts), then loops: `mr wait`
(bounded, repeated; Hermes may wait in a background terminal with
notify), `mr status`, failed jobs read with `mr logs` and fixed through the
gate or retried once when the failure is infra, and review rounds with the
bot using `address-review`: fix, decline with a written reason in the
bot's thread, or note; push through the gate, which re-requests the bot
first; `mr resolve` on
the bot's threads once the fix is pushed. Budgets: 3 review rounds and 2
CI-fix rounds per MR. It stops when the head commit has a green pipeline
and the bot's pass (`mr ready` adds you as reviewer), or when it is stuck
(the same failure twice, a round with no new diff, a declined finding
raised again, a budget spent). Either way it ends with a hand-off report in
the session: what was done, rounds used, declines, flaky tests, people's
comments (never answered by the agent) and the stuck report. Nothing is
merged, nothing changes in Jira, and nothing is sent outside the session.

`address-review` also serves a review you paste by hand: it stages the
verified fixes for you to commit and hands the declines over as a
copy-paste reply.

Every command needs:

- instance facts: `~/.config/kitchen/gitlab/<instance>.yaml` (URL, review
  bot user, review job name, the bot's note markers; start from
  `src/kitchen/core/templates/gitlab/example.yaml`), and a `gitlab:` block in the
  project's `.kitchen/KITCHEN.md` (`instance`, `project`, `target_branch`, `checks`,
  `data_paths`)
  that overrides them;
- `GITLAB_TOKEN`, a personal access token with `api` scope, from the
  process environment only. Keep it where your harness keeps its
  environment (Hermes `~/.hermes/profiles/kitchen/.env`, OpenCode's environment); kitchen
  never writes or reads it from `~/.config/kitchen/.env`.

`kitchen setup` prints, per harness, one block naming the variables the
shipped skills need (their `metadata.kitchen.env`) that are not set, how to
get each, and where it goes: `~/.hermes/profiles/kitchen/.env` for Hermes, `export` lines in
your shell profile for OpenCode. Optional ones (`CONFLUENCE_URL`,
`CONFLUENCE_PERSONAL_TOKEN`) are listed apart. For Hermes it also adds every
such name to `terminal.env_passthrough` in the profile's `config.yaml`, keeping
the entries already there, so Hermes passes them to its terminal. It never
reads or writes a value. What each variable is and how to get it lives in
`src/kitchen/core/templates/env/variables.yaml`; a skill naming a new variable
needs no code change. A non-secret such as `JIRA_URL` in
`~/.config/kitchen/.env` counts as set; a token there is ignored.

`kitchen doctor` reports the same variables, with the same hints, as set or
missing (never their values), warns when one is missing from Hermes'
`terminal.env_passthrough` or a token is left in kitchen's env file, and
names Hermes skills that the kitchen ones replace (`gitlab-mr-creation`,
`gitlab-mr-inspection`, your own `address-review`) for you to remove.
