---
type: grilling
status: closed
blocked_by: [1, 3, 6]
claimed_by: ""
gist: "Survey on request; approved findings and accepted retro proposals become GitLab tech-debt\
  \ issues (hidden key, one ask per batch); a tech-debt intake groups, ranks and picks\
  \ with the person into a plan; one committed ratchet baseline; no side fixes"
---
# The tech-debt loop

## Question

What does the architecture survey measure (GitNexus coupling and blast radius, shallow modules, variants of one pattern, baseline sizes), how often does it run and what does the person get, how are baselines kept and shrunk, and how do refactor slices reach the implementation loop?

## Answer

Decided with the person, 2026-10-26.

- The architecture survey runs on request (before a big build, for
  example). It measures GitNexus coupling, cycles and blast-radius hot spots,
  shallow modules and pass-throughs, several ways of doing one task against
  the patterns record, baseline sizes and their trend, and the files the
  journal shows fixed most. It writes a report of findings; its first run
  drafts `docs/patterns.md`.
- The person approves which findings are real; each approved one becomes a
  GitLab issue labelled `tech-debt`, one per finding (a rule in a module,
  not one per violation), carrying a hidden key so a later survey updates the
  issue instead of opening another. Creating issues is an outward write: the
  guard asks once per batch. People can file `tech-debt` issues by hand too.
  Accepted retro proposals become `tech-debt` issues the same way (this
  changes The guardrail ladder, 10).
- A tech-debt intake runs on request: it reads the open `tech-debt` issues,
  groups them (same module, same pattern, same root cause), ranks them (blast
  radius, how often the journal shows fixes there, baseline size) and picks
  candidates with the person. A picked group becomes a plan of refactor or
  guardrail slices, built by the implementation loop and the MR loop; the MRs
  close their issues. A plan on a project with Jira gets its Story the usual
  way.
- Baselines: one committed `.kitchen/baseline.yaml` per project with counts
  per rule and file, filled from each tool's JSON output (ruff, mypy,
  kitchen's `ast` rules); import-linter keeps its own `ignore_imports`. A
  kitchen pre-commit hook fails when a count rises, and when one drops
  without the file being lowered, so debt only shrinks. The baseline is the
  ratchet; the issues are the to-do list.

      ruff:
        E501:
          src/app/legacy.py: 12
      mypy:
        arg-type:
          src/app/api.py: 3
      kitchen:
        one-line-output:
          src/app/cli.py: 2

- Debt is fixed only in slices picked at intake; implementers do not clear
  it on the side, so feature MRs stay about the feature.
- Kitchen needs GitLab issue support (create, update, list by label, close
  through MRs).
