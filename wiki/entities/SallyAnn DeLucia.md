---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]"]
related: ["[[Arize AI]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[LLM-as-Judge]]", "[[Evaluation Engineering]]", "[[Laurie Voss]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[Dat Ngo]]"]
supersedes: []
superseded_by: []
tags: [evals, people]
aliases: [SallyAnn, Sally Ann DeLucia]
---

SallyAnn DeLucia is head of product at [[Arize AI]], where she has worked for about four years; one of her first projects was building Arize's in-product AI agent, Alyx, and she has built much of Arize's evals product ([[2026-10-25 How to Write Your First AI Eval]]).

## Details

- Gave the workshop "How to Write Your First AI Eval" (AI Engineer New York, 12 October 2026): vibe checks vs evals, seven types of evals, reading a trace, concrete pass/fail criteria, and a span-level LLM-as-a-judge built in Arize's prompt playground ([[2026-10-25 How to Write Your First AI Eval]]).
- Her own practice on Alyx: the first eval set was QA correctness, user frustration and safety (jailbreak, toxicity); it has grown to 32 evals, grounded in production data as usage grew; some of them use a "partially correct" label ([[2026-10-25 How to Write Your First AI Eval]]).
- Positions: judge one quality per LLM-as-a-judge eval; "an eval is better than no eval at all", so start from templates and make them specific; start with 20 traces, one dimension, one judge; every stakeholder defines "good" ([[2026-10-25 How to Write Your First AI Eval]]). See [[LLM-as-Judge]] and [[Evaluation Engineering]].

- Her seven eval types extend the five "flavors of signal" her colleague [[Dat Ngo]] presented in April 2026 with decision models and agent-as-a-judge (Inference: same slide template) ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).

## Relationships

- [[Arize AI]]: head of product; colleague of [[Laurie Voss]] (head of developer relations).
- [[Dat Ngo]]: Arize colleague (AI architect); talk on observability, five signal flavors and eval scopes ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
