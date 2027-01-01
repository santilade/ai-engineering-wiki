---
type: source
created: 2026-12-06
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]"]
related: ["[[Factory Metrics]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[Human-in-the-Loop]]", "[[Dark Factory]]", "[[Software Factory]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Test-Driven Development]]", "[[Definition of Done]]", "[[Retrospective Loop]]", "[[Feedback Loops]]", "[[Encode Lessons in Structure]]", "[[One-Way and Two-Way Doors]]", "[[AI Slop]]", "[[Claude Code]]", "[[Cursor]]", "[[Dex Horthy]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[2026-09-30 The State of AI in Software Development]]", "[[DX]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Research Plan Implement]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[McKinsey]]"]
supersedes: []
superseded_by: []
tags: [software-factories, report, metrics, code-review, code-quality, ai-adoption]
aliases: [The Acceleration Whiplash, AI Acceleration Whiplash, Faros Report 2026, Faros AI Engineering Report]
---

Vendor report by Faros, "AI Engineering Report 2026: The Acceleration Whiplash". It uses two years of telemetry from 22,000 developers and more than 4,000 teams, and compares each team's quarters of lowest and highest AI adoption. Its finding: throughput is up, and bugs, incidents, review time and unreviewed merges are up more ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

## Summary

- Publisher: Faros, a company that sells an engineering data platform ("the system for running engineering with AI"), p. 30. The data comes from its own customers ("across the Faros platform"), p. 2 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Date: the PDF gives no publication day. A versioning note on p. 4 says "This version of the report reflects analysis as of March 2026"; the copyright line is 2026 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). This page keeps the ingest date in its name.
- Length: 30 pages. Pages 27 to 29 are an appendix of six bar charts that repeat the numbers of the findings, with error bars ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- It is the second report of a series. The first, of July 2025, named the "AI Productivity Paradox" and covered more than 10,000 developers and 1,255 teams, p. 3 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- All headline numbers are percent changes between low and high AI adoption. The report gives no absolute values (for example, it does not say what share of PRs merge without review) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

## Key Points

### Method (p. 4)

- Sample: 22,000 developers and more than 4,000 teams, tracked for about two years, pp. 2 to 4. Organizations on non-standard infrastructure were excluded (footnote 1, p. 2). The number of companies is not stated ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Data: telemetry from task management systems, IDEs, static code analysis tools, CI/CD pipelines, version control, incident management systems and HR system metadata ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Focus: teams as they raised AI tool adoption above 50% weekly active users. AI adoption includes coding assistants ([[Claude Code]], [[Cursor]], GitHub Copilot, Windsurf and similar) and autonomous agents in the delivery process ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Steps ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]):
  - All metrics are standardized per company, to remove differences between organizations.
  - Spearman's rank correlation measures the relation between each metric and AI usage.
  - A metric is reported only with data from at least 6 companies and a significant correlation (p-value < 0.05).
  - For each team, the percent change is between the two quarters of lowest AI adoption and the two quarters of highest AI adoption in the period.
  - Outliers and metrics with too little history are excluded.
- The 2025 and 2026 studies are "independent cross-sections of the industry, not a longitudinal panel". Comparisons with the first report show direction only, p. 3 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

### Finding 1: adoption (pp. 6 to 8)

- 60% of developers use at least one AI tool weekly (40% in the prior dataset) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- 80% of teams are above the 50% weekly active user threshold (50% in the prior dataset) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- 60% acceptance rate of AI-generated code (20% in the prior dataset). The report says agent mode in tools such as Cursor and Claude Code, where the agent applies changes directly, drives much of this rise ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- 25% of PRs are reviewed by AI agents (zero in the prior dataset) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Code Review Agents]].
- Less than 1% of PRs are opened by AI agents (an agent writes, commits and submits the change with no human start) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- The share of developers with a license stayed flat; what changed is use of seats already bought ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

### Headline metrics: change from low to high AI adoption

All rows are from the report's finding tables and appendix charts ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

| Group | Metric | Change | Page |
| --- | --- | --- | --- |
| Cognitive load | Daily PR contexts per developer | +67.4% (prior dataset: +46%) | 8 |
| Cognitive load | Daily task contexts per developer | +17.7% (prior dataset: +9%) | 8 |
| Cognitive load | Work restarts per developer (task returns to in-progress) | +13.8% | 8 |
| Cognitive load | In-progress tasks with no PR or activity in the past 7 days | +26% | 8 |
| Throughput | Task throughput per developer | +33.7% | 10 |
| Throughput | Epics completed per developer | +66.2% | 10 |
| Throughput | PR merge rate per developer | +16.2% (2025 report: +98%) | 10, 12 |
| Throughput | Tasks completed per team with an associated PR | +210% | 10 |
| Throughput | Deployments per week (about 10% of the dataset) | -11% on p. 10, -11.7% on p. 12 | 10, 12 |
| Throughput | Code churn (lines deleted to lines added per quarter, merged code) | +861% (9.6 times the prior rate) | 10, 12 |
| Complexity | Average PR size | +51.3% (prior report: +154%) | 13, 14 |
| Complexity | Average files edited per PR | +59.7% | 13 |
| Complexity | Average files touched per developer per month | +149.9% | 13 |
| Complexity | Average repositories touched per developer per month | +11.7% | 13 |
| Pre-merge quality | Average review comments per PR | +25% | 15 |
| Pre-merge quality | Average length of PR review comments | +22.7% | 15 |
| Pre-merge quality | PRs merged without any review (human or agent) | +31.3% | 15 |
| Flow | Average time a task spends in progress | +225.2% | 17 |
| Flow | Average time a task is waiting | +81.8% | 17 |
| Flow | Median time to first PR review | +156.6% | 17 |
| Flow | Average time in PR review | +199.6% | 17 |
| Flow | Median time in PR review | +441.5% | 17, 18 |
| Flow | Average time a task is in QA | +33.7% | 17 |
| Flow | Lead time from code commit to production (about 10% of the dataset) | +480.4% | 17, 19 |
| Production quality | Incidents per PR | +242.7% | 20 |
| Production quality | Monthly incidents | +57.9% | 20 |
| Production quality | Bugs per developer | +54% (prior report: +9%) | 20 |
| Production quality | Bugs per PR | +28.7% | 20 |
| Production quality | Percentage of reopened Jira tickets | +12.6% | 20 |

- The executive summary rounds these: task completion "up 34%", epics "up 66%", "31% more PRs are merging without any review", incidents-to-PR ratio "more than tripled", median review time "increased 5X", p. 2 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

### The report's reading of the numbers

- Name of the effect: "Acceleration Whiplash". AI output floods a system that was built for human-paced work and human-quality code, p. 2 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Maturity gives no protection: organizations with strong engineering practice before AI show the same decline as the others, pp. 2 and 6. The report sets this against DORA's 2025 report, which says that AI amplifies existing strengths and weaknesses; Faros says DORA uses surveys, and "perception lags reality, while telemetry does not", p. 5 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Code-specific tasks rose more than six times as fast as tasks of all types (+210% per team against +33.7% per developer), p. 11 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- PR merge rate rose only 16.2%, against 98% in the 2025 report. The report's "most likely explanation" is a review bottleneck caused by code quality, not smaller returns from the tools, p. 12 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Incidents per PR at +242.7% means that "for every PR merged, the probability of an incident has more than tripled" against the low-adoption baseline, p. 21 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- The +31.3% rise in PRs merged without review is "the most urgent finding" of its section, p. 16 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Sampled Review]].
- Senior engineer tax: AI-written code is "superficially convincing" (idiomatic, well named), and its faults are below the surface, so review is slow work that falls on senior engineers, p. 18 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[AI Slop]].
- "This is an authoring problem, not a review problem": the code that arrives for review was not ready, p. 21 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Agent-opened PRs are under 1%, and the report calls that "a good thing" for now: the data shows AI as main author with humans still in the loop. Without the human, "every metric here faces pressure that is an order of magnitude greater", p. 22 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Dark Factory]] and [[Human-in-the-Loop]].
  - This sentence is a forecast by the report, not a measurement.

### The report's own caveats

- Code churn (p. 12): three explanations fit the data. Fast acceptance of AI code followed by its replacement (waste); large refactors of legacy code that AI makes affordable (useful work); engineers who return sooner to improve code. Metadata across customers cannot tell these apart; that needs line provenance from Git ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Review comments (pp. 15 to 16): PRs hold more code, so more comments are expected even at the same defect rate per line. The numbers do not separate human comments from agent comments, and agent review went from zero to 25% of PRs; agents comment more, and at more length ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Deployment frequency and lead time are measured by about 10% of the dataset (footnotes 4 and 7). For lead time the variance between teams is high, and the report recommends "caution in applying this specific figure", p. 19 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- PR size (footnote 6, p. 14): +51.3% here against +154% in the prior report; the datasets differ, so the comparison shows direction only ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Bugs and incidents are not normalized for PR size. The report plans to check in later editions if larger PRs explain most of the quality decline, p. 21 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Many organizations in the dataset use automated nudges for stalled work, so the flow numbers come from teams that already act on the problem, p. 19 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- The method is correlation inside each company over time. The report writes that more AI-generated code "correlates with" more bugs per developer, p. 21 ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

### Ten recommendations (pp. 22 to 26)

- Frame: more reviewers, stricter gates and longer QA treat the symptom; raise code quality where the code is written. The report asks for "an AI harness" with guardrails specific to the organization (codebase standards, architecture intent, security constraints, system history), agents that test their own output before a human sees it, and feedback loops from what is accepted and rejected ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Harness Engineering]] and [[Feedback Loops]].

1. Measure the incident-to-PR ratio, and monthly incidents against monthly code change volume. If either more than doubled since AI adoption scaled, the review gates do not keep pace ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Factory Metrics]].
2. Define a review policy and enforce it as a gate. Not "every PR must have a human review", which breaks under volume. Decide by risk which areas need a human, which a trusted AI agent, which both. "What is not acceptable under any policy is no review at all" ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[One-Way and Two-Way Doors]].
3. Set PR size guidelines for coding agents and enforce them. Use a research, plan, implement sequence; the plan must give a PR that can deploy alone ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
4. Build quality gates into the development environment, not the review queue: static analysis thresholds, lint rules, minimum test coverage, tests as the specification. The agent's definition of done is to pass those tests ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Deterministic Agent Guardrails]], [[Test-Driven Development]] and [[Definition of Done]].
5. Use workflow stage times as input to a continuous retrospective run by agents ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Retrospective Loop]].
6. Watch work restarts as a signal of poor agent context ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Context Engineering]].
7. Separate human review comments from agent review comments. Turn each human finding into a general rule in the agent's harness ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]). See [[Encode Lessons in Structure]].
8. Build an automated investigation loop around code churn ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
9. Repurpose engineering capacity; do not reduce it. A cut made on AI output gains risks a rehire in months ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
10. Build a context engine: the history of changes and the reasons for them, with standards, security constraints and test requirements ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).

## Entities

- Faros (faros.ai): publisher and data owner. No wiki page.
- [[Claude Code]] and [[Cursor]]: named as coding assistants, and as tools whose agent mode raises the acceptance rate.
- [[Dex Horthy]]: cites this report in two talks and one essay ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]; [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Passing mentions: DORA (2025 State of AI-Assisted Software Development), GitHub Copilot, Windsurf, Jira, Azure DevOps, Parnin and Rugaber (2011 paper on interrupted programming tasks).

## Concepts

- [[Factory Metrics]]: the full set of measured changes.
- [[Sampled Review]] and [[Code Review Agents]]: unreviewed merges up 31.3%; agent review on 25% of PRs; a gate by human, agent or both.
- [[Human-in-the-Loop]] and [[Dark Factory]]: the data is from human-in-the-loop work; the report warns against removal of the human.
- [[Software Factory]]: Inference: the report does not use the term; it measures the delivery system that a factory automates.
- [[Harness Engineering]] and [[Context Engineering]]: the report's answer (fix the authoring stage).
- [[Deterministic Agent Guardrails]], [[Test-Driven Development]], [[Definition of Done]]: quality gates before review.
- [[Retrospective Loop]], [[Feedback Loops]], [[Encode Lessons in Structure]]: findings feed back into agent instructions.
- [[One-Way and Two-Way Doors]]: review depth by risk; larger PRs have a wider blast radius.
- [[AI Slop]]: code that looks right and is not review-ready.

## Notable Quotes

- "Throughput measures what was shipped, not what survived." (p. 12) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]])
- "A gate only works if the gatekeeper is not buried under an avalanche." (p. 5) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]])
- "This is an authoring problem, not a review problem." (p. 21) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]])
- "What is not acceptable under any policy is no review at all." (p. 23) ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]])

## Open Questions

- Relative change, not a share: the report says PRs merged without any review rose 31.3%. It does not say that 31.3% (or 30%) of PRs merge without review, and it gives no base rate. The later Horthy talk says "30% of PRs merge without review" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]), and the essay's image text says "+31.3% of PRs skip review entirely" ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]). Both differ from the report ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Relayed elsewhere: a [[Sonar]] slide (October 2026) cites "51% larger pull requests" and "31% more code reaching production with no review" to Faros AI, 2026, matching +51.3% and +31.3% here; the speaker presented them as Sonar survey findings ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- Relayed by [[McKinsey]] (October 2026): "+54% bugs per developer; incidents per PR ~3x" (Faros, 22,000 developers) and "Review time +441%", matching +54%, +242.7% (about 3.4 times) and +441.5% here. Its slide puts adoption at 84 to 90% of developers (Stack Overflow, JetBrains 2025), against 60% weekly users here ([[2026-11-08 What AI Coding Leaders Do Differently]]).
- Vendor interest: Faros sells the visibility and control that the recommendations ask for ("You cannot govern what you cannot see", p. 26; a footnote on p. 12 says the deeper analysis is available "using Faros") ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Cause is not shown. The design compares a team's low-adoption and high-adoption quarters; the report names no control for other changes in the same two years (team size, product stage, tracking practice). Inference: the numbers show what moved together with AI adoption, not what AI caused. Horthy reads it the same way: "more of a correlation signal than a verifiable smoking gun" ([[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]).
- Small differences inside the PDF: deployments per week are -11% in the table and chart (p. 10, p. 27) and -11.7% in the text (p. 12); "5X" median review time in the summary against +441.5% (about 5.4 times) on p. 17; "tripled" incidents per PR against +242.7% (about 3.4 times); the table on p. 17 prints "+441.5" with no percent sign; the page footers read "The AI Quality Whiplash" and the title reads "The Acceleration Whiplash" ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- The appendix charts have error bars, widest on code churn, lead time and incidents per PR. The report does not say what the bars are ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Not stated: the number of companies, their industries and sizes, the exact dates of the two-year window, and how "review" and "incident" are defined across customers ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
- Compare [[DX]]'s data (another vendor, about 200,000 engineers, Q3 2025 to Q2 2026, presented in a talk, not a report in raw/): median PR size 44 → 72 lines (same direction as +51.3% here), change failure rate more volatile per company, but DORA deployment frequency "steadily increasing", against -11% deployments per week here. DX tracks trends over time; Faros compares each team's low- and high-adoption quarters ([[2026-09-30 The State of AI in Software Development]]). Which reading of deployment frequency holds is open.
- Open in the report itself: is the code churn waste or useful refactoring, and do bugs and incidents still rise after normalization for PR size ([[raw/software-factories/web/faros-ai-engineering-report-2026-acceleration-whiplash.pdf]]).
