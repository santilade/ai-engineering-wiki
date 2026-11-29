---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "Epic Link settable by REST, Parent Link not; Blocks link type; one shared workflow;\
  \ no ready marker exists"
---
# How AIH is wired

## Question

On the live AIH project, read-only: how does a Story attach to its Epic and an Epic to its Initiative, which of those fields the REST API can set on create and edit, what the blocking link type is called and whether the API can create it, which statuses and transition ids exist, and whether any status, label or field could mark a Jira ticket as ready for an agent?

## Answer

Story → Epic is the Epic Link field (customfield_10101), settable through
REST on create and edit. Epic → Initiative is the Parent Link field
(customfield_11701), which REST cannot set; a person sets it in the UI. The
blocking link type is "Blocks" (is blocked by / blocks) and the API can
create it, though AIH barely uses it today. All issue types share one
workflow with ten transitions; nothing marks a ticket as ready for an agent
(the unused "Selected for Development" status and a new label are the
candidates). Findings: [research/01-how-aih-is-wired.md](../research/01-how-aih-is-wired.md).
