---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]"]
related: ["[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Harness Engineering]]", "[[Agent Observability]]", "[[Agentic Search]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[Jediah Katz]]", "[[2026-05-25 Agentic Evaluations at Scale for Everybody]]", "[[Amp]]"]
supersedes: []
superseded_by: []
tags: [evals, people]
aliases: [Jarmak, sjarmak]
---

Stephanie Jarmak is an AI engineer at Omni Analytics, where she joined "a couple weeks" before October 2026 to work on its evaluation harness. Before that she spent a year at Sourcegraph, first as a solutions engineer for the Amp coding agent and then running much of its evaluation platform. She trained as an astronomer, and she comes to evals "from a research scientist sort of point of view" ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).

## Details

- At AI Engineer New York (13 October 2026) she gave "Don't Trust Your AI Agents. Test Them Like a Scientist" (working title "Lies, Damned Lies, and Evals"). Its main arguments ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]):
  - Cost changes can hide an unchanged failure.
  - A harness swap flips model rankings.
  - Public benchmarks are for shortlisting.
  - Design evals around a decision, with tasks, repeats and configurations.
  - Audit the scoring rule.
  - Gates must stop execution.
  - Review load has limits.
  - The agent's own record may be wrong.
  - Production is truth.
- At Sourcegraph she built a large public benchmark, heard as "Code Scale Bench" [?], because existing coding benchmarks were mostly bug fixing. She also tested a code-search MCP tool and compared search tools on precision as well as recall ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).
- She runs a personal software factory with approval queues, regular audits and explicit autonomy decisions for when to escalate to a human ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]). See [[Progressive Autonomy]] and [[Human-in-the-Loop]].
- Her published material, all listed on the talk's last slide ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]):
  - The skills repo `github.com/sjarmak/coding-agent-workflows`, with procedures for evaluation design, harness traceability and reliability.
  - The book *Engineering Reliable Coding Agents: Evaluating and Operating the System Around the Model* (sjarmak.ai), which her slides cite by chapter.
  - The paper arXiv 2608.13867.

## Relationships

- Employer: Omni Analytics (a governed semantic-layer platform for business data). Previous employer: Sourcegraph ([[Amp]]) ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).
- Her harness-swap chart puts her with the sources that find large harness effects in [[Harness Engineering]] and [[Agent Benchmarks]], against [[Jediah Katz]]'s "barely moved" studies ([[2026-10-19 Is the Agent Harness Dead]]).
- See also: [[2026-05-25 Agentic Evaluations at Scale for Everybody]].

## Open Questions

- Her book, paper and skills repo are not ingested. The benchmark's name and results are unclear ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).
