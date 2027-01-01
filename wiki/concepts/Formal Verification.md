---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]", "[[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]"]
related: ["[[TLA+]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Trust Ladder]]", "[[pstack]]", "[[poteto]]", "[[Grok Bot]]", "[[Cindy Sridharan]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[One-Way and Two-Way Doors]]", "[[Semantic Dependent Typing]]", "[[Forward Pressure and Back Pressure]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Software Atelier]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Property-Based Testing]]", "[[Kiro]]", "[[Bombadil]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]", "[[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]", "[[Agent Security]]", "[[Deterministic Agent Guardrails]]", "[[Lethal Trifecta]]", "[[Intent-Based Authorization]]", "[[Guardrail Classifiers]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, security]
aliases: [Model Checking, Automated Reasoning, Lean, Lean 4, Proof Assistant, Cedar, Verus, Aeneas, Strata, Proof-Carrying Code, Proof-Carrying Plans, Dafny]
---

Formal verification checks that a property holds in every case within a stated scope (every step order in a model, every input up to a bound), unlike tests that check chosen cases ([[2026-11-26 pstack Repository Snapshot]]). In agent work it appears in two places: as a layer that coding agents write to find races and state bugs tests rarely reach ([[2026-11-30 poteto Talk Turning Slop Into Gold]]), and as a run-time rule check on model answers ([[2026-11-30 Validation Engineering Research]]). A third use is security: an agent's plan carries a proof of safety that a small checker verifies before anything runs ([[Formal Verification#Proof-Carrying Plans]]) ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).

## Explanation

- poteto's inverse [[Trust Ladder|trust pyramid]] puts runtime and formal verification in the layer after the widest one (code, lint rules, types, tests) and before prose: they find bugs, check properties and invariants, and check whether the agent understood the goals and intent ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- poteto: none of these techniques are new; they were too expensive before, and agents cut the cost ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Cindy Sridharan's chart of testing techniques lists formal verification next to fuzz, property-based and mutation testing in pre-production ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- pstack `/create-formal-verification-skill`: choose the strongest target (a promise whose break harms users and that tests rarely reach); let the question pick the tool (model checker, proof assistant, SMT verifier; [[TLA+]] by default for ordering questions; generated-input testing if no verifier exists for the language); show each property failing on a broken variant ("a check you've never seen fail proves nothing"); never weaken a property to pass; record covered code and a sync commit ([[2026-11-26 pstack Repository Snapshot]]).
- pstack `/maintain-formal-verification-skill`: after merges and refactors, classify each check as in sync, updated, bug or blocked; a stale pass "looks like a proof" and is the dangerous case ([[2026-11-26 pstack Repository Snapshot]]).
- pstack `/statechart` turns a TLA+ model into a Mermaid chart in the reader's words for PMs and designers, marks rule-breaking states and gives the shortest path to each; each bug path is replayed against real code before hand-off ([[2026-11-26 pstack Repository Snapshot]]).
- poteto's techniques list puts formal methods ("proves behavior on all inputs") fourth: model checking with TLA+, proof assistants like Lean or Coq, SMT solvers like Z3, design by contract; pyramid v2 has a verification layer labelled "formal, runtime" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Why now, for agent output ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs|Varun Pant]], AWS, July 2026): LLM judges are probabilistic, tests cover chosen inputs and human review does not scale to agent throughput; only a proof covers every input. Division of labor: humans write and validate the specification (formally in Lean, or in natural language that AI auto-formalizes), agents write code and proof, and a small trusted kernel checks the proof; independent kernels exist in C++, Rust and Lean ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).
- Proof search as chess: tactics are moves, the theorem is checkmate; the prover searches a tree of tactics and backtracks when a branch will not close; a solver (such as Z3) is instead "a very powerful calculator" that returns satisfiable or unsatisfiable ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).

## Examples

- Grok Bot uses TLA+ to model-check major user flows (notifications across devices and platforms) and Lean to prove algorithms, for example that a custom virtualization library has no flicker or jitter; it found "quite a few bugs" but is "not a silver bullet", "another layer" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Formal models also help reason about how the product should work and whether agents understood intent ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Property-based UI testing with the Bombadil library caught a few UI bugs ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Grok Bot code review has shrunk to looking at verification artifacts, formal verification among them ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Run-time rule checks: AWS Automated Reasoning checks in Bedrock Guardrails (GA August 2025) translate natural-language rules into a formal policy, check each answer, and use an invalid result to rewrite it; AWS claims "up to 99%" verification accuracy (vendor figure) ([[2026-11-30 Validation Engineering Research]]).
- The poteto and Matt Pocock conversation predicts agent-oriented languages that merge code and proofs, citing Bend, where proofs used to need a separate language such as Lean or TLA+ ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Armin Ronacher]] (November 2026) sees "a pretty big explosion recently of verified software"; the stack is "not right there yet", but it is worth pushing toward, and "more software that is verified" is the first item on his slide "Spend the power on excellence" ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Kiro]] (November 2025) checks EARS requirements for ambiguity and conflicting constraints with "classic automated reasoning techniques" and turns them into correctness properties tested by [[Property-Based Testing]]; Al Harris says the back end may be "neurosymbolic reasoning tools", not just an LLM ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Fermat's Last Theorem in Lean ([[Anthropic]], 2026): in September Claude agents completed the formalization in 11 days (30,300 theorems proved, 29,500 used; 13 million lines of Lean, over 5x Mathlib) with the Prove2Me harness and a researcher's help; in November 1,000 [[Fable]] 5.2 agents did it in about 30 hours with only Git and a database. Lean's checker is the verifier, so correctness does not depend on the agents ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).

![[raw/assets/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar/00-02-24.jpg]]
- zlib in Lean (open-source project, 2026): AI rewrote the C compression library in Lean over about a week, from the spec "decompressing the output of compress returns the original data, for every input and every compression level", proving 1,100 theorems in about 32k lines of proof; "AI did the work. Kernel kept it honest" ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).
- Cedar (AWS): the authorization language's spec is an executable Lean model about 10× smaller than the Rust production code, with proved properties such as `forbid_trumps_permit`; about 100 million differential random tests a night compare the two, and no version ships unless model, proofs and differential tests are current ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).

![[raw/assets/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for/00-06-36.jpg]]
- Verifying Rust: Verus adds inline `requires`/`ensures` checked by the Z3 solver and erased at runtime; Aeneas translates Rust (via Charon's mid-level IR) into Lean to prove there; AWS's Strata (work in progress) lowers any language through a "dialect" to a Lean-based core that can go to proofs, SMT solvers or model checkers ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).

## Proof-Carrying Plans

Formal verification as an agent security control, not only a check on code: the agent does not act, it submits a plan with a proof that the plan is safe, and a small checker outside the agent runs only plans whose proof checks ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).

- Erik Meijer (Leibniz Labs, World's Fair, July 2026) derives it in Lean types. A proof that an answer is "safe" cannot be written, since safety of text is not a mathematical property, which is why LLM judges and alignment exist; tool calls add `IO`, so the agent does side effects while computing a "safe" answer. His fix: defer execution (the model returns a plan of type `IO Answer` instead of running the agentic loop, "air gapping the agentic loop from the agent"), then reify the plan as a program (a free-monad `Expr IO Answer`) that can be analyzed, with an inductive `IsSafeExpr` proof the model generates ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).
- His example policy: fetching email is safe, sending email is safe only with a proof that the recipient's domain is allow-listed, a sequence is safe if each step and every continuation is; `interpret` runs an expression only when given that proof. He names the technique proof-carrying code (1990s) and says compiler basics (data-flow analysis, type checking, taint analysis) then apply to agent plans ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).
- Trust moves to the checker: "we no longer have to trust the agent's proposal, or even its proof; only the checker", and policy compliance becomes "a static property, established before the first side effect" (talk description, about his Automind harness and Universalis language) ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).

![[raw/assets/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls/00-18-38.jpg]]

- Inference: this is the same division of labor as Varun Pant's (humans write the spec, agents write code and proof, a small kernel checks) applied to actions instead of programs ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]), and a formal version of the plan-first separation that [[Deterministic Agent Guardrails]] and [[Intent-Based Authorization]] enforce at runtime. The proof is only as strong as the human-written safety predicate.

## Related Ideas

- [[Agent Security]]: [[Formal Verification#Proof-Carrying Plans|proof-carrying plans]] are a deterministic control that holds before the first side effect ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]).
- [[Agent Verification]]: runtime verification proves one change on the running app; formal verification proves a property across all cases in a model. pstack ships both as skills that must be kept in sync.
- [[Validation Engineering]]: formal rule checks are pattern 8 of the run-time check stack.
- [[TLA+]]: the default tool in pstack for ordering questions.
- [[Trust Ladder]]: poteto's pyramid places formal verification in the layer after deterministic checks and before prose.
- [[Property-Based Testing]]: samples many inputs against an invariant, where formal verification covers every case in a scope.
- See also: [[Bombadil]].
- [[Spec-Driven Development]]: in Pant's version the spec is a formal theorem the proof must satisfy, which puts all the weight on validating the spec ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).
- See also: [[Guardrail Classifiers]].
