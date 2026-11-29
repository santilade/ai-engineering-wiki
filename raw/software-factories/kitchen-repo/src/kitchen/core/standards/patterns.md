# Kitchen standards

The patterns every project kitchen serves inherits, read before the
project's own patterns record. A project switches one off only in KITCHEN.md
`patterns_off`, with a reason. Each entry's example names kitchen's own code.

## Commit messages are one line

- Task: a commit on any branch that someone pushes
- Way: one line saying what the commit does, with no AI attribution such as a Co-Authored-By trailer or a generated-with line
- Example: src/kitchen/loops/mr/push.py message_problems
- Not: a body, trailers, or a line naming the agent or harness that wrote the change
- Enforced by: mr push (the push gate's commit hygiene)
- Why: the history reads as the team's work, one change per line, and the MR description carries the detail
- Status: current

## Comments describe the current code

- Task: a comment or docstring in code
- Way: say what the code does now and why, so a reader with no knowledge of past versions finds it accurate
- Example: src/kitchen/core/guard/rules.py SHELL_TOOLS
- Not: change narration ("now", "used to", "no longer", "renamed from"), tombstones or migration notes
- Enforced by: review only
- Why: history belongs in commit messages, MR descriptions and changelogs, where it stays true
- Status: current

## Plans use the ontology's words

- Task: the prose of a plan, of the work products cut from it, and of any other text kitchen keeps
- Way: use the terms of the project's ontology, never its Avoid words
- Example: src/kitchen/core/project/ontology.py avoided_words
- Not: synonyms, the Avoid words, or new words for terms the ontology already has
- Enforced by: plan validate and explain validate refuse an Avoid word; the `writing` checks of the other commands warn on one
- Why: one word per idea keeps plans, code and conversations aligned
- Status: current

## Tests come first at the plan's seams

- Task: building a slice of a plan
- Way: write the test at the plan's test seam first, see it fail, then build. Tests drive the real commands and assert on printed lines, exit codes, files and requests
- Example: tests/integration/test_mr_push.py test_ac10_commit_messages_are_one_line_without_ai_attribution
- Not: tests written after the code, or tests on internal helpers
- Enforced by: review only
- Why: a test at the seam proves the acceptance criterion from outside and survives refactoring
- Status: current
