---
name: push-gate
description: Push the current branch only through the push gate - run mr push, fix what fails and run it again within its limits, merge origin/<target> in when the branch is behind, never force-push or rebase, and report to whoever ran it when it is stuck. Use whenever commits are to leave the machine, on their own or as a step of mr-loop.
metadata:
  kitchen:
    trigger: commits ready to leave the machine; mr-loop runs it before the MR and before every push of a round
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: mr push printed "pushed <branch> at <sha>", or the gate is stuck and the stuck report is with the caller
    status: mr status
    evidence: the mr push output in the session; <git dir>/kitchen/gate.json
    env: [GITLAB_TOKEN]
---

# Push gate

Nothing leaves the machine except through `mr push`. It runs the checks in
order, stops at the first that fails, and pushes only when they pass. Your
part is fixing what fails; the counting and the push are the command's.

Write commit subjects and MR text by the `writing` skill. The commit-msg
hook and `mr create` print `warn` lines on them. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## Environment

`mr` needs `GITLAB_TOKEN` (a GitLab personal access token with `api`
scope) in its process environment. It lives in your harness's own
environment: Hermes loads it from `~/.hermes/profiles/kitchen/.env`, OpenCode from the
environment it was started in. Kitchen never stores it and reads no token
from `~/.config/kitchen/.env`. When `mr` says it is not set, stop and tell
the person where it goes; never ask them to paste it into the chat, and
never print, echo or `cat` it (the guard blocks that).
When `kitchen doctor --project` reports it set, it is already in your
environment: run `mr` directly and never load a `.env` file yourself.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## What `mr push` runs

One printed line per check (`ok`, `fail`, `skip`), in this order:

1. The project's checks: the commands under `gitlab.checks` in
   `.kitchen/KITCHEN.md` (for kitchen: the tests and pre-commit).
2. `branch rules`: not a protected branch, not the target, named by gitflow
   (`feature/`, `bugfix/`, `hotfix/`, `chore/`), and after `git fetch` not
   behind `origin/<target>`. The target follows the branch type: `develop`
   for a feature or chore, the open `release/<x.y.z>` for a bugfix
   (`develop` when none is open), `main` for a hotfix. A `release/<x.y.z>`
   branch is refused before any check: a person promotes it.
3. `commit hygiene`, for the branch's own commits: the commits ahead of
   `origin/<target>` that are not on a base branch. A plan slice's base
   branches are the branches of its blockers, so a stacked branch is judged
   without its blockers' commits, noted as `N commit(s) of <branches> left
   out`. A commit led by another slice's key that a branch of that slice
   holds is left out too. Each own commit needs a one-line
   message, no AI attribution, no added line that looks like a secret, and
   the subject's Jira key. When the task has a ticket (the key `mr create`
   takes, from the branch's plan or name), every subject leads with it as
   `KEY-123: Subject`; a keyless subject or another key fails, and the line
   shows the subject as it should be. A merge commit may go without it, and
   a keyless commit already on `origin/<branch>` is left as it is, since
   rewording it needs a force-push. A keyless commit whose committer date
   is before the repository's start date for the key rule passes too, noted
   as `N commit(s) before the key rule (<date>) left as they are`; an amended
   commit gets a new date and is judged as new. With no ticket, any key fails, with
   `no ticket: no key`. After the failing lines the check prints a `fix:`
   line with the commands for the unpushed commits.

The gate runs no review: the review bot reviews the MR in GitLab CI.
`mr push --small`, only when the person says the change is small (the
`mr-loop` skill's small mode), pushes without re-requesting the bot.

A failing check prints at most 20 lines and exits 1 without pushing. The
lines tell why the check failed: for pre-commit, the failed hooks and
their output; for pytest, the short test summary. The last line,
`full log: <path>`, names the file that holds the full output. Read that
file only when the short lines do not explain the failure. When all pass it runs a plain `git push -u origin <branch>` and
prints `ok    pushed <branch> at <sha>`. With an open MR and new commits to
push, the gate re-requests the review bot first and prints `ok
re-requested review from @<bot> on !<iid> for <sha>`. The pipeline the push
starts then reviews the new head. Do not run `mr rerequest` for that push.
When the review rounds are spent, the gate prints a `skip` line for the
re-request and pushes. `mr push --dry-run` runs the checks
and does not push.

After the checks the gate prints one `warn  data: <n> added lines of
<kinds> files under <folder>/; ...` line per top-level folder that adds more
than 300 lines of data: files under a
`gitlab.data_paths` glob of `.kitchen/KITCHEN.md`, or json, csv, diff, log
and txt files. The push goes on. Data does not belong in an MR: move it to
a local folder the project ignores, unless the person says it belongs.

Limits the command enforces before any check runs, printing
`fail  not running the push gate: <reason>`:

- one check that failed on 3 runs of the gate for the branch;
- once the MR exists, its CI-fix rounds (2), counted from GitLab.

## Procedure

1. Commit the work: one-line imperative messages, no body, no trailers, no
   AI attribution, every subject led by the task's Jira key
   (`KEY-123: Subject`) when it has a ticket and by no key when it has
   none; `git show --stat HEAD` shows only the intended files.
2. `mr push`.
3. On `ok    pushed`, report the line to the caller and stop.
4. On a failing check, fix it and run `mr push` again:

   | Failing check | Fix |
   | --- | --- |
   | a project check (tests, pre-commit) | read the output, fix the code or the test, commit; a formatter that rewrote files needs those files committed |
   | a quality hook (`quality checks`, `quality grandfathered check`) | a break the change added: fix it, never raise a count to pass; a count that dropped: `quality grandfathered write` and commit the lowered file; breaks a kitchen upgrade brought (`kitchen doctor` names them): `quality grandfathered write` in a commit of its own, then they wait for tech-debt intake |
   | `branch rules`: behind `origin/<target>` | `git merge origin/<target>`, resolve any conflict, run the checks, commit the merge; never rebase |
   | `branch rules`: protected or not gitflow | stop: the work belongs on a branch from `wt new`; tell the caller |
   | `commit hygiene` | a key problem: run the `fix:` commands it prints. Only the last commit wrong and not pushed: `git commit --amend -m "KEY-123: Subject"`. Earlier unpushed commits: fold them into one keyed commit with `git reset --soft <oldest>^` and `git commit -m "KEY-123: <the work in one line>"`, which rewrites only commits not pushed yet, with no rebase and no force-push; check `git show --stat HEAD`. A merge commit among them goes to the caller, unless nothing of the branch is on origin: then the `fix:` line folds from the merge base, merge commits included, and you run it. A wrong key already pushed goes to the caller. A secret or a message problem on the last unpushed commit: `git commit --amend`; on an earlier commit, or a secret already pushed (the person rotates it), it goes to the caller. The secret line names `path:line` |

   Every failed check is also appended to the signal journal as a quality
   signal, quietly, for a later retro; nothing for you to do.
5. Stuck: the same check fails again after your fix, a fix needs a change
   to the approved plan or to CI configuration, or `mr push` refuses with a
   limit. Do not push another way. Report to whoever ran the gate (the
   person, or `mr-loop`) with a **stuck report**: the check, what you tried,
   the last failing output, what you need.

## Pitfalls

- `git push` by hand, `--force`, `--force-with-lease` or a rebase onto
  `develop`. The guard blocks force-pushes and pushes to protected
  branches; the gate is the only way out.
- Running a check differently from CI. The project's checks are the
  commands CI runs (for example `pre-commit run --all-files`, not only
  `ruff check`); fix against their output.
- Amending a commit already pushed. Once a commit is on the remote, a fix
  is a new commit.
- A pre-commit hook that stashes the unstaged tree can leave a file out of
  the commit: check `git show --stat HEAD` and `git status` after every
  commit.
- A secret hit on a test fixture (a fake `glpat-...` or `AKIA...` string, a
  variable named `SECRET`): split the literal so its value stays the same
  (`"glpat-" + "a" * 20`), or rename the variable. Never change what the
  test expects.
- Trust the gate's `path:line` for a secret hit. The harness may redact or
  cut such strings in its file views, so the line can look unmatchable in
  your view. Do not scan the file again.

## Verification

The last `mr push` line is `ok    pushed <branch> at <sha>` and
`git status --short` is clean, or the caller has the stuck report.
