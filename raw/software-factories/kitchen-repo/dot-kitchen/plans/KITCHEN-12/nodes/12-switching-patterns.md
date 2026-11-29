---
type: grilling
status: closed
blocked_by: [6, 10, 11]
claimed_by: ""
gist: "Decided by an ADR, then one plan migrates every use in slices, the old entry marked\
  \ being replaced; its last slice adds the guardrail forbidding the old pattern and\
  \ removes the old entry"
---
# Switching patterns

## Question

When the codebase outgrows a pattern, how does the switch run: an ADR through pathfinder, a guardrail that forbids the old pattern in new code, the old uses frozen in a baseline and migrated slice by slice, and the patterns record updated?

## Answer

Decided with the person, 2026-10-26.

- A switch starts from a survey finding or from the person, and is decided
  in `grill-with-docs` or a pathfinder map that ends in an ADR.
- The migration is one plan: after the ADR, a plan moves every use of the
  old pattern to the new one, in slices (one per module, say) built by the
  implementation loop and the MR loop. While it runs, the patterns record
  has the new entry as current and the old one marked "being replaced by"
  the new, so new code follows the new pattern.
- The plan's last slice adds the guardrail that forbids the old pattern (the
  highest rung that works), with no baseline left for it, and removes the old
  entry from the patterns record.
