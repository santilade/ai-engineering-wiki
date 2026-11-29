---
type: grilling
status: closed
blocked_by: [1, 2, 6]
claimed_by: ""
gist: "to-spec checks design and records it in plan.json (pattern per decision, alternatives\
  \ considered); rubric: patterns record, eight red flags, deep-module tests; design\
  \ twice for a new module, interface or pattern; validate gates the mechanical part,\
  \ red flags are advice"
---
# The design check in planning

## Question

Where in planning is a plan's design checked (grilling, to-spec, a prototype node), against what (the patterns record, deep modules, one owner per state, a seam to test or replace), when is designing it twice required, and is the check advice to the person or does it hold back approval?

## Answer

Decided with the person, 2026-10-26.

- `to-spec` checks a plan's design before writing its implementation
  decisions and records it in `plan.json`: each decision names the pattern
  it follows from the patterns record, or says it is a new pattern, and a
  plan that needs it carries an "Alternatives considered" section. `plan.html`
  shows both; design questions the check finds open go back to grilling.
- The check looks for: the patterns record followed; poteto's eight red
  flags (shallow module, information leakage, temporal decomposition,
  pass-through method, split ownership, two ways to do one task, importable
  internals, hand-synced list); Pocock's deep-module tests (a small interface
  that is the test surface, the deletion test, a real seam to swap it).
- A plan designs it twice when it adds a module, changes a public interface
  or introduces a pattern not in the record: two structurally different
  designs, and "Alternatives considered" says why one won. When the choice
  needs seeing, it is a prototype node on the map. Small changes inside
  existing patterns are exempt.
- `plan validate` fails only on what is mechanical: a decision with no
  pattern named, or a required "Alternatives considered" missing. Red-flag
  findings are advice shown in `plan.html`; the person weighs them at
  approval.
