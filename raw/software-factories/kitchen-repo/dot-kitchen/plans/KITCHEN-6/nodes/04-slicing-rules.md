---
type: grilling
status: closed
blocked_by: []
claimed_by: ""
gist: "One-session vertical tickets, written after to-spec into plan.json after a walkthrough;\
  \ every AC covered; warn above 3 ACs; block only on real gates; prefactor and expand-contract"
---
# Slicing rules

## Question

How is an approved plan cut into Jira tickets: one implementer session per ticket, vertical slices, expand-contract for wide refactors, and at which step of the planning loop is the breakdown written?

## Answer

Decided with the person, 2026-10-24.

- Size: one Jira ticket is one vertical, demoable behaviour that one
  implementer session can finish. The Coordinator re-slices only a ticket
  that proves too big.
- When: a ticket-writer step runs right after `to-spec`, before approval,
  and writes the breakdown into `plan.json`, so `plan.html` shows it. How
  approval covers it belongs to Approval and creation (05).
- Review: before writing, the ticket writer walks the person through a
  numbered list (title, blocked by, what it delivers), asks about
  granularity, wrong edges, merge or split, and iterates until the person
  says go.
- Coverage: `plan validate` fails if a plan acceptance criterion is in no
  ticket, or a ticket names one the plan does not have.
- Size check: aim for at most 3 plan acceptance criteria per ticket;
  `plan validate` warns above that, never fails. Calibrate the number once
  the Loop runner has run real tickets.
- Blocking: only when a ticket genuinely cannot start before another
  finishes; a preferred order is not a blocker.
- Refactors: prefactoring is its own first ticket; a wide mechanical change
  is expand, migration batches (each blocked by expand), then contract.
- A plan that fits one session is one ticket; the writer never splits for
  the sake of it.
