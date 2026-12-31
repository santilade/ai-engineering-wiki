---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-05-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-07-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-09-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-10-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-11-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-30.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-14-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-15-40.jpg]]", "[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]"]
related: ["[[Hossein Niazmandi]]", "[[Braintrust]]", "[[Evaluation Engineering]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Self-Improvement Loop]]", "[[Phil Hetzel]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[Human-in-the-Loop]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, talk]
aliases: [Why Building an Eval Platform Is Harder Than It Looks, Hossein Niazmandi Braintrust Talk, Eval Platform Build vs Buy]
---

An 18-minute vendor talk by [[Hossein Niazmandi]] (head of solution engineering West, [[Braintrust]]) on the Expo Stage of the AI Engineer World's Fair 2026 (slide date 30 June 2026; posted 6 October 2026). Its argument: an eval platform is "not just a UI and a spreadsheet" but a systems problem, because teams move from spreadsheets to custom UIs, to experiments for non-engineers, to a production flywheel, and at that point agent traces (huge, nested, semi-structured) break typical data stores ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]). Video: https://www.youtube.com/watch?v=mUQoVz7THu0

This is a build-vs-buy pitch from a vendor: the stages and platform requirements carry over to any team; the claims about what Braintrust does (BTQL, automatic insights) are vendor-reported and shown without numbers. The product screenshots are summarized, not walked through, and the speaker's background beyond his role is left out.

## Key Points

### Two pillars of agent quality

- Braintrust frames agent quality as two pillars (01:12): **evals**, done before production, where teams experiment, test behavior and build confidence; and **observability**, once the agent faces real users, which reinforces the offline hypothesis through continuous monitoring. "Evals and observability are closely related to the same problem": one runs in development, the other in production ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- The "What is Braintrust?" slide pairs three questions with the pillars: "How do you know your AI feature works?" (eval with real data and score the results), "Are bad responses reaching users?" (production monitoring that alerts when quality drops) and "Can your team improve quality without guesswork?" (its "Loop" builds and refines scorers). Header: "Agents fail in unpredictable ways. Evals and observability catch issues before users do." (vendor slide) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

### Why evals matter

- Slide "Why evals are important" (02:22): "LLMs have extreme variability"; "Agents are becoming the norm for interacting with customers"; "You need to be confident with how your agent will perform". The variability that lets LLMs reason across domains is also the risk ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Three risks without evals (03:14): brand (inconsistent behavior), compliance (the agent says or does the wrong thing) and cost and maintenance (systems hard to debug or control). Evals reduce that uncertainty before launch ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]). The same three risks appear in [[Phil Hetzel]]'s Braintrust talk as reputational, systems and compliance risk ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

### The tip of the iceberg

- An eval system at its simplest has three parts (04:24): a way to execute the agent against test inputs (slide: "Agent/prompt/model executor"), a way to view outputs or scores ("UI to see outputs"), and a set of input examples. An input example is "whatever information is needed to start the agent run": a prompt, a request or context ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Below the waterline (05:16): supporting teams eventually need better datasets, scoring systems, review processes, debugging tools, and a way to connect pre-production testing with production behavior ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Why it gets complicated (05:54): LLMs are not deterministic; agent quality is "a multi-persona problem", with PMs "who used to build PRDs" now running evals and subject matter experts (SMEs) holding the domain knowledge; and evals are one part of a continuing workflow. "Gone are the days where you build once with unit tests and regression tests"; evals let you keep hill-climbing on one target, agent quality ([06:20](https://www.youtube.com/watch?v=mUQoVz7THu0&t=380s)) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-05-16.jpg]]

### The improvement loop

- The "North Star for many teams" (06:56): observe failure modes in production along dimensions you define, turn them into test cases, iterate offline to improve quality without new regressions, and keep iterating because, "just like in classical ML, drift becomes a real thing": users' behavior and the way you build agents both change ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- The hand-drawn slide's six steps: develop changes to agents based on production behavior → perform evals to measure improvement → deploy one or more agent configurations that passed evals → observe production traffic → measure technical and functional performance → cluster "unknown-unknown" behaviors to triage engineering time. Steps marked with an asterisk are "great places for human review": the evals and the performance measurement ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]). See [[Self-Improvement Loop]].

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-07-38.jpg]]

### Four stages of an eval platform

Niazmandi describes the stages Braintrust sees teams go through; the first three are what a team can build itself, the fourth is where it becomes a systems problem ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]):

| Stage (chapter) | What it is | The good | The bad |
|---|---|---|---|
| 1 Spreadsheets (07:39) | A for loop over input examples that runs the agent; results logged to a sheet | Accessibility and time; "basically zero barrier to entry" | Only documenting; no true experimentation or analysis over time; manual analytics; human scoring hard; weak collaboration; domain experts "boxed out" |
| 2 Custom ("vibe-coded") UI (09:00) | Slide: "A for loop", "A nice UI", "More durable persistence (database)", "Human review"; usually built by a product engineer | "Brings more personas into the fold" (PMs); "UI can be bespoke for your users" | "It still does not encourage experimentation"; "Is more of a reporting tool"; hard to persist data for long-horizon analytics |
| 3 Experiments for everyone (09:50) | "Dynamic experimentation"; "Adjust both prompts and other parameters": non-technical users change the system prompt, model or parameters and compare side by side | "Your subject matter experts can impact agents" | "What's happening in production?" "What steps is my agent taking?" Test cases remain a curated offline set |
| 4 Connecting production (10:21) | Slide "Building the (right) system": "A system specific for agent traces", "Multi-persona workflows" | "Measure agent quality at scale"; "Near real time feedback on application"; "'Headless' use cases" | The "so what" problem |

Stage 1 is "a good first step" and "there's no shame in that" (03:51); spreadsheets are "a great starting place but difficult to evolve" (08:48) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-09-50.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-10-54.jpg]]

### The flywheel: connecting observability and evals

- After shipping, without production data "I'm operating in the blind": no idea what steps the agent takes or when failures happen live (10:28) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- The flywheel (10:55): observe (log every input, output and step of the trace), analyze (define the dimensions of failure and success "because you know the outcomes"), turn the poor interactions into offline evals, iterate without new regressions, ship and hill-climb. The slide is the same Observe → Analyze → Eval → Improve diagram, with the same "With Braintrust" box (one platform for both pillars, production traces become eval datasets, quality improves with every deployment, debugging is proactive and data-driven; vendor claims), that [[Phil Hetzel]] showed at AI Engineer Europe 2026 ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-11-38.jpg]]

### Why agent traces are a novel data problem

- Once a team owns the flywheel it must maintain it, which is easy at POC or demo scale but not later (11:49): "agent traces are nasty". They are semi-structured JSON, and some teams log "a movie's worth of data in each interaction, hundreds of megabytes"; "your typical cloud data warehouses kind of collapse under this type of volume and load" ([12:20](https://www.youtube.com/watch?v=mUQoVz7THu0&t=740s)) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Two workloads on the same data (12:32): real-time queries on production traces as they land, to see why users are having poor experiences and fix it fast; and long-running queries, for example for fine-tuning or for humans aligning judges by annotating their outcomes ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Braintrust's own earlier architecture (slide "Example: How Braintrust used to operate", "Before Brainstore"): incoming traces went to both Postgres and an open-source warehouse, queried through BTQL, with DuckDB in the browser. BTQL is "an abstraction layer" built so people have an interface to query that data, itself "another form of complexity" (13:19) (vendor description) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]). The description links the BTQL reference at https://www.braintrust.dev/docs/reference/sql.

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-30.jpg]]

- Slide "Why this is a novel problem" (13:44), traditional observability against AI traces ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]):

| Dimension | Traditional | AI |
|---|---|---|
| Ingest | Steady, deterministic events; smaller payloads; easier coordination | Up to 100k spans/sec; continuous writes; writes without coordination |
| Payload size | 1-5 KB spans; 10-100 KB traces; at p90, KB → MB | 50 KB spans; 10 MB traces; at p90, MB → GB |
| Data shape | Strict structure; flat and shallow; micro-fields (<1 MB) | Semi-structured; deeply nested; large fields (1 MB+) |
| Read pattern | Aggregate high-volume trends; real-time triggers; static dashboarding | Inspect a huge single trace; iterate across many runs; interactive filtering and querying |

- The slide's conclusion: "Individually these are not new, but agent traces uniquely co-locate them into the same problem." Hence "building an eval platform truly becomes a systems problem", not a UI or UX problem (13:31) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-13-44.jpg]]

### Agents as first-class users of the eval platform

- The right system serves AI engineers, PMs and SMEs, and recently agents (14:39): in a "headless" experience you tell your coding agent "Find me all traces in the last 24 hours where the user had a poor experience. Run the evals for me." Because coding agents can reach the infrastructure and the codebase, "they become the mechanism to run the evals and log those results" ([14:39](https://www.youtube.com/watch?v=mUQoVz7THu0&t=879s)) ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- The slide's terminal shows Claude Code loading a `bt-eval-workflow` skill on the prompt "Can you improve my agent by running some evals?" ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- The "so what" problem (15:16): everything so far needs the engineer and PM deeply involved, which "could be laborious at times" ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-14-28.jpg]]

### What an eval platform must do at scale

- Slide "Looking forward": "Once able to operate at scale, your evals platform must: deliver insights about the unknown-unknowns of your agents; be easy to onboard onto: for humans and for agents; non-functional requirements (RBAC, data masking); perform observability by default through an integrated gateway" ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Vendor claim (15:54): because traces are logged into Braintrust, it can "run inference on them" and surface unknown unknowns automatically, such as an agent failing silently or users frustrated enough to repeat the same request. The screenshot shows a topic view clustering a customer-service agent's traces (credit balance 17.9%, failed payment verification 13.3%, refund requests 13.3%, and so on). No method or accuracy figure is given ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).
- Further work he names but does not cover (16:20): the underlying database, RBAC for controls and permissions, and data masking, each proving it is "a systems problem" ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]).

![[raw/assets/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint/00-15-40.jpg]]

### Agents iterate, humans decide

- The improvement loop is moving from humans to coding agents that change the application iteratively and suggest improvements (16:43); "the human's responsibility is to review the outcome": compare the iterations the agent ran and decide which version to ship ([[raw/evals/ai-engineer/2026-10-06-why-building-an-eval-platform-is-harder-than-it-looks-braint]]). See [[Human-in-the-Loop]].

## Entities

- [[Hossein Niazmandi]]: speaker; leads solution engineering for the West at Braintrust; formerly Salesforce and Databricks.
- [[Braintrust]]: his employer; the BTQL query layer, the "Before Brainstore" architecture and automatic topic insights are its product claims.
- Passing mentions: Claude Code (the coding agent on the headless-evals slide), Salesforce, Databricks, Postgres, DuckDB, ChatGPT ("the ChatGPT boom"), Microsoft (event presenter on the slides), and "Jess", whose session earlier in the room he refers to (Inference: [[Jess Wang]]).

## Concepts

- [[Evaluation Engineering]]: evals as continuous hill-climbing; the four platform stages and the requirements at scale.
- [[Agent Observability]]: the second pillar; why agent traces break traditional observability stores.
- [[Eval Datasets]]: input examples as the third part of any eval system; production failures turned into test cases.
- [[Self-Improvement Loop]]: the improvement loop and flywheel; coding agents running the evals, humans choosing what ships.
- [[Human-in-the-Loop]]: the asterisked human-review steps; humans reviewing agent-run iterations.

## Notable Quotes

- "Gone are the days where you build once with unit tests and regression tests, you ship to production, and you don't think about it." (06:20)
- "Agent traces are nasty." (11:49)
- "Individually these are not new, but agent traces uniquely co-locate them into the same problem." (slide, 13:44)
- "It's not necessarily that it's just a UI or UX problem, but building an eval platform truly becomes a systems problem." (13:31)
- "Ultimately, the human's responsibility is to review the outcome." (16:43)

## Transcript Corrections

- 00:01 "Hussein" → "Hossein" (slide, description)
- 00:42 "Jess" → Jess Wang (Inference: context; Wang gave a Braintrust eval talk at the same World's Fair, [[2026-10-05 Agentic Search vs Vector Search for Coding Agents]])
- 07:39 "four loop" → "for loop" (slide "A for loop", context)
- 12:32 "Brain Trust", 15:16 and 15:54 "BrainTrust" → "Braintrust" (slide, VOCABULARY.md)
- 13:44 "chat GPT" → "ChatGPT" (VOCABULARY.md)
- 16:20 "our back" → "RBAC" (slide "Non-functional requirements (RBAC, data masking)")

## Open Questions

- Trace size, speech against slide: he says some teams log "hundreds of megabytes" per interaction (11:49, 13:44), while the slide gives 10 MB traces and p90 "MB → GB". Inference: the slide gives typical values, the speech the extreme; neither cites a measurement.
- "Before Brainstore": the slide names the old architecture but the talk never says what Brainstore is or what replaced Postgres and the warehouse. Inference: Braintrust's own trace store; check a primary source. [[Langfuse]] reports a parallel move from Postgres to ClickHouse at scale ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- Automatic unknown-unknowns: the topic clustering is shown as a screenshot with no method, accuracy or human check, while other sources in the wiki have humans read traces first. See [[Agent Observability#Open Questions]].
- Build or buy: the talk argues the fourth stage is too hard to build, but it is a vendor making the case for its product, and it gives no cost, team size or time figure for building one. Langfuse, an open-source platform teams can self-host, is the obvious counter-case ([[2026-10-18 Evals for High-Stakes AI Agents]]).
- Stages or levels? These four platform stages (spreadsheet, custom UI, experiments, production) and [[Phil Hetzel]]'s four eval-maturity levels ([[2026-05-27 The Maturity Phases of Running Evals]]) come from the same company and share the flywheel slide but count different things: tooling against method. Inference: they are complementary; neither talk maps one onto the other.
- What the "so what" problem means beyond human labor is left implicit; the slide lists it as the only downside of the stage-4 system.
