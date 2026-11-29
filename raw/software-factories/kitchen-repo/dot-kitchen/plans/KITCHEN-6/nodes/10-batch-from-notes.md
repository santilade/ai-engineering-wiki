---
type: grilling
status: closed
blocked_by: [3, 5]
claimed_by: ""
gist: "plan.json kind batch: several Stories with Sub-tasks, no seams or risk; lives in\
  \ the repo it concerns or ~/projects/jira (no link there); optional assignee; same\
  \ walkthrough and creation"
---
# Batch from notes

## Question

How does a batch of Jira tickets for teammates, drafted from notes rather than from a code plan, go through the same reviewed path when the plan format expects test seams and touched modules?

## Answer

Decided with the person, 2026-10-24.

- A batch is `plan.json` with kind `batch`: no test seams, touched modules
  or risk; several Stories, each with Sub-tasks. Ticket shape, approval, dry
  run, creation step, `jira.json` and the existing-Epic rule are the same as
  for a plan.
- It lives in `.kitchen/plans/` of the repo the work is about; when it spans
  several repos or none, in `~/projects/jira` set up with `kitchen init`.
- `~/projects/jira` has no git remote, so tickets of a batch kept there carry
  a summary of the notes in Context and no plan link; the batch stays on the
  person's machine.
- Any Story or Sub-task may name a Jira user as assignee, set on create and
  shown in the dry run; unnamed stays unassigned.
- Drafting uses the same walkthrough as Slicing rules (04): numbered list
  with title, blocked by and owner, until the person says go. Notes are
  linked in Context where a link exists.
- Shared rules live once in the batch and are linked, never copied; where no
  link exists they appear once in the Story.
