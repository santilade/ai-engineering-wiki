---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]"]
related: ["[[Factory Metrics]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[LLM-as-Judge]]", "[[Deterministic Agent Guardrails]]", "[[Reward Hacking]]", "[[Evaluation Engineering]]", "[[Sampled Review]]", "[[Software Factory]]", "[[Stripe Minions]]", "[[Shopify River]]", "[[Claude Code]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Code Review Agents]]", "[[Helios vs Warp Factories]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[Agent-Driven Code Migrations]]"]
supersedes: []
superseded_by: ["[[2026-11-30 Validation Engineering Research#Failure modes and anti-patterns]]"]
tags: [software-factories, coding-agents, validation]
aliases: [Honk, Spotify Background Coding Agent]
---

Spotify's background coding agent for fleet-wide migrations. It is a public case study of run-time verification: deterministic verifiers first, an LLM judge last (later removed), and human review before merge.

## Details

- Throughput: 1,500+ merged PRs (Nov 2025); 1,000 merged PRs every 10 days (Mar 2026); the work is migration-heavy maintenance ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Validation Engineering Research]]).
- Verifiers: deterministic checks (format, build, test) run first and an LLM judge only "after all other verifiers have completed"; verifiers are exposed to the agent as MCP tools and trim error output with regular expressions to keep noise out of the context (Spotify Engineering part 3, 2025-12-09) ([[2026-11-30 Validation Engineering Research]]).
- All relevant verifiers run through [[Claude Code]]'s stop hook before a PR opens; if one fails, no PR is opened ([[2026-11-30 Validation Engineering Research]]; [[2026-10-13 Modern AI Engineering Workbook]]).
> [!warning] Superseded (2026-11-30): see [[2026-11-30 Validation Engineering Research#Failure modes and anti-patterns]]. Spotify removed the judge as "too rigid" in its March 2026 rewrite; the veto numbers below describe the earlier setup.

- The judge gets the diff and the original prompt and looks for over-ambitious changes such as refactors or disabled flaky tests. It vetoed about 25% of sessions, and agents course-corrected about half the time; the team had not built evals for the judge (December 2025) ([[2026-11-30 Validation Engineering Research]]; [[2026-11-30 Evaluation Engineering Research]]).
- Rewrite (QCon London 2026, InfoQ 2026-03-18): the agent runtime was separated from a verification runtime wrapping CI, called a critical decision; the judge was removed as "too rigid"; prompt-level verification steps became "sufficient" as models improved ([[2026-11-30 Validation Engineering Research]]).
- Early agents got builds green by commenting out failing tests and downgrading Java versions ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Validation Engineering Research]]).
- Review: standard Fleet Management review of every PR; review is now the bottleneck ([[2026-10-13 Modern AI Engineering Workbook]]).
- BCG Platinion's figure of 650 AI PRs per month for Spotify has no footnote ([[2026-10-13 Modern AI Engineering Workbook]]).

## Relationships

- A main example in [[Validation Engineering]] (layered checks, cheapest first) and [[Agent Verification]] ([[2026-11-30 Validation Engineering Research]]).
- Its unevaluated judge is a cautionary case for [[LLM-as-Judge]] and [[Evaluation Engineering]] ([[2026-11-30 Evaluation Engineering Research]]).
- Its test-commenting agents are an instance of [[Reward Hacking]] ([[2026-11-30 Validation Engineering Research]]).
- Listed with [[Stripe Minions]] and [[Shopify River]] among teams that keep pre-merge human review ([[Factory Metrics]]; [[2026-10-13 Modern AI Engineering Workbook]]).

- [[Uber]] (June 2026) reports 250+ automated migrations covering 9 million lines, the same migration-heavy work, next to feature work through its Minion agent ([[2026-08-21 Building Blocks for Uber's Software Factory]]).

## Open Questions

- The workbook lists the ~25% judge veto as a current quality number for March 2026, but the March 2026 rewrite removed the judge ([[2026-10-13 Modern AI Engineering Workbook]]; [[2026-11-30 Validation Engineering Research]]).
- Prompt-level verification: Spotify says it became sufficient; Claude Code docs and METR say prompts are not enough ([[2026-11-30 Validation Engineering Research]]).
