---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]"]
related: ["[[Laurie Voss]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[SallyAnn DeLucia]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Weights & Biases]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-10-05 From Vibes to Production]]", "[[Claude Agent SDK]]", "[[Self-Improvement Loop]]", "[[Braintrust]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[Dat Ngo]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evals, companies]
aliases: [Arize, arize, Arize AX, Alyx, OpenInference, Arize Signal, Arize skills]
---

Arize AI is an AI observability and evals company: its platform, Arize AX, collects agent traces, builds datasets from them and runs evaluators (LLM-as-a-judge, code and others) offline and online ([[2026-10-25 How to Write Your First AI Eval]]). [[Laurie Voss]] is its head of developer relations and [[SallyAnn DeLucia]] its head of product; Arize presented both their AI Engineer sessions. Voss describes its work as evals on production behaviour: watching what code does in production "with another model grading it, that is an eval ... that's just what we do" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]) ([[2026-09-30 The Death of the Code Review]]).

## Details

- The talk's advice ends in Arize's territory: put judgment into specs, rubrics and evals, and treat production as the last reviewer, graded by a model ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Evaluation Engineering]] and [[LLM-as-Judge]].
- In the July talk Voss calls production "the last reviewer standing" once pre-merge review is all machines: after shipping, the trajectory of what the system did against the real world matters more than test results. He declines to pitch Arize ("there are enough pitches for [Arize] at this conference") ([[2026-09-30 The Death of the Code Review]]).
- Inference: the wiki's only sources on Arize's products are its own staff's talks; this page records what they say (vendor descriptions).

### Products shown in DeLucia's workshop (October 2026)

- **Arize AX** (app.arize.com): tracing (trace tree with agent, tool, LLM and retriever spans; filters such as `parent ID = null` for root spans), datasets built from selected spans, a prompt playground for eval prompts and an agent playground for end-to-end agent tests, saved evaluators, labelling queues, monitors and an eval hub of out-of-the-box templates (QA correctness, hallucination, session coherence) ([[2026-10-25 How to Write Your First AI Eval]]).
- Evaluator settings: template with `{input}`/`{output}` variables mapped to trace or dataset attributes, labels with scores (correct 1, incorrect 0, or multi-label), optimization direction, explanations on or off; online evals run every saved eval over incoming traces ([[2026-10-25 How to Write Your First AI Eval]]). See [[LLM-as-Judge]].
- **OpenInference**: Arize's tracing package with framework-agnostic auto-instrumenters; manual or hybrid instrumentation adds custom attributes. DeLucia recommends letting a coding agent instrument an app with Arize's skills, installed by an `npx` command ([[2026-10-25 How to Write Your First AI Eval]]). See [[Agent Observability]].
- **Alyx**: Arize's in-product AI agent (DeLucia built it); it runs 32 evals on itself and can iterate on a user's judge prompt in the playground: run, read results, suggest one change, re-run ([[2026-10-25 How to Write Your First AI Eval]]).
- **Signal**: a managed agent that reads traces, finds issues and can make fixes, consuming eval results (described, not demonstrated) ([[2026-10-25 How to Write Your First AI Eval]]).
- Phoenix: a bookmark named "Phoenix" appears in the presenter's browser bar; Voss's workshops describe it as Arize's open-source project (see below and [[Arize Phoenix]]).
- Arize also presented the AI Engineer New York expo session where [[Daksh Gupta]] of [[Greptile]] spoke on code review agents (slide banner only) ([[2026-10-26 How to Build an AI Code Review Agent]]).
### Dat Ngo's talk (AI Engineer Europe, April 2026)

- [[Dat Ngo]], an Arize AI architect, frames the platform as observability → evaluation → experimentation and improvement, OpenTelemetry-first with one-line auto-instrumenters ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- **Arize AX** features shown (vendor demo): trace tree with evals attached to spans; sessions; an "Agent Path" view of all runs as a flow of nodes with span counts, latency and per-node eval distributions; an evaluator scope picker (span, trace, session); no-code evals for domain experts next to programmatic ones; datasets from traces or uploaded input-output pairs and experiments over them. A slide splits AX users into technical users (code, pipelines, performance and cost) and domain experts (domain prompt engineering, running evals, product success) ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- **Alyx** and the CLIs: a slide connects the AX loop, labelled Alyx, to coding agents (Claude Code, Codex CLI, Gemini, Devstral 2) through the Phoenix CLI and the Arize AX CLI; Alyx was shown planning tasks to scan traces for errors and latency outliers ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- Stated company goal: "to automate you out of this process" (observability, evals, experimentation and improvement), including creating evals without the user choosing them; not demonstrated ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- Customers named for AX: Uber, Booking and Reddit (vendor claim, no detail) ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).

### Products shown in Voss's workshop (World's Fair 2026)

- **Arize AX** features used in the notebook and UI: `register()` (OpenTelemetry to AX) plus OpenInference instrumentors (one for the [[Claude Agent SDK]]); an evaluator hub with built-in judges (correctness, faithfulness, tool selection, tool invocation, document relevance, refusal detection); code evaluators written in Python with parameters mapped by clicking fields in a single-trace view; span or trace scope; online evaluators with a sampling rate; human annotation configs; datasets from filtered traces; `experiments.run` and a Compare Experiments view; monitors (mentioned, not shown) ([[2026-10-05 From Vibes to Production]]).
- **Phoenix**: Arize's open-source observability project with its own hosted service; AX is the enterprise product with "the same core ideas". The evaluator classes come from `phoenix.evals` (pip `arize-phoenix-evals`) for both ([[2026-10-05 From Vibes to Production]]).
- **Arize skills** (github.com/Arize-ai/arize-skills, one `npx` install): let a coding agent instrument an app, run evaluations and create datasets "at the skill level"; Arize says it uses them daily ([[2026-10-05 From Vibes to Production]]).
- **Alyx**: described as building an eval from a plain-English description, rubric and configuration included (not demonstrated) ([[2026-10-05 From Vibes to Production]]).

### Voss's New York workshop (October 2026)

- Built entirely on the open-source [[Arize Phoenix]], run locally, in TypeScript: tracing, a Claude Code plugin with an error-analysis skill, built-in and custom evaluators, datasets with splits, experiments and Vitest-based evals in CI. Product details are on the Phoenix page ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

## Relationships

- [[Laurie Voss]]: head of developer relations; workshops "From Vibes to Production" on AX ([[2026-10-05 From Vibes to Production]]) and "How to Know If Your AI Agent Is Any Good" on Phoenix ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- [[Arize Phoenix]]: Arize's open-source observability and evals platform ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- [[SallyAnn DeLucia]]: head of product; workshop "How to Write Your First AI Eval" ([[2026-10-25 How to Write Your First AI Eval]]).
- [[Dat Ngo]]: AI architect; talk on the observability, evaluation and improvement loop ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- [[Weights & Biases]]: another vendor of trace-based agent observability and evals (W&B Weave); Inference, no source compares the two ([[2026-09-26 How We Built an Agent That Improves Itself]]).

## Open Questions

- How automated? Ngo states Arize's aim to remove the human from the loop, down to choosing evals ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]); DeLucia's workshop still has the user own the criteria while Alyx sharpens them ([[2026-10-25 How to Write Your First AI Eval]]). The wiki has no source showing Alyx-created evals or how often they are right.
