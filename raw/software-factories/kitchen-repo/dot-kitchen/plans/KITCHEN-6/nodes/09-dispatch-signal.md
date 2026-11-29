---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "A kitchen dispatch command records the person's approval in the plan folder; whole\
  \ plan or named Sub-tasks; loop sets In Progress and comments the MR; assignee is\
  \ the person"
---
# Dispatch signal

## Question

What marks a Jira ticket as ready for an agent to pick up, given the team workflow has no ready status, and who sets it?

## Answer

Decided with the person, 2026-10-24.

- Dispatch is a kitchen command the person runs, like `plan approve`: it
  records the dispatch approval in the plan folder and the Dispatcher reads
  that record. The guard keeps agents from running it. Jira carries no
  ready marker.
- It refuses unless the plan is approved and not stale and its Jira tickets
  exist in `jira.json`.
- The default unit is a whole plan's Story, its Sub-tasks run in blocking
  order; the person can name specific Sub-tasks and keep the rest for
  people.
- While agents work, the loop moves a Sub-task to In Progress when a worker
  starts and comments the MR link. Done, Blocked and ON HOLD stay the
  person's decisions.
- Dispatched Sub-tasks are assigned to the person: their token writes and
  they own the merge.
