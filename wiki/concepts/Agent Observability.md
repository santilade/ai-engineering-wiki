---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]"]
related: ["[[Evaluation Engineering]]", "[[Self-Improvement Loop]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Model Gateway]]", "[[Uber]]", "[[Ben Holmes]]", "[[Mike Chambers]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-06-18 The Production AI Playbook]]", "[[Sandipan Bhaumik]]", "[[Databricks]]", "[[Eval Datasets]]", "[[Revolut]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-07-18 Inside the Software Factory]]", "[[Retrieval-Augmented Generation]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[Arize AI]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[Zubin Aysola]]", "[[2026-10-05 From Vibes to Production]]", "[[Laurie Voss]]", "[[Claude Agent SDK]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-agents, governance, self-hosting]
aliases: [Agent Tracing, Agent Traces, Tracing, Agent Logging, Trace Logging, LLM Observability, Decision Trace, Distributed Tracing, Tracking Data, Spans, Root Span, Trajectories]
---

Agent observability means recording every agent run (inputs, each step's outputs and decisions, tool calls, final result) in one place where people and other agents can read single cases and aggregate them. The sources treat it as the precondition for evals, online scoring and self-improvement loops: what is not logged cannot be scored or tuned ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Explanation

- Log first: "You want to start with your logging cuz if you don't start with it, you have nothing to optimize for, let alone set up a self-learning loop" ([[Jai Chopra]], [[Uber]], July 2026) ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Shape: Uber writes every agent of its food-photo pipeline into one flat JSON structure per run, so engineers, product and non-technical staff can dive into one case to diagnose it and roll cases up into aggregates ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Why traces and not only outcomes: agents "will work around whatever roadblock that they run into, and they won't tell you about it"; at Warp an outdated skill showed up only as runs about 2 minutes slower, which a scorer over the trace exposed ([[Ben Holmes]]) ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Anthropic's eval vocabulary calls the record of a trial its transcript (trace), and its advice includes reading transcripts ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Adoption runs ahead of evals: about 89% of surveyed teams have agent observability while 52% run evals (LangChain survey, Nov-Dec 2025) ([[2026-11-30 Evaluation Engineering Research]]).
- "Traces = logs for AI. Evals = tests for AI" ([[SallyAnn DeLucia]], [[Arize AI]], October 2026): "you need observability to actually do your evals" ([[2026-10-25 How to Write Your First AI Eval]]).
- Reading a trace (DeLucia): the root span (`parent ID = null`) holds the user input and final output; each child span is "a unit of work" of kind agent, tool (fetch external data), LLM (one model call with its inputs and outputs) or retriever. Two LLM spans around a tool are often one call choosing the tool and one summarizing its result, so "sometimes you have to go down the trace to come back up". Agents make this harder: "a tree of agents, tools and model calls" where "errors cascade — and bad answers often look polished" ([[2026-10-25 How to Write Your First AI Eval]]).
- Instrumentation (vendor description): Arize's OpenInference package auto-instruments common frameworks with standard attributes (`input.value`, LLM input messages); manual or hybrid instrumentation adds use-case fields, and DeLucia suggests letting a coding agent do the instrumenting with Arize's skills ([[2026-10-25 How to Write Your First AI Eval]]).
- Same format in production and offline ([[Zubin Aysola]], [[Weights & Biases]], July 2026): the team deploying ARIA logs "the same things in the exact same format" in Weave as the team running offline simulations, so a production trace can be pulled into the offline environment as a task and both sides are compared in one platform; "the trajectory is like the meat and the data that I live behind" ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- Inference: observability is the input and evaluation the scoring; online evals are judges run over the observability store.
- Replay as the bar: "If you can't replay a failed conversation in under 5 minutes, you're not production ready" ([[Sandipan Bhaumik]], [[Databricks]], June 2026). He splits an agent's data into question data (what it needs to answer) and tracking data (distributed traces with context, latency and confidence scores; prompt versions; session storage for full replay) and warns that "most teams build Question Data and completely skip Tracking Data" ([[2026-06-18 The Production AI Playbook]]).
- Regulation: in Europe and regulated industries "you cannot even onboard AI into production without having tracing and observability in place"; his governance slide says UK financial regulators (FCA, PRA) expect every AI decision logged with full context ([[2026-06-18 The Production AI Playbook]]).
- Tracking data needs its own schema and data strategy once an organization runs hundreds of agents, because the same traces serve auditors, regulators, online monitoring and judges ([[2026-06-18 The Production AI Playbook]]).

## Examples

- Uber Eats food enhancement: every branch of the pipeline (skip, publish, do-not-publish) ends in "Logging/Traces"; sampled production records are human-labeled and compared with agent outputs to detect drift and trigger auto-tuning ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Uber's [[Model Gateway]] keeps an audit log and session traces of every model call, which feed benchmarking and self-improvement work ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Warp: collect every agent conversation (transcript, tool and MCP calls, diff or merged PR); local harnesses keep JSONL files (`~/.claude/**/*.jsonl`, `~/.codex/*.jsonl`), and in a factory traces "kind of come for free" because runs share one compute environment ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Mike Chambers]] (AWS) lists observability and evaluations last on his slide of what a built agent needs, then says "it should be the first thing"; [[Amazon Bedrock AgentCore]] offers both as services ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Bank chatbot decision trace ([[Sandipan Bhaumik]], vendor-reported): a fee-dispute run logged as intent classification (120 ms, confidence 94%), account lookup (45 ms), policy retrieval (156 ms, confidence 0.89), reasoning (892 ms) and guardrail check (34 ms); traces exposed an agent making three database calls for one balance answer, and online monitoring can cap retries at three before handing off to a human ([[2026-06-18 The Production AI Playbook]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-12-24.jpg]]

- Incident diagnosis from traces: six weeks after launch accuracy fell from 87% to 81%; the eval dashboard flagged it within 4 hours and traces showed in 90 minutes that the agent was reading an old policy document whose replacement had not been embedded ([[2026-06-18 The Production AI Playbook]]). See [[Retrieval-Augmented Generation]].
- Centralized observability (Databricks, vendor description): agents on several clouds and frameworks (CrewAI, LangChain) send traces over OTEL to Zerobus into governed Unity Catalog tables, which feed dashboards, a compliance view, an audit workspace, LLM-as-a-judge runs over traces and drift monitoring ([[2026-06-18 The Production AI Playbook]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-18-42.jpg]]

- Arize demo travel agent: trace `TripAgentGraph` with `research_agent` (ChatOpenAI, `essential_info`, `weather_brief`), `local_agent` (`VectorStoreRetriever`, ChatOpenAI, `local_flavor`) and `budget_agent`; filtering spans by `parent ID = null` or by tool name selects what goes into an eval dataset ([[2026-10-25 How to Write Your First AI Eval]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-05-14.jpg]]

- W&B Weave conversation view (vendor demo): one ARIA conversation on gpt-5.5 logged 9 turns, 99 tool calls, 164 events, 6.4M input and 44.4K output tokens, $5.94 and 22.5 minutes, with an "Add to dataset" action that turns the trace into an eval case ([[2026-09-26 How We Built an Agent That Improves Itself]]).

![[raw/assets/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig/00-03-56.jpg]]
- Instrumenting the [[Claude Agent SDK]] ([[Laurie Voss]], [[Arize AI]], 2026): "You can't evaluate what you can't observe. So observation comes first." Two calls, `register(...)` (OpenTelemetry pointed at Arize AX; `batch=False` in a notebook) and the OpenInference `ClaudeAgentSDKInstrumentor().instrument(...)`, emit a span per LLM and tool call; he wraps the agent's research and write turns in one parent span so they show as one trace, and wraps eval runs in `suppress_tracing()` so the judge does not trace itself ([[2026-10-05 From Vibes to Production]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-25-36.jpg]]

- What only the trace showed (Voss): with `allowed_tools=["WebSearch"]` and `permission_mode="acceptEdits"`, 3 of 13 runs tried to write the report to disk in Colab, failed silently and returned "report is saved"; "this fails silently. It gives you output anyway" ([[2026-10-05 From Vibes to Production]]). "15 minutes of reading real outputs will teach you more about your application than an hour of building dashboards" ([[2026-10-05 From Vibes to Production]]).

## Related Ideas

- [[Evaluation Engineering]]: offline and online evals read from the traces collected here.
- [[Error Analysis]]: reading traces by hand to find failure types.
- [[Self-Improvement Loop]]: agents that mine traces for fixes.
- Not the same as observability for the agent: [[Feedback Loops]] and [[Agent Verification]] describe giving a coding agent logs, metrics and traces of the application it is changing (OpenAI's per-worktree observability stack); this page is about observing the agent itself.

## Open Questions

- What schema? Uber uses one flat JSON per run ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]); Warp keeps harness-native JSONL transcripts ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). No source compares formats or names a standard.
- Partly answered: Bhaumik names OpenTelemetry (OTEL) as the transport from every provider into one governed table store ([[2026-06-18 The Production AI Playbook]]), and [[Revolut]] relies on OpenTelemetry logs "for investigations and audits" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); but "an OpenTelemetry export alone does not show that a shipped change can be reconstructed" ([[2026-07-18 Inside the Software Factory]]). A shared transport is not yet a shared trace schema.
- Is a trace enough for an auditor? Bhaumik treats the decision trace as the audit trail regulators expect ([[2026-06-18 The Production AI Playbook]]); no source in this wiki shows a regulator's own requirement text.
- Partly answered for one vendor: W&B avoids a format gap between production and offline traces by running byte-identical agent code in both and logging both through Weave ([[2026-09-26 How We Built an Agent That Improves Itself]]); this is a single-platform answer, not a cross-vendor schema.
