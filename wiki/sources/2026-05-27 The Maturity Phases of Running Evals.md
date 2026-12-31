---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-01-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-05-58.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-08-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-09-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-15-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-16-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-18-14.jpg]]"]
related: ["[[Phil Hetzel]]", "[[Braintrust]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Data Flywheel]]", "[[Agent Sandboxing]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[2026-10-06 Why Building an Eval Platform Is Harder Than It Looks]]", "[[User Simulation]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, talk]
aliases: [The Maturity Phases of Running Evals, Phil Hetzel Braintrust Eval Maturity, Eval Maturity Levels]
---

An 18-minute talk by [[Phil Hetzel]] (head of solution engineering, [[Braintrust]]) at AI Engineer Europe 2026, posted 27 May 2026. Evals are not unit tests: enumerate the failure modes you know, cover those, and ship; then grow through four maturity levels, from documented vibe checks to LLM judges built from human justifications, to agents whose tool calls touch external systems, to advanced techniques that capture or replay external system state ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]). Video: https://www.youtube.com/watch?v=FB-MLPhL9Ms

Hetzel says he keeps to "eval theory" rather than the platform (06:33); the few Braintrust screenshots (annotation view, playground) are left out here except one that shows the justification field. The speaker's background and the closing booth invitations are also left out.

## Key Points

### Grounding: what evals are for

- Evals exist "wholly in service to agent quality" (slide, 03:37): defence against reputational risk (an agent unkind or unhelpful to a customer), systems risk (an agent costing too much money) and compliance or legal risk, and offence, knowing with each tweak whether and how much the agent improved (04:05) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Evals are not unit tests (04:24): unit tests are exhaustive; evals start from the agent's known failure modes, which you or a subject matter expert name, and target those specifically. Trying to eval everything that could go wrong is "infinite": "you would spend all of your time writing tests and none of your time shipping" ([04:51](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=291s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- The slide's answer: "No, evals are rerunning production on known inputs" ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Eval results need not be perfect ("No, and it'd be surprising if they were"): LLM-as-judge scores will not hit 100%, and "as long as you're trending in the right directions" that is fine, because results can be directional (05:19) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- What to eval: "Start here: how would a human judge quality?" (slide) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- An eval has three parts (slide, 05:19): a **task** (the agent or prompt under test), **data** ("an array of inputs that would initiate an agent invocation") and **scorers** ("the functions that judge the result and execution of a Task") ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-05-58.jpg]]

### Four maturity levels

Hetzel sees Braintrust customers move through four levels, "probably more of a continuum than ... very discrete"; teams reach them as their agents grow more complex, because more complexity means more failure modes to account for (05:59) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]):

| Level (chapter) | Task | Data | Scorers |
|---|---|---|---|
| 0 Just get started | "Probably something simple, a prompt or workflow" | "A short human generated or synthesized dataset" | A human: "Is this good or bad?", with a written justification |
| 1 Measuring to manage | Agent | Production or UAT traces | LLM judges and code checks built from the failure modes the justifications reveal |
| 2 Accounting for complexity | "An agent" with context-gathering and CRUD tool calls to external systems | "Input examples from production traces" (input, expected) | "Built from failure modes, LLM as judge or deterministic code", automated and human, over the whole trace |
| 3 Advanced techniques | Task "running in sandbox" against mock APIs and timestamped queries | Production traces carrying the application state | Scorers |

Levels 0 and 2 follow the slide diagrams; levels 1 and 3 are from the speech and the 16:42 diagram ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

### Level 0: vibe checks, documented

- "It's not wrong to just get started with vibes" (06:57): vibe checking "is a very nasty phrase here at this conference", but it beats nothing and every team starts there ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Document while you vibe-check: run the agent over maybe 10 example inputs and have a human (the builder or, better, a subject matter expert who knows what a quality response looks like) give a thumbs up or down and, "more importantly", a justification for that choice (07:32) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Why: the justifications pull domain knowledge "out of that human annotator's head" so it can later be scaled through LLM-as-judge; the slide says "These will eventually become your scorers" ([08:04](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=484s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-08-52.jpg]]

- Do not hand annotators a generic annotation tool; build a view specific to how they expect the agent's traces to look, which encourages them to judge appropriately (09:16). Braintrust lets users "live code" their own annotation views (vendor description); the screenshot shows a customer-service trace with thumbs buttons and an "Add a short justification for your rating" field ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-09-42.jpg]]

### Level 1: measuring to manage

- Run the collected justifications through a coding agent ("[Cursor], [Claude Code] or [Codex]") to derive the failure modes behind the thumbs-downs (09:43); then you "know and understand the failure modes of your agent" ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Scale that knowledge so a few experts are not the bottleneck (10:11): LLM-as-judge, "very effective", but "just because you put a robe and a cloak on an LLM, that doesn't make it inherently more trustworthy"; evaluate the judges' outputs too, never trust them blindly ([10:37](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=637s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Objective failure modes can be checked in code: fail the eval on too many tool calls or too many tokens (11:04) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- "Most important point": gather production traces, or at least UAT-level traces, into the eval dataset; "don't think about evals as running tests. Think about evals like rerunning production" ([11:34](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=694s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

### The flywheel: connecting observability and evals

- Braintrust's internal name for it (12:02): capture agent traces in production, understand what is going wrong through a human or automated tooling, bring those examples back to an offline experimentation environment, rerun production through an eval, and use the result to choose the next improvement; this is evals "playing offense" ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- The slide's four steps: **Observe** ("Log every input, output, trace, and failure") → **Analyze** ("Find patterns. What's breaking? From whom? Why?") → **Evaluate** ("Turn failure patterns into new eval cases") → **Improve** ("Hillclimb, Ship, Repeat"). A "With Braintrust" box claims one platform for both pillars, production traces becoming eval datasets, quality improving with every deployment and proactive, data-driven debugging (vendor claims) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Braintrust treats evals (confidence before production) and observability (staying confident in production) as "very much the same problem" from a systems view (02:20) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-02.jpg]]

### Level 2: accounting for complexity

- Two kinds of tool calls (12:54): **context-gathering** tools that fetch data and inject it into the LLM, and **CRUD** tools that create, read, update or delete data in a database or external system. Both carry much of an agent's quality, and both add ways to fail ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Evaluate the whole trace, not only the final output (13:21): capture large traces, inspect every step, and target evals at individual tool or MCP calls. The slide: "Start broad and then go narrow as needed"; "You'll need the entire trace to perform these evals" ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Two problems offline (14:25): it is hard to represent the state the external systems were in when the eval input was created, and you cannot let the agent perform the C, U and D of CRUD during an eval without overwriting production data. "It's not completely solved right now" (14:53) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-12-54.jpg]]

### Level 3: representing external system state

- The problem slide (15:16): "complex agents are interacting with systems that are dynamically changing. How to represent external system state?" Mock-level APIs can approximate a production environment (15:01) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- State in the trace: agent traces "can be arbitrarily large", unlike application tracing, so you can put the external systems' state at the time into the trace and inject it into the task under eval, instead of building separate test infrastructure ([15:16](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=916s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Timestamp queries: against systems that support them, query as of the time the input was added to the dataset, for example a version query to a vector database, so the eval sees the state the original task saw (16:12). He calls both techniques "more complex" and "emerging" ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- The diagram: production traces plus application state become potential eval cases, pass an optional human annotation and become eval cases; the task runs in a sandbox with "Mock API CRUD calls pointing back to app state" and, "if possible, a timestamped query to a data store", then scorers grade it ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]). See [[Agent Sandboxing]].

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-16-42.jpg]]

### What's next

- Topic modeling at scale over production traces to uncover failure modes automatically; combining a coding agent (Claude Code in the speech) with the eval platform's CLI to iterate on the agent from eval results; and simulation, a simulated user agent talking to the agent under evaluation (slide only) (16:46) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

![[raw/assets/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust/00-18-14.jpg]]

### Q&A: deterministic graders or LLM judges?

- Asked whether to favour deterministic graders (17:11), Hetzel would "embrace LLM as judge", because "some things are subjective", and run many evals on the judge so it aligns with what a human would decide: "You would eval the eval" ([17:45](https://www.youtube.com/watch?v=FB-MLPhL9Ms&t=1065s)) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).
- Judges are easier to evaluate than agents because their outputs are discrete, so you can build a ground-truth dataset for them ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]).

## Entities

- [[Phil Hetzel]]: speaker; head of solution engineering at Braintrust, formerly KPMG and Slalom (led Slalom's global Databricks business unit).
- [[Braintrust]]: his employer, "an agent quality company" covering evals and observability.
- Passing mentions: Cursor, Claude Code and Codex (coding agents to mine justifications), MCP calls, Slalom, KPMG, Databricks.

## Concepts

- [[Evaluation Engineering]]: the four maturity levels; evals as rerunning production, not unit tests.
- [[Error Analysis]]: human thumbs plus justifications, mined by a coding agent for failure modes.
- [[LLM-as-Judge]]: judges built from expert justifications, themselves evaluated against human ground truth.
- [[Eval Datasets]]: production and UAT traces as eval data; state captured into the trace.
- [[Agent Observability]]: whole-trace evals for tool-using agents; arbitrarily large traces as state carriers.
- [[Self-Improvement Loop]]: the observe-analyze-evaluate-improve flywheel. [[Data Flywheel]] names a different loop.
- [[Agent Sandboxing]]: tasks run in a sandbox against mock CRUD APIs during evals.

## Notable Quotes

- "You would spend all of your time writing tests and none of your time shipping." (04:51)
- "Don't think about evals as running tests. Think about evals like rerunning production." (11:34)
- "Just because you put a robe and a cloak on an LLM, that doesn't make it inherently more trustworthy." (10:37)
- "You would eval the eval." (17:45)

## Transcript Corrections

- 01:12, 01:40, 02:07 "BrainTrust" → "Braintrust" (slide, VOCABULARY.md)
- 08:04, 08:52 "LMS judge" → "LLM-as-judge" (VOCABULARY.md, context)
- 09:43 "human greater" → "human grader" (context)
- 09:43 "cursor cloud code or or codex" → "Cursor, Claude Code or Codex" (VOCABULARY.md)
- 10:37 "LLMs judge" → "LLM-as-judge" (VOCABULARY.md)
- 16:46 "cloud code" → "Claude Code" (VOCABULARY.md)
- 16:46 "the eval provider CLI" kept; the slide says "your eval platform's CLI" (slide)

## Open Questions

- Embrace judges or prefer code? Hetzel would "embrace LLM as judge" for subjective qualities and keeps code checks for objective ones (tool-call and token counts) ([[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]); Husain and Shankar use a judge only when code assertions cannot test the condition ([[2026-09-18 AI Evals FAQ]]), and [[Doneyli De Jesus]] warns against relying "100% just on LLM as a judge" ([[2026-10-18 Evals for High-Stakes AI Agents]]). The positions may differ mainly in emphasis.
- "Directional" results: Hetzel accepts imperfect, trending scores; the wiki's research notes warn that small suites cannot separate close versions without error bars ([[2026-11-30 Evaluation Engineering Research]]). He gives no sample size for when a trend counts.
- Slide numbering: the 16:42 diagram is titled "Level 1 - Advanced evals" but sits in the chapter "Level 3: Advanced techniques", and the 09:42 screenshot slide is titled "Level 0" while spoken during level 1. This page follows the chapters. Inference: a slide-title slip.
- Capturing state into traces and timestamp queries are described, not measured; he says the problem is "not completely solved". How large traces get, and which data stores support as-of queries, is not said.
- Topic modeling over production traces is offered as a booth conversation, with no method shown.
- The Q&A questioner speaks of "our sphere" without naming it, so the field whose norm favours deterministic graders is unknown.
