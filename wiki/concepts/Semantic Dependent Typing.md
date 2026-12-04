---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/jev]]"]
related: ["[[Smart Software]]", "[[TypeSafe AI]]", "[[Diego Almeida]]", "[[Ontology Engineering]]", "[[Formal Verification]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]"]
supersedes: []
superseded_by: []
tags: [software-factories, type-systems, verification]
aliases: [Semantic Types]
---

Semantic dependent typing is a proposed type system where types carry semantic properties (for example NoPII) and an AI type checker verifies that these contracts compose across functions ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]). [[Diego Almeida]] of [[TypeSafe AI]] presents it as one use of reliable machine-native intelligence ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

## Explanation

- Existing type systems check structure, "do the shapes match?": `redact(text: string) -> string`, then `summarize`, then `report` ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- Semantic dependent typing checks meaning: `redact(text) -> NoPII`, `summarize(NoPII) -> NoPII`, `report(text) -> NoPII`. The AI type checker asks "does the contract compose?": redact gives NoPII and summarize preserves NoPII, so report returns NoPII ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- "Functions can rely on semantic contracts of their dependencies", so a reader does not need to read a chain of dependencies ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- The speaker imagines running a "Jev-like" model (the product name may be mis-transcribed) inside a lint checker to uphold semantic properties ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

## Related Ideas

- [[Smart Software]]: the talk's wider idea of AI as a fourth, semantic logic gate inside software ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).
- [[Ontology Engineering]]: Inference: semantic types such as NoPII are a code-level vocabulary of meanings, close to an ontology checked at build time.
- [[Formal Verification]]: Inference: both check properties beyond shape; formal verification proves them, while semantic dependent typing asks a model to judge them.

## Open Questions

- The talk gives no numbers or method for the reliability of "Jev", the model the type checker would run on ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]). Inference: how often an AI type checker would wrongly accept a contract is unknown.
