---
name: tech-debt-intake
description: Pick tech-debt issues to fix with the person - read the open tech-debt issues grouped and ranked with quality intake, choose groups together, and turn each picked group into a plan of refactor or guardrail slices that close their issues, including a pattern switch's migration plan. Use only when the person asks for a tech-debt intake.
metadata:
  kitchen:
    trigger: the person asks for a tech-debt intake
    runtime: persistent-session
    writes: buffer
    buffer: .kitchen/plans/<slug>/
    budget: {turns: 0, minutes: 0}
    exit: each group the person picked has a plan ready for approval, or is handed to grill-with-docs
    status: quality intake
    evidence: the quality intake output in the session and the plans written for the picked groups
    env: [GITLAB_TOKEN]
---

# Tech-debt intake

A tech-debt intake runs only when the person asks. Tech-debt issues come
from approved architecture findings (`architecture-survey`), accepted retro
proposals (`retro`) and people filing them by hand. The intake picks which
to fix next; the fixing is ordinary planned work, built on its slice
branches and taken through the MR loop.

Debt is fixed only in slices picked at intake, never on the side in feature
slices: feature MRs stay about the feature. Lessons for every project open
issues in kitchen's own project; those are built by hand, not through this
intake.

Write the plan text, its slices and any comment on a tech-debt issue by
the `writing` skill. In chat with the
person: short sentences, active voice, no filler, one idea per sentence.

## Environment

`quality intake` reads the issues with `GITLAB_TOKEN` (a GitLab personal
access token with `api` scope). It lives in your harness's own
environment: Hermes loads it from `~/.hermes/profiles/kitchen/.env`, OpenCode from the
environment it was started in. Kitchen never stores it. Never ask the
person to paste it, and never print, echo or `cat` it.
When `kitchen doctor --project` reports it set, it is already in your
environment: run `quality` directly and never load a `.env` file yourself.

A guard block is final: do not retry what it blocked another way (another
command, a script that parses the file, another tool). When a variable is
missing, stop and tell the person its name and where it goes: the harness's
secrets file (Hermes `~/.hermes/profiles/kitchen/.env`) and, for Hermes, the
`terminal.env_passthrough` list in `~/.hermes/profiles/kitchen/config.yaml`, since Hermes
hands its terminal only the variables listed there; then Hermes restarts.
The person's approval covers the credential they approved: using a
different one, even read-only, needs asking first.

## Procedure

1. `quality intake` prints the open tech-debt issues in groups (same
   patterns entry, same module, same lesson), ranked by fan-in, signals and
   grandfathered breaks, read-only:

       group  1  module src/app/core.py: fan-in 3, signals 0, breaks 0
       issue  #2 Core is in a cycle
       evidence  #2 here: 2 places

   It re-checks each issue's evidence against the code. An issue whose
   evidence moved or went away says `(evidence moved)` or `(evidence
   gone)` after its title, with one `evidence` line per place. Tell the
   person about those issues first: a gone issue may be fixed already, and
   a moved one needs its evidence read again before a plan cites it.
   `quality issues [--state opened|closed|all]` lists the tech-debt
   issues one line each, with number, state, key and URL. Use it to find
   an issue's URL, never the GitLab API by hand.

2. **Pick with the person.** Walk the top groups: what each costs to leave,
   what fixing it touches. The person picks; you may merge two small groups
   on the same module or split a large one.
3. **Plan each picked group.** One plan per group, of refactor or guardrail
   slices. Each issue starts with a summary paragraph (what is wrong, why it
   matters, the fix), then the fix, the guardrail and the evidence. The
   issues carry the reasons, so go straight to `to-spec` when
   the fix is clear; use `grill-with-docs` first when it needs deciding.
   Each slice's `closes` names the issue numbers its MR closes, so `mr
   create` writes `Closes #n`. A guardrail slice at the check level comes
   with the test that puts the real past mistake back, and its MR updates
   the patterns entry's "Enforced by" and removes the matching text line.
4. The person approves the plan; its slices are built and go through the
   MR loop as any other.

## Pattern switch

Moving the project from one pattern to another (a survey finding or the
person's call):

1. Decide it in `grill-with-docs` or a pathfinder map that ends in an ADR.
2. One migration plan moves every use of the old pattern to the new, in
   slices (one per module, say). Its first slice adds the new patterns
   entry as `current` and sets the old entry's Status to `being replaced
   by <new entry>`, so new code follows the new pattern while the plan
   runs; its decisions name the new entry.
3. The last slice adds the guardrail that forbids the old pattern (the
   highest guardrail level that works), with no grandfathered breaks left
   for it, and removes the old entry from the patterns record.

## Pitfalls

- Running an intake the person did not ask for, or picking for them.
- Folding debt into a feature plan, or a slice fixing debt it was not
  picked for.
- A slice without `closes` for the issues it fixes.
- A pattern switch without its ADR, split over several plans, or ending
  with the old entry still in the record.

## Verification

Each picked group has a plan whose slices' `closes` together name every
issue in the group, and `plan validate` passes on it.
