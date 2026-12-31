---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-05-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-16.jpg]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-58.jpg]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/retrieval/ai-engineer/2026-09-16-where-rl-will-take-search-maximilian-david-rumpf-sidai]]", "[[raw/software-factories/ai-engineer/2026-08-28-your-code-has-bugs-lean4-has-proofs-formal-verification-for]]", "[[raw/software-factories/ai-engineer/2026-05-27-why-rust-is-the-ideal-language-for-vibe-coding-daniel-szoke]]"]
related: ["[[2026-07-26 State of Data]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Validation Engineering]]", "[[Post-Training]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[Agent Verification]]", "[[Taste]]", "[[Evaluation Engineering]]", "[[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]", "[[Human Evaluation]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[2026-09-16 Where RL Will Take Search]]", "[[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]", "[[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]"]
supersedes: []
superseded_by: []
tags: [evals, validation, post-training, benchmarks, retrieval]
aliases: [Verifiers Law, Verifier Law, Asymmetry of Verification, Three Axes of Verification, Verifiability]
---

Verifier's Law is Jason Wei's claim that the ease of training AI on a task is proportional to how verifiable the task is ([[2026-11-30 Validation Engineering Research]]). Sources in this wiki use it to explain why coding agents matured first and to predict which domains come next, and they warn the other way too: what is cheap to verify gets trained on, and so gets gamed.

## Explanation

- The law, from Jason Wei's blog post "Asymmetry of verification and verifier's law": some tasks are much harder to check than to do (fact-checking an article), others are easy to check; OpenAI reports code verification is cheaper than generation ([[2026-11-30 Validation Engineering Research]]).
- Sean Cai's slide puts it as "trainability ∝ verifiability" and splits verifiability into three axes ([[2026-07-26 State of Data]]):
  - Asymmetry: can you break the task into checkable steps?
  - Veracity: is there consensus on what "correct" means?
  - Proliferation: how often does the real world hand you fresh verified examples?
- Coding scores high on all three because GitHub supplied them at once: unit tests (objective, decomposable correctness), shared agreement on working code, and effectively infinite commits whose messages are free reasoning traces. Bio, cyber, finance, health care, law and taste score low, and their verified examples are locked in enterprise workflows ([[2026-07-26 State of Data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-05-52.jpg]]

## Examples

- Predicting domains: Cai reads the order code → search → finance → health care and law → (next) cyber, biology, scientific discovery and maybe taste off the three axes, and checks it against lab data spend ([[2026-07-26 State of Data]]).
- Verifiable but not trainable: Cai's "demand hillclimbness, not difficulty": a task with pass@1 = 0 but pass@32 = 30% is trainable, one with pass@256 = 0 "is just a benchmark" ([[2026-07-26 State of Data]]). Inference: verifiability is necessary for RL but not sufficient; the model also has to succeed sometimes.
- The other edge: "anything cheap to verify gets beaten, gets trained on", so a reliable benchmark of mergeability would at once become a training signal (Sarah Guo, as quoted by [[Laurie Voss]]) ([[2026-09-30 The Death of the Code Review]]).
- Benchmark design: [[Daniel Han]] asks for benchmarks that are verifiable without an LLM (calculator, word count) and have an effectively infinite sampling space, so they are hard to benchmax ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Run-time checks: the research notes infer that validation is easy for code and structured data and still hard for open prose and research answers ([[2026-11-30 Validation Engineering Research]]). See [[Validation Engineering]].

- A spectrum of verifiability (Cameron Wolfe, Netflix, October 2026): creative writing, chat, deep research, workplace tasks, SWE, instruction following, competitive programming, math, from non-verifiable to verifiable. At the non-verifiable end an LLM judge or rubric replaces the deterministic grader, adding a second source of noise, so he anchors evaluation on calibrated human raters ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). See [[Human Evaluation]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-58.jpg]]

- Browser tasks (Browserbase and Microsoft Research, July 2026): web-agent tasks break deterministic checks three ways, open-ended (many valid paths), no ground truth ("Yesterday's expected answer is today's 404") and a hostile environment (CAPTCHAs, login walls, stock-outs), so "every team reaches for the only tool left: an LLM judge" ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). Browserbase first kept its Stagehand evals deterministic by patching static sites and adding checkpoints, which "just didn't scale" ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). See [[Universal Verifier]].
- Search (Rumpf, SID.ai, June 2026): document retrieval has a checkable reward (did it find the correct documents?) and can be attempted thousands of times a second, which he calls "an ideal target for RL" ([[2026-09-16 Where RL Will Take Search]]).
- Proof checking is the extreme case of cheap verification: Lean's small trusted kernel accepts or rejects a proof immediately, however long the AI's search for it was (the zlib rewrite took about a week and 32k lines of proof) ([[2026-08-28 Your Code Has Bugs Lean4 Has Proofs]]).
- Language choice as verifier choice (Daniel Szoke, April 2026): a strict compiler is a cheap, fast, deterministic verifier for whole bug classes, which he ranks above ease of generation when choosing an agent's language ([[2026-05-27 Why Rust Is the Ideal Language for Vibe-Coding]]).

## Related Ideas

- [[Post-Training]]: RL with verifiable rewards is where the law bites; low-verifiability domains need rubrics, judges and process data instead.
- [[Reward Hacking]]: a cheap verifier is also a cheap target.
- [[Agent Verification]]: the coding-agent practice of giving the agent a check to run.
- [[Taste]]: Cai's example of the least verifiable domain ([[2026-07-26 State of Data]]).
- [[Agent Benchmarks]] and [[Evaluation Engineering]].
- [[Human Evaluation]]: the reference for tasks too subjective to verify by code.

## Open Questions

- Which axis matters most? Cai gives no weights, and his coding/finance/taste placements on the slide are qualitative ([[2026-07-26 State of Data]]).
- LLM verifiers: Han rejects benchmarks that need an LLM to verify ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); Cai grades low-verifiability finance tasks with deterministic verifiers plus an LLM judge ([[2026-07-26 State of Data]]). Whether an LLM judge raises a task's effective verifiability or only hides the problem is open. See [[LLM-as-Judge]].
- The Jason Wei post is cited through the research notes and Cai's talk; it is not ingested.
- An LLM verifier that works, for one domain: the [[Universal Verifier]] for computer-use agents matches human-human agreement (κ 0.58 vs 0.53–0.57), and SFT data it filters trains a better model than data from a weaker verifier ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). Inference: on this evidence a carefully built LLM verifier can raise effective verifiability, while the judges bundled with benchmarks (passing 22–45% of failures) mostly hide the problem; it does not settle Han's concern that a model checking a model can be gamed ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
