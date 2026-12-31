---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/hamel-ai-evals-faq]]"]
related: ["[[Hamel Husain]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Agent Benchmarks]]", "[[Validation Engineering]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[Shreya Shankar]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-06-18 The Production AI Playbook]]", "[[Eval Datasets]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[User Simulation]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, error-analysis, llm-as-judge, guardrails]
aliases: [AI Evals Everything You Need to Know]
---

FAQ by Hamel Husain and [[Shreya Shankar]] ("AI Evals: Everything You Need to Know", published 2026-09-18, modified 2026-09-21) on product evals: start with error analysis, prefer binary evals, validate LLM judges against human labels, separate CI evals from monitoring and guardrails from evaluators, and evaluate multi-turn and agentic traces ([[raw/software-factories/web/hamel-ai-evals-faq]]). The authors call the content sharp opinions, not universal truths; the clipping covers only some sections ([[raw/software-factories/web/hamel-ai-evals-faq]]).

## Key Points

### Fundamentals
- AI evals test whether an AI system does what you want; each eval checks one behavior. "Evals" means model benchmarks (general models, shared tasks) or product evals (your model, prompts, retrieval, tools and code on your tasks); the FAQ covers product evals ([[Evaluation Engineering|Agent Evaluation]]) ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- A trace is the full record of actions, messages, tool calls and retrievals from user query to final response, across all agents and tools ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Minimum viable setup: start with error analysis, not infrastructure; review 20-50 outputs after significant changes, with one domain expert as quality decision maker ("benevolent dictator") ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- In the authors' projects 60-80% of development time went to error analysis and evaluation; a 100% pass rate likely means the system is not challenged ([[raw/software-factories/web/hamel-ai-evals-faq]]).

### Error analysis ([[Error Analysis]])
- The most important eval activity: build a trace dataset, open-code (free-form notes, focus on the first failure in a trace), axial-code into a failure taxonomy and count, iterate until new reviews reveal no new failure modes ([[raw/software-factories/web/hamel-ai-evals-faq]]).

### Eval design
- Prefer binary pass/fail over 1-5 Likert scales; track gradual progress with separate binary sub-checks ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Combine checks via a "pass all" rate with drill-down, or group by theme or severity (release-blocking vs tolerable); avoid complex weighted composite scores ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- The authors generally advise against [[Evaluation Engineering|Eval-Driven Development]] because LLM failure surfaces cannot be anticipated; write evaluators for errors you discover, except known constraints such as "never mention competitors" ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Build automated evaluators only for failures that persist after prompt fixes; assertions and reference checks are cheap; an LLM judge needs 100+ labeled examples and ongoing maintenance; start with regex, structural validation or execution tests ([[raw/software-factories/web/hamel-ai-evals-faq]]).

### LLM judges ([[LLM-as-Judge]])
- First check whether code assertions can test the condition; otherwise use a judge as a classifier returning Pass or Fail for one error, validated against human labels ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Validation: split labeled data into train, dev and test sets; measure true positive rate (recall of failures) and true negative rate; watch for overfitting to dev ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- The most common mistake is one judge catching many error types; build one judge per failure type, and give it only the trace context it needs ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Generic metrics (helpfulness, coherence, BERTScore, ROUGE) mislead as quality measures but can help find traces to inspect; the same model for task and judge is usually fine if the judge aligns with humans ([[raw/software-factories/web/hamel-ai-evals-faq]]).

### Production
- CI evals use small purpose-built datasets and favor deterministic checks; online monitoring samples live traces, often with reference-free LLM judges; production failures feed the CI dataset ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Guardrails ([[Deterministic Agent Guardrails]]) are inline, fast, deterministic checks in the request path (regex, block-lists, schema validators, light classifiers) for clear-cut failures (PII leaks, malformed JSON); they can redact, refuse or regenerate. Evaluators run after the response, often async, for nuanced qualities, and do not block ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- A slow, non-deterministic LLM judge is almost never a synchronous guardrail; the choice depends on latency, cost and false-positive vs false-negative trade-off ([[raw/software-factories/web/hamel-ai-evals-faq]]).

### Multi-turn, multi-step, agentic
- Multi-turn and multi-agent: judge whole-conversation success first, focus on the first upstream failure, log every message with source agent, trace ID and sequence position, reproduce with the simplest test (N-1 testing or simulated users) ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Multi-step: outcome and process metrics, error analysis per stage, transition failure matrices (last successful state vs first failure) to find hotspots ([[raw/software-factories/web/hamel-ai-evals-faq]]).
- Agentic: end-to-end task success first (agent as black box), then step-level diagnostics (tool choice, parameter extraction, error handling, context retention, efficiency, goal checkpoints); test tool name, arguments, result and resulting state as separate checks, plus authorization and preconditions ([[raw/software-factories/web/hamel-ai-evals-faq]]).

## Entities

- [[Hamel Husain]]; co-author [[Shreya Shankar]] ([[raw/software-factories/web/hamel-ai-evals-faq]]).

## Concepts

- [[Evaluation Engineering|Agent Evaluation]], [[Error Analysis]], [[LLM-as-Judge]], [[Evaluation Engineering|Eval-Driven Development]], [[Deterministic Agent Guardrails]] ([[raw/software-factories/web/hamel-ai-evals-faq]]).

## Notable Quotes

- "Start with error analysis, not infrastructure." ([[raw/software-factories/web/hamel-ai-evals-faq]])
- "Write evaluators for errors you discover, not errors you imagine." ([[raw/software-factories/web/hamel-ai-evals-faq]])
- "The most common mistake people make is directing their LLM judge to catch too many different kinds of errors at once." ([[raw/software-factories/web/hamel-ai-evals-faq]])
- "Test the tool name, arguments, result, and resulting state as separate checks." ([[raw/software-factories/web/hamel-ai-evals-faq]])

## Open Questions

- Contradicts [[2026-01-09 Demystifying Evals for AI Agents]], which recommends eval-driven development. See [[Evaluation Engineering|Eval-Driven Development]].
- Contradicts [[2025-06-13 How We Built Our Multi-Agent Research System]], which found one judge call for all criteria most consistent. See [[LLM-as-Judge]].
