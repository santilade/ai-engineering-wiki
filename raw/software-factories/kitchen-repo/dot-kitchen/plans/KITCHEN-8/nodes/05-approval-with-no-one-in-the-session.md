---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Workers do nothing outward (asks become blocks, no push, mr, jira --apply or HTTP\
  \ writes); dispatch approves local building only; push and MR stay in the MR loop\
  \ the person starts; the hermes -z auto-approve is closed by a separate fix"
---
# Approval with no one in the session

## Question

The MR loop's one approval is the guard asking at mr create; who approves outward writes when the worker runs headless, and what does the dispatch itself approve?

## Answer

Decided with the person, 2026-10-25.

- A headless worker does nothing outside its own worktree: for a worker
  role the guard turns every "ask" into "block" and blocks `git push`,
  `mr` writes, `jira --apply` and HTTP writes. Workers commit on their own
  branch only.
- The person's dispatch (`jira dispatch`, or its equivalent for a plan
  without Jira) approves workers building those slices on local branches
  and the runner's own local steps. Pushing and the MR stay in the MR loop
  the person starts, which asks at `mr create` as it does today.
- `hermes -z` treats the guard's "ask" as approved (research 02). That is
  closed outside this plan, by a separate fix: under a non-interactive
  Hermes run the guard answers "block" instead of "ask". Runner workers
  started with `hermes -z` are covered by it too.
