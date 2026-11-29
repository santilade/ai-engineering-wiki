---
type: grilling
status: closed
blocked_by: [4]
claimed_by: ""
gist: "Done adds the person as reviewer and ends with a session message; stuck ends with\
  \ the session message only; the report stays in the session; the MR loop changes\
  \ nothing in Jira (In Progress at work start belongs to the dispatch loop)"
---
# Hand-off to the person

## Question

When the loop ends, how does the person learn the MR is ready (review request, notification), and how does it tie into jira start and the plan?

## Answer

Decided with the person, 2026-10-25.

- Done: the agent marks the MR for review by adding the person as a
  reviewer (the bot stays on), and ends with a message in the session that
  ran the loop. Stuck or out of budget: only the session message. No other
  notification.
- The hand-off report stays in the session: what was done, rounds used,
  declined findings, flaky tests, comments from people, and the stuck report
  when there is one. Nothing extra is posted on the MR; its description and
  threads carry the record.
- The MR loop changes nothing in Jira. The Sub-task goes In Progress when
  work on it starts, which belongs to the dispatch loop, not this plan; the
  MR's mention on the Jira ticket comes from GitLab's Jira integration and
  the key in the MR title.
