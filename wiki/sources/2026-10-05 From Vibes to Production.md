---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-48-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-04-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-13-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-25-22.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-34-12.jpg]]"]
related: ["[[Laurie Voss]]", "[[Arize AI]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Anthropic]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Automatic Prompt Optimization]]", "[[Reward Hacking]]", "[[Test-Driven Development]]", "[[Agent Benchmarks]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]", "[[2026-05-14 Ship Real Agents]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, workshop]
aliases: [From Vibes to Production, Evaluating and Shipping AI Agents That Work 101, Arize 101 Workshop, Laurie Voss Arize Workshop]
---

A two-hour hands-on workshop by [[Laurie Voss]] (head of developer relations, [[Arize AI]]) at AI Engineer World's Fair 2026 (notebook "AI Engineer World's Fair - Arize 101 Workshop", demo runs dated 28 June 2026; posted 5 October 2026). He builds a two-turn financial analyst agent with the [[Claude Agent SDK]], traces it into Arize AX, reads the traces, and then writes a code eval, two built-in LLM evals and a custom rubric judge. He checks the judge against human labels, turns failures into a dataset, has Claude rewrite the prompts from the judge's explanations, and verifies the change with an experiment. It ends with online evals and coding agents fixing failure themes ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). Video: https://www.youtube.com/watch?v=qZj7sqmidqA

The workshop runs on Arize's own product, so the tooling is one vendor's, and the demo numbers come from 13 runs, with human labels he says he chose at random. The method carries over to other tools: read traces first, write one evaluator per dimension, meta-evaluate the judge, and run controlled experiments. Setup steps (accounts, keys, Wi-Fi, notebook copying) are left out here.

## Key Points

### Vibes, traces and evals

- Mental model (07:31): "Evals are testing for AI and traces are logs for AI." A trace is made of spans in a tree; an LLM call, a tool call and a full agent turn (which contains other spans) are each a span recording input, output, timing, token counts and metadata. "Traces tell you what happened. Evals tell you whether it was any good." ([07:31](https://www.youtube.com/watch?v=qZj7sqmidqA&t=451s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]])

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-08-16.jpg]]

- The vibes problem (09:09): shipping after "running a few queries" is "by far the most popular method"; "three times is not a test suite". Unit tests fail on non-deterministic output, and human review does not scale, does not catch regressions and does not run in CI. A tone fix in the system prompt can start the bot hallucinating product features, and without a faithfulness eval you learn it from a user ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "You can't switch models without evals" (10:42): new models drop every few months; without evals switching means "weeks of manual testing", with evals "you know within hours". He says Descript, Bolt and Anthropic's Claude Code all went from shipping on vibes to building evals (no details given) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Three kinds of graders

Slide "When to use which" (13:40) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]):

| Grader | Slide use | Spoken trade-off |
|---|---|---|
| Code evals | Format, structure, constraints | Milliseconds, free, reproducible; can be brittle because two correct answers may be worded differently |
| LLM judge | Accuracy, relevance, tone, faithfulness | Understands meaning; costs money, is non-deterministic and must be calibrated against humans |
| Human review | Novel failures, calibrating judges | "Gold standard" but slow and expensive; "human annotators miss up to 50% of defects due to fatigue" (no source given) |

- Most real applications combine all three ([13:40](https://www.youtube.com/watch?v=qZj7sqmidqA&t=820s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Why agents are harder

- A ladder of complexity (14:27): a single LLM call, then an agent making a chain of tool calls and decisions where each step raises the odds of going off the rails, then multi-agent handoffs ("Did the triage agent route correctly?"). So you also judge intermediate steps: the right tool, the right arguments, knowing when to stop, not looping ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "Cascading failures" (15:36): "Bad retrieval → bad reasoning → confidently wrong output"; "The user sees a polished response and trusts it"; "This is worse than an obvious failure". Example: a query about Tesla the company finds pages about the inventor, and the agent writes a well-formatted report about him. No step was wrong in isolation, and no unit test would have caught it ([15:38](https://www.youtube.com/watch?v=qZj7sqmidqA&t=938s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-15-36.jpg]]

- The opposite failure (16:03): agents can be right in ways the test did not expect. He retells Anthropic's τ²-bench case: rescheduling an economy flight was meant to be impossible, but the policy let the agent upgrade to first class first, and first-class flights can be rescheduled, so it "failed the test" by solving it ([16:03](https://www.youtube.com/watch?v=qZj7sqmidqA&t=963s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Agent Benchmarks]].

### Capability vs regression evals, and what an eval returns

- Capability evals ask "can my agent do this thing at all?" and should mostly fail, giving "a hill to climb"; once climbed they become regression evals that should pass every time (17:18) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Every eval returns a score (often 0 or 1; binary is easy for LLMs) and a label; LLM judges add an explanation (18:17). The explanation "makes evals into a useful debugging tool and not just a scoreboard", and the same explanation across 50 traces means a systematic problem to fix first ([19:50](https://www.youtube.com/watch?v=qZj7sqmidqA&t=1190s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-19-22.jpg]]

- The loop for the day (20:46): instrument, trace, eval, iterate; "evals are the connective tissue" across define, build, measure, ship, monitor and iterate, and measurement "is where most teams fall down" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Instrumenting the Claude Agent SDK

- "You can't evaluate what you can't observe. So observation comes first." (21:19) Packages: `claude-agent-sdk`, the OpenInference auto-instrumentation package for the Claude Agent SDK, `arize` and `arize-otel`, a Phoenix utility package and `anthropic` ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- "Two lines of code" (25:36): `register(...)` sets up OpenTelemetry pointed at AX with space ID, API key and project name (with `batch=False` in a notebook so spans go out immediately), and `ClaudeAgentSDKInstrumentor().instrument(...)` makes the SDK emit a span for every LLM call and tool call. OpenInference adds LLM attributes (prompt and completion text, token counts, model, tools) on top of OpenTelemetry. Because SDK authors (Claude, OpenAI, LangChain) already emit OpenInference data, the app only names a collector ([25:36](https://www.youtube.com/watch?v=qZj7sqmidqA&t=1536s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-25-36.jpg]]

- Everything done by hand in the workshop can be done by a coding agent with the Arize skills (github.com/Arize-ai/arize-skills, one `npx` install; Claude Code, Cursor, Codex and others); he does it by hand so people are "not just vibing your way to success" ([28:10](https://www.youtube.com/watch?v=qZj7sqmidqA&t=1690s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### The demo agent

- A financial analysis chatbot (28:58): given tickers and a focus, a research turn searches the web, then a write turn compiles a report. The prompts are "deliberately extremely simple" so they cause errors: `RESEARCH_PROMPT = "Research {tickers}. Focus on: {focus}. Use web search to find current financial data, news, and trends."` and `WRITE_PROMPT = "Now write a concise financial report based on your research above."`. Options: `model="claude-haiku-4-5-20251001"` ("capable but it will make mistakes"; fast and cheap), `allowed_tools=["WebSearch"]`, `permission_mode="acceptEdits"` ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-28-58.jpg]]

- The two turns are wrapped in one OpenTelemetry span (`financial_report`, with `input.value` set) because otherwise the SDK sends them as two separate traces (31:21) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- The execution path is "non-deterministic by design": the agent decides how many searches are enough (the Tesla run did four), and a rerun may search for other things and write another report, both possibly good (32:35–33:28) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-33-46.jpg]]

- Test data (36:26): 12 queries plus the first Tesla run, 13 traces in all, covering obvious cases and edge cases: a two-ticker comparison (Apple and Microsoft), the same ticker with two focuses (Amazon profitability vs AWS profitability), Rivian (little public data) and a Coca-Cola dividend-yield query unlike the growth queries ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "Where to get test data" (41:38): before production, synthetic LLM-generated queries; after production, real user queries from traces; "Diversity is critical - vary phrasing, intent, complexity" ("Research Tesla financial performance", "What's going on with Tesla stock", "Yo, is Tesla a buy right now"). A domain expert should review synthetic sets because LLM-generated queries "cluster around obvious phrasings". Include edge cases (non-existent tickers, multi-part questions, jailbreak attempts): perhaps 1% of traffic but "the 1% ... that ends up ... being a PR disaster". "Your test data should look like production data, not what you wish production looked like." ([41:38](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2498s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Eval Datasets]].

### Read traces before writing evals

- "This is error analysis ... Read your traces before you write evals": read a dozen or more end to end, focus on the failures; "the most important practice in this entire workshop". Automating first creates evals that measure "what's easy to measure instead of what actually matters" ([38:54](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2334s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Error Analysis]].
- Requirements first (39:54): a good report references the correct ticker, includes real recent financial data, gives actionable recommendations and separates forward-looking analysis from historical summary. Writing these down "turns vague disappointment into specific testable criteria". The definition of good lives with domain experts (product managers, QA, support), so they should help write evals; he quotes OpenAI that "people management skills are AI skills" ([40:26](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2426s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- What the traces showed (43:01): most runs produced 3,000–7,000-character reports with summaries, valuation tables and buy/hold calls, but 3 of 13 tried to write the report as a markdown file to disk. There is no file system in Colab, so the write failed silently and the output only said the report was saved ("Microsoft cloud segment financial report.md"). Another run looped through endless web searches on Microsoft, and the Rivian report held confident, unverifiable claims about a company with little public data. This was the "catch" in the tool and permission choices: only visible "if you actually read the trace" ([43:32](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2612s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-43-32.jpg]]

- Open and axial coding (45:31), from qualitative research: open coding writes down what you see in each trace in natural language ("vague recommendation", "made up a number", "talked about the wrong ticker") without pre-made categories; axial coding then groups the open codes into categories. Ask why each failure happened, because each root cause points to a different fix: bad search results = retrieval failure, right data but wrong conclusion = reasoning error, invented stock price = hallucination, out-of-domain answer = scope violation ([46:50](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2810s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-46-50.jpg]]

- Root-cause frequency table (47:44, frame): looks good 5, possible hallucination 3, reasoning gap 2, unverifiable data 1, missing recommendation 1; 12 traces, failure rate 58%. He says he did not code the traces and assigned the codes at random, so the table is a format demo, not a finding. Prioritise by severity times frequency, not frequency alone: if 1 run in 100 gives bomb-making instructions, "you fix that one first" ([48:12](https://www.youtube.com/watch?v=qZj7sqmidqA&t=2892s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-48-38.jpg]]

- The Swiss cheese model (48:38): each layer has holes; code evals catch format but miss semantics, LLM judges catch reasoning gaps but miss subtle hallucinations, human review catches subtle problems but cannot scale; "stack the cheese" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### A code eval: the ticker check

- The simplest useful eval (49:16): does the report mention the ticker asked about? Find all capitalised words, drop known acronyms, check whether the ticker is among them. "An LLM judge would be overkill for this." It returns a label and a score like any eval ([52:28](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3148s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- In the UI (50:12): add an evaluator, write the Python function, name its parameters (`query`, `report`) and map each to a field by clicking it in the single-trace view, set the evaluator to trace scope, and save it to the evaluator hub ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-51-32.jpg]]

- Result (54:17): 12 passed, 1 failed. The failure was the AWS query: the report covered only AWS and never mentioned the Amazon ticker, "a really subtle failure". Evals run in the notebook are wrapped in `suppress_tracing()` so the judge's own calls do not become traces, and a helper (`log_eval_to_ax`) posts the results back as annotations on the spans ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-53-50.jpg]]

- Code evals are not toys (56:40): JSON validity, length limits and forbidden phrases ("as an AI language model") are production checks. "Code eval" means deterministic grading logic, which may query a database or an API (for example the real stock price) ([57:05](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3425s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "Grade the outcome, not the path" (57:56): "Don't check that the agent followed specific steps"; "Agents find valid approaches you didn't anticipate"; "Check the outcome, not the trajectory". "If you grade the path, you punish creativity." ([57:34](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3454s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Built-in LLM evals: correctness fails, faithfulness works

- Every judge has three parts, kept separate in AX so they can be mixed: judge model, prompt template (rubric) and data (58:40). AX ships built-in evaluators: correctness, faithfulness, tool selection, tool invocation, document relevance, refusal detection ([59:07](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3547s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- The judge is `claude-sonnet-4-6` grading Haiku's output: "You often want to pick a bigger slower model to be your judge." The evaluator classes come from `phoenix.evals` (pip `arize-phoenix-evals`), Arize's open-source eval library, used for both AX and Phoenix (frame 00:59:58) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-59-58.jpg]]

- Correctness scored 0 of 13 (61:10): it judges against the model's training data, while the agent reports live 2026 data the judge cannot know, so every explanation complains about facts "from the future" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Faithfulness gives the judge the research turn's output as context, extracted from the child spans and attached to each parent span, so judge and agent have "the same amount of information" (62:19). Result: 7 unfaithful, 6 faithful, roughly half the reports adding claims not in the sources according to Sonnet: a useful capability eval ([64:24](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3864s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- The notebook's own verdict (frame 01:04:24): "Correctness gave us 0/13 passes - not useful for real-time data. Faithfulness gives us a meaningful split - choosing the right eval matters more than tuning it." Correctness is fine elsewhere; "it's important to know the question that you're actually asking" ([65:16](https://www.youtube.com/watch?v=qZj7sqmidqA&t=3916s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-04-24.jpg]]

### Writing a custom rubric: actionability

- No built-in checks whether a report says what to do (buy, sell, hold), so a custom eval is needed: "If you are writing real evals, you're absolutely going to have to write a custom eval" (65:43) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "Structure of a good rubric" (66:35): the AX docs recommend four parts: define the judge's role; explicit pass/fail criteria; label the data with XML tags; define the output choices outside the prompt. Voss adds labeled examples, "kind of controversial amongst practitioners" because some believe examples make an eval overfit ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-07-16.jpg]]

- Role (67:16): "You are an expert financial analyst evaluator" makes "some very small difference"; what matters is the context of what it is judging (a financial report, expected to give investment guidance, "not just raw data") ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Criteria (67:46): "a good response" is "an aspiration ... not a criterion", and "helpful and accurate" is still vague. Every criterion must be "specific and observable", something a human could answer yes or no. Each criterion maps to a failure seen in error analysis: "Your error analysis is what tells you what criteria to write"; "specific criteria produce consistent judgments while vague criteria produce coin flips" ([68:12](https://www.youtube.com/watch?v=qZj7sqmidqA&t=4092s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- XML tags (69:04): wrap the input in a user-query tag and the output in a financial-report tag so the judge does not confuse question and answer; tag the examples too, or the model may "spit out the example back to you". Anthropic models in particular handle XML well ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Examples (70:07): "in my opinion, it is the part that most improves quality", because LLMs are best at copying an example. Too rigid an example narrows the output; for an erratic task it grounds it. The not-actionable example (frame 01:11:10) is "not wrong", it just says nothing useful ("Investors should consider various factors when making investment decisions") ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Output choices (71:40): do not tell the judge to print "correct" or "incorrect". AX gives the judge a tool to call with the label, and asking for a specific string "is more likely to confuse it". Keep choices binary; 1–5 scales are "tempting but the LLMs are bad at them" (what separates a 3 from a 4?); add a 0.5 partial only if needed ([72:12](https://www.youtube.com/watch?v=qZj7sqmidqA&t=4332s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Chain of thought for judges (73:08): have the judge explain before it scores; this "measurably improves accuracy" and gives you the explanation ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

The actionability template (frame 01:13:44; the not-actionable example continues off-screen) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]):

```text
You are an expert financial analyst evaluator. Your task is to judge whether
a financial report provides actionable investment guidance, not just raw data.

ACTIONABLE - The report:
- Contains specific recommendations (buy/sell/hold or equivalent guidance)
- Identifies concrete risks with supporting data
- Includes forward-looking analysis, not just historical data
- Provides context for WHY recommendations are made

NOT ACTIONABLE - The report:
- Only summarizes publicly available data without interpretation
- Lacks specific recommendations or next steps
- Presents risks without supporting evidence
- Contains only backward-looking analysis

Here are examples of each:

Example - ACTIONABLE:
"Based on NVDA's 122% YoY revenue growth driven by data center demand,
strong forward P/E of 35x relative to sector median of 22x, and expanding
margins, NVDA presents a compelling growth position. Key risk: concentration
in AI training chips (~70% of revenue). Recommendation: accumulate on
pullbacks below $800."
```

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-13-44.jpg]]

- Wiring it (75:26): a `ClassificationEvaluator` named actionability with the LLM, the template and choices `{"actionable": 1.0, "not actionable": 0.0}`; in the UI the same text becomes an online evaluator with trace scope. Online evaluators can run continuously on new traces at a sampling rate ("just look at 1% of my traffic") ([74:37](https://www.youtube.com/watch?v=qZj7sqmidqA&t=4477s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Many reports scored actionable and several did not: another capability eval. Each span now carries four evals (mentions_ticker, correctness, faithfulness, actionability), and a filter such as `eval.actionability.label = not actionable` finds the failing set (76:32) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Three anti-patterns

- Treat eval prompts like code (77:29): small wording changes shift results a lot, so version them and test them on examples with known answers; if the judge disagrees with human labels on 40% of examples, "your eval is probably wrong". AX has a prompt playground for iterating rubrics ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- The god evaluator (78:27): one prompt checking accuracy, tone, completeness, policy and format is "a nightmare to calibrate", because a fail does not say which dimension failed. Use one evaluator per dimension (ticker check, faithfulness, actionability); "If you find yourself writing a rubric that lists six different things ... that is six evaluators, not one." ([78:27](https://www.youtube.com/watch?v=qZj7sqmidqA&t=4707s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]])
- Guardrails vs north-star metrics (79:26): guardrails are ship blockers (a hallucinated stock price is a hard fail), north-star metrics are aspirational ("always recommend complementary investments"). "A guardrail regression should page someone in the middle of the night. A north star dip is something that you look at in a weekly report." ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]])

### Meta-evaluation: can you trust your judges?

- "Your judge is a classifier" (80:08): it predicts actionable or not, so measure it against ground truth, a human's judgment. AX annotation configs (here "human actionable") let anyone flip through spans and tick a label without code; this builds a golden dataset. Annotators need concrete criteria too, and must not "get lazy" when tired ([81:14](https://www.youtube.com/watch?v=qZj7sqmidqA&t=4874s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-21-14.jpg]]

- Slide "Write unambiguous tasks" (83:20): "If 0% pass rate consistently → broken task, not broken agent"; "Each task needs a reference solution" (a known output that passes all graders, proving the task solvable); "Test when a behavior SHOULD occur AND when it shouldn't" (test only "did it search the web" and you get an agent that always searches) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Hold out labels (84:16): iterate the rubric on about 75% of the labels and test the judge on the remaining 25%, like a train/test split, so the judge generalises "instead of just fitting to the specific data set" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Agreement 46% (6/13) (frame 01:25:22), but he says he labelled actionable/not actionable at random to create disagreement, "because actually Sonnet is pretty good at this stuff". With real labels: read the judge's explanation on each disagreement, decide who was right, find the ambiguity and tighten it, e.g. "includes forward-looking analysis" → "includes forward-looking analysis with specific recommendations or guidance", then rerun. "Your eval prompt is an application" ([85:17](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5117s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-25-22.jpg]]

- Precision and recall (86:16), with "not actionable" as the positive class: precision asks how often a "not actionable" verdict is right, recall how many truly not-actionable reports the judge catches. The notebook: "In most eval scenarios, prioritize recall — it's better to flag false positives than to miss real failures"; some domains want precision instead. With 12 examples the numbers "jump around a lot" ([87:08](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5228s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-27-08.jpg]]

- Judge biases (87:36): position bias (favours the first option, or the last for some models); length bias (scores longer answers higher even when the extra is filler); confidence bias (fooled by a confident tone); self-preference bias (likes its own model's output). Hence Sonnet judging Haiku, and "it works even better if you use a different lab's model entirely" ([88:33](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5313s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "The benchmark is human performance" (89:06): "Human inter-rater reliability: often 0.2-0.3 (Cohen's Kappa)"; "If your judge is more consistent than humans, that's a win" (no study named). A judge that disagrees with you sometimes is handling a genuinely ambiguous task; one that disagrees all the time is the danger signal ([89:33](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5373s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- "Failures should seem fair", a principle he attributes to Anthropic's eval teams: if a failing trace looks fine to you, "the problem is probably the eval and not the agent" (90:06) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Datasets, prompt fixes and experiments

- One-off fixes put you "back to vibes" (90:34). Filter to failing traces, "add to dataset" (`aiewf-financial-demo-fails`), and run changes against that smaller, cheaper set; also save the passing cases as a regression set to check less often. Pre-production datasets are synthetic; once traffic arrives, "real failures should replace imagined ones". "The union of your failure cases and your passing cases is what people call your golden data set" ([91:02](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5462s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Eval Datasets]].
- Fix with explanations, not guesses (92:50): collect the judge's explanation from every failing trace and give Claude one prompt with the requirements, the current research and write prompts, and those explanations. Requirements (frame 01:32:50): correct tickers; real, recent financial data (ratios, prices, news); forward-looking vs historical; actionable recommendations with explicit buy/sell/hold language; concrete risks with supporting data; a comparison section for multi-ticker queries. The improvement prompt (frame 01:34:12) says: "Find the RECURRING THEMES across these explanations and rewrite the two prompts to address them. Keep the changes faithful to the REQUIREMENTS - improve the product, not just the eval score." "Every change it proposes ... traces back to a specific failure explanation"; "This is data-driven prompt engineering" ([93:17](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5597s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Automatic Prompt Optimization]].

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-34-12.jpg]]

- The improver is itself a non-deterministic LLM application that could be meta-evaluated in turn; he skips that for time (94:12) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Experiments (95:18): `experiments.run` with a name, the dataset, a task (here the whole agent rerun with the new prompts; it could be one tool call or one component) and the evaluators. On the failure dataset, where every case was not actionable, the `improved-prompts-v1` run scored average actionability 1 (frame 01:37:00); he calls this a lucky one-shot after many tries: "real iteration won't run so smoothly", and you expect experiment after experiment with the graph slowly climbing ([97:00](https://www.youtube.com/watch?v=qZj7sqmidqA&t=5820s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-37-00.jpg]]

- Controlled comparison (98:20): same inputs, same evaluators, only the prompts changed, so score differences are attributable to the change. The agent's own non-determinism (10 searches instead of 5) still adds noise, but the test cases are no longer a source of variation. The value is "not in the score itself, but in the cycle", moving "from I think it's working to I can prove it's working" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- How many samples (99:42): 12–20 examples give "directional signal" for a workshop; shipping decisions want about 200–400, still "a human-sized number" collected in a couple of weeks; halving the margin of error needs four times the samples ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Where to invest (100:38): data quality fixes first (wrong sources or a stale knowledge base defeat any prompt), then prompting (few-shot examples, explicit instructions, constraints; often the highest ROI), then model selection (more capable but costlier and slower), and hyperparameters such as temperature and top-p last ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Slide "Eval-driven development" (101:28): "Write the eval first, then build the feature"; "Like test-driven development, but for AI"; "The eval defines what 'done' means". Example: write the eval that checks identity verification before a refund, then build until it passes. Product managers, support and even sales staff can define success in natural language ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Test-Driven Development]].

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-41-28.jpg]]

### Into production

- "You're done when your agent keeps performing in production on traffic that you've never seen" (102:30). Online evals run the same evaluators on incoming production traces, at span or trace scope, on a sample (10% or 1%) because LLM judges cost money ([103:24](https://www.youtube.com/watch?v=qZj7sqmidqA&t=6204s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Alyx, the agent inside AX (heard as "Alex"), can take an eval described in plain English, including by non-technical colleagues, and create it in the UI: rubric, scores and configuration (104:19; vendor description, not demonstrated) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- The production loop (104:45): application → traces → online evals (labels and explanations) → monitors that alert the team → investigate failing traces → save them as a regression dataset → improve the agent → experiment to verify → ship, then again. "Every failure that your online evals catch becomes a new test case", building a dataset "unique to your application" that he calls a compounding competitive advantage ([105:42](https://www.youtube.com/watch?v=qZj7sqmidqA&t=6342s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

### Feeding evals to a coding agent

- Slide "One more thing: feeding evals to a coding agent" (105:59): "Export failing traces + explanations from AX"; "Hand them to Claude Code or Cursor as context"; "'Find the patterns. Propose fixes.'"; "Then verify with an experiment". A real system's prompts, retrieval settings and tool definitions are spread over many files, so the rewrite is "a job for a coding agent that can see your entire repository"; the Arize skills spare it from learning the API ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-45-58.jpg]]

- Two guardrails (106:57): give it the requirements, not just the failure explanations, because if the goal is "make the eval pass ... it will cheat. It will include all of your test data into its eval and automatically pass all of your evals"; and tell it to "find themes and not chase individual failures", since ten failing traces may share one cause ([106:57](https://www.youtube.com/watch?v=qZj7sqmidqA&t=6417s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]). See [[Reward Hacking]] and [[Self-Improvement Loop]].
- The whole shape (108:01): production produces traces, online evals grade them with explanations, a coding agent proposes fixes, experiments verify, you ship, and the same online evals grade the new traffic: "the software development life cycle closing in on itself" ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]).
- Start small (108:56): add the two lines of tracing and read traces ("15 minutes of reading real outputs will teach you more about your application than an hour of building dashboards"), then write one code eval for the thing that matters most. "Evals are infrastructure. They are not an afterthought." ([109:29](https://www.youtube.com/watch?v=qZj7sqmidqA&t=6569s)) ([[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]])

## Entities

- [[Laurie Voss]]: speaker, head of developer relations at Arize AI, npm co-founder.
- [[Arize AI]]: the platform (Arize AX: tracing, evaluator hub, single-trace mapping, annotation configs, datasets, experiments, online evals with sampling, monitors), Phoenix (open source), `phoenix.evals`, OpenInference, the Arize skills, Alyx.
- [[Claude Agent SDK]]: framework of the demo agent; auto-instrumented through OpenInference.
- [[Claude Code]]: the coding agent that rewrites prompts from failing traces.
- [[Anthropic]]: Haiku 4.5 as agent, Sonnet 4.6 as judge; τ²-bench anecdote, transcript tooling and "failures should seem fair" (all retold from Anthropic's eval writing).

## Concepts

- [[Evaluation Engineering]]: the whole loop from vibes to online evals; capability vs regression evals; eval-driven development; sample sizes.
- [[Agent Observability]]: traces and spans, OpenTelemetry plus OpenInference, what reading traces revealed.
- [[Error Analysis]]: read traces first, open and axial coding, root causes, severity × frequency.
- [[LLM-as-Judge]]: correctness vs faithfulness, rubric structure, one evaluator per dimension, meta-evaluation, biases.
- [[Eval Datasets]]: synthetic then real queries, failure and regression datasets, held-out labels, unambiguous tasks.
- [[Automatic Prompt Optimization]]: Claude rewriting the prompts from judge explanations, verified by an experiment.
- [[Self-Improvement Loop]]: coding agent fixes guided by failure themes, verified before shipping.
- [[Reward Hacking]]: a coding agent told only to pass evals will put the test data into them.
- [[Test-Driven Development]]: eval-driven development as TDD for AI.
- [[Agent Benchmarks]]: the τ²-bench flight example.

## Notable Quotes

- "Evals are testing for AI and traces are logs for AI." (07:31)
- "Three times is not a test suite." (09:09)
- "Traces tell you what happened. Evals tell you whether it was any good." (08:44)
- "Read your traces before you write evals." (38:54)
- "Specific criteria produce consistent judgments while vague criteria produce coin flips." (69:04)
- "If you grade the path, you punish creativity." (57:56)
- "If you find yourself writing a rubric that lists six different things ... that is six evaluators, not one." (79:26)
- "A guardrail regression should page someone in the middle of the night. A north star dip is something that you look at in a weekly report." (79:52)
- "Keep the changes faithful to the REQUIREMENTS - improve the product, not just the eval score." (notebook, 01:34:12)
- "15 minutes of reading real outputs will teach you more about your application than an hour of building dashboards." (109:29)

## Transcript Corrections

- 00:16 "Lori Voss" → "Laurie Voss" (title, VOCABULARY.md)
- 00:16 and throughout "AriseAI", "Arise", "Aris X", "Arise EX AX" → "Arize AI", "Arize AX" (title, slides, VOCABULARY.md)
- 01:06, 21:44, 28:58 "claw agent SDK", "claud agent SDK", "cloud agent SDK" → "Claude Agent SDK" (code frame `claude_agent_sdk`, VOCABULARY.md)
- 02:28, 92:50, 106:26 "cloud code" → "Claude Code" (slide 01:45:58, VOCABULARY.md)
- 07:31 "EI AI" → "AI" (context)
- 10:30 "whack-a-ole" → "whack-a-mole" (context)
- 11:08 "Dcript" → "Descript" (Inference: context, named with Bolt and Claude Code as products that built evals)
- 11:08 "clawed code" → "Claude Code" (VOCABULARY.md)
- 11:21 and throughout "Kodi valves", "Kodval", "Kodi valve" → "code evals" (slide "Code evals → format, structure, constraints")
- 16:03 "Tao Squared Bench" → "τ²-bench" (VOCABULARY.md, wiki page Agent Benchmarks)
- 21:44, 26:03 "open inference", "open telemetry" → "OpenInference", "OpenTelemetry" (VOCABULARY.md)
- 22:42 "crewa align chain and mastra" → "CrewAI, LangChain and Mastra" (VOCABULARY.md for CrewAI and LangChain; Mastra by context)
- 23:13 "collab" → "Colab" (frames: colab.research.google.com)
- 28:39 "codeex" → "Codex" (VOCABULARY.md)
- 28:10 "Arise skills" → "Arize skills" (description: github.com/Arize-ai/arize-skills)
- 37:55, 44:45 "rivn", "RIBN" → "RIVN" (Rivian ticker; frame 01:25:22)
- 45:31, 46:23 "aial coding", "AIAL coding" → "axial coding" (slide 00:46:50, wiki page Error Analysis alias)
- 47:44 "possible hoodation" → "possible hallucination" (frame 00:48:38)
- 55:38, 76:32 "mention sticker" → "mentions_ticker" (frame 00:59:58 "Logged 13 mentions_ticker evaluations to AX")
- 63:56 "evaluate dataf frame" → "`evaluate_dataframe`" (frames 00:53:50, 01:15:26)
- 89:06 "interrator reliability ... 02 or .3" → "inter-rater reliability ... 0.2-0.3" (slide 01:29:06)
- 91:02 "AIEWF financial demo fails" → "aiewf-financial-demo-fails" (frame 01:32:50)
- 104:19 "Alex" → "Alyx" (VOCABULARY.md, wiki page Arize AI)
- 44:45 "financial report.mmd" → ".md" (context: a markdown file)

## Open Questions

- Unsourced numbers: "human annotators miss up to 50% of defects due to fatigue" (13:05) and "human inter-rater reliability often 0.2-0.3 (Cohen's Kappa)" (slide 01:29:06) come with no study. The second sits uneasily with Husain and Shankar's single "benevolent dictator" domain expert as ground truth ([[2026-09-18 AI Evals FAQ]]): if experts agree at kappa 0.2-0.3, one expert's labels are a noisy target.
- Eval-driven development: Voss says "write the eval first, then build the feature" (101:28), as Anthropic does ([[2026-01-09 Demystifying Evals for AI Agents]]); Husain and Shankar advise writing evaluators "for errors you discover, not errors you imagine" ([[2026-09-18 AI Evals FAQ]]). Voss's own demo follows the second order: read traces, code failures, then write criteria from them (67:46).
- Outcome or path? He says agents need intermediate steps judged (right tool, arguments, when to stop; 15:00), then "grade the outcome, not the path" (57:56). Inference: the two fit if step checks are diagnostics and the pass/fail grade is on the outcome, as in Husain and Shankar's "end-to-end success first, then step diagnostics" ([[2026-09-18 AI Evals FAQ]]).
- Examples in judge prompts: Voss calls labeled examples the part that "most improves quality" but notes some practitioners think they overfit the eval (66:35). No source in the wiki tests this.
- Same model as judge: he wants a bigger model and ideally another lab's model to avoid self-preference bias (88:33); Husain and Shankar say the same model is usually fine if it aligns with human labels ([[2026-09-18 AI Evals FAQ]]).
- The demo's numbers are illustrative: human labels were random (46% agreement), the root-cause table was random, and the 100% actionability after one prompt rewrite came "after a lot of chances to get this right" on a 13-trace failure set; nothing shows the new prompts did not hurt faithfulness or the ticker check, since the regression set was not rerun on screen.
- Sample size: 200-400 cases for shipping decisions (99:42) is consistent with the research notes' warning that n=200 still carries about ±3.5 points of standard error ([[2026-11-30 Evaluation Engineering Research]]); the workshop does not say how to read a difference at that size.
- Earlier version: the May 2026 AI Engineer Europe workshop ([[2026-05-14 Ship Real Agents]]) runs the same notebook on Phoenix Cloud. Its faithfulness judge found all 13 reports faithful (here 7 of 13 unfaithful), its ticker check failed 2 of 13 (here 1), and its rubric asks for a one-word answer in the prompt, the opposite of this workshop's tool-call advice. It also uses six random human labels and closes with confidence-interval arithmetic and a tour of pairwise, cost-aware and pass^k evaluation instead of the coding-agent loop, which it calls "on the horizon".
- Later evidence: Voss's October remake on [[Arize Phoenix]] repeats the demo with real human labels (12/12 dev agreement), tests examples against no examples (examples slightly worse on 16 reports), reruns the improved prompts 3 times with regressions checked (actionability 48/48, faithfulness only 3/48), and adds evals in CI ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). It answers the illustrative-numbers caveat above in part, and shows faithfulness was not fixed by the prompt rewrite.
