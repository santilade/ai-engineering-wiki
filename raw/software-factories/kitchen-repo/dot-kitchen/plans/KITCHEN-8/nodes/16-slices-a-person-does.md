---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Slices have a kind (code default; release, docs, other are a person's work); the\
  \ Dispatcher never takes non-code slices; code slices they block start once they\
  \ are Done in Jira or marked done; their ACs are proven by evidence, not tests"
---
# Slices a person does

## Question

Some slices are not code (a release to the POC environment, documentation, an access request): how are they marked, what does the Dispatcher do with them, how do code slices blocked by them start, and how are their acceptance criteria proven?

## Answer

Decided with the person, 2026-10-25.

- A slice has a kind: `code` (the default), `release`, `docs` or `other`.
  Only `code` slices can be built by an agent; every other kind is work a
  person does. `to-slices` sets the kind, `plan validate` accepts it and
  `plan.html` shows non-code slices distinctly. This changes the KITCHEN-6
  breakdown schema and belongs to this plan.
- The Dispatcher never takes a non-code slice: `jira dispatch` refuses to
  hand one to agents and says why, the runner skips it, and the board shows
  it as waiting on a person.
- A code slice blocked by a non-code slice starts once that slice is done:
  its Jira issue is Done, or, without Jira, the person marks it done with a
  command (for example `plan slice done S-3`). There is no branch to stack
  on, so the blocked slice starts from develop plus its code blockers'
  branches.
- A non-code slice's acceptance criteria are proven by evidence, not a test
  seam: a link, a POC URL, the document page. Validation does not require a
  test for them; the person attaches the evidence when marking the slice
  done.
