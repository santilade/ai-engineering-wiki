---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Coordinator runs jira start for the slices it starts, one ask per call; jira start\
  \ drops --mr and its comment, assigns and moves to In Progress; no dispatch needed,\
  \ any slice of an approved plan; nothing outward without Jira"
---
# Jira at work start

## Question

jira start today moves the Sub-task to In Progress with an MR link; KITCHEN-7 decided In Progress belongs at work start with no MR link. When and how does the runner call it, and what changes in jira start?

## Answer

Decided with the person, 2026-10-25.

- A delegated slice's Jira issue goes to In Progress when its implementer
  starts: the Coordinator runs `jira start <keys> --apply` for the slices it
  is about to start, in one call, and the guard asks the person once per
  call in their session.
- `jira start` drops the MR link: no `--mr` and no comment. It assigns the
  issue to the token's owner unless it is already theirs and moves it to In
  Progress. The MR shows on the ticket through GitLab's Jira integration and
  the key in the MR title. The `gitflow` skill's line about running it once
  the MR is open changes to work start.
- `jira start` works for any slice with a Jira key in an approved plan, so a
  manual session can start one too; the dispatch gates only `implement`.
- Plans without Jira do nothing outward at work start; `implement status`
  shows the slice as building.
