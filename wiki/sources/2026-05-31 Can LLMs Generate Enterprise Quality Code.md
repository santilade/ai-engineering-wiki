---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]"]
related: ["[[Sonar]]", "[[Agent Benchmarks]]", "[[AI Slop]]", "[[SlopCodeBench]]", "[[Guides and Sensors]]", "[[Inner Loop and Outer Loop]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Andrej Karpathy]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, code-quality, benchmarks, vendor]
---

A 15-minute vendor talk by Prasenjit Sarkar (technical product marketing, [[Sonar]]) at AI Engineer Europe 2026 (posted 31 May 2026). Sonar ran 4,444 Java programming assignments through 53+ models and analyzed the output with SonarQube: pass rates above 80% hide code that is verbose, complex, buggy and insecure, and newer models write more code. Sonar's answer is its "agent-centric development cycle" (ACDC): guide, verify, solve ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]). Video: https://www.youtube.com/watch?v=NuePCNMpWGc. All figures are vendor-reported.

## Key Points

### Pass rate is not quality

- Framing: [[Andrej Karpathy]]'s 25 February 2026 post ("You're not typing computer code into an editor... that era is over. You're spinning up AI agents, giving them tasks *in English* and managing and reviewing their work in parallel"); the Pragmatic Engineer survey (March 2026) found 55% of developers regularly use AI agents (00:34–01:42) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]).

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-01-08.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-01-42.jpg]]

- Leaderboard pass rates of 82–84% come from HumanEval, MBPP and SWE-bench and measure functional correctness on test cases; missing are security, real-world reliability, architecture, maintainability and tech debt (02:08–02:58) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]). See [[Agent Benchmarks]].
- Method: an evaluation framework over 4,444+ distinct Java assignments from an open dataset, 50+ models (Opus 4.6 Thinking, Opus 4.5 Thinking, GPT-5.2 Codex High, GPT-5.2 High, Gemini 3 Pro, Claude Sonnet 4.5 among them), analyzed with SonarQube Enterprise; results public at sonar.com/leaderboard (03:00–03:38, 06:45) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]).

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-02-58.jpg]]

- Slide "High-performing models can produce problematic code" (pass rate; lines of code; cyclomatic complexity; bugs per million LoC; security issues per million LoC): Gemini 3.1 Pro High 84.17%, 307k (concise), 234, 614, 210; Opus 4.5 Thinking 83.62%, 639k (high bloat), 243, 660, 110; Opus 4.6 Thinking 82.38%, 563k, 239, 740, 170; Claude Sonnet 4.6 81.76%, 627k (high bloat), 231, 706, 300 (highest risk); Gemini 3 Pro 81.72%, 289k, 216, 777, 190. GPT-5.4 and GPT-5.4 Pro High generated about 1.2 million lines for the same assignments (03:39–05:22) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-03-38.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-04-12.jpg]]

### Why, and the trend

- Causes he names: mixed-quality training code, built-in security flaws and subtle logic bugs in training data; and the nature of LLMs (probabilistic, so different results each time; limited context, so no understanding of the company's codebase; not explainable, so hard to diagnose) (05:24–06:45) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]).

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-06-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-08-04.jpg]]

- Complexity: cyclomatic complexity counts linearly independent paths (branches, loops); cognitive complexity, Sonar's own metric, measures how hard code is for a human to read, penalizing structures that break linear flow, especially nesting (08:30–09:00) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]).

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-09-00.jpg]]

- Lines of code rise with newer models: GPT-4o under 250,000 lines, GPT-5.2 High about a million; complexity rises with them. Total vulnerabilities per model are falling, but newer models produce "finer" bugs and security issues that are very hard for a human to detect (09:01–10:32) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]).

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-09-48.jpg]]

### ACDC: guide, verify, solve

- Guide: Sonar Context Augmentation (beta; pushes codebase context into the LLM) and SonarSweep (private beta; cleans the data used to train a model, so bad data does not become bad code). Verify: SonarQube (server, cloud, MCP server, IDE, CLI) with SonarQube Agentic Analysis (open beta): an agent calls it over MCP before commit, analysis takes 1–5 seconds against 1–5 minutes for CI, and findings go back to the agent to fix before the PR. Solve: SonarQube AI CodeFix and the SonarQube Remediation Agent (open beta): for a failed quality gate or selected tech-debt issues it opens one PR per issue, re-runs analysis and compilation on each fix, and discards fixes that regress (10:41–14:05) ([[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]). See [[Guides and Sensors]], [[Inner Loop and Outer Loop]] and [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s/00-10-42.jpg]]

## Entities

- [[Sonar]], [[Andrej Karpathy]]. Prasenjit Sarkar: no page (single vendor talk).

## Concepts

- [[Agent Benchmarks]], [[AI Slop]], [[SlopCodeBench]], [[Guides and Sensors]], [[Inner Loop and Outer Loop]], [[Code Review Agents]], [[Agent Verification]].

## Notable Quotes

- "As new models increase performance, they often produce code that is verbose, complex, buggy, and [insecure]" (slide, 03:38).

## Transcript Corrections

- 00:15 "Prasanjit Sarkar" → Prasenjit Sarkar (description)
- 00:34 "Adnan Qureshi who 2 months back said" → Andrej Karpathy (slide)
- 01:20 "Wind Surf", "anti-gravity", "Code X" → Windsurf, Antigravity, Codex (VOCABULARY.md)
- 02:08 "human eval MBPP SWE bench" → HumanEval, MBPP, SWE-bench (context; VOCABULARY.md)
- 04:12 "Gemini 3 Pro is creating the highest sorry, the Claude Sonnet 4.6" → Claude Sonnet 4.6 (speaker's self-correction; slide)
- 04:49, 05:18 "high blow" → "high bloat" (slide)
- 09:01 "GPT 4.0" → GPT-4o (description)
- 11:06 "Sonar sweep" → SonarSweep (slide)
- 11:42, 12:40 "Sonar cube" → SonarQube (slide)
- 11:42 "using a cloud or codex" → "using Claude or Codex" (context; Inference)

## Open Questions

- The 1.2M-line GPT-5.4 figure is from speech and the description only, not a slide.
- Opus 4.5 Thinking has the fewest security issues per MLoC (110) but among the most code (639k); whether "issues per million lines" or "issues per assignment" is the fairer measure when line counts differ by 4× is not discussed (Inference).
- Relation to [[SlopCodeBench]], which also measures verbosity growth: the two use different task sets and metrics; neither source compares them.
