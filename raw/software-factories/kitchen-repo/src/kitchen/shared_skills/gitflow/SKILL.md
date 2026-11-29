---
name: gitflow
description: Branch, commit, push and release conventions for every kitchen project. Use before any git command.
metadata:
  kitchen:
    trigger: any git operation
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the change is on a feature branch with an open MR
    evidence: branch name, commits, MR link
    env: [GITLAB_TOKEN, JIRA_URL, JIRA_PERSONAL_TOKEN]
---

# Gitflow

Write commit subjects and MR titles by the `writing` skill: an imperative
verb phrase of at most about 8 words, no trailing period. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## When to use

Before creating a branch, committing, pushing or preparing a release in a
project that carries a `.kitchen/KITCHEN.md`.

## Procedure

1. Read `.kitchen/KITCHEN.md` for the protected branches. Default: `develop` is the
   integration branch, `main` is production.
2. Work only on a branch created by `wt new <KEY>`. `wt new` picks the base
   by type, and `mr` sends the MR back to the same branch:
   - `feature/<KEY>-<slug>` and `chore/<KEY>-<slug>`: from and to `develop`.
   - `bugfix/<KEY>-<slug>`: from and to the open release branch
     `release/<x.y.z>`, never through `develop` first. With no release
     branch open (the library profile), from and to `develop`.
   - `hotfix/<KEY>-<slug>`: from and to `main`.
   The ticket key is the identity; the slug is for people: give
   `wt new` a short one with `--name record-component-version` (a few
   meaningful words, at most 40 characters), not the whole title.
   Release branches are named for a version, not a ticket, and a person
   cuts them (step 6); `wt` does not make them.
3. Commit in logical units with a one-line imperative message and no body.
   Stage only what belongs to the unit; a pathspec on `git commit` keeps the
   rest staged. When the task has a ticket, every subject leads with its
   Jira key, a colon and a space: `KEY-123: Add the retry queue`. The key is
   the one `mr create` would put in the title, from the branch's plan or
   name. The commit-msg hook refuses a
   subject without it or with another key and prints the subject as it
   should be; the push gate's commit hygiene fails the same commits. A merge
   commit may go without it. The rule holds from the repository's start
   date on (`.git/kitchen/commit-key-rule.json`, set when kitchen first meets
   the repo); keyless commits made before it stay as they are, never reword
   them. A branch with no ticket (develop, `plan/<slug>`
   without one, a detached HEAD) takes no key. Never invent one, never
   borrow the style of other commits, never use the epic or initiative key.
4. Push only through the push gate (`push-gate`, which runs `mr push`).
   When the person asks for the MR, `mr-loop` opens it to the branch's
   target with `mr create` (title given without a key: kitchen leads it with the task's
   key and never takes a guessed one or the epic; the description rendered from
   data, ready unless they ask for a draft) and sees it through CI and the
   review bot. A branch behind its target (`origin/develop`, or for a
   bugfix or hotfix its release branch or `main`) gets the target merged
   in, never a rebase. Never push to a protected branch, never
   force-push, never merge. The guard blocks these; do not look for a way
   around it. When the ticket is a slice with a Jira key, run
   `jira start <KEY> --apply` when work on the slice starts: it assigns the
   issue to the person and moves it to In Progress. It also moves a To Do
   Story and Epic above the slice to In Progress. The MR shows on the
   ticket through GitLab's Jira integration and the key in the MR title.
   A plan slice's branch starts with `wt new` and goes to `mr-loop` like
   any other branch.
5. Planning runs on `plan/<KEY>`, created by `plan init`. Only planning
   files change there. It reaches develop through `plan publish` after the
   person approves the plan, never through a git merge or push. Publishing
   pushes to the shared develop: ask the person first and wait for their
   yes, for every publish, a later one that carries `jira.json` too.
6. Releases are a person's work. An agent never cuts a release branch,
   opens an MR to `main` from `develop` or a release branch, merges, or
   tags. Which profile the project follows is in `.kitchen/KITCHEN.md`
   prose; a project without environments follows the library profile.
   - Library profile (a tool or library, no environments): no release
     branch. `develop` reaches `main` by a reviewed MR, and a tag on
     `main` is the release.
   - Service profile (the project has environments): the person cuts
     `release/<x.y.z>` from `develop` when the work is ready, not by the
     calendar, and takes in only the features that are ready; a feature
     that fails QA is cut, not hidden behind a flag. The release branch
     is deployed to staging. Bugfixes land on the release branch, by a
     `bugfix/` branch and an MR into it; the version bump is committed
     on it directly. After staging sign-off the release branch goes to
     `main` by a fast-forward MR, the tag goes on that commit, and the
     release branch merges back into `develop`. One release branch is
     open at a time unless the person decides otherwise.
   - Hotfix: `hotfix/<KEY>` from `main`, fast-forward MR to `main`, tag,
     then `main` merges back into `develop`. A hotfix that reaches `main`
     while a release branch is in QA: the release branch merges `main` in
     before sign-off.
   - MRs into `main` merge by fast-forward only, never squash and never a
     merge commit, so the tag lands on the exact commit that was tested.
     `mr create` turns squash off for them.
   - A person cuts a tag only on `main` and never moves or reuses it. A wrong
     release gets a new version, not a moved tag.

## Environment

`mr` needs `GITLAB_TOKEN`; `jira start` needs `JIRA_URL` and
`JIRA_PERSONAL_TOKEN`. Tokens live in your harness's own environment:
Hermes loads them from `~/.hermes/profiles/kitchen/.env`, OpenCode from the environment it
was started in. Kitchen never stores a token and reads none from
`~/.config/kitchen/.env`; `JIRA_URL` may sit there or in the environment.
Never print, echo or `cat` a token (the guard blocks that).
When `kitchen doctor --project` reports them set, they are already in your
environment: run `mr` and `jira` directly and never load a `.env` file
yourself.

Read Jira through the `jira` CLI first: `jira status --slug <SLUG>` shows
each of a plan's issues (key, status, assignee, Target start and end,
summary, who last edited it), and `jira check` and `jira drift` cover the
project's facts and the work out of step. Send a direct HTTP GET with the
person's token only for what no `jira` subcommand shows (an issue's
description, say), and never write to Jira over HTTP.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Pitfalls

- A branch that tracks `origin/develop` instead of its own upstream looks
  normal until push. Report it; do not change tracking on your own.
- `git stash drop`, `reset --hard` and `clean -f` are blocked, and so is
  deleting a protected branch. Discarding work is a person's decision.
- `git branch -D` on another branch asks the person. Before it, say in
  chat which branch goes, why, and that `git reflog` gives its last commit
  back. When the ask times out or is declined, do not delete the branch
  another way.
- Do not rebase a branch that already has an MR with review threads; the
  threads lose their anchors.
- Never `git tag -f`, delete a pushed tag or push a tag again under the
  same name. A tag is the release; the next fix gets the next version.
- `mr push` and `mr create` refuse a `release/<x.y.z>` branch: the person
  promotes it. Report it and stop.

## Verification

`git status --short` is clean, `git log --oneline origin/develop..HEAD`
shows only this ticket's commits, and the MR link is in the final report.
