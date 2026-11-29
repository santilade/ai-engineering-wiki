---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "Gate: tests and pre-commit, branch rules (gitflow name, not protected, merged up\
  \ to date with develop), commit hygiene, then acr local up to 3 rounds; a failing\
  \ check is fixed and re-run at most 3 times, else no push and a report to the caller"
---
# What the push gate checks

## Question

What must pass locally before a commit leaves the machine: tests and pre-commit only, or also a local bot review (acr local, up to how many rounds), the explain deck, commit hygiene checks; and what does the gate do when a check fails?

## Answer

Decided with the person, 2026-10-25.

- The gate runs, in order: tests and pre-commit; branch rules (not a
  protected branch, named by gitflow, up to date with `origin/develop`,
  merging it in on conflict as in Approval for the outward writes (03));
  commit hygiene (one-line messages, no AI attribution, only the intended
  files in each commit checked with `git show --stat`, nothing that looks
  like a secret); then the review bot locally, `acr local` against the
  target branch, at most 3 rounds, fixing what it finds between rounds. It
  pushes when every check passes and the local verdict passes, or when the
  review rounds run out with everything else green.
- Not in the gate: the explain deck and the plan's approval state.
- On a failing check the agent fixes it and re-runs, at most 3 times per
  check. Still failing, the gate does not push and reports the failure to
  whoever ran it; the MR loop counts it toward stuck.
- To confirm while building: `acr local` installs and runs outside CI with
  the same rules as the CI job (the operating model lists packaging it as
  still to do).
- Decided with the person while writing the plan: the gate runs before
  the MR and again before every push of the MR loop, but `acr local` runs
  only before the MR exists (at most 3 rounds). Once the MR is open the bot
  reviews in CI (at most 3 rounds), so the gate skips the local review.
  Tests and pre-commit run before every push and again in CI.
