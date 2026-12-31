---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]", "[[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]", "[[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]", "[[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]", "[[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]", "[[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]", "[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]"]
related: ["[[Laurie Voss]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[SallyAnn DeLucia]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Weights & Biases]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-10-05 From Vibes to Production]]", "[[Claude Agent SDK]]", "[[Self-Improvement Loop]]", "[[Braintrust]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[Dat Ngo]]", "[[2026-05-14 Ship Real Agents]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[Harbor]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Snorkel AI]]", "[[Automatic Prompt Optimization]]"]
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

### Voss's Europe workshop (May 2026)

- The earliest version of Voss's workshop ran on [[Arize Phoenix]] through the free Phoenix Cloud, in Python; he warned attendees that the home page's sign-up button creates an AX account, "the enterprise product". His closing list of what AX adds over Phoenix: SOC 2 and compliance, SAML and SSO, storage for billions of traces, session-aware tracing, Alyx, dashboards, metrics and monitoring, and evals that run online on the platform rather than on the client (vendor description) ([[2026-05-14 Ship Real Agents]]).

### Voss's New York workshop (October 2026)

- Built entirely on the open-source [[Arize Phoenix]], run locally, in TypeScript: tracing, a Claude Code plugin with an error-analysis skill, built-in and custom evaluators, datasets with splits, experiments and Vitest-based evals in CI. Product details are on the Phoenix page ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

### Jakovcevic's talk (October 2026)

- Sofia Jakovcevic, a forward deployed engineer, presented a five-step regression loop (dataset from production traces, per-dimension evaluators, baseline experiment, one change and rerun, CI gate) at AI Engineer New York; method on [[Evaluation Engineering]] ([[2026-10-24 Your Agent Fix Just Broke Something Else]]).
- Product features named (vendor description): a prompt playground that tests one agent as a prompt with tools and a model configuration, prompts versioned in a prompt hub, side-by-side variants over a dataset, pre-built evaluators (hallucination, user frustration, code templates, security checks); experiment views tracking latency, eval scores, total cost and error rate over time, for PR changes and playground runs; an agent playground that calls a remote agent over HTTP to test multi-agent systems; SDK (`client.run_experiment`), REST and CLI access; and a public skills repository connecting coding agents to every UI feature ([[2026-10-24 Your Agent Fix Just Broke Something Else]]). See [[Agent Skills]].
- Demo claim (vendor-reported): her best candidate on the refund agent reached +18 points action safety and +6 task completion over baseline; not readable in the frame ([[2026-10-24 Your Agent Fix Just Broke Something Else]]).

### Ali's workshop (October 2026)

- Fuad Ali, a product manager, ran a workshop on the full loop with a toy-shopping agent and a planted bug; method on [[Self-Improvement Loop]] ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- **Signal** (vendor-reported, demonstrated): an always-on agent that reads a project's traces on a schedule (6 hours by default, 3 hours to monthly), clusters failures into deduplicated issues (overview, evidence traces, proposed fix, match count, next steps), reopens fixed issues that return, sends a weekly digest, and with a GitHub repo attached opens fix PRs (Enterprise); plan limits Free 10 issues a month, Pro 25, Enterprise unlimited. In the demo it found the planted category-casing bug in 6 minutes ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- **Managed agents / Agent Studio** (vendor description): templates (Signal, a cost agent that flags expensive models doing cheap work) or custom agents with a config, project, task and skills (GitHub, Datadog, RBAC checks), triggered on a schedule or an alert, in Arize-managed or bring-your-own sandboxes (Modal, Daytona, E2B) and harnesses (Codex, Cursor, Claude Code, OpenCode) ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- **Alyx** drafted an eval from an issue's evidence traces with one click; the AX CLI appends dataset rows (`ax datasets append`), exports traces (`ax traces export`) and runs experiments (`ax experiments run`) ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- Roadmap slide: one click from issue to experiment, Signal in Slack and coding agents, "Evals that write themselves", experiments on any agent ([[2026-10-26 Agents That Self-Improve While You Sleep]]).

### Song's talk (October 2026)

- Xander Song, an engineer who maintains [[Arize Phoenix]] and OpenInference, explained [[Harbor]] and the Phoenix integration at AI Engineer New York; he says Arize recently donated the OpenInference spec to the CNCF and the OTel working group (vendor statement, no other source) ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).
- **PXI** ("Pixie"): Phoenix's server-side agent with MCP access to Phoenix's REST and GraphQL APIs and a bash emulator; one of three agent surfaces (with coding agents via the CLI or the MCP server) that the team tests in Harbor ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).

### Dhinakaran's keynote (World's Fair, July 2026)

- Aparna Dhinakaran, co-founder and chief product officer, opened the Evals track arguing for three kinds of eval: code, classic LLM-as-a-judge and agent-as-a-judge ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]). See [[LLM-as-Judge#Agent-as-a-Judge]].
- Usage (vendor-reported slide): 100M evals a month; 12.3 eval jobs for the average team, 3,800+ for the top teams; logos include Reddit, Booking.com, Uber, Atlassian, DoorDash, Wayfair and PagerDuty ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]).
- **Signal** launched here as Arize's agent-as-a-judge: a long-running agent that reads traces, finds patterns of issues (loops, repeated tool calls, inefficient trajectories) and can open a fix PR (vendor-reported, not demonstrated) ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]).
- **Alyx** as Arize's own testbed: each new frontier capability added to it (longer memory, dynamic UIs, search over large trace volumes) brought failures classic judges missed: lost context, not knowing when it was done, loops ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]).

### On Snorkel AI's slides (July 2026)

- Rustem Feyzkhanov ([[Snorkel AI]]) puts Arize AX in both of his loops: as the observability store for production traces, sessions, spans, failures, cost and latency, and as the record of simulation experiments (runs, evaluator scores, metadata, artifacts) that a release decision compares to baseline ([[2026-07-25 From Agent Traces to Agent Simulations]]).

## Relationships

- [[Laurie Voss]]: head of developer relations; workshops "Ship Real Agents" on Phoenix Cloud ([[2026-05-14 Ship Real Agents]]), "From Vibes to Production" on AX ([[2026-10-05 From Vibes to Production]]) and "How to Know If Your AI Agent Is Any Good" on Phoenix ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- [[Arize Phoenix]]: Arize's open-source observability and evals platform ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- [[SallyAnn DeLucia]]: head of product; workshop "How to Write Your First AI Eval" ([[2026-10-25 How to Write Your First AI Eval]]).
- [[Dat Ngo]]: AI architect; talk on the observability, evaluation and improvement loop ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]).
- [[Weights & Biases]]: another vendor of trace-based agent observability and evals (W&B Weave); Inference, no source compares the two ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- See also: [[Automatic Prompt Optimization]].

## Open Questions
- Signal as judge or as reviewer: Dhinakaran launched it as agent-as-a-judge ([[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]); Ali lists agent-as-a-judge as a separate evaluator kind next to Signal ([[2026-10-26 Agents That Self-Improve While You Sleep]]). See [[LLM-as-Judge#Open Questions]].

- How automated? Ngo states Arize's aim to remove the human from the loop, down to choosing evals ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]); DeLucia's workshop still has the user own the criteria while Alyx sharpens them ([[2026-10-25 How to Write Your First AI Eval]]). The wiki has no source showing Alyx-created evals or how often they are right.
- How automated, a fourth Arize voice: Ali shows Signal drafting a fix PR and an experiment, but his slides keep four human checkpoints ("Signal never ships a change on its own"), while his spoken vision is "almost zero human involvement until you need to go test something" ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- How automated, a third Arize voice: Jakovcevic presents agents that investigate traces and "fix themselves" as the direction of observability, with engineers closing the loop today; nothing agent-made is shown ([[2026-10-24 Your Agent Fix Just Broke Something Else]]).
