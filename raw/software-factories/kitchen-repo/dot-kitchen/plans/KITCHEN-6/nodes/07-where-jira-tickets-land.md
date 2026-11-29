---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "One Story per plan (the plan), Sub-tasks per slice (one-slice plan: Story alone);\
  \ Epic named in plan, KITCHEN.md default, never created; initiative label on every\
  \ issue"
---
# Where Jira tickets land

## Question

Which issue type does each slice become (Story, Task or Sub-task), and how are the project, the stage Epic and the initiative label chosen for a plan?

## Answer

Decided with the person, 2026-10-24.

- One Story per plan; each slice is a Sub-task under it (native `parent`).
  The one-session sizing of Slicing rules (04) applies to the Sub-tasks.
- The Story carries the plan: title, problem and solution, all acceptance
  criteria, plan link. Each Sub-task carries one slice in the shape of Jira
  ticket shape (03). Blocks links run between Sub-tasks.
- A plan with one slice is a Story alone, carrying that slice.
- Prefactoring and expand, migrate and contract tickets are Sub-tasks like
  any slice.
- The Epic is named in `plan.json`; the ticket writer proposes the project's
  current stage Epic from `KITCHEN.md` and the person confirms it in the
  walkthrough. The Story attaches through Epic Link (customfield_10101).
- Kitchen never creates Epics or Initiatives: a stage starts at the Friday
  gate review and Parent Link is set only in the UI. If the Epic is missing,
  the step stops and names it.
- The initiative label goes on the Story and every Sub-task, as the
  Confluence rules page says. No per-plan label.
