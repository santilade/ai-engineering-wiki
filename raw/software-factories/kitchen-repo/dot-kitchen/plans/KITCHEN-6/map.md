---
destination: plan
adr: ""
---
# Jira loop for Jira-tracked projects

## Destination

A plan for the kitchen code that runs the Jira loop on a project tracked in
Jira: an approved plan becomes Jira tickets, a batch of tickets for
teammates comes from notes through the same reviewed path, and a drift check
run on demand compares git history and Hermes sessions with Jira and proposes
updates.

## Notes

- Kitchen's own work stays local (KITCHEN-n slugs, `.kitchen/`); the Jira
  loop applies only to projects tracked in Jira, such as AIH.
- While charting, the coding agent never calls Jira or Confluence itself;
  research that needs live data runs as Hermes sessions. How the built loop
  reaches Jira is Write path (08).
- Team rules: Confluence page 372876069 (Jira Workflow, AIHUB space):
  Initiative, one Epic per stage (0 Exploration, 1 PoC, 2 MVP, 3 Production),
  Stories, Tasks and Sub-tasks under the stage Epics; internal work starts in
  Backlog, external requests in Assessment; the initiative label on every
  issue; stage advancement only at the Friday gate review.
- Today's Hermes skills: `jira-planning`, `jira-initiative-reporting`,
  `jira-daily-brief` (weekday cron), all under
  `~/.hermes/skills/productivity/`. Their notes on the instance contradict
  each other on how an Epic attaches to its Initiative.
- Borrow from Pocock's `to-tickets`: vertical slices sized to one session,
  blocking edges, review of the breakdown before publishing, blockers created
  first and linked in a second pass, ticket body as a contract (what to
  build, acceptance criteria, blocked by), no file paths in tickets.
- Not in this map: initiative reporting and the intake of external requests
  (Assessment funnel). The drift check is manual, not a cron.
- Follow-up after this map, its own plan: rename "decision ticket" to
  "decision" in kitchen (CLI, skills, widget, ontology), so it never collides
  with Jira tickets.

## Decisions so far

- [Jira ticket shape](nodes/03-jira-ticket-shape.md): Behaviour title; Context with plan link, What to build, AC with plan ids, Out of scope, provenance footer; blockers as links; no paths; rendered from data
- [Slicing rules](nodes/04-slicing-rules.md): One-session vertical tickets, written after to-spec into plan.json after a walkthrough; every AC covered; warn above 3 ACs; block only on real gates; prefactor and expand-contract
- [How AIH is wired](nodes/01-how-aih-is-wired.md): Epic Link settable by REST, Parent Link not; Blocks link type; one shared workflow; no ready marker exists
- [What a Hermes session records](nodes/02-what-a-hermes-session-records.md): state.db sessions and messages hold cwd, git, tool calls; read-only safe but internal; hermes sessions export is the stable interface
- [Approval and creation](nodes/05-approval-and-creation.md): Approved with the plan; own step after approval, dry run unless --apply; blockers first, links second; Backlog; keys in jira.json; resumable; re-approve then sync
- [Instance facts and today's skills](nodes/06-instance-facts-and-today-s-skills.md): Instance facts in kitchen config, project facts in KITCHEN.md overriding them; read-only check against Jira and the Confluence rules; retire jira-planning, brief replaced by drift check, reporting kept
- [Write path](nodes/08-write-path.md): Kitchen script over REST for standard jobs (create, sync, facts check, drift reads); MCP for ad hoc; one approval per --apply; person's token; Hermes and OpenCode
- [Where Jira tickets land](nodes/07-where-jira-tickets-land.md): One Story per plan (the plan), Sub-tasks per slice (one-slice plan: Story alone); Epic named in plan, KITCHEN.md default, never created; initiative label on every issue
- [Dispatch signal](nodes/09-dispatch-signal.md): A kitchen dispatch command records the person's approval in the plan folder; whole plan or named Sub-tasks; loop sets In Progress and comments the MR; assignee is the person
- [Batch from notes](nodes/10-batch-from-notes.md): plan.json kind batch: several Stories with Sub-tasks, no seams or risk; lives in the repo it concerns or ~/projects/jira (no link there); optional assignee; same walkthrough and creation
- [Drift check](nodes/11-drift-check.md): Manual, all initiatives; repo map in config with KITCHEN.md overrides; git, Hermes sessions and plan records; today's findings plus kitchen's; since last run; ignore list; script finds, session drafts, one approval; chat only
- [Timelines](nodes/13-timelines.md): Window from the plan or a schedule command, shaped by the person's context; Blocks order, S/M/L sizes, per-person daily capacity; working days; Target dates through jpo-issue-properties, logged in jira.json; Gantt in plan.html

## Not yet specified


## Out of scope

- [Stage gate checklists](nodes/12-stage-gate-checklists.md): Gates belong to people at the Friday review; kitchen never creates or edits Epics
