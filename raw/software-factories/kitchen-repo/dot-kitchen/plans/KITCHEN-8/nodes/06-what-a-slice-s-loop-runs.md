---
type: grilling
status: closed
blocked_by: [1, 2]
claimed_by: ""
gist: "prepare, brief, implementer works test first running its own validations, report\
  \ and check (push gate without push), triage doubts, built; failed checks start\
  \ a new attempt; no review bot here; doubts accepted, reworked or asked"
---
# What a slice's loop runs

## Question

Which steps run for one slice, in which order and by which role (brief, implement, tests, push gate, MR loop, jira start at work start), and which of them are script, typed agent or worker?

## Answer

Decided with the person, 2026-10-25.

- One code slice runs: `implement prepare` (worktree from its base branch,
  GitNexus refreshed, the brief's standing part); the Coordinator writes the
  slice's part of the brief and starts an implementer; the implementer works
  test first where it can (a failing test, then the fix), runs the
  validations itself as it goes (tests, types, lint, pre-commit, GitNexus,
  the app where there is one), commits on its branch and writes its report;
  `implement report` and `implement check` (tests, pre-commit, branch rules,
  commit hygiene: the push gate without pushing); the Coordinator triages
  the doubts; `implement built` marks the slice built and unblocks its
  dependents. A failed check starts the next attempt with the failure in
  its brief, within the limits of Budgets and stuck slices (08).
- The review bot does not run here: the push gate the person starts in the
  MR loop runs it before the MR.
- Doubts: the Coordinator accepts one, sends it back as rework with a fixed
  brief, or, when it changes the plan's scope, decisions or acceptance
  criteria, marks the slice waiting on a question for the person. Every
  doubt is kept in the slice's log.
- Whether an attempt is a fresh sub-agent or continues the last one depends
  on Sub-agents in Hermes and OpenCode (18).
