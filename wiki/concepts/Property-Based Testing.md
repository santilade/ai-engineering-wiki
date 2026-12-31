---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]"]
related: ["[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]", "[[Spec-Driven Development]]", "[[Formal Verification]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Bombadil]]", "[[Grok Bot]]", "[[Cindy Sridharan]]", "[[poteto]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Spec Frameworks Compared]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, testing]
aliases: [PBT, Property Tests, Correctness Properties, Property-Based Tests]
---

Property-based testing states an invariant of the system and lets a generator try many inputs to find one that falsifies it, instead of checking chosen examples ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). In agent work it appears as a way to tie written requirements to code ([[Kiro]]) and as a layer that catches edge cases agent fuzzing misses ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).

## Explanation

- Al Harris ([[Kiro]], November 2025): property-based testing tries to produce "a single test case that falsifies the invariant"; if any counterexample is found the requirement is not met, and if none is found you have "some high degree of confidence", where "high" is "doing a little bit of heavy lifting because it depends on how well you write your tests". Libraries he names: Hypothesis (Python), fast-check (Node), Clojure's spec library ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Bombadil's framing: property-based tests assert that outputs make sense for any input and run through thousands or millions of inputs, where an agent using the app "like a human would" cannot reach every edge case ([[Bombadil]]).
- In [[Cindy Sridharan]]'s chart of testing techniques it sits in pre-production next to fuzz, formal verification and mutation testing ([[2026-11-30 poteto Talk Turning Slop Into Gold]]); poteto's techniques list puts it under testing ("checks behavior on examples"), one step below formal methods ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). See [[Formal Verification]].

## Examples

- **Requirements to properties ([[Kiro]], GA 17 Nov 2025).** Acceptance criteria written in EARS notation ("WHEN ... THE ... SHALL ...") "can be translated directly into properties of the system which are effectively invariants". After the design, Kiro extracts correctness properties from the agreed requirements and design, merges redundant ones ("property reflection"), and the design's testing strategy implements each property as one fast-check test with at least 100 iterations, custom generators, and a comment naming the property. The goal is a "through-line" from requirements to code ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Spec-Driven Development]].
- **UI properties ([[Grok Bot]] team).** [[Bombadil]] from Antithesis drives the UI with random clicks, fast random typing and every keyboard shortcut; it has caught a few UI bugs and complements release fuzzing by an agent ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-12-11 Software Factories and Mindset with Lauren Tan]]). See [[Agent Verification]].
- **Fuzzing a compiler ([[Bun]], Nov 2026).** Agents wrote 352 program generators (`arrays-shifted-during-gc`, `closures-tested-before-escape` and others) that produced 49 million programs in 5 days and "find most of the bugs", plus Google's Fuzzilli extended to TypeScript types; the oracle is that JIT, AOT and type-stripped builds must give the same output. Sumner's caution: "it's really easy to fool yourself that it's finding bugs when it's not" ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Differential random testing against a formal model (AWS Cedar): random requests, data and policies go to the Lean model and the Rust production code, and allow/deny must match; about 100 million such tests run nightly as a release gate ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).

## Related Ideas

- [[Formal Verification]] proves a property for every case in a scope; property-based testing samples many cases. pstack's formal-verification skill falls back to "generated-input testing if no verifier exists for the language" ([[Formal Verification]]).
- [[Test-Driven Development]] writes example tests first; Kiro also adds explicit unit test cases to each task, next to the property tests ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- See also: [[Spec Frameworks Compared]].

## Open Questions

- Kiro says its benchmarks show a lift in task accuracy from property-based testing, published on its blog; the wiki has no numbers ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Who checks the properties? In Kiro the agent derives the properties and writes the tests from requirements it also helped write ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). Inference: that shares the risk [[Test-Driven Development]] sources raise about agent-written tests that pass for the wrong reason; no source tests it.
