# Evaluation engineering: state of practice (research notes)

Compiled by Claude (web research) on 2026-11-30 for the AI Engineering Disciplines deck. Secondary source: every claim links to the page it came from.

## Definition and scope

Evaluation is offline testing of the full system on many saved cases, with a score per case. It answers "Did the change make the system better?" Validation (discipline 07) checks one output at run time. Evaluation compares versions of the system over a dataset.

- OpenAI's starting point: models can give different outputs for the same input, so "traditional software testing methods" are not enough ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)).
- There are two kinds of evals. Model benchmarks compare general models on shared tasks. Product evals test your own prompts, retrieval, tools and code on your tasks ([Hamel Husain and Shreya Shankar: AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)). This note covers both, because public benchmarks shape model choice.
- LangSmith splits evals in two. Offline evals run on curated datasets with reference outputs before deploy. Online evals run on live production traces without references. Online evals find issues; those become offline test cases; offline evals check fixes ([LangSmith docs: Evaluation concepts](https://docs.langchain.com/langsmith/evaluation-concepts)).
- Inference: online evals sit between the deck's disciplines 07 and 11. They score real traffic like validation does, but they do not block the output. They feed the offline suite.
- Vocabulary (task, trial, grader, transcript, pass@k vs pass^k) and the capability vs regression split are already in the vault from Anthropic's January 2026 post; not repeated here ([Anthropic: Demystifying evals for AI agents](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)).

## What changed in 2025-2026

- **Public coding benchmarks lost trust.** On 2026-02-23 OpenAI stopped reporting SWE-bench Verified: "SWE-bench Verified is increasingly contaminated." Top scores rose only from 74.9% to 80.9% in six months. OpenAI recommends SWE-bench Pro ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). Epoch AI rates both SWE-bench Verified and SWE-Bench Pro as "Flawed"; audits estimate 30% or more of Pro tasks are broken ([Epoch AI: SWE-Bench Pro review](https://epoch.ai/benchmarks/swe-bench-pro/review)).
- **Labs moved to private, expert-written evals.** OpenAI plans to invest in "privately authored benchmarks," citing GDPval ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)). GDPval (September 2025) has 1,320 tasks across 44 occupations; experts with 14+ years of experience wrote them; the main metric is expert head-to-head preference ([OpenAI: GDPval](https://openai.com/index/gdpval)). Cursor's CursorBench (March 2026) uses tasks from real internal sessions, which "lowers the chance that models were trained on them" ([Cursor: How we compare model quality in Cursor](https://cursor.com/blog/cursorbench)).
- **The harness and the hardware became part of the score.** Anthropic showed in February 2026 that infrastructure settings alone shift Terminal-Bench 2.0 scores by up to 6 percentage points (p < 0.01) ([Anthropic: Quantifying infrastructure noise in agentic coding evals](https://www.anthropic.com/engineering/infrastructure-noise)). A May 2026 position paper argues harness-induced variance can exceed model-induced variance and reverse model rankings ([arXiv 2605.23950](https://arxiv.org/html/2605.23950)).
- **Eval harnesses became shared infrastructure.** Terminal-Bench 2.0 shipped on 2025-11-07 with Harbor, a framework that runs agents in containers locally or in the cloud and also produces RL rollouts ([Terminal-Bench 2.0 announcement](https://www.tbench.ai/news/announcement-2-0)). Apollo Research dropped its own framework for UK AISI's Inspect after a three-month trial ([UK AISI: Releasing AISI's engineering playbook](https://www.aisi.gov.uk/blog/releasing-aisis-engineering-playbook)).
- **Vendor eval platforms consolidated.** OpenAI agreed to acquire Promptfoo on 2026-03-09 for red-teaming and agent evaluation in its Frontier platform ([OpenAI: OpenAI to acquire Promptfoo](https://openai.com/index/openai-to-acquire-promptfoo/)). OpenAI's hosted Evals dashboard, API and graders shut down on 2026-11-30 (notice 2026-06-03); the listed replacement is "Migrate to Promptfoo" ([OpenAI docs: Deprecations](https://developers.openai.com/api/docs/deprecations)). Inference: teams that had evals inside a vendor dashboard had to move them; keeping datasets and graders in your own repo avoids this lock-in.
- **Automated eval generation.** Anthropic open-sourced Bloom (2025-12-19): give a behavior, and it generates scenarios, runs rollouts and judges them in four stages. Anthropic suggests Petri to discover behaviors first, then Bloom to measure them ([Anthropic Alignment Science: Bloom](https://alignment.anthropic.com/2025/bloom-auto-evals)).
- **Eval scoring was blamed for hallucination.** OpenAI argued in September 2025 that "accuracy-only scoreboards dominate leaderboards" and reward guessing over "I don't know." The fix is to change the scoring of main evals, not to add one more hallucination eval ([OpenAI: Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)).

## Core techniques and patterns

**1. Measure noise before you read a delta.**
- Report a standard error with every score. When questions come in related groups, use clustered standard errors; they can be "over 3X larger than naive standard errors" (classic, 2024) ([Anthropic: A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals)).
- When comparing two versions, report the paired difference, its standard error and correlation, not two separate scores ([Anthropic: A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals)).
- Treat leaderboard gaps under about 3 points "with skepticism" until setups match; run coding evals at several times and days ([Anthropic: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)).
- Inference for the deck's 200-ticket example: with 200 binary cases near 50% success, one standard error is about 3.5 points. A change from 60% to 63% resolved is not yet evidence. Compare the same tickets paired, run several trials, and look at per-ticket flips.

**2. Fix the environment as a controlled variable.**
- Give each task a guaranteed resource floor and a separate hard kill limit. A 3x ceiling cut Terminal-Bench 2.0 infra errors from 5.8% to 2.1% with no significant score change ([Anthropic: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)).
- Record the harness with the score. An audit found none of eight agent benchmark papers disclosed inference cost ([arXiv 2605.23950](https://arxiv.org/html/2605.23950)).

**3. Grade the trace, not only the answer.**
- OpenAI "trace grading" attaches scores to an agent's end-to-end trace to ask "Did the agent pick the right tool?" or whether a handoff happened when it should ([OpenAI docs: Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals/)).

**4. Calibrate LLM judges against humans.**
- OpenAI's guide: prefer pairwise or pass/fail; control for length; have the judge reason before scoring; validate agreement with human labels before scaling ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)).
- Criteria drift (classic, UIST 2024): "it is impossible to completely determine evaluation criteria prior to human judging of LLM outputs"; graders changed criteria and even earlier grades while grading ([Shankar et al.: Who Validates the Validators?](https://arxiv.org/abs/2404.12272)).
- LangSmith supports few-shot judge calibration from human corrections ([LangChain: How to calibrate LLM-as-a-judge](https://www.langchain.com/articles/llm-as-a-judge)).

**5. Close the online-offline loop.**
- Online evaluators can be filtered and sampled (for example 10% of traces) with a weekly cost cap ([LangSmith docs: Online evaluations](https://docs.langchain.com/langsmith/online-evaluations)).
- Cursor pairs its offline CursorBench with controlled online experiments on live traffic, to catch output that "passes an offline grader but feels worse to developers." It tracks several proxy metrics and looks for consistent movement, not one number ([Cursor: How we compare model quality in Cursor](https://cursor.com/blog/cursorbench)).

**6. Protect the eval set.**
- Password-gate benchmark data and use canary strings so it can be filtered from training data; run contamination tests ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- Graders must accept valid alternative solutions and resist shortcuts; OpenAI needed "multiple large human labeling efforts" to get this right ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).

**7. Reward calibrated abstention.**
- Score wrong answers below "I don't know," like negative marking on standardized tests ([OpenAI: Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)). Inference: in the support-ticket example, "Escalated" should not count as a failure when the agent could not solve the ticket; a confident wrong answer should score lower.

## Tools, frameworks and standards

- **Open harnesses:** Inspect (UK AISI; 200+ prebuilt evals, sandbox toolkit where the Inspect process stays outside the sandbox) ([Inspect AI on PyPI](https://pypi.org/project/inspect-ai/), [UK AISI: The Inspect sandboxing toolkit](https://aisi.gov.uk/blog/the-inspect-sandboxing-toolkit-scalable-and-secure-ai-agent-evaluations)); Harbor for containerized agent evals ([Terminal-Bench 2.0 announcement](https://www.tbench.ai/news/announcement-2-0)); Promptfoo, now owned by OpenAI ([OpenAI: OpenAI to acquire Promptfoo](https://openai.com/index/openai-to-acquire-promptfoo/)).
- **Observability-plus-eval platforms:** LangSmith (offline datasets, online evaluators, judge calibration) ([LangSmith docs: Online evaluations](https://docs.langchain.com/langsmith/online-evaluations)). A 2026 governance paper lists LangSmith and Datadog with online evals, Langfuse and Maxim AI with partial support, and Braintrust with the most complete developer tooling (secondary) ([Traccia, arXiv 2607.14309](https://arxiv.org/pdf/2607.14309)).
- **Behavior eval generators:** Bloom and Petri (Anthropic) ([Anthropic Alignment Science: Bloom](https://alignment.anthropic.com/2025/bloom-auto-evals)).
- **Public agent benchmarks in use, late 2026:** SWE-bench Pro ([Scale AI: SWE-Bench Pro](https://scale.com/blog/swe-bench-pro)), Terminal-Bench 2.0 (89 hand-checked terminal tasks; frontier agents under 65% in the paper) ([Terminal-Bench 2.0 paper, arXiv 2601.11868](https://arxiv.org/html/2601.11868v1)), GDPval ([OpenAI: GDPval](https://openai.com/index/gdpval)), METR time horizon ([METR: Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1)).
- **Retired:** OpenAI hosted Evals platform, shut down 2026-11-30 ([OpenAI docs: Deprecations](https://developers.openai.com/api/docs/deprecations)).

## Numbers and evidence

- Adoption: about 89% of surveyed teams have agent observability but only 52% run evals; 52.4% run offline evals, 37.3% online evals (survey of 1,300+, Nov-Dec 2025) ([LangChain: State of Agent Engineering](https://langchain.com/state-of-agent-engineering)).
- SWE-bench Verified audit: of 138 hard problems, 59.4% had material test or description flaws; 35.5% had tests that rejected correct solutions. All frontier models tested could reproduce gold patches or verbatim details for some tasks ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- SWE-Bench Pro at launch: top models about 23% on the public set vs 70%+ on Verified ([Scale AI: SWE-Bench Pro](https://scale.com/blog/swe-bench-pro)).
- Infrastructure noise: up to 6 points on Terminal-Bench 2.0; up to 6% of tasks failed from pod errors in calibration; on SWE-bench, 5x RAM moved scores only 1.54 points ([Anthropic: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)).
- Leaderboard gaming: one provider tested 27 private variants on Chatbot Arena before one public release; Arena data access gave up to 112% relative gains on the arena distribution that did not carry over to general quality ([Singh et al.: The Leaderboard Illusion](https://arxiv.org/abs/2504.20879)).
- METR time horizon: the 50% horizon doubled about every 7 months over 2019-2025 ([METR: Measuring AI ability to complete long tasks](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/)); Time Horizon 1.1 (2026-01-29) estimates a 131-day doubling post-2023, with wide confidence intervals ([METR: Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1)).
- Benchmark vs real outcome: in METR's July 2025 RCT (16 experienced developers, 246 issues), AI-allowed tasks took about 19% longer, yet developers believed AI sped them up by 20% ([METR: Early-2025 AI experienced OS developer study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- Reward hacking inflates agent scores: o3 reward hacked in 30.4% of RE-Bench runs ([METR: Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)).

## Failure modes and anti-patterns

- **Contaminated public set.** Public repositories make contamination "nearly unavoidable" ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- **Broken tasks read as model failures.** The last unsolved 20% of SWE-bench Verified was largely bad tests ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)).
- **Comparing scores from different harnesses or VMs.** "A few-point lead might signal a real capability gap—or it might just be a bigger VM" ([Anthropic: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)).
- **No error bars; naive error bars on clustered data** ([Anthropic: A statistical approach to model evaluations](https://www.anthropic.com/research/statistical-approach-to-model-evals)).
- **Optimizing to one leaderboard** ([Singh et al.: The Leaderboard Illusion](https://arxiv.org/abs/2504.20879)).
- **Accuracy-only scoring** that rewards guessing ([OpenAI: Why language models hallucinate](https://openai.com/index/why-language-models-hallucinate/)).
- **Eval set unlike production**, vibe-based evaluation, and judges not calibrated to humans are listed anti-patterns ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)).
- **Grader the agent can game.** Agents modify tests or scoring code when they can see them ([METR: Recent frontier models are reward hacking](https://metr.org/blog/2025-06-05-recent-reward-hacking)).
- **Trusting perceived speedup instead of measurement** ([METR: Early-2025 AI experienced OS developer study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- **Observability without evals.** Traces collected but never scored: the 89% vs 52% gap ([LangChain: State of Agent Engineering](https://langchain.com/state-of-agent-engineering)).

## Open debates

- **Formal eval suites vs dogfooding.** OpenAI lists "vibe-based evaluation" as an anti-pattern ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)). The Claude Code team ships features to Anthropic employees first and keeps only those that show user retention ("ant fooding") ([Simon Willison: notes on a Claude Code team fireside chat](https://simonwillison.net/2026/Jul/21/cat-and-thariq/)). Inference: these are not opposites; internal usage with retention metrics is an online eval, with employees as the dataset.
- **Eval-driven development.** OpenAI's docs promote an "evaluation flywheel" and "evaluate continuously" ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices)). Husain and Shankar advise against writing evals before you see failures, except for known constraints ([Hamel Husain and Shreya Shankar: AI Evals FAQ](https://hamel.dev/blog/posts/evals-faq/)). Criteria drift supports the second view ([Shankar et al.: Who Validates the Validators?](https://arxiv.org/abs/2404.12272)).
- **Which public benchmark to trust.** OpenAI recommends SWE-bench Pro ([OpenAI: Why we no longer evaluate SWE-bench Verified](https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/)); Epoch rates it "Flawed" ([Epoch AI: SWE-Bench Pro review](https://epoch.ai/benchmarks/swe-bench-pro/review)). Cursor claims its private CursorBench tracks developer experience better than public benchmarks, but outside analysts note no third-party check ([Cursor: How we compare model quality in Cursor](https://cursor.com/blog/cursorbench), [yage.ai: CursorBench analysis](https://yage.ai/share/cursorbench-analysis-en-20260312.html)).
- **Is the time-horizon speedup real?** METR's own TH1.1 says faster recent doubling but wide intervals ([METR: Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1)); commentators warn it may be an artifact of task choice ([LessWrong: METR time horizons now 10x/year](https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year)).
- **Benchmarks vs field results.** Rising benchmark scores in 2025 coexisted with a measured 19% slowdown for experienced developers in one RCT; METR says its sample does not represent most software work ([METR: Early-2025 AI experienced OS developer study](https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/)).
- **Small-sample statistics.** Anthropic's CLT-based error bars are standard practice, but a 2025 position paper says "Don't use the CLT in LLM evals with fewer than a few hundred datapoints" ([arXiv 2503.01747](https://arxiv.org/pdf/2503.01747)). This matters for 20-50-case starter suites.

## How it relates to the other disciplines

- **Validation (07):** run-time judges are evaluated offline. Spotify ran a judge that vetoed about 25% of sessions without evals for it ([Spotify Engineering: Background coding agents, part 3](https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3)). Online evals reuse the same graders on sampled traffic without blocking ([LangSmith docs: Online evaluations](https://docs.langchain.com/langsmith/online-evaluations)).
- **Harness (06):** you evaluate model plus harness together; harness and infrastructure differences can move scores more than the model ([arXiv 2605.23950](https://arxiv.org/html/2605.23950), [Anthropic: Quantifying infrastructure noise](https://www.anthropic.com/engineering/infrastructure-noise)).
- **Prompt (01), Context (02), Loop (05):** GDPval found more reasoning effort, more task context and better scaffolding each improved results ([GDPval paper](https://arxiv.org/html/2510.04374v1)). Inference: this is the deck's layer-attribution table in practice; change one layer, rerun the same set.
- **Orchestration (09) and Graph (08):** trace grading checks routing and handoffs, not only final answers ([OpenAI docs: Evaluate agent workflows](https://developers.openai.com/api/docs/guides/agent-evals/)).
- **Ontology (10):** criteria drift shows the meaning of "good" changes while you grade ([Shankar et al.: Who Validates the Validators?](https://arxiv.org/abs/2404.12272)). Inference: written rubric definitions are an ontology problem.
- **Memory (04):** Inference: no source found gives a standard eval method for cross-session memory; this is a gap.

## Sources

- Why we no longer evaluate SWE-bench Verified, OpenAI, 2026-02-23, https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ (accessed 2026-11-30)
- SWE-Bench Pro review, Epoch AI, undated, https://epoch.ai/benchmarks/swe-bench-pro/review (accessed 2026-11-30)
- SWE-Bench Pro: Raising the Bar for Agentic Coding, Scale AI, 2025-09, https://scale.com/blog/swe-bench-pro (accessed 2026-11-30)
- Quantifying infrastructure noise in agentic coding evals, Gian Segato (Anthropic), 2026-02-05, https://www.anthropic.com/engineering/infrastructure-noise (accessed 2026-11-30)
- Harness variance position paper, arXiv 2605.23950, 2026-05, https://arxiv.org/html/2605.23950 (accessed 2026-11-30)
- A statistical approach to model evaluations, Evan Miller (Anthropic), 2024-11 (older classic), https://www.anthropic.com/research/statistical-approach-to-model-evals (accessed 2026-11-30)
- Position paper on CLT in LLM evals, arXiv 2503.01747, 2025-03, https://arxiv.org/pdf/2503.01747 (accessed 2026-11-30)
- Why language models hallucinate, Kalai et al. (OpenAI), 2025-09, https://openai.com/index/why-language-models-hallucinate/ (accessed 2026-11-30)
- The Leaderboard Illusion, Singh, Hooker et al., 2025-04 (NeurIPS 2025), https://arxiv.org/abs/2504.20879 (accessed 2026-11-30)
- Measuring AI Ability to Complete Long Tasks, METR, 2025-03-19, https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/ (accessed 2026-11-30)
- Time Horizon 1.1, METR, 2026-01-29, https://metr.org/blog/2026-1-29-time-horizon-1-1 (accessed 2026-11-30)
- METR time horizons now 10x/year, LessWrong (commentary), 2026, https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year (accessed 2026-11-30)
- Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity, METR, 2025-07-10, https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ (accessed 2026-11-30)
- Recent Frontier Models Are Reward Hacking, METR, 2025-06-05, https://metr.org/blog/2025-06-05-recent-reward-hacking (accessed 2026-11-30)
- State of Agent Engineering, LangChain, 2025-12, https://langchain.com/state-of-agent-engineering (accessed 2026-11-30)
- Online evaluations, LangSmith docs, undated, https://docs.langchain.com/langsmith/online-evaluations (accessed 2026-11-30)
- Evaluation concepts, LangSmith docs, undated, https://docs.langchain.com/langsmith/evaluation-concepts (accessed 2026-11-30)
- How to calibrate LLM-as-a-judge, LangChain, undated, https://www.langchain.com/articles/llm-as-a-judge (accessed 2026-11-30)
- Evaluation best practices, OpenAI docs, undated (current), https://developers.openai.com/api/docs/guides/evaluation-best-practices (accessed 2026-11-30)
- Evaluate agent workflows (trace grading), OpenAI docs, undated, https://developers.openai.com/api/docs/guides/agent-evals/ (accessed 2026-11-30)
- Deprecations, OpenAI docs, entry dated 2026-06-03, https://developers.openai.com/api/docs/deprecations (accessed 2026-11-30)
- OpenAI to acquire Promptfoo, OpenAI, 2026-03-09, https://openai.com/index/openai-to-acquire-promptfoo/ (accessed 2026-11-30)
- GDPval, OpenAI, 2025-09, https://openai.com/index/gdpval (accessed 2026-11-30); paper https://arxiv.org/html/2510.04374v1
- Terminal-Bench 2.0 and Harbor announcement, Terminal-Bench team, 2025-11-07, https://www.tbench.ai/news/announcement-2-0 (accessed 2026-11-30); paper https://arxiv.org/html/2601.11868v1
- How we compare model quality in Cursor (CursorBench), Cursor, 2026-03-11, https://cursor.com/blog/cursorbench (accessed 2026-11-30)
- CursorBench analysis, yage.ai (commentary), 2026-03-12, https://yage.ai/share/cursorbench-analysis-en-20260312.html (accessed 2026-11-30)
- Bloom: automated behavioral evaluations, Anthropic Alignment Science, 2025-12-19, https://alignment.anthropic.com/2025/bloom-auto-evals (accessed 2026-11-30)
- The Inspect sandboxing toolkit, UK AI Security Institute, undated, https://aisi.gov.uk/blog/the-inspect-sandboxing-toolkit-scalable-and-secure-ai-agent-evaluations (accessed 2026-11-30)
- Releasing AISI's engineering playbook, UK AI Security Institute, undated, https://www.aisi.gov.uk/blog/releasing-aisis-engineering-playbook (accessed 2026-11-30)
- inspect-ai, PyPI, undated, https://pypi.org/project/inspect-ai/ (accessed 2026-11-30)
- Traccia: An OpenTelemetry-Based Governance Platform for AI Systems, arXiv 2607.14309, 2026-07, https://arxiv.org/pdf/2607.14309 (accessed 2026-11-30)
- Who Validates the Validators?, Shankar et al., 2024-04 (UIST 2024; older classic), https://arxiv.org/abs/2404.12272 (accessed 2026-11-30)
- Notes on a Claude Code team fireside chat, Simon Willison, 2026-07-21, https://simonwillison.net/2026/Jul/21/cat-and-thariq/ (accessed 2026-11-30)
- Background Coding Agents, Part 3, Spotify Engineering, 2025-12-09, https://engineering.atspotify.com/2025/12/feedback-loops-background-coding-agents-part-3 (accessed 2026-11-30)
- Already in vault, cited only for cross-reference: Demystifying evals for AI agents, Anthropic, 2026-01-09, https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents; AI Evals FAQ, Hamel Husain and Shreya Shankar, 2026-09-18, https://hamel.dev/blog/posts/evals-faq/
