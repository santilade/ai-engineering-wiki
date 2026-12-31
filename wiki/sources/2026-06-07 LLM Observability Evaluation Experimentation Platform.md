---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-00-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-02-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-03-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-05-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-05-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-08-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-09-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-10-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-13-54.jpg]]"]
related: ["[[Dat Ngo]]", "[[Arize AI]]", "[[Arize Phoenix]]", "[[Agent Observability]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Self-Improvement Loop]]", "[[Eval Datasets]]", "[[SallyAnn DeLucia]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-05-14 Ship Real Agents]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-as-judge, vendor-talk]
aliases: [LLM Observability Evaluation Experimentation Platform, Dat Ngo Arize Talk]
---

A 16-minute talk by [[Dat Ngo]] (AI architect, [[Arize AI]]) at AI Engineer Europe (recorded around 10 April 2026, posted 7 June 2026) on the loop Arize sells: observability (what is my agent doing), evaluation (deriving signal from it) and experimentation and improvement (changing prompts, models, orchestration or configuration and checking for regressions). Its transferable parts are the observability views beyond single traces (sessions, the distribution of agent paths), five flavors of eval signal, four eval scopes from one span to a whole session, and a "minimal set of evals" rule; it ends with Arize's aim to automate the whole loop with its agent Alyx ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]). Video: https://www.youtube.com/watch?v=JsCCrBF7F1g

The demos run in Arize AX; product features and customer names below are vendor descriptions. UI click-through (dark/light mode switching, menu navigation, integration pages) is left out.

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-00-20.jpg]]

## Key Points

### Three parts: observability, evaluation, improvement

- Slide "Building GenAI is Hard, So How Are Teams Tackling This?" (02:04): **Observability** ("What is happening in my application? Can I root cause down into the problem?") plus **Evaluation** ("How well is the AI product that I've built, actually performing according my criteria?") lead to **Experimentation & Improvement** ("The ultimate goal of observability and evaluation is to know where to iterate and know where to improve the system") ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).
- In a nondeterministic system, a change you think fixes one thing "might have actually produced like two or three regressions that you didn't really know about" (02:05) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).
- AI engineering "feels like software reimagined ... the same set of patterns, just maybe a different flavor"; "it feels like magic, but it's not magic ... it's all just engineering" (01:32) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-02-04.jpg]]

### Observability: traces, sessions, agent paths, analytics

- OpenTelemetry first: everything Arize collects goes through OpenTelemetry (OTel), so the harness, agent or model setup does not matter; an auto-instrumenter is "one line of code" that watches a framework or SDK and emits OTel traces and spans (02:40–03:14) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).
- A trace is "the audit record of what did my agent do": "code doesn't audit agents or harnesses, it's actually the telemetry that does that" ([03:26](https://www.youtube.com/watch?v=JsCCrBF7F1g&t=206s)) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]). The demo trace (frame 03:36) is a LangGraph `Financial_Data_Agent` answering "What's Lenovo's stock price today?" with `agent`, `call_model`, `ChatOpenAI` (2 evals, 525 tokens, $0.000087) and a `get_stock_price` tool span, with evals such as `malicious_intent` and `user_frustration` attached.
- Sessions (03:48): the back-and-forth state across runs of one conversation. Enterprise teams often eval at this level and "don't really care" about individual tool calls as much as "was the end user satisfied? Were all their questions kind of answered?" (04:28) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-03-36.jpg]]

- Distribution of agent paths (04:52): instead of one trace, look over "all instantiations of your agent": every path, branch and loop, what percentage of traffic goes down each branch, and which component on a branch adds latency. The Arize AX "Agent Path" view (frame 05:34) shows a `Planner-Copilot` node (42 spans) splitting into embedding, search-tool and LLM-router branches with span counts ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-05-34.jpg]]

- Evals per path node (frame 05:56): hovering `SearchRouter - ChatCompletion` (20 spans, 8.8 s latency) shows its eval distribution, `SearchArgumentCorrectness` incorrect 20%, partial_match 13%, correct 67%, and `SearchCorrectness` correct 75% ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).
- The worked example behind trajectory evals ([05:56](https://www.youtube.com/watch?v=JsCCrBF7F1g&t=356s)): one path scores well, another path's signal drops; the root cause is that two components ran out of order: "I did B before A and actually B has a dependency on A", because of how the LLM chose to call them. The fix is context: tell the model "before you do this, you need to do that" ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-05-56.jpg]]

- "Things like analytics aren't dead": enterprises also want custom real-time views of their agents (06:25) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

### Five flavors of eval signal

After observability, "you have to determine signal", and "signal comes in actually many various forms" (06:53). Slide "What Metrics Should You Think About For Your Application" (08:26), with a "Development Metrics" bar under the first three columns and a "Production Metrics" bar under all five ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]):

| Flavor | Slide bullets | Spoken notes |
|---|---|---|
| LLM as a Judge | Different templates for different tasks; question answering; summarization; encoder-only BERT-based token classifiers (SLMs), "LibreEvals" | "It may seem like a simple concept, but in actuality, it can actually get quite complex" |
| Code/Logic Based Evals | Unstructured → structured verification; CodeGen; code checks / validation; successful Python / TypeScript runs; ROUGE/BLEU | Cheaper than an LLM call or a human: "Determinism is super nice": valid JSON, right schema, non-null fields |
| Annotations | Golden datasets; label (good / bad, hallucinated / factual); score (0-1); notes (text); can be generated synthetically | Trusted because the labeller "know[s] the domain"; tune the LLM judge on a golden dataset until it approximates "this person or this data set that I trust" |
| User Based Feedback | Thumbs up / down; accept / reject response; free text | End users' signal is "extremely valuable" to technical and non-technical people alike |
| Business Metrics | Number of times a customer is kicked to a human; conversation ended unexpectedly; recommended-item CTR; adoption | Every product serves one of three purposes: make money, save money or save time |

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-08-26.jpg]]

- Compared with [[SallyAnn DeLucia]]'s seven types six months later ([[2026-10-25 How to Write Your First AI Eval]]): the same five categories appear, with the same development/production bars, plus two new ones, **decision models** and **agent-as-a-judge**, and her development bar covers four types (decision models added) where Ngo's covers three. Ngo's LLM-judge column already lists small BERT-style token classifiers; Inference: DeLucia's separate "decision models" type (fast, cheap, no explanation) may grow out of that bullet. Both put user feedback and business metrics in production only; DeLucia's code column drops CodeGen and Python/TypeScript runs and keeps regex, validation and ROUGE/BLEU. Inference: the two decks share a template, so the seven-type list reads as Arize's later revision of this five-type list rather than an independent second view.

### Two personas: technical users and domain experts

- Slide "Arize AX Personas" (09:24): **Technical users** (AI engineer, developer, data scientist) own code/automation, pipelines/frameworks and application performance/costs; **domain experts** (subject matter experts, AI product managers) own domain prompt engineering, tracking and running evals, and ensuring product success. "You want people who can code coding and you want people who know the domain to work in that domain", so evals must be runnable without code (choose a model, pick a template or customize one) as well as programmatically (08:50–09:54) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-09-24.jpg]]

### Eval scope: span, multi-span, trajectory, session

Besides which flavor, decide "at what scope and depth" (11:26) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]):

- **Span**: one component's single input and output, for example one LLM call (10:19).
- **Multi-span**: data from several components, for example "how well are agents passing data back and forth to each other?", which needs every agent's data and hand-offs (10:42).
- **Trajectory**: all spans in a trace: "Did we call things in the right trajectory to finish the business process?" (11:08).
- **Session**: evaluate the conversation as a state machine: "was the user ever frustrated? Did we answer all of their questions?" (11:26).
- The product's scope picker (frame 10:26) has three options, not four: Span ("Evals on an individual span - Q&A, Hallucination, etc"), Trace ("Evals that look at spans across an entire trace - Agent Trajectory, Task Correctness") and Session ("Evals that look across traces in a session - Overall Tone, etc"). Multi-span is not a separate option there ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-10-26.jpg]]

- Minimal evals: "just because you can eval something doesn't mean you always should. It's not this exhaustive thing"; aim for "the minimal set of evals I can get away with" to know whether the application works as intended, "because there's a cost associated with this stuff" ([11:52](https://www.youtube.com/watch?v=JsCCrBF7F1g&t=712s)) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

### Experimentation and improvement

- Two ways into a dataset (12:16): from traces (query where the signal is bad or something is missing, collect those spans), or upload input-output pairs if you have no traces. A dataset is "just rows and columns of data" ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]). See [[Eval Datasets]].
- An experiment runs a change over the dataset: "changes to prompts, changes to models, changes to orchestration, changes to configurations", in a UI or programmatically (12:43) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

### Where Arize says this is going (vendor claims)

- "Most people don't want to live in dashboards or buttons or manual things"; "software will compress" (13:11). Slide "What have we been building and Why It Matters: Agent Interfaces for Observability & Evals" (13:38–13:54): the observability → evaluation → improvement box, labelled Alyx, connects both ways to a coding agent (Devstral 2, Gemini, Claude Code, Codex CLI) through the Phoenix CLI and the Arize AX CLI. Arize exposes "all the primitives via the CLI and a set of tools and skills", and a coding agent can also call Alyx ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

![[raw/assets/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng/00-13-54.jpg]]

- Alyx demo (14:24–15:28): asked "do you see any issues with my application?", Alyx plans and runs tasks ("Preview recent traces and spans to identify common issues such as errors, high latency, or abnormal patterns"; "Analyze error rates, latency outliers, and any unusual trends") and reports high latency and errors ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).
- Stated goal: "our ultimate goal as a company is actually to automate you out of this process. Observability, evals, experimentation and improvement. We think the whole flywheel is very much automatable" ([14:30](https://www.youtube.com/watch?v=JsCCrBF7F1g&t=870s)); "you shouldn't even have to choose your evals": an AI with the traces as context should create evals on the fly and notice when a new one is needed (14:58) ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]). See [[Self-Improvement Loop]] and Open Questions.
- Two products (15:30): [[Arize Phoenix]], open source, for "engineering first folks": a single container, deployable locally, no Kubernetes layer needed; Arize AX for the largest enterprises, with Uber, Booking and Reddit named as users ([[raw/evals/ai-engineer/2026-06-07-llm-observability-evaluation-experimentation-platform-dat-ng]]).

## Entities

- [[Dat Ngo]]: speaker, AI architect at Arize AI working with large enterprises.
- [[Arize AI]]: the company; Arize AX (agent path view, scope picker, personas), Alyx, the AX CLI.
- [[Arize Phoenix]]: the open-source single-container product and its CLI.
- Passing mentions (plain text): OpenAI DevDay token milestones (Ngo says he used "between 100 billion and 1 trillion tokens last year"), Anthropic's managed agents release "2 days ago" (see Transcript Corrections), LangGraph (the demo agent's framework), Claude Code, Codex, Gemini, Devstral 2, Uber, Booking, Reddit.

## Concepts

- [[Agent Observability]]: traces as the audit record, sessions, the distribution of agent paths, OTel-first instrumentation.
- [[Evaluation Engineering]]: five signal flavors, four scopes, minimal set of evals, experiments as changes.
- [[LLM-as-Judge]]: tuning a judge on a golden dataset; small classifiers as judges.
- [[Eval Datasets]]: datasets from bad-signal traces or uploaded input-output pairs.
- [[Self-Improvement Loop]]: Arize's goal of automating the observe-evaluate-improve flywheel.

## Notable Quotes

- "Code doesn't audit agents or harnesses, it's actually the telemetry that does that." (03:26)
- "I did B before A and actually B has a dependency on A." (05:56)
- "Just because you can eval something doesn't mean you always should." (11:52)
- "Our ultimate goal as a company is actually to automate you out of this process." (14:30)
- "You shouldn't even have to choose your evals." (14:58)

## Transcript Corrections

- 15:29 chapter title "Arise platform offerings" → "Arize platform offerings" (VOCABULARY.md, slides; the captions themselves spell Arize correctly)
- 02:40, 03:00 "Otel" → "OTel" (OpenTelemetry) (context; spoken alongside "open telemetry")
- 13:38 "cloud code and code X's" → "Claude Code and Codex" (VOCABULARY.md; slide shows Claude Code and Codex CLI)
- 13:54 "cloud code" → "Claude Code" (VOCABULARY.md)
- 13:54, 14:24, 14:58 "Alex" → "Alyx" (slide "Alyx"; VOCABULARY.md; the video description also writes "Alex")
- 03:48 "the Anthropic paper, managed agents" → Anthropic's Claude Managed Agents release. Inference: context; "paper" is probably an announcement or engineering post, and no document is named.

## Open Questions

- Who chooses the evals? Ngo says "you shouldn't even have to choose your evals" and an AI should create them from traces (14:58); his colleague [[SallyAnn DeLucia]] says of Alyx refining a rubric "You still own the criteria" ([[2026-10-25 How to Write Your First AI Eval]]), and Husain and Shankar say "Write evaluators for errors you discover, not errors you imagine" ([[2026-09-18 AI Evals FAQ]]). Auto-generated evals are a stated goal here, not a demonstrated result; the demo only shows Alyx flagging latency and errors.
- Four scopes or three? The talk names span, multi-span, trajectory and session, while the AX scope picker on screen offers span, trace and session; DeLucia's workshop says "every eval today is span-level" ([[2026-10-25 How to Write Your First AI Eval]]) and Voss's uses span or trace scope ([[2026-10-05 From Vibes to Production]]). How a multi-span eval is set up in the product is not shown.
- Minimal set vs many: Ngo argues for the minimal set of evals because of cost (11:52); DeLucia's Alyx runs 32 evals grown from production ([[2026-10-25 How to Write Your First AI Eval]]). Inference: not a contradiction (minimal for the question at hand can still be many for a mature product), but no source gives a cost rule for when to add one.
- "LibreEvals" on the LLM-judge column of the slide: the wiki has no source on what it is (Inference: an Arize classifier or dataset name).
