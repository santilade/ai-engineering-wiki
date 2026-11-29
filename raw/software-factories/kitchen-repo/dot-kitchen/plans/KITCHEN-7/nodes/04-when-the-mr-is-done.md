---
type: grilling
status: closed
blocked_by: [1]
claimed_by: ""
gist: "Done is green CI plus the bot's pass verdict on the head commit; at most 3 review\
  \ and 2 CI-fix rounds, tests and pre-commit locally before every push; stuck (same\
  \ failure twice, no new diff, a declined finding repeated) or out of budget hands\
  \ over with a stuck report"
---
# When the MR is done

## Question

When does the agent stop the loop and hand over: which state of CI and of the bot's findings counts as done, how many rounds at most, and what counts as stuck?

## Answer

Decided with the person, 2026-10-25.

- Done: every CI job on the head commit passed and the bot's overall
  verdict on that commit's review is a pass. Findings the verdict lets
  through may stay open for the person.
- Budget per MR: at most 3 bot review rounds and 2 rounds of fixing failed
  CI jobs. The agent runs the tests and pre-commit locally before every
  push, so CI rounds are spent on what only CI catches.
- Stuck: the same check fails twice, a round produces no new diff, or the
  bot repeats a finding already declined in its thread. Stuck or out of
  budget, the agent stops, requests the person's review with a short stuck
  report (what was tried, the last failing output) and notifies them.
- To confirm while building: where the bot's verdict appears (published
  note or job artifact) and its pass value.
