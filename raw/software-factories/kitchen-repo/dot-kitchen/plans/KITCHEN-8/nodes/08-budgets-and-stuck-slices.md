---
type: grilling
status: closed
blocked_by: [1, 2]
claimed_by: ""
gist: "3 attempts; stuck also on the same failing check twice, two timeouts or two invalid\
  \ reports in a row, or an attempt with no new commit; 60-minute hard ceiling per\
  \ attempt; tokens and time recorded, no cost; a stuck slice holds only its dependents,\
  \ with a stuck report"
---
# Budgets and stuck slices

## Question

What limits apply per slice and per group (wall clock, worker attempts, tokens or cost), what counts as stuck, and what happens to the group's other slices when one is stuck?

## Answer

Decided with the person, 2026-10-25.

- At most 3 attempts per slice; `implement spawn` refuses a fourth and
  marks the slice stuck.
- A slice is also stuck, before its attempts run out, when two attempts in
  a row end with the same failing check and output, or time out, or write
  no valid implementer report, or when an attempt ends without a new commit
  on the slice's branch.
- Each attempt has a hard limit of 60 minutes: `implement spawn` stops the
  process there and the attempt fails. It is a safety ceiling so nothing
  runs forever, not the expected time; a slice should take much less.
- Each attempt's tokens and wall-clock time are recorded in the state and
  shown by `implement status`. No cost is tracked: the team runs its own
  models.
- A stuck slice holds back only its dependents; independent slices go on.
  The Coordinator hands the person a stuck report (what was tried, the last
  failing output, what they need to decide).
