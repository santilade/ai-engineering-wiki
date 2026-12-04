---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/jev]]"]
related: ["[[Assistance vs Automation]]", "[[Doing the Right Task]]", "[[Semantic Dependent Typing]]", "[[Graph Engineering]]", "[[Structured Outputs]]", "[[Inner Loop and Outer Loop]]", "[[Diego Almeida]]", "[[TypeSafe AI]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]"]
supersedes: []
superseded_by: []
tags: [software-factories, reliability]
aliases: [Just-in-time Software, Fourth Logic Gate, Semantic Logic Gate]
---

[[TypeSafe AI]]'s name for software whose fixed control flow calls reliable AI at chosen decision points, as a new "semantic logic gate". It is set against traditional fixed logic and against "just-in-time" software, where an LLM improvises the whole flow.

## Explanation

- Slide with three shapes ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]):
  - Traditional software: a fixed decision tree; one branch ends in a stuck robot ("SOS").
  - Just-in-time software: a long LLM-driven chain of steps; an overwhelmed brain; ends in "?".
  - Smart software: a decision tree with small AI "brains" at chosen nodes; every leaf pays off.
- Software has barely changed except being cheaper to write; the field focuses too much on coding agents and not enough on putting intelligence "into the inner loop" ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Blue LED analogy: a new primitive composes with old ones and multiplies their uses; AI adds a "fourth semantic logic gate" to AND, OR and NOT ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Slide gates next to AND, OR, NOT: NOUL (probability true or false), SCORE (graded), CHOICE (probability per option); "Infinitely replicable lego blocks → software" ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- "Software research" for this: decomposition, verifiable stages, and explicit state management instead of global state in a KV cache ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

## Related Ideas

- [[Assistance vs Automation]]: smart software keeps automation in code and uses AI only for the decision.
- [[Semantic Dependent Typing]]: TypeSafe's typing approach for these gates.
- [[Doing the Right Task]]: the gates need models trained for reliability.
- Inference: close to deterministic workflows that call LLMs at narrow steps, as in [[Graph Engineering]] and [[Structured Outputs]].
- Inference: "inner loop" here means the runtime logic of an application, not the coding loop of [[Inner Loop and Outer Loop]].
