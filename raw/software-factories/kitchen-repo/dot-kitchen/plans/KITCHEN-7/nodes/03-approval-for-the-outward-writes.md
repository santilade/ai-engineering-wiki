---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "One approval per loop: the guard asks once at mr create, later mr writes on that\
  \ MR pass; merge, force-push, protected pushes stay blocked; conflicts are resolved\
  \ by merging origin/develop in, never rebase"
---
# Approval for the outward writes

## Question

Which of push, MR create, thread replies, bot re-requests, job retries and the final review request does the person approve, and how often: once per loop, once per round, or per write?

## Answer

Decided with the person, 2026-10-25.

- Approval is once per loop: asking the agent to run the MR loop approves
  every write the loop makes on that MR (push, MR create, thread replies,
  bot re-requests, job retries, the final review request).
- The guard asks the person once, when the loop opens the MR (`mr create`);
  every later `mr` write on that MR passes. Merge, force-push, pushes to a
  protected branch and branch deletion stay blocked.
- When the branch conflicts with `develop`, the agent merges
  `origin/develop` into the branch, resolves, runs the checks and pushes
  normally. No rebase, no force-push; the MR squashes on merge.
- Re-requesting the bot keeps every other reviewer on the MR (today's
  reviewer_ids PUT replaces the whole list).
