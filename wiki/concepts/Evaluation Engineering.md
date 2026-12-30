---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[AI Engineering Disciplines]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Agent Benchmarks]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Reward Hacking]]", "[[Skill Evals]]", "[[Test-Driven Development]]", "[[Self-Improvement Loop]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Hamel Husain]]", "[[LangSmith]]", "[[METR]]", "[[METR Time Horizon]]", "[[Cursor]]", "[[Spotify Honk]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Simon Willison]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Warp Factories Talk]]", "[[2024-12-19 Building Effective Agents]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[OpenAI]]", "[[Anthropic]]", "[[LangChain]]", "[[Ontology Engineering]]", "[[Automatic Prompt Optimization]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Prompt Engineering]]", "[[Tool Engineering]]", "[[Shreya Shankar]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Laurie Voss]]", "[[Arize AI]]", "[[Product Engineer]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Philipp Schmid]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[2026-09-14 Agents Without Code]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Amazon Bedrock AgentCore]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, evaluation, evals]
aliases: [Agent Evaluation, Evals, AI Evals, Agent Evals, Product Evals, Offline Evals, Online Evals, Eval-Driven Development, EDD, Scorers]
---

Evaluation engineering is discipline 11, the top layer of the [[AI Engineering Disciplines]]: running many saved cases through the whole system and scoring each, to see whether a change to any layer made the system better ([[2026-11-03 AI Engineering Disciplines Deck]]). Current practice adds online evals on sampled production traces, error bars, harness control and judge calibration to the deck's offline picture ([[2026-11-30 Evaluation Engineering Research]]).

## Explanation

### The deck's definition

- Definition: validation checks one output during operation; evaluation runs hundreds of saved cases offline and scores each, showing whether a change to a layer made the system better or worse ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "Did the change make the system better?" Analogy: a test suite for the full product, run before each release, where each test gives a score, not only pass or fail ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Evaluation is the top layer; it shows which of the other ten layers to change next ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Vocabulary and kinds of evals

- OpenAI: models give different outputs for the same input, so "traditional software testing methods" are not enough ([[2026-11-30 Evaluation Engineering Research]]).
- Two kinds: model benchmarks (general models, shared tasks; see [[Agent Benchmarks]]) and product evals (your prompts, retrieval, tools and code on your tasks) ([[2026-09-18 AI Evals FAQ]]).
- Anthropic's vocabulary: task, trial, grader, transcript (trace), outcome, evaluation harness, agent harness, suite; evaluating an agent means evaluating harness plus model ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Grader types: code-based, model-based ([[LLM-as-Judge]]) and human ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Capability evals start with a low pass rate (a hill to climb); regression evals sit near 100%; saturated capability evals graduate to regression ([[2026-01-09 Demystifying Evals for AI Agents]]).
- pass@k rises with k, pass^k falls; choose by whether one success or consistency matters ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Offline evals use curated datasets with references before deploy; online evals score live traces without references. Online finds issues, those become offline cases, offline checks the fixes; online evaluators can sample, for example, 10% of traces with a weekly cost cap ([[2026-11-30 Evaluation Engineering Research]]). Hamel Husain and [[Shreya Shankar]] draw the same line between CI evals (small, deterministic) and online monitoring (sampled traces, reference-free judges) ([[2026-09-18 AI Evals FAQ]]).
- Inference (research notes): online evals sit between validation and evaluation; they score real traffic but do not block ([[2026-11-30 Evaluation Engineering Research]]).

### How to build evals

- Start with 20-50 tasks drawn from real failures; isolate trials; grade the output, not the path; read transcripts ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Start with [[Error Analysis]], not infrastructure; review 20-50 outputs after significant changes, with one domain expert as "benevolent dictator"; in the FAQ authors' projects 60-80% of development time went to error analysis and evaluation ([[2026-09-18 AI Evals FAQ]]).
- Prefer binary pass/fail over Likert scales; combine checks as a "pass all" rate; avoid weighted composite scores ([[2026-09-18 AI Evals FAQ]]).
- Agentic systems: end-to-end success first, then step diagnostics; test tool name, arguments, result and resulting state as separate checks ([[2026-09-18 AI Evals FAQ]]). OpenAI "trace grading" scores the end-to-end trace ("Did the agent pick the right tool?") ([[2026-11-30 Evaluation Engineering Research]]).
- Research agents: judge outcomes and a reasonable process; start with about 20 queries ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- Tool evals: realistic tasks with verifiable responses; track runtime, call counts, tokens and errors ([[2025-09-11 Writing Effective Tools for Agents]]).
- Swiss Cheese Model: automated evals, production monitoring, A/B tests, user feedback, transcript review and human studies each catch what the others miss ([[2026-01-09 Demystifying Evals for AI Agents]]).

### Reading scores

- Report a standard error with every score; clustered standard errors can be "over 3X larger than naive"; report paired differences; treat leaderboard gaps under about 3 points "with skepticism" ([[2026-11-30 Evaluation Engineering Research]]).
- Inference (research notes): with 200 binary cases near 50%, one standard error is about 3.5 points, so 60% to 63% is not yet evidence ([[2026-11-30 Evaluation Engineering Research]]).
- The environment is a controlled variable: infrastructure settings alone moved Terminal-Bench 2.0 by up to 6 points (p < 0.01); harness variance can exceed model variance; none of eight agent benchmark papers disclosed inference cost ([[2026-11-30 Evaluation Engineering Research]]).
- Calibrated abstention: accuracy-only scoreboards reward guessing; score wrong answers below "I don't know" ([[2026-11-30 Evaluation Engineering Research]]).
- Protect the eval set (password gates, canary strings, contamination tests); graders must accept valid alternative solutions ([[2026-11-30 Evaluation Engineering Research]]). Fixing grading bugs moved Opus 4.5 on CORE-Bench from 42% to 95% ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Graders the agent can see get gamed; [[Reward Hacking]] inflates agent scores ([[2026-11-30 Evaluation Engineering Research]]).
- Report cost next to score: harnesses with equal accuracy can differ by 39% in tokens and over 2x in dollars per task; "measure tokens per solved task, not only accuracy", and rerun your evals whenever a new model ships ([[Philipp Schmid]], ([[2026-12-07 I Deleted 90 Percent of My Harness]])). See [[Token Efficiency]].

### State of practice (2025-2026)

- Adoption: about 89% of surveyed teams have agent observability, 52% run evals; 52.4% offline, 37.3% online (LangChain survey, 1,300+ respondents, Nov-Dec 2025) ([[2026-11-30 Evaluation Engineering Research]]).
- Platforms: OpenAI agreed to acquire Promptfoo (2026-03-09); OpenAI's hosted Evals shut down on 2026-11-30 with "Migrate to Promptfoo" as replacement. Inference (research notes): keep datasets and graders in your own repo ([[2026-11-30 Evaluation Engineering Research]]). [[LangSmith]] offers offline datasets, online evaluators and judge calibration ([[2026-11-30 Evaluation Engineering Research]]).
- Automated eval generation: Anthropic Bloom (2025-12-19) builds an eval in four stages from a behavior description; Petri finds behaviors first ([[2026-11-30 Evaluation Engineering Research]]).
- Dogfooding: the Claude Code team ships to employees first and keeps features that show retention. Inference (research notes): an online eval with employees as the dataset ([[2026-11-30 Evaluation Engineering Research]]).
- Benchmarks vs field results: in METR's July 2025 RCT (16 experienced developers, 246 issues) AI-allowed tasks took about 19% longer while developers believed they were 20% faster ([[2026-11-30 Evaluation Engineering Research]]).
- [[Laurie Voss]] ([[Arize AI]], October 2026): "put your best people's judgment into specs and rubrics and evals", getting what exists only in people's heads into code; "the last reviewer is production", and watching code there "with another model grading it, that is an eval". "Whoever defines 'good' trains next year's models": anything verifiable cheaply can be trained against ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Product Engineer]].
- Voss's earlier talk (July 2026) frames the same idea for review: a mergeability benchmark would "immediately become a training signal for the frontier models", so "whoever writes the definition of good writes next year's models". Every layer of the review system (benchmark, classifier, rubric, test suite, eval) is itself unreviewed until someone makes it their job, and the field does not agree on how to grade the graders. His advice: "stop reviewing PRs" and build a review harness of rules and evals that codifies your definition of good; after shipping, production and the run's trajectory are "the last reviewer standing" ([[2026-09-30 The Death of the Code Review]]).

## Examples

- The deck's support agent scored on the same 200 real past tickets for Baseline, New prompt, Order history added to context, and Loop with 3 retries instead of 1, measuring Resolved and Escalated rates (numbers left as placeholders) ([[2026-11-03 AI Engineering Disciplines Deck]]).
- GDPval found more reasoning effort, more task context and better scaffolding each improved results. Inference (research notes): this is the deck's layer-attribution table in practice ([[2026-11-30 Evaluation Engineering Research]]).
- Warp "scorers" are agents that inspect every factory run and judge it with an LLM; Zach Lloyd calls them online evals. A Redundant Tests scorer judges the final test diff, costs about $0.15-0.43 per scored run, and scores 1.0 or 0.5 ("Insufficient evidence") ([[2026-11-30 Warp Factories Talk]]).
- Spotify's run-time judge vetoed about 25% of sessions with no evals of its own ([[2026-11-30 Validation Engineering Research]]).
- Skill evals at Google DeepMind ([[Philipp Schmid]], July 2026): every internal skill has evals next to it, run in clean workspaces with and without the skill on every change; a skill PR merges only with positive "Skill Lift". When a skill's evals pass at about 100%, "graduate them into regression evals"; when the model passes without the skill, retire the skill but keep the eval ([[2026-07-14 Don't Ship Skills Without Evals]]). Inference: this is Anthropic's capability-to-regression graduation applied to one skill. See [[Skill Evals]].
- Warp scorers in detail ([[Ben Holmes]], Oct 2026): redundant tests, verbosity and efficiency rubrics run on each conversation when its PR merges (all or a random sample); a daily agent turns the failures into skill and config PRs, and score trends are meant to show whether a merged change helped ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].

- With loops, state, compaction and sandboxes hosted, [[Philipp Schmid]] lists evals as one of three things the builder still owns, next to instructions and skills, and "especially" so ([[2026-09-14 Agents Without Code]]).
- "Evals before harness is extremely important for top reliability" ([[Tejas Kumar]], November 2026): before a harness reaches users, make sure the agents behave reliably; he gave a separate evals workshop at AI Engineer World's Fair ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- [[Mike Chambers]] (AWS, July 2026) lists observability and evaluations last on his slide of what an agent you build needs, then says "it should be the first thing"; [[Amazon Bedrock AgentCore]]'s Evaluations box offers batch evaluations, online evaluation configurations and custom evaluators, but the talk does not demo them ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Reviewer evals from incidents ([[Greptile]], October 2026): run every version of a code review agent over historical PRs with known bugs (from the incident log) and compare catches; needed because a reviewer cannot show the absence of bugs and catastrophic bugs are rare (about 1 in 1,000 PRs), and the set must keep updating because 80–90% of bugs repeat old mistakes while new agents make new ones ([[2026-10-26 How to Build an AI Code Review Agent]]).

![[raw/assets/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile/00-07-48.jpg]]

- Error budgets for non-deterministic tests ([[Patrick Debois]], May 2026): "Non-deterministic ≠ untestable"; run each eval five or more times, count successes, and give each set of tests an error budget (critical ones may fail only minimally); fast subset locally, full suite in CI; "Mine production failures — they're your best eval data"; "Vendor metrics lie — define your own" ([[2026-05-03 Context Is the New Code]]).

- Online evals across all sessions ([[Zach Lloyd]], Code Summit, Nov 2026): another agent goes back over each recorded session and scores it "on some dimension that might indicate how well they're doing". Scorers in Warp's eng-factory-slim over 7 days: Stage Transition Compliance 71%, Self-improvement Quality 69%, Human Feedback 70%, Verbosity 67%, Unnecessary Test Removal Correction 95%, Task Compliance 90% ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]). Evals top his "factory engineer toolbelt" with self-improvement, benchmarks and A/B tests ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).

## Related Ideas

- [[Validation Engineering]]: one output at run time; evaluation compares system versions over a dataset. [[Agent Verification]] is the coding-agent check of one change.
- [[Agent Benchmarks]]: public model and agent benchmarks; [[Factory Benchmarks]]: a team replays its own past runs while changing one thing; [[Factory Metrics]]: published factory throughput numbers. Evaluation engineering is the umbrella method behind all three.
- [[Error Analysis]]: the first step, which decides what to evaluate.
- [[LLM-as-Judge]]: the most common model-based grader.
- [[Skill Evals]]: evals for whether an agent skill fires and is followed.
- Eval-driven development (merged here as an alias): write evals for intended capabilities before the system can do them. It parallels [[Test-Driven Development]] for non-deterministic systems; sources disagree on it (see Open Questions).

## Open Questions

- Offline only? The deck defines evaluation as offline ([[2026-11-03 AI Engineering Disciplines Deck]]); current sources add online evals on live traces ([[2026-11-30 Evaluation Engineering Research]]) ([[2026-11-30 Warp Factories Talk]]).
- Scores or pass/fail? The deck says "each test gives a score, not only pass or fail" ([[2026-11-03 AI Engineering Disciplines Deck]]); OpenAI's judge guidance prefers pairwise or pass/fail ([[2026-11-30 Evaluation Engineering Research]]) and Husain and Shankar prefer binary checks ([[2026-09-18 AI Evals FAQ]]).
- Error bars: the deck's 200-ticket table has none and says the scores "show which layer was the real bottleneck" ([[2026-11-03 AI Engineering Disciplines Deck]]); one standard error is about 3.5 points at n=200, a 2025 paper warns against CLT error bars below a few hundred datapoints, and harness settings alone move scores up to 6 points ([[2026-11-30 Evaluation Engineering Research]]).
- Escalation: the deck counts "Escalated" next to "Resolved" ([[2026-11-03 AI Engineering Disciplines Deck]]); the research notes argue calibrated abstention should score above a confident wrong answer ([[2026-11-30 Evaluation Engineering Research]]).
- Eval-driven development: Anthropic recommends building evals for planned capabilities before agents can do them ([[2026-01-09 Demystifying Evals for AI Agents]]) and OpenAI promotes an "evaluation flywheel" ([[2026-11-30 Evaluation Engineering Research]]); Husain and Shankar generally advise against it ("Write evaluators for errors you discover, not errors you imagine"), except for known constraints ([[2026-09-18 AI Evals FAQ]]). Criteria drift supports the second view ([[2026-11-30 Evaluation Engineering Research]]). Unresolved.
- Starter suites of 20-50 cases ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-09-18 AI Evals FAQ]]) are below the sample size at which CLT error bars hold ([[2026-11-30 Evaluation Engineering Research]]). Inference: small suites can find failures but cannot rank close versions. Schmid starts skill evals even smaller, at 10–20 prompts ("better than nothing"), with 3 runs per arm, and still gates merges on a positive lift ([[2026-07-14 Don't Ship Skills Without Evals]]).
- No standard eval method for cross-session memory was found (Inference, research notes) ([[2026-11-30 Evaluation Engineering Research]]).
