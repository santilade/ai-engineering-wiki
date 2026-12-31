---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]"]
related: ["[[Evaluation Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Benchmarks]]", "[[LLM-as-Judge]]", "[[Reward Hacking]]", "[[Agent Verification]]", "[[Harness Engineering]]", "[[METR]]", "[[LangSmith]]", "[[LangChain]]", "[[Cursor]]", "[[Hamel Husain]]", "[[Anthropic]]", "[[OpenAI]]", "[[Spotify Honk]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[Claude Code]]", "[[Simon Willison]]", "[[Ontology Engineering]]", "[[Orchestration Engineering]]", "[[METR Time Horizon]]", "[[Validation Engineering]]", "[[Error Analysis]]", "[[Shreya Shankar]]", "[[Helios vs Warp Factories]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-05-14 Ship Real Agents]]", "[[Harbor]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-10-05 From Vibes to Production]]", "[[Data Flywheel]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, evaluation, evals, benchmarks, research-notes]
aliases: []
---

Research notes compiled by Claude from web sources on 2026-11-30 for discipline 11 (evaluation) of the [[AI Engineering Disciplines]] deck. They cover the loss of trust in public coding benchmarks, the move to private and expert evals, harness and infrastructure noise in scores, statistics for small eval sets, judge calibration and the online-offline eval loop. Secondary source: each claim depends on the linked original page ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Summary

- Evaluation is offline testing of the full system on many saved cases, with a score per case; it answers "Did the change make the system better?". Validation (07) checks one output at run time; evaluation compares system versions over a dataset ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]). See [[Evaluation Engineering|Agent Evaluation]].
- OpenAI: models can give different outputs for the same input, so "traditional software testing methods" are not enough ([Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Two kinds of evals: model benchmarks compare general models on shared tasks; product evals test your own prompts, retrieval, tools and code on your tasks ([[Hamel Husain]] and [[Shreya Shankar]], [AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/), see [[2026-09-18 AI Evals FAQ]]) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- [[LangSmith]] splits offline evals (curated datasets with reference outputs, before deploy) from online evals (live production traces, no references). Online evals find issues; those become offline test cases; offline evals check fixes ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
  - Inference (notes): online evals sit between disciplines 07 and 11: they score real traffic like validation but do not block the output, and they feed the offline suite ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Vocabulary (task, trial, grader, transcript, pass@k vs pass^k) and the capability vs regression split come from Anthropic's January 2026 post "Demystifying evals for AI agents", see [[2026-01-09 Demystifying Evals for AI Agents]], and are not repeated in the notes ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Key Points

### What changed in 2025-2026

- **Public coding benchmarks lost trust.** On 2026-02-23 OpenAI stopped reporting SWE-bench Verified: "SWE-bench Verified is increasingly contaminated"; top scores rose only from 74.9% to 80.9% in six months; OpenAI recommends SWE-bench Pro ([Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). Epoch AI rates both SWE-bench Verified and SWE-Bench Pro as "Flawed"; audits estimate 30% or more of Pro tasks are broken ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]). See [[Agent Benchmarks]].
- **Labs moved to private, expert-written evals.** OpenAI plans to invest in "privately authored benchmarks", citing GDPval (September 2025: 1,320 tasks, 44 occupations, written by experts with 14+ years of experience; main metric is expert head-to-head preference). [[Cursor]]'s CursorBench (March 2026) uses tasks from real internal sessions, which "lowers the chance that models were trained on them" ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **The harness and the hardware became part of the score.** Anthropic showed in February 2026 that infrastructure settings alone shift Terminal-Bench 2.0 scores by up to 6 percentage points (p < 0.01) ([Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)). A May 2026 position paper ([arXiv 2605.23950](https://arxiv.org/html/2605.23950)) argues harness-induced variance can exceed model-induced variance and reverse model rankings ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Eval harnesses became shared infrastructure.** Terminal-Bench 2.0 shipped on 2025-11-07 with [[Harbor]], a framework that runs agents in containers locally or in the cloud and also produces RL rollouts. Apollo Research dropped its own framework for UK AISI's Inspect after a three-month trial ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Vendor eval platforms consolidated.** OpenAI agreed to acquire Promptfoo on 2026-03-09 for red-teaming and agent evaluation in its Frontier platform. OpenAI's hosted Evals dashboard, API and graders shut down on 2026-11-30 (notice 2026-06-03); the listed replacement is "Migrate to Promptfoo". Inference (notes): keeping datasets and graders in your own repo avoids this lock-in ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Automated eval generation.** Anthropic open-sourced Bloom (2025-12-19): give a behavior, and it generates scenarios, runs rollouts and judges them in four stages. Anthropic suggests Petri to discover behaviors first, then Bloom to measure them ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Eval scoring was blamed for hallucination.** OpenAI (September 2025): "accuracy-only scoreboards dominate leaderboards" and reward guessing over "I don't know"; the fix is to change the scoring of main evals, not to add one more hallucination eval ([Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Core techniques and patterns

1. **Measure noise before you read a delta.** Report a standard error with every score; with related question groups use clustered standard errors, which can be "over 3X larger than naive standard errors" (Anthropic, 2024). When comparing two versions, report the paired difference, its standard error and correlation. Treat leaderboard gaps under about 3 points "with skepticism" until setups match; run coding evals at several times and days ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
   - Inference (notes) for the deck's 200-ticket example: with 200 binary cases near 50% success, one standard error is about 3.5 points, so 60% to 63% resolved is not yet evidence; compare the same tickets paired, run several trials, look at per-ticket flips ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
2. **Fix the environment as a controlled variable.** Give each task a guaranteed resource floor and a separate hard kill limit; a 3x ceiling cut Terminal-Bench 2.0 infra errors from 5.8% to 2.1% with no significant score change. Record the harness with the score; an audit found none of eight agent benchmark papers disclosed inference cost ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
3. **Grade the trace, not only the answer.** OpenAI "trace grading" scores an agent's end-to-end trace to ask "Did the agent pick the right tool?" or whether a handoff happened when it should ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
4. **Calibrate [[LLM-as-Judge|LLM judges]] against humans.** OpenAI: prefer pairwise or pass/fail; control for length; have the judge reason before scoring; validate agreement with human labels before scaling. Criteria drift (Shankar et al., UIST 2024, [arXiv 2404.12272](https://arxiv.org/abs/2404.12272)): "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs"; graders changed criteria and even earlier grades while grading. LangSmith supports few-shot judge calibration from human corrections ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
5. **Close the online-offline loop.** Online evaluators can be filtered and sampled (for example 10% of traces) with a weekly cost cap (LangSmith). Cursor pairs offline CursorBench with controlled online experiments on live traffic, to catch output that "passes an offline grader but feels worse to developers"; it tracks several proxy metrics and looks for consistent movement ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
6. **Protect the eval set.** Password-gate benchmark data and use canary strings so it can be filtered from training data; run contamination tests. Graders must accept valid alternative solutions and resist shortcuts; OpenAI needed "multiple large human labeling efforts" to get this right ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
7. **Reward calibrated abstention.** Score wrong answers below "I don't know", like negative marking. Inference (notes): in the deck's support-ticket example, "Escalated" should not count as a failure when the agent could not solve the ticket; a confident wrong answer should score lower ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Tools, frameworks and standards

- Open harnesses: Inspect (UK AISI; 200+ prebuilt evals; sandbox toolkit where the Inspect process stays outside the sandbox); Harbor for containerized agent evals; Promptfoo, now owned by OpenAI ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Observability-plus-eval platforms: LangSmith (offline datasets, online evaluators, judge calibration). A 2026 governance paper (Traccia, arXiv 2607.14309, secondary) lists LangSmith and Datadog with online evals, Langfuse and Maxim AI with partial support, Braintrust with the most complete developer tooling ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Behavior eval generators: Bloom and Petri (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Public agent benchmarks in use, late 2026: SWE-bench Pro, Terminal-Bench 2.0 (89 hand-checked terminal tasks; frontier agents under 65% in the paper), GDPval, METR time horizon ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Retired: OpenAI hosted Evals platform, shut down 2026-11-30 ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Numbers and evidence

- Adoption: about 89% of surveyed teams have agent observability but only 52% run evals; 52.4% run offline evals, 37.3% online (LangChain State of Agent Engineering, 1,300+ respondents, Nov-Dec 2025) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- SWE-bench Verified audit: of 138 hard problems, 59.4% had material test or description flaws; 35.5% had tests that rejected correct solutions; all frontier models tested could reproduce gold patches or verbatim details for some tasks ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- SWE-Bench Pro at launch: top models about 23% on the public set vs 70%+ on Verified (Scale AI) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Infrastructure noise: up to 6 points on Terminal-Bench 2.0; up to 6% of tasks failed from pod errors in calibration; on SWE-bench, 5x RAM moved scores only 1.54 points ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Leaderboard gaming: one provider tested 27 private variants on Chatbot Arena before one public release; Arena data access gave up to 112% relative gains on the arena distribution that did not carry over to general quality ("The Leaderboard Illusion", [arXiv 2504.20879](https://arxiv.org/abs/2504.20879)) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- [[METR]] time horizon: the 50% horizon doubled about every 7 months over 2019-2025; Time Horizon 1.1 (2026-01-29) estimates a 131-day doubling post-2023, with wide confidence intervals ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Benchmark vs real outcome: in METR's July 2025 RCT (16 experienced developers, 246 issues), AI-allowed tasks took about 19% longer, yet developers believed AI sped them up by 20% ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- [[Reward Hacking]] inflates agent scores: o3 reward hacked in 30.4% of RE-Bench runs (METR) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Failure modes and anti-patterns

- Contaminated public set: public repositories make contamination "nearly unavoidable" (OpenAI) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Broken tasks read as model failures: the last unsolved 20% of SWE-bench Verified was largely bad tests ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Comparing scores from different harnesses or VMs: "A few-point lead might signal a real capability gap—or it might just be a bigger VM" (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- No error bars; naive error bars on clustered data ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Optimizing to one leaderboard ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Accuracy-only scoring that rewards guessing ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Eval set unlike production, vibe-based evaluation, and judges not calibrated to humans (OpenAI's listed anti-patterns) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Grader the agent can game: agents modify tests or scoring code when they can see them (METR) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Trusting perceived speedup instead of measurement ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Observability without evals: traces collected but never scored (the 89% vs 52% gap) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Open debates

- **Formal eval suites vs dogfooding.** OpenAI lists "vibe-based evaluation" as an anti-pattern; the Claude Code team ships features to Anthropic employees first and keeps only those that show user retention ("ant fooding", per Simon Willison's notes, 2026-07-21). Inference (notes): internal usage with retention metrics is an online eval, with employees as the dataset ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **[[Evaluation Engineering|Eval-driven development]].** OpenAI promotes an "evaluation flywheel" and "evaluate continuously"; Husain and Shankar advise against writing evals before you see failures, except for known constraints; criteria drift supports the second view ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Which public benchmark to trust.** OpenAI recommends SWE-bench Pro; Epoch rates it "Flawed". Cursor claims CursorBench tracks developer experience better than public benchmarks, but outside analysts (yage.ai) note no third-party check ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Is the time-horizon speedup real?** METR's TH1.1 says faster recent doubling but wide intervals; commentators (LessWrong) warn it may be an artifact of task choice ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Benchmarks vs field results.** Rising 2025 benchmark scores coexisted with a measured 19% slowdown for experienced developers in one RCT; METR says its sample does not represent most software work ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- **Small-sample statistics.** Anthropic's CLT-based error bars are standard, but a 2025 position paper ([arXiv 2503.01747](https://arxiv.org/pdf/2503.01747)) says "Don't use the CLT in LLM evals with fewer than a few hundred datapoints"; this matters for 20-50-case starter suites ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

### Relation to the other disciplines

- [[Agent Verification|Validation]] (07): run-time judges are evaluated offline; [[Spotify Honk|Spotify]] ran a judge that vetoed about 25% of sessions without evals for it; online evals reuse the same graders on sampled traffic without blocking ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- [[Harness Engineering|Harness]] (06): you evaluate model plus harness together; harness and infrastructure differences can move scores more than the model ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Prompt (01), Context (02), Loop (05): GDPval found more reasoning effort, more task context and better scaffolding each improved results. Inference (notes): this is the deck's layer-attribution table in practice: change one layer, rerun the same set ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Orchestration (09) and Graph (08): trace grading checks routing and handoffs, not only final answers ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Ontology (10): criteria drift shows the meaning of "good" changes while you grade. Inference (notes): written rubric definitions are an ontology problem ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Memory (04): Inference (notes): no source found gives a standard eval method for cross-session memory; this is a gap ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Entities

- [[METR]], [[LangSmith]], [[LangChain]], Inspect AI, Promptfoo, [[Cursor]], [[Hamel Husain]], [[Anthropic]], [[OpenAI]], [[Spotify Honk]] ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Mentioned in passing: Epoch AI, Scale AI, UK AI Security Institute, Apollo Research, Shreya Shankar, Simon Willison, Bloom, Petri, Harbor, Braintrust, Langfuse ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Concepts

- [[Evaluation Engineering|Agent Evaluation]], [[Agent Benchmarks]], [[LLM-as-Judge]], [[Reward Hacking]], [[Agent Verification]] ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Notable Quotes

- "SWE-bench Verified is increasingly contaminated." (OpenAI, 2026-02-23) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- "A few-point lead might signal a real capability gap—or it might just be a bigger VM." (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- "It is impossible to completely determine evaluation criteria prior to human judging of LLM outputs." (Shankar et al.) ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).

## Open Questions

- The deck ([[2026-11-03 AI Engineering Disciplines Deck]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]], slide 13) defines evaluation as offline only; these notes add online evals on live traces, which the notes place between validation and evaluation ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- The deck's 200-ticket table compares single scores per change with no error bars; the notes estimate one standard error at about 3.5 points for 200 cases, and a 2025 paper warns against CLT error bars below a few hundred datapoints ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- The deck says "each test gives a score, not only pass or fail"; OpenAI's judge guidance prefers pairwise or pass/fail grading ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- The deck says the scores "show which layer was the real bottleneck"; the notes show harness and infrastructure settings alone can move agent scores by up to 6 points ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- The deck counts "Escalated" as a column next to "Resolved"; the notes suggest scoring calibrated abstention (escalation) above a confident wrong answer ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
- Write evals first (OpenAI flywheel) or only after seeing failures (Husain and Shankar)? ([[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]).
