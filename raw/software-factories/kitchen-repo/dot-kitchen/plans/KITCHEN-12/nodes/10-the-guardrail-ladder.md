---
type: grilling
status: closed
blocked_by: [3, 9]
claimed_by: ""
gist: "Four rungs (import contract or refactor; ruff rule, type or stdlib ast rule with\
  \ Violation/Fix/Why; test; text), highest that works; a test puts the past mistake\
  \ back; accepted proposals become tech-debt issues picked at intake; text retires in the MR that\
  \ adds its check"
---
# The guardrail ladder

## Question

Which guardrails can the quality loop propose at each layer (an architecture change or import contract, a lint or semgrep rule, a type, a test, a patterns-record entry, a skill or KITCHEN.md line), how does a new rule prove it fails on the real past mistake, how are approved guardrails built (slices through the implementation and MR loops), and when does a text rule retire?

## Answer

Decided with the person, 2026-10-26.

- Four rungs, no new dependency; the retro proposes the highest that works:
  1. Architecture: an import-linter contract with `broken_contract_guidance`,
     or a refactor that makes the mistake impossible.
  2. Checks: a ruff rule switched on, a type, or a project rule as a small
     standard-library `ast` script run by a kitchen pre-commit hook, printing
     Violation, Fix and Why.
  3. A test.
  4. Text: a patterns entry marked "review only", or a skill or KITCHEN.md
     line.
- A new check proves itself with a test that puts the real past mistake back
  (taken from the retro's cases) and asserts the check fails with its fix
  message; the test stays in the suite. Current code passes, or its existing
  violations go into the baseline (The tech-debt loop, 11).
- Accepted proposals become GitLab `tech-debt` issues (The tech-debt loop,
  11); the tech-debt intake picks them with the person into a plan of
  guardrail slices, approved with `plan approve` and built by the
  implementation loop and MR loop. No extra grilling: the issues carry the
  reasons.
- The patterns record is the rule-to-enforcer table, through its "Enforced
  by" field. The MR that adds a check updates the entry and removes the
  matching skill or KITCHEN.md line in the same change.
