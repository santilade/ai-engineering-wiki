---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]"]
related: ["[[Formal Verification]]", "[[Spec-Driven Development]]", "[[Kiro]]", "[[Agent Verification]]", "[[Verifier's Law]]", "[[Property-Based Testing]]", "[[LLM-as-Judge]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, formal-verification, specs]
---

A 10-minute talk by Varun Pant (AWS, leads AI product teams in formal verification) at AI Engineer World's Fair (AI-Native Enterprises track, 1 July 2026; posted 28 August 2026). Agents open hundreds or thousands of PRs a week, and none of the usual checks (LLM judge, tests, human review) can say the code is correct for every input; formal verification can. His division of labor: humans own the specification, machines own the code and the proof. Examples: an AI rewrite of zlib in Lean with about 32,000 lines of proof, AWS Cedar (Lean model, Rust production, about 100 million differential tests a night), Verus, Aeneas and AWS's Strata ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]). Video: https://www.youtube.com/watch?v=lRa9sPaMyy4

## Key Points

### The problem and the split

- "Coding agents are generating more code than ever ... How do you know that this is correct?" LLM-as-judge is probabilistic, tests check some inputs, human review "doesn't scale to match agent speed"; "none of these can say for all inputs the code is correct. Formal verification can" (00:12–00:51) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]). See [[Formal Verification]] and [[LLM-as-Judge]].
- Workflow, in spec-driven development (e.g. with [[Kiro]]): write the specification (what correct means) formally in Lean, or in natural language and let AI auto-formalize it; then **validate the specification**, by human review or by testing it on some inputs, because "the specification is upstream ... everything else is downstream from this"; the coding agent implements and the verification tool proves the implementation matches. "Humans own the specification and machines own the code and proof" (01:06–02:12) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]). See [[Spec-Driven Development]].

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-00-50.jpg]]

### Lean

- Lean is a programming language and a proof assistant: one language for definitions and proofs, no translation layer, implemented in Lean (extensible), with a small trusted kernel; proofs can be exported and checked independently (02:12) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- Example file: a list-reverse function and a theorem that `reverse (a ++ b) = reverse b ++ reverse a` for every list; "tactics do the work, kernel checks" (02:33–03:16) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- Chess analogy: tactics are moves, the theorem is checkmate; you search a tree of tactics, backtrack when a branch will not close, and the kernel confirms the final proof. An incorrect proof is rejected immediately; you only trust the small kernel, and independent kernels exist in C++, Rust and Lean, so you can write your own (03:16–04:30) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-02-32.jpg]]

### Example 1: spec and code in Lean (zlib)

- An open-source project in which AI converted zlib to Lean over about a week. Natural-language spec: "Decompressing the output of compress returns the original data, for every input and every compression level"; the AI wrote the formal theorem (checking it "is key"), then the Lean code, then helper lemmas, and proved the theorem. "AI decomposed problem → lemmas. Proved each → tactics. Assembled → final theorem. Kernel checked → ✓. AI did the work. Kernel kept it honest." Slide: 1,100 theorems across about 32k lines of proof (04:41–05:59) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-04-52.jpg]]

### Example 2: Lean model, Rust production (Cedar)

- Cedar, AWS's open-source authorization policy language (used by AWS Verified Permissions and Verified Access), has its spec written in Lean; proved properties of the evaluator, authorizer and validator include `forbid_trumps_permit` (any satisfied forbid policy denies the request), `allowed_only_if_explicitly_permitted` and `typecheck_is_sound` (06:06–06:36) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- The executable Lean model is about 10× smaller than the Rust production code. Differential random testing feeds the same random requests, data and policies to both and compares allow/deny: about 100 million tests nightly (Lean 5 µs per test, Rust 7 µs). Release gate: "no Cedar version ships unless model, proofs, and differential tests are current" (06:36–07:10) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]). See [[Property-Based Testing]].

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-06-36.jpg]]

### Example 3: deductive verification of Rust, and any language

- A solver is "a very powerful calculator": feed a formula, get satisfiable or unsatisfiable. Verus (open source) uses the Z3 solver: specifications sit inline as `requires` (precondition) and `ensures` (postcondition), checked statically and erased at runtime, "almost like ghost code" (07:10–08:05) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- Aeneas: Rust → Charon (mid-level IR) → Aeneas (functional translation) → Lean → prove (08:05–08:26) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- Strata (AWS, open source, work in progress): write a "dialect" per language that lowers it, like a compiler, to Strata Core, written in Lean; from there programs can go to Lean proofs, SMT solvers or model checkers (08:26–09:05) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).
- Start today: pick your most critical code, write what correct means, let the coding agent implement and the verification tool prove, for software that is "not probably correct, but provably correct" (09:05–09:38) ([[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-07-30.jpg]]

## Entities

- [[Kiro]]: named as the spec-driven development tool.
- AWS, Varun Pant, Cedar, Verus, Z3, Aeneas, Charon, Strata: plain mentions (single source).

## Concepts

- [[Formal Verification]], [[Spec-Driven Development]] (humans own the spec), [[Agent Verification]] and [[LLM-as-Judge]] (the checks that cannot cover all inputs), [[Verifier's Law]] (a cheap, exact verifier: the kernel), [[Property-Based Testing]] (differential random testing against a model).

## Notable Quotes

- "Humans own the specification and machines own the code and proof" (02:00).
- "AI did the work. Kernel kept it honest" (slide, 05:34).
- "Not probably correct, but provably correct" (09:38).

## Transcript Corrections

- 00:12 "Using LM as a judge" → "LLM-as-judge" (slide)
- 01:14 "back driven development" → "spec-driven development" (slide "Spec-driven development (e.g. with Kiro)")
- 04:03 "a link to the Arena Lang" [?]: a site that collects independent Lean kernels; name unclear
- 04:41 "this is open source Andreo" [?]: the name of the open-source zlib-in-Lean project is unclear
- 06:06 "forbid Trump's permit" → "`forbid_trumps_permit`" (slide)
- 06:06 "AWS verified permissions and access" → "AWS Verified Permissions and AWS Verified Access" (slide)
- 08:05 "Eneus" → "Aeneas" (slide "Verifying Rust: Aeneas → Lean")
- 09:38 "not probably correct, but probably correct" → "not probably correct, but provably correct" (context)

## Open Questions

- The zlib project's name ("Andreo" [?]) and the kernel collection ("Arena Lang" [?]) are unclear in the capture.
- Spec validation is the step the method rests on, and Pant offers only human review or testing on some inputs; how to validate an auto-formalized spec at agent volume is not addressed.
