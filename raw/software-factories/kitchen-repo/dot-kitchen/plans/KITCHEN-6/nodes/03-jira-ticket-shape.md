---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Behaviour title; Context with plan link, What to build, AC with plan ids, Out of\
  \ scope, provenance footer; blockers as links; no paths; rendered from data"
---
# Jira ticket shape

## Question

What goes in a Jira ticket the loop creates: which sections in the body, how it links back to the plan and its acceptance criteria, and how it says whether a person or an agent should take it?

## Answer

Decided with the person, 2026-10-24.

- Title: the behaviour the slice makes work, in plain words, at most about
  80 characters, no prefix. Stage and initiative come from the Epic and
  label.
- Description sections, in order:
  - Context: one line and a GitLab link to the plan folder on develop.
  - What to build: the behaviour, from the user's point of view.
  - Acceptance criteria: checkboxes, each carrying the plan's id (AC-3),
    plus "and the plan's shared rules" as a link. Rules shared by every
    ticket live once in the plan and are never copied.
  - Out of scope: omitted when empty.
  - Footer: "Drafted by kitchen from plan <slug>, approved by <person> on
    <date>."
- Blockers are real Jira issue links, never text in the body.
- No file paths, line numbers or code; naming a module or interface is fine.
- Not marked for a person or an agent: every ticket starts as work for
  people. Handing one to an agent belongs to Dispatch signal (09).
- Kept as data and rendered to Jira wiki markup on creation; nobody writes
  markup by hand.
- A batch for teammates uses the same shape.
