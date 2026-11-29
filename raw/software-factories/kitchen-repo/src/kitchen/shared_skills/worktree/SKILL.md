---
name: worktree
description: One git worktree per ticket with the wt CLI. Use when starting or finishing work on a ticket, or when several tickets are in flight.
metadata:
  kitchen:
    trigger: start or end of work on a ticket
    runtime: script
    writes: none
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: the worktree exists (new) or is gone (rm)
    evidence: wt ls output
---

# Worktrees

## When to use

Every ticket gets its own worktree so parallel sessions never share a
working tree, and a fresh session resumes from files on disk rather than
from inherited context.

## Procedure

1. `wt new PROJ-123 --name short-name` creates `feature/PROJ-123-short-name`
   from `origin/develop` and a worktree at `<repo>.worktrees/PROJ-123`. A
   second call for the same key prints the existing path. `--type bugfix`
   starts from the open `release/<x.y.z>` branch (`develop` when none is
   open), `--type hotfix` from `main`; `--base` names another base.
2. `cd "$(wt path PROJ-123)"` and work there. Commit often; the worktree is
   the slice's memory.
3. When the MR is merged: `wt rm PROJ-123 --delete-branch`. The branch
   delete refuses if anything is unmerged, which is the safety.
4. `wt ls` shows every worktree and its branch; the main checkout is marked
   with `*`.

## Pitfalls

- Never run `wt` with a key that is not a ticket. Branch names are the link
  back to Jira.
- `wt` makes no release branch: a release branch is named for a version
  and a person cuts it (the `gitflow` skill).
- `results/` from a local Code reviewer run must be gitignored in the
  worktree; check before the first commit.

## Verification

`wt ls` lists the worktree on the expected branch; `git -C "$(wt path KEY)"
status` is clean after each commit.
