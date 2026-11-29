---
type: prototype
status: closed
blocked_by: [11]
claimed_by: ""
gist: "HTML page with one ranked table: approve checkbox, finding, kind, guardrail level,\
  \ proposal; evidence on row click; approved rows open tech-debt issues (prototype/KITCHEN-12-survey-report,\
  \ variant B)"
---
# What the survey report looks like

## Question

What does the architecture survey's report look like for the person to approve findings from (HTML page or terminal, how findings are grouped and shown with their evidence, how approval is marked): two or three variants filled with real kitchen data, the person picks one?

## Answer

Variant B, picked by the person from three variants (cards by kind, ranked
table, tick file) built with real kitchen findings on branch
`prototype/KITCHEN-12-survey-report`.

- The survey report is an HTML page with one ranked table, one row per
  finding, ordered by the cost of leaving it.
- Columns: approve checkbox, rank, finding, kind, guardrail level, proposal.
- Clicking a row shows its evidence (file:line, counts) under it.
- A footer counts the approved findings and opens a `tech-debt` issue for
  each one.
