---
name: prototype
description: Build a throwaway prototype that answers one question - how an API, tool or library behaves, whether a logic or state model feels right, or what a web page, terminal screen or output should look like - on its own branch, never merged. Use for a pathfinder prototype node, or when talking cannot settle how something behaves or should look.
metadata:
  kitchen:
    trigger: a question that only a concrete artifact can settle
    runtime: persistent-session
    writes: none
    buffer: prototype/<slug>-<name> branch
    budget: {turns: 0, minutes: 0}
    exit: a try-out's observed behaviour is recorded, or the person has picked a variant or given a verdict and the answer is recorded
    evidence: the prototype branch and the recorded answer
---

# Prototype

Adapted from Matt Pocock's `prototype` skill
(github.com/mattpocock/skills, MIT, see `LICENSE-mattpocock-skills`).

A prototype is **throwaway code that answers one question**. The question
decides its shape.

Write the recorded answer by the `writing` skill. In chat with the person:
short sentences, active voice, no filler, one idea per sentence.

## Pick the shape

- **"How does this API, tool or library behave?"**: a try-out. A script
  that makes the calls in question and prints what comes back, run by the
  agent alone. It stays local or read-only: when it needs the person's
  credentials beyond what the guard allows, or writes outside the
  repository, it is a task node instead. It runs on the credential the
  person approved; another one, even read-only, needs asking first.
- **"Does this logic or state model feel right?"**: `references/logic.md`.
  One HTML file that drives the model through cases hard to reason about on
  paper.
- **"What should this page look like?"**: `references/web-ui.md`. Several
  structurally different variants on one route, switched by a URL parameter.
- **"What should this terminal screen look like?"**: `references/tui.md`.
  Several variants of one screen, switched by a flag or a key.
- **"What should this report, message or output say?"**: several variants
  of the text, filled with real data, side by side in one file.

If the question is ambiguous and the person is around, ask. Otherwise pick
the shape that matches the surrounding code and state the assumption at the
top of the prototype.

## Where it lives

Never on the planning branch or a feature branch. Create a worktree on its
own branch next to the other worktrees:

```
git worktree add -b prototype/<slug>-<name> ../<repo>.worktrees/<slug>-<name> develop
```

Work and commit there. The branch is never merged: it is the record of what
was tried. Remove the worktree when the question is answered; keep the
branch.

## Rules

1. **One question.** Write it at the top of the prototype, where the person
   sees it when they open it.
2. **Trivial to run.** One command, or one file to open. Say which.
3. **No persistence** unless persistence is the question; then a scratch
   file or database named so nobody mistakes it.
4. **No polish.** No tests, no error handling beyond what makes it run, no
   abstractions.
5. **Show the state.** After every action or variant switch, show the full
   relevant state.
6. **The person picks.** Present the variants and stop. Never choose a
   variant yourself, and never close the node on your own verdict. A try-out
   has no variants: what it observed is the answer.

## Record the answer

Write the verdict (which variant or which model, and why), or for a try-out
what it observed and the calls that showed it, under `## Answer` in the
pathfinder node, with the branch name, then
`plan node close <n> --gist "<one line>"`. The validated decision goes into
the plan through `to-spec`, not into the code from here.
