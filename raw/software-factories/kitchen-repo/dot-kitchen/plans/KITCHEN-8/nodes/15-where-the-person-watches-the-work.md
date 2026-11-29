---
type: grilling
status: closed
blocked_by: [14]
claimed_by: ""
gist: "Hermes /board widget (read-only overlay like /map), implement status as text elsewhere;\
  \ columns Blocked, Ready, Building (agent or by hand), Waiting, Stuck, Built, In\
  \ review, Done; every plan of the repo incl. other worktrees; plan map and /map\
  \ scan all worktrees, tagged by branch"
---
# Where the person watches the work

## Question

Which board does the person use to see dispatched, running, stuck and ready slices across manual and delegated work: the Hermes Kanban, a kitchen Textual TUI, the map widgets, or Jira itself, and what does it read?

## Answer

Decided with the person, 2026-10-25.

- The board is a Hermes `/board` widget, an overlay like `/map` in the Hermes
  TUI, read-only and with no new dependency. In OpenCode and any shell,
  `implement status` is the plain-text view.
- Columns follow a slice's whole life: Blocked, Ready, Building (marked agent
  or by hand), Waiting on you, Stuck, Built, In review (MR open), Done
  (merged or Jira Done). Non-code slices sit in the same columns, marked as
  the person's.

      Blocked | Ready | Building     | Waiting | Stuck | Built | In review | Done
      S-4     | S-3   | S-1 agent    | S-2 ?   |       |       | S-0 !12   |
              |       | S-5 by hand  |         |       |       |           |

- A slice is building by hand when its branch exists and `implement` has no
  attempt for it, so manual work shows without going through the loop.
- One board covers every plan with slices in the repository, including plans
  on branches in other worktrees, grouped by plan, with a filter for one.
  The widget reads one JSON command; In review and Done come from GitLab and
  Jira where the plan has them.
- `plan map` and the `/map` widget scan every worktree of the repository too,
  tagging a map with its branch; once the map is on develop, that copy wins.
