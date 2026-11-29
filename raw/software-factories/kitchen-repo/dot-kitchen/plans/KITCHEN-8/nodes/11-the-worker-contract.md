---
type: grilling
status: closed
blocked_by: [2, 7]
claimed_by: ""
gist: "Standing brief: kitchen rules, project validations, report and stop rules; report:\
  \ outcome, summary, ACs with tests, validations, doubts, question; implement report\
  \ checks schema and facts; both kept per attempt in implement's state, never committed"
---
# Brief and implementer report

## Question

What goes into a brief (the standing part `implement prepare` writes and the slice's part the Coordinator writes) and what must an implementer report hold, and how does `implement report` validate it?

## Answer

Decided with the person, 2026-10-25.

- The brief's standing part, written by `implement prepare`:
  - kitchen rules: stay in this worktree and branch; nothing outward (no
    push, MR, Jira); test first; one-line commits without AI attribution;
    comments describe current code; the ontology's words;
  - the project's validations: the exact commands from KITCHEN.md's checks,
    GitNexus, and how to run the app when there is one;
  - report and stop rules: how to write and validate the report, when to stop
    with a blocking question, the 60-minute limit.
  The project's KITCHEN.md and skills are not named in it; the harness loads
  them.
- The implementer report holds outcome (`built`, `question` or `gave-up`), a
  short summary, each slice AC with the tests that prove it, the validations
  run with pass or fail, doubts `{what, choice, why, changes_plan}`, and the
  question when the outcome is `question`:

      {"outcome": "built", "summary": "...",
       "acs": [{"id": "AC-2", "tests": ["tests/test_x.py::test_y"]}],
       "validations": [{"name": "tests", "status": "pass"}],
       "doubts": [{"what": "...", "choice": "...", "why": "...",
                   "changes_plan": false}],
       "question": null}

  Commits, time, tokens and the harness session id are recorded by
  `implement`, not by the implementer.
- `implement report` checks the schema and the facts it can: the ACs are the
  slice's, the named tests exist, `built` means new commits on the branch, a
  question only with outcome `question`. The implementer runs it before
  ending and fixes what fails; a run that ends without a valid report counts
  as invalid (Budgets and stuck slices, 08).
- Briefs and reports live in `implement`'s state for the plan, one of each
  per attempt; they are never committed to the slice branch.
