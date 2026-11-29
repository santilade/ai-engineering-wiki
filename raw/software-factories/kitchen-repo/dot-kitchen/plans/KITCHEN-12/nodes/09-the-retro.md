---
type: grilling
status: closed
blocked_by: [2, 4]
claimed_by: ""
gist: "Retro on request; hand-offs capture cases quietly into a local journal, plus the\
  \ bot's ledgers from GitLab; the retro names classes, the CLI counts two in different\
  \ MRs or slices; a proposals file the person accepts, backlogs or rejects"
---
# The retro

## Question

When does the retro run (after each MR loop, on a schedule, on request), what does it read, how does it group mistakes into classes and count one seen twice across sessions, where are its records kept, and how do its proposals reach the person for approval?

## Answer

Decided with the person, 2026-10-26.

- The retro runs only when the person asks. Capture is quiet and
  mechanical: every MR loop and implementation loop hand-off appends its
  cases (stuck reports, declined findings, failed checks, doubts) to the
  journal, with no grouping and no proposals.
- Records: the journal in `<git-common-dir>/kitchen/quality/journal.jsonl`
  for what otherwise lives only in the session, plus the review bot's
  ledgers read from GitLab, which already last. The journal is local to the
  clone; what matters ends up in proposals and committed guardrails.
- When the person runs the retro, the agent groups cases into classes: the
  patterns entry when one is cited, else the bot's category plus a short
  name, reusing existing classes. Class keys are stored, so counting is
  mechanical from then on: two cases in different MRs or slices make a class
  seen twice.
- Proposals reach the person in a proposals file, as with `jira drift`: each
  class seen twice with its cases as evidence and the guardrail proposed at
  the highest layer that works. The person accepts, backlogs or rejects each;
  accepted ones are built as in The guardrail ladder (10); a rejected class
  is not proposed again.
