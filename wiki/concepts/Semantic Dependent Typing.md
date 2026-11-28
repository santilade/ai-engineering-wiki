---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.57.03.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]"]
related: ["[[Assistance vs Automation]]", "[[Deterministic Agent Guardrails]]", "[[TypeSafe AI]]", "[[2026-11-28 TypeSafe AI Jev Talk]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-reliability, type-systems]
aliases: [Semantic Logic Gate, fourth logic gate]
---
A speculative proposal from Diego Almeida of [[TypeSafe AI]]: types that carry semantic properties (for example "contains no PII"), checked by a reliable AI type checker so that functions can rely on the meaning, not only the structure, of their dependencies. It builds on his idea of reliable AI as a fourth, semantic logic gate.

## Explanation

### The semantic logic gate

- Software is built from three basic logic gates (AND, OR, NOT). Machine-native intelligence adds "a fourth semantic logic gate": programming with common sense and intent ([[2026-11-28 TypeSafe AI Jev Talk#A Fourth Logic Gate]]).
- The slide names three such gates: NOUL (outputs P(true)/P(false)), SCORE (a gradient) and CHOICE (probabilities over options) ([[2026-11-28 TypeSafe AI Jev Talk#A Fourth Logic Gate]]).
- Blue LED analogy: adding one new primitive multiplies the uses of the others ([[2026-11-28 TypeSafe AI Jev Talk#A Fourth Logic Gate]]).
- Example: match "a real-looking Gmail address" instead of writing a complex regex ([[2026-11-28 TypeSafe AI Jev Talk#A Fourth Logic Gate]]).

### Semantic types

- Slide example: `redact -> NoPII`, `summarize(NoPII) -> NoPII`, so `report` returns NoPII. Existing types check structure; an AI type checker checks meaning ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).
- It could run as a lint step with a reliable model ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).

## Related Ideas

- [[Assistance vs Automation]]: the reliability argument behind the proposal.
- [[Deterministic Agent Guardrails]]: Inference: a semantic type check would be a lint rule for properties that ordinary lint cannot see, which extends poteto's "corrections become checks" approach to meaning.

## Open Questions

- A research direction in one talk, not a shipped tool. No source says how reliable such a checker must be, or what happens on a false pass.
