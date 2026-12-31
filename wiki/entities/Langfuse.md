---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-04-42.jpg]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]"]
related: ["[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[Annabell Schäfer]]", "[[Doneyli De Jesus]]", "[[Agent Observability]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Human-in-the-Loop]]", "[[Braintrust]]", "[[LangSmith]]", "[[Arize Phoenix]]", "[[2026-07-19 Build Evals That Actually Matter]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, companies, self-hosting]
aliases: [LangFuse, Langfuse by ClickHouse, Langfuse Academy, Langfuse skill]
---

Langfuse is an open-source platform to "continuously trace, monitor and improve" AI systems: tracing, dashboards, prompt versioning, datasets, experiments, evaluators (LLM-as-a-judge and code) and human annotation queues, available as a SaaS cloud or self-hosted ([[2026-10-18 Evals for High-Stakes AI Agents]]). Most of what the wiki knows comes from a workshop by two Langfuse employees, so product descriptions and adoption numbers here are vendor-reported.

## Details

### Products shown in the workshop (October 2026, vendor description)

- **Tracing**: a root trace with aggregate time and cost, and a tree of generations and tool calls with inputs, outputs and metadata; a masking function can redact PII before a trace is stored (`[REDACTED_CARD]`); voice calls are traced with a link to the audio and the transcript ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Scores and evaluators**: scores computed on each new trace by evaluators (LLM-as-a-judge, code evaluators in Python or TypeScript, and a "Decision model" option) or sent from the client application; numeric and categorical scores can be filtered and saved as views ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Human annotation**: annotation queues where a domain expert sets a few score fields and writes a comment on sampled traces; the annotation stays on the trace ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Datasets and experiments**: datasets from CSV upload or from production traces; experiments run a configuration over a dataset and compare runs score by score ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Prompts and automations**: versioned prompts with labels (production, staging, development); an automation on prompt changes can trigger a GitHub Actions job that runs the experiment and reports a pass/fail gate ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Dashboards** of cost, latency, judge scores, user feedback, failure modes and security risks ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- **Agent access**: a CLI, an MCP server and APIs; a Langfuse agent skill (github.com/langfuse/skills) that teaches coding agents to instrument apps and follow Langfuse's practices, linked to its docs, integration pages and Langfuse Academy ([[2026-10-18 Evals for High-Stakes AI Agents]]). See [[Agent Skills]].
- Langfuse frames its method as "the AI engineering loop": trace, monitor (online), build datasets, experiment, evaluate (offline), deploy ([[2026-10-18 Evals for High-Stakes AI Agents]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-04-42.jpg]]

### Company and architecture (vendor-reported)

- Founded by a team that went through Y Combinator about three years before October 2026; slides brand it "Langfuse by ClickHouse" ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- Claimed adoption: more than 150,000 developers, 21 of the Fortune 50, more than 90 billion observations ingested per month; named customers Ramp, Canva, Khan Academy and SumUp ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- Data plane: started on Postgres, moved to ClickHouse at "billions of events per day"; export to S3; cloud (on Amazon) or self-hosted deployment ([[2026-10-18 Evals for High-Stakes AI Agents]]).

### Mentions elsewhere

- [[Anthropic]]'s agent-eval guide lists Langfuse among eval frameworks with Harbor, [[Braintrust]], [[LangSmith]] and [[Arize Phoenix]]/AX ([[2026-01-09 Demystifying Evals for AI Agents]]).
- [[Matt Pocock]]'s software-factory skill lists it as an LLM-tracing option with Phoenix, LangSmith and Braintrust ([[2026-11-27 Matt Pocock Skills Repository]]).

- [[Lyft]]'s evals talk names it with [[LangSmith]] as a tool to log and view agent traces (July 2026) ([[2026-07-19 Build Evals That Actually Matter]]).

## Relationships

- [[Annabell Schäfer]] (AI solutions engineer) and [[Doneyli De Jesus]] (lead, AI solution architecture) ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- Peers in trace-based evals: [[Arize AI]], [[Braintrust]], [[LangSmith]], [[Weights & Biases]] (Weave). Inference: no source in the wiki compares them.

## Open Questions

- What is the relationship with ClickHouse? The slides say "by ClickHouse" and the demo workspace is named `clickhouse`, but no source in the wiki explains it ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- The adoption numbers come only from Langfuse's own staff; no independent source checks them.
