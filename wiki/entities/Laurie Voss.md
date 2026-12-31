---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]"]
related: ["[[Arize AI]]", "[[Product Engineer]]", "[[Theory of Constraints]]", "[[Code Review Agents]]", "[[Factory Metrics]]", "[[Evaluation Engineering]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Software Factory]]", "[[Human-in-the-Loop]]", "[[Dex Horthy]]", "[[AI Slop]]", "[[Spec-Driven Development]]", "[[2026-09-30 The Death of the Code Review]]", "[[Agent Benchmarks]]", "[[Prompt Injection]]", "[[Sampled Review]]", "[[Answerability]]", "[[Taste]]", "[[Peter Steinberger]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-09-11 Building Ambitious Software]]", "[[SallyAnn DeLucia]]", "[[2026-10-05 From Vibes to Production]]", "[[Claude Agent SDK]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Automatic Prompt Optimization]]", "[[Reward Hacking]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, evals]
aliases: [Laurie]
---

Laurie Voss is head of developer relations at [[Arize AI]] and, "in a former life", co-founder of npm, Inc. He gave two AI Engineer talks on the review bottleneck and two two-hour evals workshops, on Arize AX ([[2026-10-05 From Vibes to Production]]) and on [[Arize Phoenix]] ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). At the World's Fair (July 2026, posted September) he surveyed what the industry does about review and concluded that code review is being rebuilt as an engineered system, not killed ([[2026-09-30 The Death of the Code Review]]). At AI Engineer New York (October 2026) he argued that the bottleneck keeps moving until it stops at finding out what people need and defining what "good" means: the job of the [[Product Engineer]] ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Details

### Talks

- "The Death of the Code Review" (World's Fair 2026): evidence talk. It covers the review bottleneck (+741% code, +30% shipped; the Cisco review limits), tests-pass vs mergeable (METR, FrontierCode), automated reviewers in production (GitHub Copilot, Cursor, CodeRabbit, Greptile, Graphite), the no-human-in-the-loop experiments (Carlini's C compiler, Bun's Zig-to-Rust port, OpenAI), prompt injection against reviewers, and production as the last reviewer ([[2026-09-30 The Death of the Code Review]]).
- "The Rise of the Product Engineer" (New York, October 2026) reuses the opening numbers and the Dex Horthy quote, refers back to the earlier talk for the review argument, and moves on to careers and what is left for humans ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). Some figures differ between the talks (see Open Questions).
- "From Vibes to Production: Evaluating and Shipping AI Agents That Work 101" (World's Fair 2026, posted October 2026): a two-hour hands-on Arize workshop. He traces a [[Claude Agent SDK]] financial analyst, reads and codes its traces, writes a code eval, built-in correctness and faithfulness judges and a custom actionability rubric, meta-evaluates the judge against human labels, and closes the loop with datasets, Claude-rewritten prompts and experiments ([[2026-10-05 From Vibes to Production]]).
- "How to Know If Your AI Agent Is Any Good: Evals With Phoenix & Claude" (New York, 12 October 2026, posted 17 October): the same financial analyst rebuilt in TypeScript on a local [[Arize Phoenix]], with real human labels, a coding agent doing the error analysis, a three-repetition experiment, an upgrade from Haiku 4.5 to Haiku 5.5 and evals gated in CI with Vitest ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). Differences from June are tabled on the source page.

### Positions

- The bottleneck moved from writing code to code review and will keep moving (operations, then security) until it reaches something agents can't do; that is what is left for humans. He gives review about 12 months of real progress and operations, scaling and security 5 to 10 years ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Theory of Constraints]].
- "Review harder" fails: reviewers burn out, and the Cisco study's limits make a 10,000-line agent PR three to four working days of real review ([[2026-09-30 The Death of the Code Review]]).
- Passing tests is not mergeable: maintainers would merge about half of SWE-bench-passing PRs, and Fable 5 scores 88% on SWE-bench Pro vs 29% on FrontierCode's hardest slice ([[2026-09-30 The Death of the Code Review]]). See [[Agent Benchmarks]].
- AI reviewers are worth running but not reliable alone: four reviewers on the same PRs flagged no line in common, so "you're never going to run just one of them" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). False positives "kill a reviewer", hence multi-pass review and default suspicion; all vendors optimise for human acceptance, so "humans still need to review the reviews" ([[2026-09-30 The Death of the Code Review]]). See [[Code Review Agents]].
- Taking the human out moves review rather than deleting it: Carlini's compiler still had "a human on the loop" (the test harness), Bun's port passed its tests with 13,044 unchecked `unsafe` blocks, and OpenAI rebuilt review "as a system, and that system is built by humans" ([[2026-09-30 The Death of the Code Review]]). See [[Human-in-the-Loop]].
- What agents lack is "the sense of what good means", which lives in the heads of maintainers and customers and doesn't transfer between products; once someone writes it down, models can train on it and the bottleneck moves again ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). The earlier talk puts it as "Whoever writes the definition of good writes next year's models" ([[2026-09-30 The Death of the Code Review]]).
- Automated reviewers are easier to fool than humans (88% vs 35% in a March 2026 study) ([[2026-09-30 The Death of the Code Review]]). See [[Prompt Injection]].
- Software development and programming "have become divorced in 2026"; within 10 years the profession will be bigger, pay about as well and be "mostly shaped like product engineering", after "ten ugly years" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- The junior ladder is gone ("Code review was the apprenticeship, and we just automated it"); leaders must grow product engineers on purpose: juniors with customers on day one, writing specs and evals ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Product Engineer]].
- What to do now: in July, "stop reviewing PRs" and build a review harness that codifies your definition of good, company context and domain knowledge ([[2026-09-30 The Death of the Code Review]]); in October, review only high blast radius code, delegate what is cheap to verify, put your best people's judgment into specs, rubrics and evals, and measure what ships, not what is written. Both talks end on "the last reviewer is production" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]) ([[2026-09-30 The Death of the Code Review]]).
### Positions on evals (workshop)

- "Read your traces before you write evals", "the most important practice in this entire workshop"; criteria come from the failures you saw ([[2026-10-05 From Vibes to Production]]). See [[Error Analysis]].
- One evaluator per dimension; no "god evaluator"; binary labels; reasoning before the score; labeled examples in the rubric, which he admits is "kind of controversial" ([[2026-10-05 From Vibes to Production]]). See [[LLM-as-Judge]].
- "Your judge is a classifier": check it against human labels with a held-out split, prioritise recall, and use a bigger or other-lab judge against self-preference bias ([[2026-10-05 From Vibes to Production]]).
- "Grade the outcome, not the path", since agents find valid approaches you did not anticipate ([[2026-10-05 From Vibes to Production]]).
- Eval-driven development ("Write the eval first, then build the feature") and a production loop where online evals feed a coding agent that fixes failure themes, guarded by the requirements so it does not game the evals ([[2026-10-05 From Vibes to Production]]). See [[Self-Improvement Loop]] and [[Reward Hacking]].
- October updates (Phoenix workshop): coding agents "are aces at reading traces", so let one do the open and axial coding and sample-check it by hand; test the judge prompt with and without examples (he found examples slightly worse on 16 reports); a tighter rubric can make the judge agree less with humans; run repetitions and read pass^k; gate CI on a guardrail eval plus a judge's average, not single judge verdicts ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Error Analysis]] and [[LLM-as-Judge]].

## Relationships

- Works at [[Arize AI]], which presented both talks; colleague of [[SallyAnn DeLucia]], head of product ([[2026-10-25 How to Write Your First AI Eval]]).
- Quotes [[Dex Horthy]] ("I was wrong. Please, please read the code.") as evidence that taking humans out of review backfires ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]) ([[2026-09-30 The Death of the Code Review]]).

## Open Questions

- The maintainer-merge numbers differ: 88% vs 29% (FrontierCode hardest slice) in July; 80% vs 54% (spoken "from 87%") in October ([[2026-09-30 The Death of the Code Review]]) ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Cisco study: three to four working days for a 10,000-line PR in July, "about a week" in October ([[2026-09-30 The Death of the Code Review]]) ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- "Stop reviewing PRs" (July) vs "review only high blast radius code" (October). Inference: the later talk narrows the earlier advice rather than reversing it; the July talk already keeps human checkpoints where the blast radius is large ([[2026-09-30 The Death of the Code Review]]).
- His workshop cites human inter-rater reliability of "0.2-0.3 (Cohen's Kappa)" and annotators missing "up to 50% of defects due to fatigue" without naming studies ([[2026-10-05 From Vibes to Production]]).
- Automating error analysis: in June he warned that automating before understanding measures "what's easy to measure" ([[2026-10-05 From Vibes to Production]]); in October a coding agent with Phoenix's error-analysis skill does the coding and humans sample it ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). Inference: a change of tooling more than of principle, since he still says to read a dozen traces first.
