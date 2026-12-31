---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]"]
related: ["[[Arize AI]]", "[[Laurie Voss]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[Agent Observability]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Braintrust]]", "[[Langfuse]]", "[[LangSmith]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[Dat Ngo]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, tools]
aliases: [Phoenix, phoenix.evals, arize-phoenix-evals, Phoenix evals, Phoenix plugin]
---

Arize Phoenix is [[Arize AI]]'s open-source AI observability and evals platform: it collects traces from an AI app in any framework, stores evals next to the traces, runs datasets and experiments, and gives a UI to dig through all of it. It runs on a laptop (localhost:6006) or on a shared server; Arize AX is the company's enterprise product with "the same core ideas" ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]) ([[2026-10-05 From Vibes to Production]]). Everything on this page comes from Arize staff or lists that name it, so feature claims are vendor descriptions.

## Details

### Tracing

- Built on OpenTelemetry plus Arize's OpenInference conventions; frameworks already emit the data, so setup only turns it on and points it at Phoenix. The TypeScript setup for the [[Claude Agent SDK]] is `register({ projectName })` from `@arizeai/phoenix-otel` and `ClaudeAgentSDKInstrumentation().manuallyInstrument(...)`; Phoenix claims adapters for "every possible framework" and LLM provider (Vercel AI SDK, Mastra, LangChain, OpenAI Agents SDK named) and SDKs in Python and TypeScript ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Agent Observability]].
- A Phoenix CLI setup command has a coding agent add tracing to an app "in every language" (vendor description, not shown) ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- The UI shows the span tree with each span's kind, input, output, timing, tokens and cost; spans can be filtered with expressions such as `parent_id is None` or `trace_annotations['harness_leakage'].label == 'present'`, sorted by eval score, and opened from a failing score to the step that caused it ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

### Coding-agent integration

- A [[Claude Code]] plugin (`claude plugin marketplace add Arize-ai/phoenix`, `claude plugin install arize-phoenix@arize-phoenix`), plugins for Cursor and Codex, and a skill for other agents (`npx skills add Arize-ai/phoenix --skill phoenix-error-analysis`). The plugin connects the agent to a local Phoenix and supplies a Phoenix error-analysis skill; in Voss's run the agent read 16 traces, proposed categories and wrote them back as annotations in about 9 minutes ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Error Analysis]].

### Evals

- The open-source eval library (Python `phoenix.evals`, pip `arize-phoenix-evals`; TypeScript `@arizeai/phoenix-evals`) is used by both Phoenix and AX ([[2026-10-05 From Vibes to Production]]) ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- Built-in evaluators: correctness, faithfulness, completeness, hallucination, refusal, PII, toxicity, and for agents tool selection, tool invocation and tool response handling; "just prompts that we've already written and battle tested". The TypeScript evals reach judge models through the Vercel AI SDK ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[LLM-as-Judge]].
- Custom evaluators: `createEvaluator` wraps a plain function as a code eval; a classification evaluator takes a name, model, template (with `{{variables}}`) and choices with scores, returned through a tool call rather than a string; results go back onto spans with `logSpanAnnotations` ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- Human annotations (for example "human actionable") are set by clicking through traces, building a golden dataset ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

### Datasets, experiments and CI

- Datasets built from selected spans, with splits built in (Voss's script sends every fourth example, sorted by span ID, to a test split). An experiment is "a dataset, a task, and evaluators" (`runExperiment` with repetitions and concurrency); results are stored for comparison ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Eval Datasets]].
- `@arizeai/phoenix-client/vitest` runs evals as Vitest tests (`px.describe`, `px.test.each`, `px.logOutput`, `px.evaluate`) with acceptance criteria that fail the build and print the judge's explanation; it can run in GitHub Actions with Phoenix as a service container ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Evaluation Engineering]].

### Deployment and CLI (Ngo, April 2026)

- [[Dat Ngo]] pitches Phoenix to "engineering first folks": open source, a single container that deploys locally and needs no Kubernetes layer, while Arize AX serves the largest enterprises (vendor description) ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- A slide shows a Phoenix CLI next to the Arize AX CLI as the way coding agents (Claude Code, Codex CLI, Gemini, Devstral 2) reach the observability and eval primitives ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).

### In other sources

- [[Anthropic]]'s agent-eval guide lists "Arize Phoenix/AX" among eval frameworks with Harbor, [[Braintrust]], [[LangSmith]] and [[Langfuse]] ([[2026-01-09 Demystifying Evals for AI Agents]]).

## Relationships

- Made by [[Arize AI]]; taught by [[Laurie Voss]] in a TypeScript workshop built entirely on Phoenix ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]) and mentioned as the open-source sibling of AX in his World's Fair workshop ([[2026-10-05 From Vibes to Production]]).
- Comparable tracing and eval tools in the wiki: [[Braintrust]], [[Langfuse]], [[LangSmith]] (Inference: no source compares them).

## Open Questions

- Phoenix vs AX: the wiki has no list of what AX adds over Phoenix beyond "enterprise" and hosting (Ngo's split is engineering-first single container vs largest enterprises, [[2026-06-07 LLM Observability Evaluation Experimentation Platform]]); the online evals with sampling, monitors and Alyx shown in AX demos ([[2026-10-05 From Vibes to Production]]) are not shown for Phoenix.
