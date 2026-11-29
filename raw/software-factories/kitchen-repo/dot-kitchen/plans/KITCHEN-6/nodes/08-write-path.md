---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "Kitchen script over REST for standard jobs (create, sync, facts check, drift reads);\
  \ MCP for ad hoc; one approval per --apply; person's token; Hermes and OpenCode"
---
# Write path

## Question

Who writes to Jira: a kitchen script calling the REST API with the person's token, or a Hermes session through the MCP server and the Atlassian write guard?

## Answer

Decided with the person, 2026-10-24.

- Standard jobs go through a kitchen script calling the Jira REST API:
  creating Jira tickets, syncing after a plan change, the instance facts
  check and the Jira side of the drift check. It sends exactly the approved
  data; no model sits between the plan and Jira.
- The Hermes MCP tools stay for general questions and one-off requests,
  behind the Atlassian write guard.
- Reads and dry runs need no approval. `--apply` asks the person once,
  through the harness's guard, after the dry run was shown; that one yes
  covers the batch.
- The person's `JIRA_PERSONAL_TOKEN` writes for now, so they appear as
  reporter; a bot account can come later.
- Hermes and OpenCode both run it, with the same guard rule in each.
