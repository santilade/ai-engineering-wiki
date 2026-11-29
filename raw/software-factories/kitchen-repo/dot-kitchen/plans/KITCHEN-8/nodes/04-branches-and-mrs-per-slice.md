---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "One branch, worktree and MR per slice (per Sub-task, or the Story when it carries\
  \ its only slice); blocked slices stack on their built blockers' branches; names\
  \ from the slice's key via wt; mr create refuses until blockers are merged"
---
# Branches and MRs per slice

## Question

Does each slice get its own branch and MR into develop, or do a group's slices share a branch, and how does a slice blocked by another wait: until the blocker is merged, or stacked on its branch?

## Answer

Decided with the person, 2026-10-25.

- One branch, one worktree and later one MR per slice. In Jira terms that
  is one MR per Sub-task, and one MR for a Story that carries its only
  slice (`on_story`). Each merges and closes on its own.
- A slice blocked by another starts once its blocker is built, branching
  from the blocker's branch; with several blockers, from their branches
  merged together. Work flows without waiting for the person's merges. Its
  MR shows the blocker's commits until the blocker merges; the MR loop then
  merges `origin/develop` in as usual.
- Branch names come from the slice's own key through `wt`: with Jira
  `feature/<Sub-task or Story key>-<slug>`; without Jira
  `feature/<plan key>-S<n>-<slug>` (the slice id leads the slug). Manual and
  delegated work use the same names.
- MRs open in blocking order: `mr create` refuses a slice whose blocker is
  not merged into develop yet and names the blocker.
