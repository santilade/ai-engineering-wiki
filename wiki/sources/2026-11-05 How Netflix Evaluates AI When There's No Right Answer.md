---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-01-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-01-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-58.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-03-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-04-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-06-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-08-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-09-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-12-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-13-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-13-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-14-10.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-15-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-16-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-17-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-17-42.jpg]]"]
related: ["[[Evaluation Engineering]]", "[[Human Evaluation]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Agent Benchmarks]]", "[[Agent Observability]]", "[[Verifier's Law]]", "[[Taste]]", "[[Post-Training]]", "[[Lyft]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, human-evaluation, statistics]
aliases: [How Netflix Evaluates AI When There's No Right Answer, A Roadmap for Evaluating Highly-Subjective Tasks, Cameron Wolfe Netflix Evals Talk]
---

An 18-minute breakout talk by Cameron Wolfe (staff research scientist at Netflix, author of the Deep (Learning) Focus newsletter) at AI Engineer New York (14 October 2026, Turing Room; posted 5 November 2026), deck title "A Roadmap for Evaluating Highly-Subjective Tasks" ([video](https://www.youtube.com/watch?v=zLc8zeGeNaY)). It gives a repeatable three-part framework for tasks with no single right answer, such as creative writing: calibrated human evaluation as the North Star, LLM judges and rubrics checked against human "golden" data to scale offline evals, and A/B tests plus production monitoring to confirm results, with statistics (power analysis, error bars, resampling) against noise at every step.

The talk is a method overview, not a Netflix system walkthrough: the only Netflix-specific result is one sentence about a judge whose scores were causally linked to viewers abandoning shows (10:26). It is listed under [[Evaluation Engineering]] and [[Human Evaluation]].

## Key Points

### Why evals are hard: noise

- Evals are difficult, and the field shows it: constant new benchmarks and revisions. The slide pairs a "benchmaxxing" interview (Matt Turck with Sebastian Raschka: "why benchmarks are getting less trustworthy"), an Epoch AI chart "The Benchmark Landscape Is Exploding" (87 benchmarks tracked, 13 capability domains, as of Oct 2026) and OpenAI's "Why SWE-bench Verified no longer measures frontier coding capabilities" ("increasingly contaminated. We recommend SWE-bench Pro") (00:50) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). See [[Agent Benchmarks]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-01-12.jpg]]

- Three reasons evals are hard (slide, 01:13): scope (agents have broad capabilities across diverse tasks and domains), cost (benchmarks with many long-running or expensive test cases) and noise (non-determinism from several sources makes the evaluation process variable). The talk is about noise ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-01-34.jpg]]

- An evaluation trial: an eval suite of tasks goes to a non-deterministic agent, which produces a rollout and a solution, and a grader returns pass/fail (01:35). Because recent benchmarks can cost "50, 100,000 dollars to run", suites stay small, which together with a non-deterministic agent already makes results hard to rely on ([02:03](https://www.youtube.com/watch?v=zLc8zeGeNaY&t=123s)) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- Most eval work focuses on verifiable tasks, where the grader is a deterministic check: "String match, symbolic verification, executable test cases, and more" (slide, 02:34) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-34.jpg]]

### The spectrum of verifiability

- Real tasks lie on a spectrum from non-verifiable to verifiable (slide, 02:50): creative writing, chat, deep research, workplace tasks, SWE, instruction following, competitive programming, math. Math sits at the verifiable end (string matching or symbolic verification against a ground-truth answer); creative writing at the other, where pass/fail is "extremely subjective and open-ended, and it's hard even for humans to evaluate reliably" ([03:06](https://www.youtube.com/watch?v=zLc8zeGeNaY&t=186s)) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). See [[Verifier's Law]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-02-58.jpg]]

- For subjective tasks the deterministic grader is replaced by an LLM judge or rubric, a second non-deterministic component, so "These tasks introduce more noise and subjectivity in the evaluation process" (slide, 03:24) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

### A three-part framework

- Goals (slide, 03:54): a repeatable three-part framework for subjective evaluation, best practices for each component, and "Reduce noise and draw reliable conclusions". The parts are offline evaluation, human evaluation and production monitoring; the practices apply "both to subjective tasks and just to evaluation in general" ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-03-54.jpg]]

### Step one: human evaluation as the North Star

- The first step for a subjective task is a human evaluation process, "the North Star for defining, measuring, and improving the quality of our task over time"; it requires a clear definition of quality (04:27) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- Partner with a small number of subject matter experts to write quality guidelines (slide, 04:46): a small set of quality criteria, how to rate them ("usually using some type of like binary or Likert score"), and details and specific examples, so that humans have "as much information possible" and subjectivity is minimized ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-04-46.jpg]]

- "Don't trust the quality... calibrate the evaluation process" (slide, 05:19): take several human ratings of the same data, measure their agreement, and revise the guidelines where raters disagree; "you're literally just talking with humans" to find what in the guideline is unclear. The result is "Calibrated + clear guidelines" ([05:19](https://www.youtube.com/watch?v=zLc8zeGeNaY&t=319s)) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). The further-reading slide names Fleiss' kappa and Krippendorff's alpha as calibration metrics (17:42). See [[Human Evaluation]].

### How much data, and what kind

- Amount of data: power analysis estimates how much data an eval needs to detect a real difference between two models, from the effect size to detect, the noise in eval results ("you can estimate this with like resampling model completions") and the desired significance level (06:05) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- The slide's formula (06:46): n = (z<sub>α/2</sub> + z<sub>β</sub>)² (ω² + σ²<sub>A</sub>/K<sub>A</sub> + σ²<sub>B</sub>/K<sub>B</sub>) / δ², with ω² = Var(x<sub>A</sub>) + Var(x<sub>B</sub>) − 2Cov(x<sub>A</sub>, x<sub>B</sub>), σ²<sub>A</sub> = E[σ²<sub>A,i</sub>] the expected per-question variance, K<sub>A</sub>, K<sub>B</sub> the number of resamples per model and δ the minimum detectable effect ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). Inference: the covariance term is why paired designs (both models on the same questions) need fewer questions, and the σ²/K terms are why resampling each question helps; the slide gives no source for the formula.

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-06-46.jpg]]

- Type of data (slide "Data type / quality: diverse, realistic, difficult, discriminative, accurate", 07:11): data should reflect the tasks the agent solves in production; be difficult and discriminative, separating models' capabilities, usually checked by "profiling" (sampling rollouts to see which problems a model can and cannot solve); and be accurate, through model and human filtering over time ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). The slide stresses "Applicable to all forms of evaluation!"; the same sampling serves offline evals (07:37). See [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-08-06.jpg]]

### Step two: offline evals with LLM judges and rubrics

- Human evaluation of every new agent or model becomes a bottleneck, so build an "efficient (but imperfect!) proxy for human verification": LLM-as-a-judge and rubric-based judges (slide, 08:20) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- Judges vs rubrics (08:35): an LLM judge gets the high-level quality guidelines, much as a human rater does, and the same guidelines apply across all tasks; a rubric is "a task-specific checklist of individual items that are each separately verified with an LLM judge", which makes the evaluation "way more objective" ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). See [[LLM-as-Judge]].
- Example from the DR Tulu paper (09:07): a deep-research query "How did Netflix manage to successfully adapt One Hundred Years of Solitude ... to the screen?", graded by rubric items such as "Mention that Netflix's adaptation avoided a literal replica", "worked closely with García Márquez's family" and "used 3D scans of real Colombian towns". The slide's diagram shows "Search-Guided Rubrics Co-Evolve with the Policy": rubric rewards S(x, y) = (1/W) Σ w<sub>k</sub> JUDGE(r<sub>k</sub>, y), with evolving rubrics generated during training next to closed-book baseline rubrics ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). See [[Post-Training]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-09-36.jpg]]

### Checking the judge against humans

- Meta-evaluation: judges are proxies and so imperfect; measure the agreement of the judge or rubric with "golden" samples, human evaluation examples "that we're confident in their quality", using correlation metrics and binary accuracy (slide, 09:48) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- The Netflix example (10:26): "we actually took an LLM judge and showed that the outputs of this LLM judge were causally correlated with key streaming metrics like abandonment. So, if your LLM judge tells you something is bad, it's likely that somebody will abandon the show after trying to watch it" ([10:26](https://www.youtube.com/watch?v=zLc8zeGeNaY&t=626s)) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). The talk does not say what the judge graded, how causality was shown, or give numbers; the further-reading slide links "LLM-as-a-Judge work at Netflix" (two refs).
- What agreement is good enough? It depends on the task, and more subjective tasks reach lower agreement; use human inter-rater agreement as the baseline and aim for judge-human agreement at a similar level (10:58) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- With verified judges, build benchmarks around them: sample data as for human evaluation, grade with judges or rubrics, and keep revising the data (11:25) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

### Fighting noise with statistics

- Offline evals now have two non-deterministic components, model and evaluator, so "apply the kitchen sink" of statistics (slide "How do we handle noise? Use statistics!", 11:45): power analysis for benchmark size, error bars with every result, and resampling (several rollouts from the model "or from the judge as well") to reduce variance ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).
- Report results with "clear confidence signals" and work to make them tight, so that a higher score means "the model is actually better, not because of noise" (12:28) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-12-28.jpg]]

- Scale experiments offline (the slide marks the offline box "×1000"), then pass what works back to human evaluation for a higher-fidelity check (13:04) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-13-04.jpg]]

### Step three: production monitoring and A/B tests

- Deploying after human evaluation would skip "a super important part of the evaluation process" (13:17). Define and track production usage metrics, explicit (thumbs up/down, user preference feedback) and implicit (session length, abandonment rate), chosen because they correlate with whether the agent performs well (slide, 13:34) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-13-34.jpg]]

- Measure those metrics in an A/B test against the current system, sized with power-analysis-style statistics, and treat it as a "soft" model deployment: vet quality in production before a full rollout (slide, 14:10) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-14-10.jpg]]

- Keep monitoring after rollout for concerning trends, failing cases and new use cases, and "Ground your evaluations with data from the real world!": production failures flow back into human and offline evals (slide, 14:58) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-15-14.jpg]]

- Keep improving every component: new or better quality criteria, better calibration of humans or judges, new error examples from production, or the whole process repeated for a new domain (15:14) ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

### Recap

- Takeaways (slide, 16:02): "Evaluation is already hard, subjective tasks are even noisier"; human evaluation is the "North star for quality, provides a clear quality definition that humans agree on"; "Use calibrated LLM judges or rubrics as a proxy to scale experiments"; "Monitor and A/B test key production metrics for further evaluation"; "fight noise at every step!" with power analysis, confidence intervals and resampling ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-16-02.jpg]]

- "Multi-Step Evaluation: Offline → Human → A/B test → Deploy" (slide, 16:57): many offline evals, the best to human evaluation, then an A/B test, then deployment, with failures from monitoring worked back into every earlier step ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-17-24.jpg]]

- Further reading (slide, 17:42): human evaluation (annotation guidelines and setup; calibration metrics Fleiss' kappa, Krippendorff's alpha), LLM judges and rubrics (LLM-as-a-judge setup, LLM-as-a-judge work at Netflix, rubric-based judges), statistics for LLM evaluation (power analysis, confidence intervals, re-sampling, pairwise comparison) and guides on building benchmarks and evaluating LLM agents. The link targets are not readable in the frame ([[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]).

![[raw/assets/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron/00-17-42.jpg]]

## Entities

- Cameron Wolfe: speaker, staff research scientist at Netflix, author of the Deep (Learning) Focus newsletter; no entity page (one talk in the wiki).
- Netflix: the speaker's employer; the talk's only Netflix-specific claim is the abandonment-linked judge, so no entity page.
- [[Lyft]]: a related company case study with the same offline → launch gate → production loop ([[2026-07-19 Build Evals That Actually Matter]]).
- DR Tulu (paper): source of the rubric example; Epoch AI, OpenAI and Sebastian Raschka appear on the motivation slide only.

## Concepts

- [[Evaluation Engineering]]: the three-part framework and the multi-step funnel.
- [[Human Evaluation]]: quality guidelines, calibration by inter-rater agreement, human agreement as the judge's target.
- [[LLM-as-Judge]]: judges vs rubrics, meta-evaluation on golden data, a judge validated against a business outcome.
- [[Eval Datasets]]: power analysis for size; diverse, realistic, difficult, discriminative, accurate data.
- [[Verifier's Law]]: the spectrum of verifiability, with creative writing at the far end.
- [[Agent Observability]]: explicit and implicit production metrics, A/B tests as soft deployment.
- [[Agent Benchmarks]]: benchmaxxing and contamination as the motivation.
- [[Post-Training]]: DR Tulu's evolving rubrics as rewards.
- [[Taste]]: creative writing as the hardest end of subjective evaluation.

## Notable Quotes

- "Human evaluation is our North Star for quality. It provides a clear quality definition that humans agree on." (16:02)
- "If your LLM judge tells you something is bad, it's likely that somebody will abandon the show after trying to watch it." (10:26)
- "We know if one score on an eval is better, it's because the model is actually better, not because of noise." (12:28)
- "We have to fight noise at every step." (16:32)

## Transcript Corrections

- 00:12 "deep learning focused newsletter" → "Deep (Learning) Focus newsletter" (description, title slide)
- 00:50 "during AIEE" → "during AIE" (AI Engineer New York; title slide branding, context)
- 03:06, 08:20, 08:35 "LM judge" → "LLM judge" (slides "LLM-as-a-Judge", VOCABULARY.md)
- 09:07 "Dr. Tulu" → "DR Tulu" (slide)
- 16:32 "how our engine is performing" → "how our agent is performing" (Inference: context)

## Open Questions

- The Netflix judge: what did it grade (scripts, synopses, artwork, recommendations?), how was the causal link to abandonment shown, and how strong was it? The talk gives none of this (10:26); the two "LLM-as-a-Judge work at Netflix" references on the further-reading slide are not readable in the frame and are not ingested.
- Several raters or one? Wolfe calibrates with several human raters per item and revises guidelines until they agree (05:19); Husain and Shankar use a single domain expert as "benevolent dictator" ([[2026-09-18 AI Evals FAQ]]), and [[Annabell Schäfer]] calls several raters the "academic approach" ([[2026-10-18 Evals for High-Stakes AI Agents]]). See [[Human Evaluation#Open Questions]].
- Target agreement: Wolfe sets the judge-human target at the human-human level for the task (10:58), with no number; [[Tejas Kumar]] gives 80-85% raw agreement ([[2026-10-05 Evals in AI a Deep Dive]]) and [[Laurie Voss]] calls kappa 0.4 very good given human kappa of 0.2-0.3 ([[2026-05-14 Ship Real Agents]]). Inference: Wolfe's rule is the general form; the others are task-specific numbers.
- Likert or binary? Wolfe allows "binary or Likert" ratings in the guidelines (04:46); Husain and Shankar prefer binary pass/fail ([[2026-09-18 AI Evals FAQ]]).
- Order of the funnel: Wolfe puts human evaluation first to define quality and again after offline evals to confirm winners (13:04, 16:57); [[Lyft]]'s flywheel goes offline eval → launch gate → production with annotators feeding back ([[2026-07-19 Build Evals That Actually Matter]]). Inference: compatible; Wolfe adds a human check between offline and A/B.
- The power-analysis formula's origin is not given on the slide (06:46).
