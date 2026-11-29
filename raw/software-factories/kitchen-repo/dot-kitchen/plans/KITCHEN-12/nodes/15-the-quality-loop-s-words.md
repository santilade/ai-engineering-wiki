---
type: grilling
status: closed
blocked_by: [6, 9, 10, 11, 13]
claimed_by: ""
gist: "Ontology terms added: Quality loop, Patterns record, Pattern, Kitchen standards,\
  \ Alternatives considered, Quality signal, Signal journal, Lesson, Retro, Retro\
  \ proposal, Guardrail, Guardrail level, Grandfathered breaks, Architecture survey\
  \ and finding, Tech-debt issue and intake, Pattern switch"
---
# The quality loop's words

## Question

Which ontology terms does the quality loop add (patterns record, kitchen standards, retro, journal, class, proposal, guardrail, rung, baseline, survey, finding, tech-debt issue, tech-debt intake, pattern switch), with their meanings, Avoid words and relations, without breaking the words approved plans use?

## Answer

Decided with the person, 2026-10-26. Written to `docs/ontology.md` on this
branch.

- New terms: Quality loop, Patterns record, Pattern, Kitchen standards,
  Alternatives considered, Quality signal, Signal journal, Lesson, Retro,
  Retro proposal, Guardrail, Guardrail level, Grandfathered breaks,
  Architecture survey, Architecture finding, Tech-debt issue, Tech-debt
  intake, Pattern switch, with their relations.
- Renamed from the earlier nodes' working words: a case is a Quality signal,
  the journal is the Signal journal, a mistake class is a Lesson, a rung is a
  Guardrail level, the baseline is Grandfathered breaks (file
  `.kitchen/grandfathered.yaml`), a survey finding is an Architecture
  finding.
- Avoid words added only where they break no approved plan: coding
  standards, style guide, convention, postmortem, audit, backlog grooming.
  "Rule" stays the guard's owner-written rule; a lint or `ast` check is a
  Guardrail at the check level, though "rule" cannot be an Avoid word since
  approved plans use it (branch rules).
