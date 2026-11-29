---
type: grilling
status: closed
blocked_by: [2]
claimed_by: ""
gist: "Manual, all initiatives; repo map in config with KITCHEN.md overrides; git, Hermes\
  \ sessions and plan records; today's findings plus kitchen's; since last run; ignore\
  \ list; script finds, session drafts, one approval; chat only"
---
# Drift check

## Question

What does the manual drift check compare (git history, Hermes sessions, Jira), what does it report, how is it started, and how are its proposed Jira updates approved?

## Answer

Decided with the person, 2026-10-24.

- Manual only: the person asks for it in a Hermes or OpenCode session and a
  skill runs kitchen's drift command. No cron.
- Every run covers all initiatives.
- Repos per initiative come from a map in kitchen's config, seeded from
  today's `repo-map.json`; a repo's `KITCHEN.md` project facts override it.
  Active repos missing from the map are reported, never guessed.
- Evidence: commits and branches (the person's and teammates', with Jira
  keys from gitflow names), the person's Hermes sessions per repo through
  `hermes sessions export`, and kitchen's plan records (`jira.json`,
  dispatch records).
- Findings: work without a ticket, a ticket with work but no update, stale
  In Progress, thin hand-written descriptions; and kitchen's own: a merged
  slice not Done, `jira.json` out of step with Jira (ticket edited, moved or
  deleted).
- Window: since the last run, else 14 days; `--days N` overrides.
- An ignore list in config, seeded with today's exclusions (presentation and
  enablement material), is never flagged.
- The script gathers evidence and computes findings; the session drafts
  proposals (such as a title for unticketed work); the person approves once;
  the script applies the standard ones (create, transition, comment) with
  `--apply`. Anything else stays a proposal for the person.
- Output is the chat only; no report file.
