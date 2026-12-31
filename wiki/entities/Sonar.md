---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-03-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-12-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-10-14-rebuilding-ci-for-ai-scale-commit-volume-gautam-korlam-sonar]]", "[[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]"]
related: ["[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Addy Osmani]]", "[[Validation Engineering]]", "[[Guides and Sensors]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Factory Metrics]]", "[[Agent Readiness]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-07-06 Field Guide to Fable]]", "[[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]", "[[2026-05-31 Can LLMs Generate Enterprise Quality Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-quality, verification, company]
aliases: [SonarSource, SonarQube, Sonar State of Code, Gitar]
---

Sonar (SonarSource Sàrl, maker of SonarQube) is a code-quality and code-security company. In this wiki it appears as the source of developer surveys on AI code and as an advocate of "zero trust and multilayered" verification of agent output ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).

## Details

- Manish Kapur, VP Product Marketing & DevRel at Sonar, ran a leadership session with [[Addy Osmani]] at AI Engineer New York (14 Oct 2026), "Who verifies the software factory?" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- **State of Code Developer Survey** (preview shown in October 2026, n=1,026, ahead of the full State of Code report): 85% of organizations use coding agents to write code today and 95% expect to within a year; 76% of developers generate AI code faster than they can verify it; 53% now spend more time reviewing code than writing it; 84% say AI gets features and fixes to production faster; 5% of organizations run software factories with agents working autonomously, 34% expect to in a year, 39% in financial services; 28% have approved agents with few shared controls ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Earlier Sonar figures on [[Addy Osmani]]'s July 2026 slides: 42% of committed code is AI-generated or significantly assisted (up from 6% in 2023 and 19% in 2024); 96% of people don't fully trust AI code but only about half always verify before committing; and a study in which clean code took 7–8% fewer agent tokens and 34% fewer file revisits than messy code at about the same pass rate ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Agent Readiness]].
- **Zero-trust, multi-layered verification** ("Sonar POV" slide): verify agent output in every loop (the agentic loop, the CI loop, code maintenance). A deterministic layer (syntax and style, SCA, data and control flows, taint analysis, structure and architecture, secrets) plus an agentic layer (intent, emergent anomaly detection, business logic, deep semantics, performance, state and environment), and, spoken only, a supply-chain layer (CVEs, malware, malicious packages); "each layer is tuned and optimized to catch a certain type of issue" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). See [[Validation Engineering]], [[Guides and Sensors]].
- **"Guiderails"**: Sonar's word for guardrails that guide agents along a specific path and keep them inside the sandbox ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Kapur's takeaways: "Count what gets merged and stays in production, not what agents generate", and "Autonomy is earned": put independent, automated verification inside the loops before the factory goes dark ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- **Gitar** (acquired by Sonar, 2026): AI code review and CI repair; co-founder and CTO Gautam Korlam (ex-Uber build and merge infrastructure, SubmitQueue) joined Sonar as a principal engineer. Gitar reviews first, commits fixes with the engineer as co-author, and auto-approves routine PRs by plain-English policy rules; vendor-reported: Gitar's own commit rate up almost 10× in three years, reviewed PRs growing about 25% a month, 13% of PRs with a recorded CI failure ([[2026-10-14 Rebuilding CI for AI-Scale Commit Volume]]).
- **LLM code-quality leaderboard** (Prasenjit Sarkar, AI Engineer Europe 2026; vendor-reported): 4,444+ Java assignments run through 53+ models and analyzed with SonarQube Enterprise, published at sonar.com/leaderboard. Pass rates of 81–84% sit next to 289k–639k lines of code, 614–777 bugs and 110–300 security issues per million lines (Claude Sonnet 4.6 highest at 300); GPT-5.4 wrote about 1.2 million lines against under 250,000 for GPT-4o. Newer models have fewer total vulnerabilities but "finer" bugs that are harder for humans to find ([[2026-05-31 Can LLMs Generate Enterprise Quality Code]]).
- **ACDC (agent-centric development cycle)**: guide (Sonar Context Augmentation, SonarSweep for training data), verify (SonarQube, including Agentic Analysis over MCP in 1–5 seconds before commit, against 1–5 minutes in CI), solve (AI CodeFix and a Remediation Agent that opens one PR per issue and discards fixes that fail re-analysis or compilation) ([[2026-05-31 Can LLMs Generate Enterprise Quality Code]]).

## Relationships

- Exhibitor at AI Engineer New York (the "big red booth" in the expo hall); its CEO gave a keynote on multi-layered verification at AI Engineer New York ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]). A lower third in another capture names a talk "In the Land of AI Agents, the Verifiers Are King" by Tariq Shaukat, CEO, Sonar ([[2026-07-06 Field Guide to Fable]]).
- Sonar is a vendor of deterministic code analysis, so its view that every loop needs a deterministic layer matches its product (Inference).

## Open Questions

- Sonar's State of Code report is not in raw/; all figures here are from slides. Whether the July 2026 "State of Code Developer Survey report 2026" and the October preview (n=1,026) are the same survey is not said ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]; [[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
