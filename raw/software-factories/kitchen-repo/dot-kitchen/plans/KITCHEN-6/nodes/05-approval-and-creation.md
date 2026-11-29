---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Approved with the plan; own step after approval, dry run unless --apply; blockers\
  \ first, links second; Backlog; keys in jira.json; resumable; re-approve then sync"
---
# Approval and creation

## Question

Is the breakdown approved together with the plan or on its own, what does a second run of the creation step do, and what happens when the plan changes after its Jira tickets exist?

## Answer

Decided with the person, 2026-10-24.

- The breakdown lives in `plan.json`, so one `plan approve` covers the plan
  and its Jira tickets; editing either makes the approval stale.
- Creation is its own step, run after approval and not inside
  `plan publish`. It refuses an unapproved or stale plan.
- Dry run by default: it prints every ticket, field and link it would create
  or change. `--apply` writes; the Atlassian write guard still asks per
  write.
- Blockers are created first; the Blocks links are added in a second pass.
- New tickets start in Backlog.
- The step writes `jira.json` next to `plan.json` (ticket id to Jira key,
  links made). The person commits it like any plan file; re-runs, the drift
  check and the acr loop read it.
- A re-run creates only what is missing, never duplicates.
- On a failed write it stops, keeps what was created in `jira.json`, prints
  what is left; a re-run resumes. Nothing is ever deleted.
- Plan changed after creation: the person re-approves; the step shows the
  diff, creates new tickets, updates changed descriptions and links, and
  lists removed tickets for the person to close by hand.
