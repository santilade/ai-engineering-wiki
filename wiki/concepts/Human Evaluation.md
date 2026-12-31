---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-04-46.jpg]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]", "[[raw/self-hosting/ai-engineer/2026-06-02-task-fidelity-scaling-laws-kobie-crawdord-snorkel]]"]
related: ["[[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Error Analysis]]", "[[Human-in-the-Loop]]", "[[Taste]]", "[[Verifier's Law]]", "[[Lyft]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Snorkel AI]]", "[[Agent Benchmarks]]", "[[Agent Observability]]", "[[Post-Training]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[2026-06-02 Task Fidelity Scaling Laws]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, human-evaluation]
aliases: [Human Eval, Human Evals, Human Raters, Human Annotation, Annotation Guidelines, Quality Guidelines, Inter-Rater Reliability, Inter-Annotator Agreement, Rater Calibration, Golden Data, North Star Evaluation]
---

Human evaluation means people rating model or agent outputs against written quality guidelines. In this wiki's sources it is the reference that automatic graders are checked against: Cameron Wolfe (Netflix) calls it "the North Star for defining, measuring, and improving the quality" of a subjective task, to be calibrated before it is trusted ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). Sources disagree on how many raters it needs and on how much humans agree with each other.

## Explanation

### Why it comes first

- For tasks at the non-verifiable end of the spectrum (creative writing, chat), no deterministic grader exists, so quality has to be defined by people before any judge can stand in for them ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). See [[Verifier's Law]].
- Human graders are the gold standard for matching expert judgment, but expensive and slow; use them to calibrate model-based graders ([[2026-01-09 Demystifying Evals for AI Agents]]).

### Writing quality guidelines

- Wolfe's recipe: work with a small number of subject matter experts to define a small set of quality criteria, how to rate each (binary or Likert), and detailed definitions with specific rating examples, giving raters "as much information possible" to minimize subjectivity ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-04-46.jpg]]

- [[Uber]]'s labelers get "a very objective guideline" to cut subjective noise, and their labels are "the golden source of truth" for its judges ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Binary pass/fail labels are preferred over Likert scales by Husain and Shankar ([[2026-09-18 AI Evals FAQ]]).

### Calibrating the raters

- Wolfe: never assume the process is reliable. Collect several ratings of the same items, measure agreement, and revise the guidelines wherever raters disagree, talking with the raters to find what is unclear; repeat until agreement is high ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). His reading list names Fleiss' kappa and Krippendorff's alpha as the agreement metrics.
- Golden data: once calibrated, human-rated examples "that we're confident in their quality" become the golden set for meta-evaluating judges ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). See [[Eval Datasets]] and [[LLM-as-Judge]].

- Judge first, then see the verifier (Browserbase and Microsoft Research, July 2026): expert annotators judge a computer-use trajectory from the full evidence on their own, then see the [[Universal Verifier]]'s verdict and say whether they agree. Two annotators label each held-out trajectory. "The gold standard is to hire humans and train them to do the verification task themselves and then see whether your system agrees with it" (Corby Rosset) ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).

### Human agreement as the ceiling

- Wolfe: how much agreement is achievable depends on the task, and more subjective tasks reach less; aim for judge-human agreement at the level humans reach with each other ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]).
- [[Laurie Voss]]: human inter-rater reliability is "often 0.2-0.3 (Cohen's Kappa)", and annotators "miss up to 50% of defects due to fatigue" (no study named) ([[2026-10-05 From Vibes to Production]]); a judge reaching 0.4 agreement with him is "really, really" good ([[2026-05-14 Ship Real Agents]]).
- [[Tejas Kumar]]: human support teams agree "about 80% of the time", so he targets 80-85% judge agreement ([[2026-10-05 Evals in AI a Deep Dive]]).

- Computer-use outcomes: two trained annotators per trajectory agree at κ 0.53–0.57, and the Universal Verifier reaches 0.58 with them ([[2026-10-05 Your LLM Judge Is a Confident Liar]]).
- Raters miss failures: after reading the verifier's reasoning, annotators flipped 16.6% of their outcome judgments, 31 of 34 flips adopting a failure they had missed; human false-negative rate fell from 0.62 to 0.35 ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). This fits Voss's "miss up to 50% of defects" ([[2026-10-05 From Vibes to Production]]).
- Snorkel (2026) measures inter-annotator agreement both among human experts and between LLM judges and humans, on shared rubrics, as part of task quality assessment ([[2026-06-02 Task Fidelity Scaling Laws]]).

### Where it sits in the loop

- Wolfe's funnel: human evaluation defines quality, offline judges scale experiments, the best candidates go back to human evaluation for a higher-fidelity check, then to an A/B test and deployment ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]).
- [[Lyft]]: PMs and QA annotate failed production traces in an annotation queue, and those labels feed offline cases and judge alignment ([[2026-07-19 Build Evals That Actually Matter]]). See [[Error Analysis]].

- Experts on disagreements only ([[Snorkel AI]], July 2026): even with many subject-matter experts, Snorkel does not have them review everything; it routes the cases where the agent and the verifiers disagree (a task that should have passed is marked failed, a trace judged not optimal) to an expert, who then tunes the reviewing agent ([[2026-07-25 From Agent Traces to Agent Simulations]]).

- Reviewing model diffs, not outputs (OutRival, October 2026): after a shadow run, reviewers label each disagreement as candidate better, production better or equally acceptable; in the illustrative case 443 regressions against 2,463 improvements in 100,000 requests ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]).

## Related Ideas

- [[LLM-as-Judge]]: the proxy that human labels calibrate.
- [[Human-in-the-Loop]]: people as approvers at run time, a different role from raters of outputs.
- [[Taste]]: the least verifiable quality, where human judgment matters most.
- [[Evaluation Engineering]]: the umbrella method.
- See also: [[Agent Benchmarks]], [[Agent Observability]], [[Post-Training]].

## Open Questions

- One rater or several? Wolfe calibrates several raters per item ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]); Husain and Shankar rely on one domain expert as "benevolent dictator" ([[2026-09-18 AI Evals FAQ]]); [[Annabell Schäfer]] calls several raters the "academic approach" and one human's labels the practical one ([[2026-10-18 Evals for High-Stakes AI Agents]]). Inference: a single expert removes disagreement by construction but cannot measure the human ceiling Wolfe uses as the judge's target.
- How much do humans agree? Voss's kappa of 0.2-0.3 ([[2026-10-05 From Vibes to Production]]) and Kumar's 80% raw agreement ([[2026-10-05 Evals in AI a Deep Dive]]) are different measures, neither cites a study, and Wolfe gives no number ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]).
- Binary or Likert? Wolfe allows both ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]); Husain and Shankar prefer binary ([[2026-09-18 AI Evals FAQ]]).
- Needed in the loop? Sofia Jakovcevic ([[Arize AI]]) presents human review of subjective metrics only as the step LLM judges automate, and her CI gate relies on judges with no human labels mentioned ([[2026-10-24 Your Agent Fix Just Broke Something Else]]); Wolfe makes calibrated human evaluation the reference that judges are checked against ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]).
- How much do humans agree, a measured value: κ 0.53–0.57 between two annotators on computer-use outcomes ([[2026-10-05 Your LLM Judge Is a Confident Liar]]), well above Voss's "often 0.2-0.3" ([[2026-10-05 From Vibes to Production]]). Inference: consistent with Wolfe's point that the ceiling depends on the task ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]); a pass/fail outcome on a web task is less subjective than most of Voss's examples.
- Should a judge be allowed to change the labels? The Browserbase and Microsoft protocol shows annotators the verifier's verdict after their own judgment and counts flips toward it as the verifier catching misses ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). Inference: this improves label recall but couples the labels to the system being validated; the held-out labels used for the reported κ need to come from the blind pass to stay independent, and the talk does not say which pass they are.
