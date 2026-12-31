---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-03-48.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-05-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-05-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-22-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-29-06.jpg]]"]
related: ["[[SallyAnn DeLucia]]", "[[Arize AI]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Error Analysis]]", "[[Multi-Agent Systems]]", "[[LangGraph]]", "[[OpenAI]]", "[[Laurie Voss]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-05-03 Context Is the New Code]]", "[[Automatic Prompt Optimization]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[Dat Ngo]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, workshop]
aliases: [How to Write Your First AI Eval, SallyAnn DeLucia Arize Workshop, Evaluations 101 Arize]
---

A 35-minute hands-on workshop by [[SallyAnn DeLucia]] (head of product, [[Arize AI]]) at AI Engineer New York (12 October 2026, Shannon Room; posted 25 October 2026), deck title "AI Eng NY Evaluations 101". It moves from vibe checks to a first real eval: what an eval is and how it differs from a unit test, seven types of evals, how to read an agent trace, how to turn "good" into concrete pass/fail criteria, and how to build a span-level LLM-as-a-judge from a dataset of traces in Arize's prompt playground, then align it, run it online and track its pass rate ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). Video: https://www.youtube.com/watch?v=gv4w23xYj-0

The workshop runs on Arize's own product (Arize AX), so the method is shown through one vendor's UI; the criteria-writing recipe and judge template carry over to any tool. Setup steps (accounts, API keys, finding the demo project) are left out here.

## Key Points

### Why evals: the vibes problem

- "The vibes problem" (02:06, slide): Monday you change a prompt and it "feels" better; Tuesday you ship it; a week later a use case is broken; next week "nobody can prove why", what got worse or when ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- "What you can't do without evals" (02:46, slide): detect regressions when you change a prompt; compare prompt and model versions objectively; know if a new model is actually better; put a quality gate in CI ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- She calls evals "our primary signal for our agents" (00:31) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

### Is an eval just a unit test?

- No (03:12): a software test has one input and one correct output, and you can read all the logic in the code; an agent's logic cannot be read in advance and "comes out after in the form of traces" ([03:12](https://www.youtube.com/watch?v=gv4w23xYj-0&t=192s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Slide "Software tests vs. AI evals": `assert total(cart) == 42.00` passes ("One input, one correct output"), while for "Plan 3 days in Lisbon under $1,200" a day-by-day itinerary at $1,050 passes, a budget breakdown with no itinerary fails ("no plan") and a great 5-day plan at $1,400 fails ("over budget"). "Many valid outputs. You have to define what 'good' means." ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]])

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-03-48.jpg]]

- "Traces = logs for AI. Evals = tests for AI" (04:08, slide); "the hard pill is you kind of need traces, you need observability to actually do your evals" ([04:08](https://www.youtube.com/watch?v=gv4w23xYj-0&t=248s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-04-08.jpg]]

### Why agents make this harder

- Slide "Why agents make this harder" (04:14): a single LLM call is one span, input to output; an agent is "a tree of agents, tools and model calls", and "errors cascade — and bad answers often look polished". The example trace `TripAgentGraph` (agent, 9.7 s, "3 evals") contains `research_agent` (ChatOpenAI LLM call, `essential_info` and `weather_brief` tools), `local_agent` (`VectorStoreRetriever`, ChatOpenAI, `local_flavor` tool) and `budget_agent` (ChatOpenAI), each with kind, latency and a timeline bar ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- One unit test cannot capture that composition of many LLM calls (04:45) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-05-14.jpg]]

### Types of evals

Slide "Types of evals" (05:36), with a bar showing the first four used in development and all seven in production ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]):

| Type | Slide description | Spoken notes |
|---|---|---|
| LLM-as-a-judge ("Today") | A model grades with your rubric; QA, summarization, relevance; label + explanation | Explanations give the reasoning behind a label, so you need not "take a label at face value" |
| Decision models | Yes/no, choices, scores; fast and cheap; usually no explanation | "Pretty new"; returns a probability and a label; she expects them to be "a huge part of evals in the future" |
| Code / logic | Structured output checks; code runs, regex, validation; ROUGE / BLEU | For deterministic criteria (a word in the output, valid JSON) |
| Annotations | Golden datasets; labels, scores, notes; can be synthetic | Counted as a form of evaluation |
| Agent-as-a-judge | An agent evaluates an agent; handles complex success; can use skills | Newer, "over the last 6 months"; for "super complex" success criteria |
| User feedback | Thumbs up / down; accept / reject | Production only |
| Business metrics | Handoffs to a human; conversations ended early; adoption, CTR | Production only |

- Use the development-stage evals in production too: "you don't want to like put a lot of investment in something you're using in development and just throw it away"; evals "can grow with you over time" (06:55) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- On decision models she says [[OpenAI]] "just last week released their decision model API" and refers to an event "about 2 weeks ago" heard as "the Jevus a Jev storm" [?] (05:36). The wiki has no other source for an OpenAI decision model API ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-05-36.jpg]]

### The scenario: a travel planning agent

- The demo project (10:22, slide) is a travel planning agent that "takes a trip request plus a follow-up from the user, calls tools, and returns a plan". "Good" in product terms: "Answers the follow-up the user actually asked" and "Respects the trip's days and budget". A request has `destination` (Marrakech, Morocco), `duration` (1 week), `budget` ($1500), `travel_style` (authentic) and a `user_input` follow-up ("Explain what etiquette and local customs I need to know.") ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- First exercise: before writing anything, open one or two traces and take inventory: what users ask for, which tools the agent called, what it answered, and "was this an answer that you would share?" (10:48) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). Inference: this is a light version of [[Error Analysis]].
- Slide "How would you measure success for this agent?" (13:42): "What would a user call a good answer?", "What would stop you shipping it?", "Where in the trace would you look?"; think as the product person, engineer or any real stakeholder ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-10-22.jpg]]

### How to read a trace

- A trace is "a collection of all the steps an agent took to answer a user's question" (14:09). The root span sits at the top, technically `parent ID = null`, and usually holds the input and final output; every other span is "a unit of work" ([14:20](https://www.youtube.com/watch?v=gv4w23xYj-0&t=860s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Span kinds have their own icons: agent spans, tool spans (fetch external data such as weather, sights, etiquette), LLM spans (inputs and outputs of each model call, for example a "concise travel assistant" system prompt summarizing tool output), retriever spans (15:10) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). The demo agent is a multi-agent system, with sub-agents doing tasks on behalf of the larger agent (14:46). See [[Multi-Agent Systems]].
- Two LLM spans around one tool (16:28–17:34): the first LLM call chose the tool, the second received the tool's data and summarized it; "sometimes you have to go down the trace to come back up" ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Who decides? It depends on architecture: a supervisor or orchestrating agent that plans for sub-agents, or an LLM with a set of tools going step by step. The demo is a [[LangGraph]] agent with "a few like modular agents" and no supervisor (17:34–18:02) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Instrumentation: Arize is framework-agnostic, with auto-instrumenters in its OpenInference tracing package; common attributes (such as `input.value` and the input messages sent to the LLM) come out of the box, and manual or hybrid instrumentation adds use-case fields like the trip request (18:02, 23:04) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Instrumenting your own app: an `npx` command on the starter page installs Arize's agent skills, "the best way to do tracing these days. Let your agent figure out how to instrument it, and you can kind of nudge it along" (23:29) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). Inference: the command was heard as "MPX evals"; its exact name is not shown.

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-14-46.jpg]]

### Defining what good means

- First step of any eval: define what good means, with concrete criteria (19:03). Slide "Vague vs. concrete criteria": not "Helpful", "Accurate", "Good response" but "Answers the user's follow-up first", "Matches the requested number of days", "Keeps totals within the stated budget" ([19:18](https://www.youtube.com/watch?v=gv4w23xYj-0&t=1158s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- "Judge one quality per eval" (19:53): decision models and agent-as-a-judge can handle several criteria in one, but for LLM-as-a-judge "there's lots of research that shows that it really only does well with handling one criteria at a time" (no study named). Start with one and add evals over time ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). See [[LLM-as-Judge]].
- Evals are iterative, not "set it and forget": her first evals for Alyx, Arize's in-product agent, were QA correctness, user frustration and safety evals (jailbreak, toxicity); Alyx now runs 32 evals, grown from production data as usage grew ([20:46](https://www.youtube.com/watch?v=gv4w23xYj-0&t=1246s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Generic or specific? A specific eval for your use case is generally better, "but ... an eval is better than no eval at all": Arize's eval hub has out-of-the-box templates (QA correctness, hallucination, session coherence), good for starting and for reuse across an organization, as long as you then align them to your use case and make them more specific (21:13) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). See Open Questions.

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-19-52.jpg]]

### Writing pass/fail criteria

The criteria template, written in pairs (22:06, slide "Write your criteria") ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]):

| Field | Length | Spoken example (24:16) |
|---|---|---|
| Task | One line | User sends a follow-up about their trip |
| Success | One sentence | Answers the follow-up directly using the trip's details |
| Failure | One sentence | Falls back to "a generic budget" [?] |
| Judging | One quality, e.g. relevance | |
| Pass when | Up to 3 bullets | |
| Fail when | Up to 3 bullets | |

- Why bullets and not just the one-liner: the criteria become the judge prompt, so they must be specific enough for an LLM to follow; write them as you would describe success to a coworker or stakeholder (24:47) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Debrief slide (25:14): "What did you cut to make it concrete? Your criteria become your eval prompt." ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]])

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-22-06.jpg]]

### Building a dataset from traces

- Slide "What you're building" (25:18): LLM-as-a-judge, span-level, label + explanation. "Every eval today is span-level. Pick any span": agent span "Did the final response answer the follow-up?" (e.g. `TripAgentGraph`); tool span "Did the tool return what the agent needed?" (e.g. `weather_brief`, `local_flavor`); retriever span "Did retrieval find relevant results?" (e.g. `VectorStoreRetriever`) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Which spans go in the dataset follows from the criterion: to check input against itinerary, save root spans (filter `parent ID = null`, or the default traces view); to check a tool, save that tool's spans (filter by name, e.g. the essential-info tool); select them and add them to a new dataset (25:19–26:18) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). See [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-25-18.jpg]]

### Building and testing the LLM judge

Lab steps (slide "Lab: take a first pass", 27:02 and 32:10): 1 in Traces, filter to the span you're judging; 2 select the spans relevant to your criteria; 3 add them to a new dataset; 4 open a new Playground; 5 Add evaluator → New, write your criteria; 6 load your dataset, map `{input}`/`{output}`, run. Name it `workshop-[name]-[quality]` ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-32-10.jpg]]

- Arize has a prompt playground (for eval prompts or any LLM prompt) and an agent playground (end-to-end agent tests); the judge is built in the prompt playground, from a blank eval or an eval-hub template (27:38–28:10) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Template structure (28:56): first centre the model in its job, then give the data as variables, then paste the pass/fail bullets, then the labelling rule. Her "Output Accuracy v1" template, run on GPT-4.1-mini (frame 00:29:06) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]):

```text
You are evaluating whether an assistant's output accurately captures the details requested or provided in the input.

INPUT:
{input}

OUTPUT:
{output}

Decide whether the OUTPUT contains the correct details based on the INPUT.

Check in particular:
- Destination/location details
- Property type
- Number of people, guests, or travelers
- Dates, duration, or timing when present
- Any other explicit requirements, preferences, or constraints

Mark Correct only when the output is consistent with the input and does not omit or contradict material details. Minor wording differences are acceptable when the meaning remains accurate.

Mark Incorrect if the output has a wrong destination, property type, people count, dates, or another important detail; invents unsupported information; or misses a material requirement.
```

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-29-06.jpg]]

- Variable mapping (29:07): write generic variable names in the template and map them to the exact trace or dataset attributes in the task, so one eval runs on a dataset and on traces that name fields differently without editing the eval ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Params (30:06, frame 00:30:38): labels with scores (correct = 1, incorrect = 0); multi-label is possible (correct, incorrect, partially correct, not applicable) and she uses "partially correct" for Alyx where "somewhat correct" matters; the eval returns exactly one label; an optimization direction (Maximize: is a higher score good?); and explanations on, the reasoning behind each label ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Iterate (31:04): load the dataset, run, read each output and explanation, note where you agree or disagree, adjust the prompt, rerun; then "Save evaluator" to reuse it across projects ([31:30](https://www.youtube.com/watch?v=gv4w23xYj-0&t=1890s)) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-30-38.jpg]]

### Next steps: Alyx, alignment, online evals, Signal

- Optional, after your first pass (32:10, slide "Optional: iterate with Alyx"): Arize's agent Alyx can run the playground, read results, update the prompt and repeat. Slide prompt: "Here's my instruction-following eval for the travel agent. Review it against the explanations on my dataset. Where is the rubric vague or the judge disagreeing with me? Suggest one change and re-run it." "Ask it to sharpen your rubric. You still own the criteria." ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]) See [[Automatic Prompt Optimization]].
- The rest of the loop (32:32): Signal, Arize's managed agent, reads traces, finds issues and can make fixes, consuming eval results as signal ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]). Vendor description; not demonstrated.

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-32-32.jpg]]

- Slide "What good teams do next" (33:02) ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]):
  - **Alignment**: "Label data, re-run the judge, repeat until it agrees with you": annotate the dataset's examples and check the eval matches the human labels.
  - **Online eval**: "Promote the judge to production traffic. Sample — don't grade 100% on day one." In Arize, every incoming trace can be evaluated by all your evals and the results posted back for monitoring.
  - **Monitor**: "Track the pass rate and alert on drops."

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-33-16.jpg]]

- "Every stakeholder evaluates the agent" (33:41, slide): who defines "good" is "Engineering, product, support, domain experts — anyone who owns an outcome" (spoken: also security). "Metrics tell you something broke. Evals tell you which failure mode." Use both ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- Try next (34:11): convert an LLM judge into a decision-judge question and compare their performance ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).
- "Start small" (34:38, slide): 20 traces, 1 dimension, 1 judge, read the explanations, then expand ([[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]).

![[raw/assets/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai/00-34-38.jpg]]

## Entities

- [[SallyAnn DeLucia]]: speaker, head of product at Arize AI.
- [[Arize AI]]: the company; products shown: Arize AX (tracing, datasets, prompt and agent playgrounds, evaluators, eval hub), Alyx (in-product agent), Signal (managed agent), OpenInference (tracing package).
- [[LangGraph]]: framework of the demo travel agent.
- [[OpenAI]]: ChatOpenAI LLM spans in the demo; GPT-4.1-mini as judge model; the claimed decision model API.

## Concepts

- [[Evaluation Engineering]]: the whole method, from vibes to a CI gate.
- [[LLM-as-Judge]]: the judge template, labels, explanations, one quality per eval, alignment.
- [[Agent Observability]]: traces and spans as the precondition for evals; reading a trace tree.
- [[Eval Datasets]]: datasets built from filtered spans; start with 20 traces.
- [[Error Analysis]]: reading traces before writing criteria.
- [[Multi-Agent Systems]]: the demo's sub-agents.
- [[Automatic Prompt Optimization]]: Alyx iterating on the judge prompt.

## Notable Quotes

- "Traces [are the] logs for AI. Evals [are] tests for AI." (04:08, slide wording "Traces= logs for AI / Evals= tests for AI")
- "Errors cascade — and bad answers often look polished." (slide, 04:14)
- "An eval is better than no eval at all." (21:13)
- "Your criteria become your eval prompt." (slide, 25:14)
- "Metrics tell you something broke. Evals tell you which failure mode." (slide, 33:41)
- "Ask it to sharpen your rubric. You still own the criteria." (slide, 32:10)

## Transcript Corrections

- 00:01 "Sally Ann" → "SallyAnn" (description, title)
- 00:01, 20:46, 30:06, 32:10 "Alex" → "Alyx" (slide "Optional: iterate with Alyx"; Arize UI button)
- 00:01 and throughout "Arise", "a rise", "our eyes" → "Arize" (slides, description, VOCABULARY.md)
- 07:29 "app.arise.com" → "app.arize.com" (browser URL in frames)
- 07:55 "AX" → "Arize AX" (slide "Log into Arize AX")
- 06:03, 19:53, 34:11 "Elements of AI Judge", "LM as a judge", "elements as a judge" → "LLM-as-a-judge" (slide, VOCABULARY.md)
- 06:29 "Rouge and Blue scores" → "ROUGE and BLEU scores" (slide)
- 15:10 "adequate things" → "etiquette" (Inference: context; the demo request asks about etiquette and local customs)
- 18:02 "link graph agent" → "LangGraph agent" (VOCABULARY.md, context)
- 18:02 "genetic frameworks" → "agentic frameworks" (VOCABULARY.md "genetic search")
- 18:02 "open inference" → "OpenInference" (context: Arize's tracing package)
- 23:29 "input down value" → "`input.value`" (Inference: the OpenInference attribute name)
- 23:29 "MPX evals" → an `npx` command [?] (VOCABULARY.md "MPX skills"; exact command not shown)
- 31:04 "41 mini" → "GPT-4.1-mini" (frame 00:29:06 model selector)
- 32:32 "signal" → "Signal" (chapter title "Next steps: alignment, online evals, Signal")
- 05:36 "the Jevus a Jev storm" → unclear [?]

## Open Questions

- What is "the Jevus a Jev storm" [?] (05:36), and did OpenAI release a "decision model API" in early October 2026? No other source in the wiki confirms it. [[Will Brown]] also talks about decision models, but as a model in the harness that picks a route or action, trained on human decisions ([[2026-11-02 Your Company Should Train Its Own AI Models]]); DeLucia's decision models are cheap judges that return a label and probability without an explanation. The same name may cover two things.
- Generic templates and ROUGE/BLEU: DeLucia lists ROUGE/BLEU as code evals and recommends out-of-the-box templates (QA correctness, hallucination, coherence) as a start, since "an eval is better than no eval at all" (21:13); Husain and Shankar say generic metrics (helpfulness, coherence, BERTScore, ROUGE) mislead as quality measures and help only to find traces to inspect ([[2026-09-18 AI Evals FAQ]]). Both say custom, specific evals are the goal; they differ on whether a generic one is a useful starting point.
- One quality per judge: DeLucia supports one criterion per LLM judge, citing unnamed research, which agrees with Husain and Shankar and Anthropic's eval guide but not with Anthropic's research system or Bhaumik's combined judge (see [[LLM-as-Judge#Open Questions]]). Her own sample template checks five details (destination, property type, people, dates, other constraints) under one "output accuracy" quality, so where one "quality" ends is a judgment call.
- Binary or multi-label: she allows "partially correct" and "not applicable" labels; Husain and Shankar prefer binary ([[2026-09-18 AI Evals FAQ]]).
- How many aligned labels are enough? "Repeat until it agrees with you" gives no agreement threshold or label count; Husain and Shankar ask for 100+ labeled examples and TPR/TNR on held-out splits ([[2026-09-18 AI Evals FAQ]]).
- "Falls back to a generic budget" [?] (24:16): the failure sentence of her criteria example is garbled; possibly "a generic answer".
- Five types or seven: [[Dat Ngo]]'s April 2026 Arize slide lists five (LLM-as-a-judge, code/logic, annotations, user feedback, business metrics) with development metrics under the first three ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]); this workshop's slide adds decision models and agent-as-a-judge and puts four types under development. Inference: a revision of the same Arize slide, not an independent taxonomy.
