---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "Instance facts in kitchen config, project facts in KITCHEN.md overriding them; read-only\
  \ check against Jira and the Confluence rules; retire jira-planning, brief replaced\
  \ by drift check, reporting kept"
---
# Instance facts and today's skills

## Question

Where do the facts about a Jira instance live (field ids, link types, statuses, label rules): per project, per team or in kitchen's own config, and what happens to the Hermes skills jira-planning, jira-initiative-reporting and jira-daily-brief?

## Answer

Decided with the person, 2026-10-24.

- Instance facts (field ids, link type, transitions, what the API can and
  cannot set, quirks): one file per Jira instance in kitchen's config, the
  general defaults for every project on that instance.
- Project facts (project key, Initiative, its label, current stage Epic):
  in the project's `KITCHEN.md`, which can override any instance fact.
- A read-only check compares the facts with live Jira and with the team's
  Confluence rules page (status names, removed statuses, stage and label
  rules), reports drift and never edits either. It runs through the path
  Write path (08) picks.
- `jira-planning` stays as it is until kitchen's ticket writer and batch
  from notes ship, then it is retired.
- `jira-daily-brief` and its cron give way to kitchen's manual drift check
  (11).
- `jira-initiative-reporting` stays a Hermes skill outside this map; it
  reads the shared facts file and its wrong `linkedIssuesOf` query is fixed.
