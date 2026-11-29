---
type: research
status: closed
blocked_by: []
claimed_by: ""
gist: "correct: classes of mistakes, a class seen twice fixed at the highest layer, proven\
  \ by putting a past mistake back, rule-to-enforcer table, add-more-only ratchet,\
  \ exceptions with expiry; architect's eight red flags and two designs; no stored\
  \ counter"
---
# What poteto's quality skills do

## Question

What do pstack's principle-encode-lessons-in-structure, correct, architect, reflect and no-comments, and noodle's or Dune's boundaries do step by step (how mistakes become classes, how 'seen twice' is counted, which layer a fix lands in, how a rule proves itself and how prose retires), and what fits kitchen?

## Answer

pstack's `/correct` reads commits, reverts, review comments, instruction files and workaround comments, groups mistakes into classes, and fixes a class seen twice at the highest layer that works: architecture, then types and a lint or CI check whose error names the fix (failing only when a change adds more, when the pattern is already common), then tests, docs and agent rules last. It proves a new check by putting a real past mistake back and watching it fail (PR #494 put back five), keeps a rule-to-enforcer table in the agent instructions, drops a rule once its mistake cannot happen, and records each exception on the offending line with a reason, an expiry and a person's approval. Nothing keeps a stored counter: "twice" is the agent reading history, two or more reviewers agreeing in `reflect`, or a match against a brain note in noodle. `architect` lists eight design red flags (shallow module, information leakage, temporal decomposition, pass-through method, split ownership, two ways to do one task, importable internals, hand-synced list) and requires two structurally distinct designs with an "Alternatives considered" section. noodle enforces boundaries with a script whose errors print Violation, Fix and a link to the principle. Approval is uneven: `reflect` and `ruminate` wait for the person (closest to proposals the person approves, like kitchen's drift-check), `/correct` commits directly. Kitchen would have to build the durable record of mistakes. Findings: [research/02-what-poteto-s-quality-skills-do.md](../research/02-what-poteto-s-quality-skills-do.md)
