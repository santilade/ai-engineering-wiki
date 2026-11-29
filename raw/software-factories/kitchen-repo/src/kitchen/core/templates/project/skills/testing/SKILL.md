---
name: testing
description: Test conventions for this project. Use before writing or changing any test.
metadata:
  kitchen:
    trigger: writing or changing a test
    runtime: persistent-session
    writes: mr
    buffer: "-"
    budget: {turns: 0, minutes: 0}
    exit: a commit holds the failing test before the fix, and the test passes after it
    evidence: red commit, green commit, test names carrying acceptance criterion ids
---

# Testing

## When to use

Before writing or changing any test in this project.

## Procedure

1. Red before green: commit the failing test before the fix, so history
   shows the behaviour was missing and then present.
2. Test at the agreed seams, the boundaries named in the approved plan, not
   at every function.
3. Name or document each test with the acceptance criterion id it proves
   (AC1, AC2, ...).
4. Run the project's test command from `AGENTS.md` before every commit.

## Pitfalls

- A test that restates the implementation is tautological, and review
  rejects it. A test must fail when the behaviour breaks and survive a change
  of internals.
- Never edit conftest, shared fixtures, lint or CI configuration to make a
  test pass. Those checks measure your work; the guard blocks
  them for agents in a guarded role and flags them for people.

## Verification

The test command passes, and `git log --oneline` shows the red commit before
the green one.
