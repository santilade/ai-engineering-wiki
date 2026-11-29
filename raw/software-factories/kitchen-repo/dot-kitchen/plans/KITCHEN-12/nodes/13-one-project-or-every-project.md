---
type: grilling
status: closed
blocked_by: [6, 9]
claimed_by: ""
gist: "Kitchen ships its patterns record and ast rules, inherited by every project (switched\
  \ off only with a reason); upgrades freeze new violations into the baseline; retro\
  \ marks 'for every project', the person decides, an issue opens in the kitchen repository,\
  \ built by hand"
---
# One project or every project

## Question

Are patterns, guardrails and retro lessons kept per project, or can a lesson that holds for every project move into the kitchen package (its standards, skills and templates), and who decides that?

## Answer

Decided with the person, 2026-10-26.

- The kitchen package ships its own patterns record, in the same entry
  shape, with its `ast` rules and pre-commit hook. Every project inherits
  them: briefs, the review bot and the survey see kitchen's entries, then the
  project's. A project switches a kitchen entry off in KITCHEN.md only with a
  reason, as the guard's owner rules do.
- A kitchen upgrade never breaks a project's build: a new rule's existing
  violations go into the project's baseline (`kitchen doctor` says so and a
  command writes it), and the next survey turns them into `tech-debt`
  issues.
- When a retro finds a class that is not specific to the project (it breaks
  a kitchen standard, or would hold anywhere), its proposal is marked "for
  every project". The person decides; an accepted one opens an issue in the
  kitchen repository rather than the project's, and kitchen issues are
  reviewed and built by hand, not by the tech-debt intake.
