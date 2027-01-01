---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-05-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-11-30.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-14-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-18-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-18-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-20-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-22-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-27-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-31-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-34-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-37-40.jpg]]"]
related: ["[[Arize AI]]", "[[Arize Phoenix]]", "[[Self-Improvement Loop]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Human-in-the-Loop]]", "[[Automatic Prompt Optimization]]", "[[Continual Learning]]", "[[TypeSafe AI]]", "[[Laurie Voss]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[Harbor]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-as-judge, self-improvement, workshop]
aliases: [Agents That Self Improve While You Sleep, Fuad Ali Arize Workshop, Arize Signal Workshop]
---

A 53-minute workshop by Fuad Ali, product manager at [[Arize AI]], at AI Engineer New York (12 October 2026, Turing Room; posted 26 October 2026) on building a self-improvement loop for agents: trace everything, let an always-on agent (Arize's Signal) read the traces on a schedule and file deduplicated issues, turn failures into a growing regression dataset and an eval, have a coding agent draft the fix, prove it with an experiment on the failure cases plus controls, and keep people at the highest-leverage points ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). Video: https://www.youtube.com/watch?v=UGuNt2_Oz8s

This is a vendor workshop on a toy-shopping agent ("Wonder Toys") with a planted bug. The loop's steps, the dataset columns, the human checkpoints and the cost advice carry over to any stack; Signal, Alyx and the managed-agent features are vendor-reported, and the setup and UI click-through are left out here.

## Key Points

### The missing three boxes

- Slide "Most teams have the traces, maybe some evals, and none of the rest" (05:42): traces (usually there), evals (some), and three missing: "Someone reading the traces", "Failures saved as tests", "Proof a fix broke nothing". "An agent that improves itself is a loop. Today we build the missing three and connect them." A show of hands in the room: many had tracing, many had evals, a couple had the last three ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Nobody reads all the traces of internal coding agents or of a chatbot serving millions of customers, so reading them is the job to hand to an agent (06:39) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-05-42.jpg]]

- The loop (07:50): trace → Signal reads the traces → a dataset from the failures → a proposed eval → an automatic fix → an experiment that proves the fix → a person reviews and merges → back into the loop. Each step adds context as the agent moves into new use cases ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### Step 1: a trace a reviewer agent can read

- Slide "A trace that a reviewer agent can read" (11:30): a root agent span with the user input and the final answer; a session ID that groups turns into one conversation; a span per tool call with arguments and results; model calls with prompts and token counts. Arize's AX CLI and skills let a coding agent add the instrumentation; auto-instrumenters for major providers and frameworks are open source (09:48) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-11-30.jpg]]

### Step 2: an always-on agent reads the traces and files issues

- Signal (12:15, vendor description) reads a project's traces on a schedule (every 6 hours by default, from every 3 hours to monthly), clusters what it finds and files one issue per problem "the way a reviewer would", deduplicated, so resolved or ignored issues are not filed again and a fixed issue reopens if it comes back (18:34). Plan limits on the slide: Free 10 issues a month, Pro 25, Enterprise unlimited ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- An issue carries an overview "in plain words", evidence (links to the traces), a proposed fix ("where in the agent to look"), matches (how many traces hit it) and next steps (create an evaluator, add to a dataset, open a PR). Slide footer: "Your first checkpoint. Open the evidence traces and confirm the issue is real before it becomes a test." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]])

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-18-34.jpg]]

- The demo issue (13:40, vendor-reported): "Agent makes redundant search retries, causing 3 sequential LLM calls and 14–17s latency". Connected to the GitHub repo, the agent worked for 6 minutes and found the root cause in code: categories are stored as lowercase hyphenated slugs, but the LLM passes title-case names with spaces, so a filtered search returns nothing and the agent falls back to searching every product ([15:21](https://www.youtube.com/watch?v=UGuNt2_Oz8s&t=921s)). Signal also caught an unplanned issue, orphan spans from his own instrumentation mistake (25:00) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-14-56.jpg]]

- Beyond the built-in templates (Signal; a cost agent that flags "expensive models doing cheap work" and quantifies savings), custom agents get a config, a project, a task and skills: GitHub, a third-party RBAC system to check that tool calls stay inside permission boundaries, Datadog for metrics, logs and APM traces around an alert. They run on a schedule or off an alert ("latency spike above 10 seconds") in Arize-managed sandboxes or a bring-your-own sandbox (Modal, Daytona, E2B) and harness (Codex, Cursor, Claude Code, OpenCode) (16:34–17:57, vendor description). On data sources: connect only what triage needs, scoped, "because more isn't always better" (50:20) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### Step 3: the failure becomes a dataset ("living fixtures")

- Slide "The failure becomes a dataset" (18:54): from the issue, "Add to dataset", each evidence trace becomes one example; add columns that say what should have happened; "Add passing examples too, so the experiment can catch what the fix breaks"; optionally an auto-add task keeps adding matching spans as they arrive. Columns worth adding: `input`, `expected_tool`, `forbidden_behavior`, `failure_mode`, `source_trace_id`; from a terminal `ax datasets append DATASET_ID --json '[{...}]'` ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Ali calls these "living fixtures": unlike test cases defined once before shipping, they grow as new use cases and failure modes appear in production, so "you're not beholden to one definition at one time of what has failed" (19:20). Adding to the dataset is left manual on purpose: a person judges whether a finding is good enough for the fixture (23:52) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-18-54.jpg]]

### Step 4: write the eval from the finding

- Four kinds of judge, with cost (slide, 20:52): code check (fields and values; exact rules such as a filter applied or a tool called; "next to nothing"), LLM judge (one span's input and output; the quality of one answer; one model call per record), agent-as-a-judge (the whole span tree; multi-step behaviour and wrong paths; highest, it reads the trace), and "Jev-as-a-Judge", a decision model (typed yes, no, choice or score; always-on checks on every trace; $0.045 per 1,000). Slide note: "Same benchmark: a frontier LLM judge cost about $14.30 per 1,000. Jev is experimental", citing arize.com/blog/decision-model-benchmark ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). Spoken: agent-as-a-judge suits goals where "you're not actually sure what you're evaluating", since the agent picks its own rails and scores; decision models have been around "a month-ish" and [[Laurie Voss]] has published benchmarks of them (22:17). See [[LLM-as-Judge]].
- The same slide contrasts a judge "guessed up front", "Was the answer helpful?", which "scores everything a little" and lets the planted bug pass "because the answer sounds helpful", with one "from the finding", "Did every product returned respect the limit the user gave?": "One question, tied to a failure you have seen. Easy to check, easy to trust." Then run it on the dataset: "It should fail the bad rows and pass the controls." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]])

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-20-52.jpg]]

- In the demo, "Create evaluator" on the issue opens Alyx, Arize's in-product agent, which drafts the judge from the evidence traces (25:18): inspect the full trajectory including tool calls and return "redundant retry" when search products is called more than once, with score and label written onto the trace. The eval then runs on incoming traces, can be graphed, alerted on and costed; once the case is covered by a development-time regression check, the production eval can be retired to save tokens (26:09) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### Step 5: hand the issue to a coding agent

- Slide "Hand the issue to a coding agent" (22:56): on any plan, copy the issue into Claude Code or Cursor, whose arize-trace skill pulls the evidence traces itself; on Enterprise with a repo attached, a managed agent writes the patch from the issue and its example traces and opens a PR; from a terminal `ax traces export PROJECT --filter "..." --output-dir .arize-tmp-traces`. "Second checkpoint. A person reviews and merges. Signal never ships a change on its own." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]])
- Trace data plus eval results are "really rich context for a coding agent" (22:56); the PR description lists the failing traces (five in the demo) so a reviewer can check them (36:40) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-22-56.jpg]]

### Step 6: prove the fix, and prove nothing else broke

- The experiment answers whether the fix is real, not "slop code that the agent produced" for "an issue that didn't actually exist" (27:04). Slide: same dataset and same evals, before and after, on the rows Signal found and on control rows; `ax experiments run --name fix-v2 --dataset DATASET --task task.py`. The slide cites Sofia Jakovcevic's example, "0.89 → 0.72: Task completion after a fix that raised action safety. The average looked fine." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]) ([[2026-10-24 Your Agent Fix Just Broke Something Else]])
- In the demo the "category enum fix" experiment scored 88.9%, which he judged good enough to ship; the threshold is "up to you to define" (28:27). The agent can replay the failure cases through the v2 agent via the CLI, re-measure latency and tool retries, and check that "three other evals that you don't want to fail on" did not regress, so in the morning you have a PR plus validation results (29:19) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Annotating an experiment output you disagree with becomes context for the next run (29:46). The experiment can go into CI/CD, with care for cost: running the agent is expensive, and an LLM judge's model choice and sampling rate decide whether validating every push balloons spend (30:27) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Open problem for experiments (35:18): how many dependencies the agent needs to run; mock the database, stub tools, or run the whole thing in a Docker image, and whether that can be done safely. The demo agent has none (it spins up its own DB), which he calls the simple case ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-27-04.jpg]]

### What runs on its own, and what waits for you

- Slide "What keeps running when nobody is watching" (31:12). Runs on its own: the eval scores every new trace; an auto-add task keeps adding new failures to the dataset; Signal re-runs every 6 hours and reopens a fixed issue if it comes back; a weekly Signal digest. Waits for you: confirming a new issue is real; writing down what the right answer looks like; merging the fix; promoting the new version. "The loop runs on its own. The decisions stay with you." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]])
- "You can't just trust every single issue that comes out of this agent ... use it as a starting point" (31:50). Human value sits in validating the fix and reading the PR (mandatory in high-stakes domains such as finance), curating the dataset, and eval design, "imparting your taste of what is good onto the agent"; auto-merging PRs is left "to your discretion" (23:52–32:16) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[Human-in-the-Loop]].

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-31-12.jpg]]

- Confidence routing (32:53): decision models return an explicit confidence score, so low-confidence results can be auto-routed to an annotation queue. The thresholds are use-case specific ("I wouldn't say that an 80% confidence score is the right threshold for everyone"). Slide example (vendor-reported, from a TypeSafe benchmark post, arize.com/blog/typesafe-jev-llm-judge): in a spam test, sending the 4.6% of cases scored between 0.3 and 0.7 confidence to people left the rest at 99.5% accuracy ([33:28](https://www.youtube.com/watch?v=UGuNt2_Oz8s&t=2008s)) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[TypeSafe AI]].

### Toward a fully automated loop

- Slide "Our vision for the future" (34:14): one click from issue to experiment ("An issue sets up the dataset, the eval and the before-and-after run"); Signal wherever you work (terminal and coding agent, through an API, CLI and skills; Slack); issue to reviewed PR for every team; "Evals that write themselves" (Signal proposes the online evals that watch every new trace); experiments on any agent, "your laptop included". "More of the loop runs itself. The decisions stay with you." ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]])
- Spoken (34:47): the vision is the full loop "with almost zero human involvement until you need to go test something", such as clicking around a UI. Signal also proposes eval health changes: retire an eval that passes "99.999% of the time" to save tokens, or strengthen one in poor health, plus eval alignment so the judge is not "outputting scores that I don't believe in" (36:40) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-34-14.jpg]]

- Takeaways (39:01): reading a ton of data "should definitely be just be done by an agent"; "Just because you can automate something doesn't mean it should be automated, but you should use that automation to really inform the reviewer"; and keep human judgment, eval scores and trace evidence "held together in the same place feeding that context for the next run" ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### Q&A: evaluating qualitative output

- Signal as a product is judged by how often it is right about its PRs (40:16). Quantitative issues (latency, retry count, a casing bug) are easy to codify; qualitative ones are harder, and "the definition of what is good is only emergent from as much signal as you can give it": one example makes an agent overfit (41:45) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Example, Alyx's "filter with AI" feature (42:11): a filter can parse and return results and still be bad. Arize combines session-level behaviour (did the user ask again, were they happy, how many more filters they created) with hand annotations by a PM who knows what to expect, then has a coding agent turn that context into an eval template and treats it as prompt optimization: "how good can I get this eval template on the lowest cost model so I can run this at scale?" (43:05) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[Automatic Prompt Optimization]].
- Where to run evals is an ROI question (43:59): if the agent is right 99.9% of the time but the 0.1% is catastrophic, that is "a very different discussion". Guideline: "whatever you can catch in CICD you should", as non-optional checks rerun on every push or before merge over the fixtures where the eval failed, plus a sampled eval on production traces; evaluating all of production or only development are both extremes (44:35–45:40) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]). See [[Evaluation Engineering]].
- Evaluating the evaluator (46:04): eval runs and Signal's own runs are traced, so another agent (or Signal on Signal) can review them. Proxy metrics for Signal: PR merge rate, session transcripts, whether a session was handed off, whether a dataset or eval was created. Beyond those, returns diminish because there is no ground truth: "You're just vibing with the agent's output and pretending you're increasing shareholder value" (47:37–48:04) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### Q&A: decision models and cost

- What excites him about decision models (48:21): their low latency allows checks at execution time, routing a request while the agent runs instead of grading post hoc; cheaper evals mean more people run evals; small models suggest on-device uses; and confidence scores help multimodal evals (judging a generated image or how a click box was read) by routing uncertain cases to humans faster ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).
- Cost of the loop (50:57): "it depends" on harness, providers and run frequency; Arize shows Signal's own cost next to the agent's so you can ask, for example, whether a shopping agent that cost $8 is worth $20 of self-improvement. No rule such as a fixed share of the agent budget. Levers: how much context and how many skills you give the reviewer agent, eval design, how often evals run and their sampling rate ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

### References (slide, 37:40)

- github.com/Arize-ai/arize-skills; arize.com/docs/ax/observe/signal; arize.com/docs/ax/improve/agent-experiments-overview; related talks the next day: Sofia (Tue 3:20, "your agent fix just broke something else", [[2026-10-24 Your Agent Fix Just Broke Something Else]]) and Fuad (Tue 3:45, "2 years of shipping a production agent", on Alyx) ([[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai/00-37-40.jpg]]

## Entities

- Fuad Ali: speaker, product manager at Arize AI (no page; slide handles in/ahmedfuadali and @tofuadmiral).
- [[Arize AI]]: the vendor; Arize AX, the AX CLI, Signal, managed agents (Agent Studio), Alyx, the arize-skills repository.
- [[Arize Phoenix]]: the Phoenix team's [[Harbor]] integration, presented earlier the same day; that talk is [[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]].
- [[TypeSafe AI]]: maker of Jev, the decision model on the judge slide and in the spam-test confidence example.
- [[Laurie Voss]]: named as having published decision-model benchmarks at Arize.
- Claude Code, Cursor, Codex, OpenCode: harnesses the managed agents can run; Claude Code or Cursor for the copy-the-issue path.
- Datadog, GitHub, Modal, Daytona, E2B: plain mentions.

## Concepts

- [[Self-Improvement Loop]]: the trace → issue → dataset → eval → fix → experiment → human merge loop, with named human checkpoints.
- [[Eval Datasets]]: living fixtures from failure traces, with passing controls and expected-behaviour columns.
- [[LLM-as-Judge]]: the four judge kinds with cost, the from-the-finding judge, confidence routing.
- [[Evaluation Engineering]]: CI vs sampled online evals as an ROI question; eval retirement.
- [[Agent Observability]]: a trace a reviewer agent can read; tracing the evaluators and the reviewer itself.
- [[Human-in-the-Loop]]: checkpoints that stay with people.
- [[Automatic Prompt Optimization]]: optimizing an eval template to run on the cheapest model.
- [[Continual Learning]]: living fixtures as the agent's accumulated record of failures.

## Notable Quotes

- "An agent that improves itself is a loop." (slide, 05:42)
- "Signal never ships a change on its own." (slide, 22:56)
- "One question, tied to a failure you have seen. Easy to check, easy to trust." (slide, 20:52)
- "The loop runs on its own. The decisions stay with you." (slide, 31:12)
- "Just because you can automate something doesn't mean it should be automated, but you should use that automation to really inform the reviewer." (39:01)
- "You're just vibing with the agent's output and pretending you're increasing shareholder value." (48:04)

## Transcript Corrections

- 00:12 "Fouad Ali" → "Fuad Ali" (title, slide "Fuad Ali · Product, Arize")
- 00:12, 03:38, 17:30, 28:04 and throughout "Arise", "Rise", "a Rise", "Arise X" → "Arize", "Arize AX" (description, slides, VOCABULARY.md)
- 00:38 "Lori" → "Laurie" ([[Laurie Voss]]; VOCABULARY.md)
- 04:07 "Claude Coder Chris" → "Claude Code or Cursor" (slide "Optional: Claude Code or Cursor")
- 17:00 "R back" → "RBAC" (context: permissions)
- 17:30 "Cloud Code", "Open Code" → "Claude Code", "OpenCode" (wiki pages, context)
- 17:00, 50:20 "DataDog" → "Datadog" (frame "Datadog: Pull metrics, logs, and APM traces around the alert")
- 15:21 "the element is passing human-readable names" → "the LLM is passing" (Inference: context)
- 22:17 "we Lower actually at Arize has published" → "Laurie actually at Arize has published" (Inference: context, VOCABULARY.md "Lori")
- 25:18, 37:40, 40:44 "Alex" → "Alyx" (slide "Alyx drafts it", VOCABULARY.md)
- 21:24, 30:27 "LM as a judge" → "LLM-as-a-judge" (slide, VOCABULARY.md)
- 32:53, 48:21 "decision one models", "decision law models" → "decision models" (context; the same speaker says "decision models" at 22:17)
- 20:52 slide "Jev-as-a-Judge" and "TypeSafe's spam test" confirm the spelling "Jev" (slide; VOCABULARY.md, [[TypeSafe AI]])
- 27:33, 34:47 "harbor", "Harbors of the world" → "Harbor" (context; eval framework named on the Agent Benchmarks page)
- 46:36 "our MC internal MCP" → "our internal MCP" (Inference: context)
- 48:21 "post talk" → "post hoc" (Inference: context)
- 49:25 "route this to him a lot faster" → "route this to humans" (Inference: context)

## Open Questions

- Signal's accuracy is not given: Ali says Signal is judged internally by how often it is right about its PRs and by proxies such as PR merge rate, but shows no rates. Compare Warp's 13 of 51 and 1 of 43 approved proposals ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Self-Improvement Loop#Open Questions]].
- Single threshold or per-dimension gate? The demo experiment shipped at 88.9% ("pretty good ... ship it"), while the same deck cites Jakovcevic's warning that an average hides a −0.17 drop and her CI gate per dimension ([[2026-10-24 Your Agent Fix Just Broke Something Else]]). He does mention checking three other evals for regression, but no criteria are shown.
- How automated, a fourth Arize voice: the slides keep four human checkpoints ("Signal never ships a change on its own"), the spoken vision is "almost zero human involvement", and Dat Ngo states the goal to "automate you out of this process" ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]). See [[Arize AI#Open Questions]].
- The demo bug was planted and has a deterministic fix; the talk does not show the loop on a qualitative failure, which Ali himself calls the harder case (41:10).
- Jev costs ($0.045 vs $14.30 per 1,000) and the spam test (4.6% routed, 99.5% accuracy on the rest) come from Arize and TypeSafe blog posts shown on slides as faded overlays; the benchmark task and accuracy at that cost are not given in the talk.
- 52:26 "coding agents, which you get a substantious cost for" [?]: probably a subscription or subsidized cost of coding agents, unclear.
