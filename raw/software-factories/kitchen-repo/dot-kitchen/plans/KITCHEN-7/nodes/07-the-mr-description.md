---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "Title leads with the Jira key; description rendered by the mr CLI (what changed,\
  \ Door, Blast radius, Risk score, ACs, Evidence; parts without a source left out,\
  \ no Plan line); the bot finds the plan from the title key (ai-code-review branch,\
  \ merged separately); MRs open ready since drafts are not reviewed"
---
# The MR description

## Question

What does the MR description hold (Door, Blast radius, Risk score, acceptance criteria, Evidence, Plan line, explain deck), and where does each part come from?

## Answer

Decided with the person, 2026-10-25.

- The MR title leads with the Jira key: `AIH-123: Add the retry queue`.
  Work with no Jira key has none.
- The description is rendered by the `mr` CLI from data, never written by
  hand: 2 to 4 bullets of what changed, then one line each for Door
  (one-way or two-way), Blast radius (GitNexus caller count and affected
  flows), Risk score (from plan.json), Acceptance criteria (the ids covered,
  each with its test) and Evidence (the push gate's results). Parts with no
  source (no matching plan: no Risk score or Acceptance criteria) are left
  out rather than invented. No Plan line.
- The review bot finds the plan from the title's key: the key is a slice's
  Sub-task or a plan's Story in a plan's `jira.json`, or the `ticket` key of
  a plan folder, on the target branch. A match adds the plan (problem,
  acceptance criteria, out of scope) to the review context; no match, the
  bot reviews without it.
- That review prep change belongs to this plan but lives in the
  ai-code-review repository, on its own feature branch, merged separately
  from the kitchen work.
- The MR opens ready, because the bot does not review drafts. It opens as
  a draft only when the person asks, and then the bot does not run.
