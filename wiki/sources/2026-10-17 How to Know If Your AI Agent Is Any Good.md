---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-15-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-18-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-20-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-32-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-38-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-39-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-42-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-46-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-48-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-02-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-03-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-12-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-30-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-35-32.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-40-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-41-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-42-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-51-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-52-48.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-54-48.jpg]]"]
related: ["[[Laurie Voss]]", "[[Arize AI]]", "[[Arize Phoenix]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Anthropic]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Agent Benchmarks]]", "[[Test-Driven Development]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-05-14 Ship Real Agents]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, workshop]
aliases: [How to Know If Your AI Agent Is Any Good, Evals With Phoenix and Claude, Phoenix 101 Workshop, Laurie Voss Phoenix Workshop]
---

A two-hour hands-on workshop by [[Laurie Voss]] (head of developer relations, [[Arize AI]]) at AI Engineer New York (12 October 2026, Turing Room; posted 17 October 2026), the TypeScript and [[Arize Phoenix]] remake of his World's Fair workshop [[2026-10-05 From Vibes to Production]]. The same [[Claude Agent SDK]] financial analyst is traced into a local Phoenix, error-analysed by a coding agent, graded by a code eval, built-in judges and a custom actionability rubric, checked against real human labels, improved with an experiment, upgraded from Claude Haiku 4.5 to Haiku 5.5, and gated in CI with Vitest ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). Video: https://www.youtube.com/watch?v=SHMCGrNJJGc (repo github.com/seldo/aie-nyc).

About two thirds of the method repeats the earlier workshop (traces as logs and evals as tests, three grader kinds, cascading failures, the τ²-bench anecdote, open and axial coding, severity × frequency, the Swiss cheese model, grade the outcome, built-in correctness vs faithfulness, rubric parts, god evaluator, guardrails vs north stars, judge as classifier, judge biases, Cohen's kappa, golden-set rules, eval-driven development). Those points are only listed here with a pointer to [[2026-10-05 From Vibes to Production]]; this page compiles what is new or different, chiefly real numbers where the June demo used random labels. It is one vendor's workshop on its own product: Phoenix features are vendor descriptions. Setup steps (Node 22, uvx install, API keys, checkpoints, seed data) and product click-through are left out.

## Key Points

### What changed since the World's Fair workshop

The first column adds the earliest version, AI Engineer Europe (posted May 2026, [[2026-05-14 Ship Real Agents]]).

| | Europe (May 2026) | World's Fair (June 2026) | New York (October 2026) |
|---|---|---|---|
| Platform | Phoenix Cloud (hosted Phoenix), Python notebook in Colab | Arize AX (hosted), Python notebook in Colab | [[Arize Phoenix]] on the laptop (localhost:6006), TypeScript, "no Python" |
| Agent | Claude Haiku, `acceptEdits` | Claude Haiku 4.5, `permission_mode="acceptEdits"` | Claude Haiku 4.5, permission mode "don't ask" (Inference: `dontAsk`), then Haiku 5.5 |
| Judge | `claude-sonnet-4-6` | Claude Sonnet 4.6 | Claude Sonnet 5.5 |
| Data | 13 traces | 13 traces | 16 runs ("Phoenix 101 golden" seed project) |
| Error analysis | by hand; LLM help mentioned | by hand; codes assigned at random | a coding agent with Phoenix's error-analysis skill |
| Faithfulness | 13/13 faithful | 7 of 13 unfaithful | 14 of 16 unfaithful |
| Judge output | one word asked for in the prompt | label via tool call | label via tool call |
| Human labels | 6, random, 2 disagree | random, 46% agreement | real labels against the rubric; 12/12 on dev |
| Experiment | one-shot fix, 6/6 failures actionable | one-shot fix, actionability 1.0 on the failure set | 3 repetitions, regressions checked, faithfulness still bad |
| End state | tour of next techniques; closed loop "on the horizon" | production loop, coding agent fixes | model upgrade with evidence, evals in CI |

Sources: ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]), [[2026-10-05 From Vibes to Production]] and [[2026-05-14 Ship Real Agents]].

- Repeated basics, with small changes (04:57–15:04): "traces tell you what happened and evals tell you whether it was any good"; "three tries is not a test suite"; code evals (fast, free, brittle), LLM judges ("rubric just means rules"; they cost money and "can be confidently wrong"), human review (gold standard, but humans "get bored and start skimming"; no "50% of defects" figure this time); the Tesla-the-inventor cascading failure and the τ²-bench flight case; score, label and explanation, with the explanation "the most valuable part" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). Slide "You can't switch models without evals" now ends "With evals: an afternoon" (June: "within hours") (07:46).
- The loop for the day (15:04, slide): Trace → Read → Evaluate → Check → Improve → Lock it in ("evals in CI, so it stays fixed"); "Every production failure becomes a new example, and the loop goes round again" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-15-04.jpg]]

### Tracing a TypeScript Claude Agent SDK agent

- "Tracing takes about five lines" (20:14, slide): `register({ projectName: "phoenix-101" })` from `@arizeai/phoenix-otel`, `new ClaudeAgentSDKInstrumentation()` from `@arizeai/openinference-instrumentation-claude-agent-sdk`, and `instrumentation.manuallyInstrument(ClaudeAgentSDKModule)` on the module from `@anthropic-ai/claude-agent-sdk`. Frameworks already emit OpenTelemetry plus OpenInference data, so register only "turn[s] it on and point[s] it over here" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- TypeScript gotcha (21:13): the SDK is an ES module, whose exports are read-only, so the instrumentor cannot patch it in place as in Python; use the instrumented copy `manuallyInstrument` returns, or "it won't break, it just won't log anything". The repo imports the SDK only from its instrumentation file ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-20-14.jpg]]

- The agent (18:26, slide): a query (`tickers: "TSLA"`, `focus: "growth"`) runs two turns in one `financial_report` trace; turn 1 Research "searches the web, as many times as it decides", turn 2 Write turns the research into a report; "Each turn is one query() call. The second resumes the first", via `resume: sessionId` ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). Prompts are "deliberately bad", one line each (25:13).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-18-26.jpg]]

- Isolating the SDK from your own [[Claude Code]] (19:22, 23:11): the SDK runs the same engine as Claude Code, so when you work in Claude Code the agent "tends to pick up the options ... and the tools and the skills" of your copy, which makes runs "extremely non-deterministic in an unhelpful way", and "the two versions of Claude Code tend to try to cooperate with each other and that makes them cheat the eval". The repo adds options that keep the agent in its own isolated configuration ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Claude Agent SDK]].
- Model choice (22:17): Haiku 4.5 because it is "fast, it is cheap, and it is sort of usefully dumb": its mistakes are "nice and predictable" even with a simple agent, while frontier models need a complicated agent and tasks to fail ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- The same silent failure as in June (27:56–30:37): told to "write" a report with no destination, running non-interactively, the agent tries to write a file and then asks "Would you like me to display the report here?". The trace shows the failing tool call and the missing permission; without it "you just would have got a mysterious output" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Agent Observability]].
- Test data (32:16, slide "Edge cases are where agents fall over"): `AAPL · MSFT: compare two companies`, `RIVN: much less data out there`, `KO: dividends, not growth`, `ZZZQ: a ticker that doesn't exist`, `TSLA: "yo is it a buy rn"`; 15 queries run five at a time with `npm run batch` ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). The made-up ticker tests whether the agent invents a company; it answered that ZZZQ "does not appear to be a valid or active financial ticker symbol" (41:14).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-32-16.jpg]]

- Requirements for a good report (33:14): real current data, the right company, sticks to what it found, and a buy, hold or sell call; written down, they turn "vague disappointment into specific things that you can test". Domain experts and customer-facing people must help define good; synthetic queries seed a dataset but are "relatively conservative", and real traffic is "the gold standard" (34:10–35:57) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). Same advice as in June.

### Reading traces, now with a coding agent

- Still "read your traces before you write a single eval", a dozen or more end to end, to find "the unknown unknowns"; Anthropic's team "regularly sits down and reads eval transcripts by hand" (36:36). New: reading "doesn't scale" (1,600 traces "is going to take a week out of your life"), "coding agents are aces at reading traces", so point one at them, but keep manual inspection "as a sampling technique", because agents "are not always going to find what you expected" (37:34–38:00) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Error Analysis]].
- Phoenix plugin or skill (38:24, slide): for Claude Code `claude plugin marketplace add Arize-ai/phoenix` and `claude plugin install arize-phoenix@arize-phoenix`; anything else `npx skills add Arize-ai/phoenix --skill phoenix-error-analysis`; plugins also for Cursor and Codex. The plugin connects the coding agent to the local Phoenix and hands it a "Phoenix error analysis skill with instructions on how to do error analysis properly" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-38-24.jpg]]

- The prompt (39:18, slide "Ask your agent to do the error analysis"): "Use Phoenix at localhost:6006, project phoenix-101. Read the financial_report traces. Propose failure categories, count how many traces fall in each, and annotate each trace with its category." An annotation is "a human readable string of text attached to a trace". His run took about 9 minutes (40:11) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-39-18.jpg]]

- What his own reading found (41:14–43:12): Coca-Cola opens with an apology about restricted mode and ends "KO is an excellent long-term income vehicle for risk-averse investors" with no buy, sell or hold, which sets his actionability standard; Rivian is "full of emojis" and ends "Would you like me to save this as a file in your repository?" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-42-46.jpg]]

- The 116% analyst consensus (43:23): the "yo is Tesla a buy right now" report said 50% of analysts say buy, 52.6% hold and 13.1% sell, "116% of analysts", merging percentages from two web searches on different data sets. Each search result was fine, so it was a reasoning error, not a retrieval failure: "the answer was wrong is a symptom. It's not a cause" ([44:22](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=2662s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). The root-cause list (retrieval, reasoning, hallucination, scope) repeats June's.
- Open coding first, axial coding second, because engineers who guess categories in advance pick ones "too narrow or too broad" (45:34); Swiss cheese model (46:36, Anthropic's diagram "Zooming Out: The Swiss Cheese of Quality": automated evals, manual transcript review and early access, production monitoring with A/B tests and user feedback); "several small evals, not one giant super eval" (47:36) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-46-36.jpg]]

- "Check your agent's homework" (48:06, slide): the coding agent invented a category, `harness_leakage`, for the agent asking for permissions it does not have; a Phoenix filter `trace_annotations['harness_leakage'].label == 'present'` lists 12 `financial_report` runs whose outputs begin "I'm unable to write the...", "I don't have permissio...", "I apologize—Claude C...", "I need permission to ...". It also found hallucinations and reasoning errors such as the Tesla percentages; each attendee's agent produces different labels (48:39–49:38) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-48-06.jpg]]

- Prioritise by frequency times severity, as in June (50:06) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

### Code evals

- Pull the root spans (`parent ID null`) from Phoenix with a helper (`get agent runs`) that returns span ID, input, output and the research turn's output; the ticker check is an ordinary function wrapped by `createEvaluator` from the Phoenix evals package, marked as a code eval, returning a label, a score and the missing ticker "so the failure explains itself"; results go back with `logSpanAnnotations` (51:08–52:58). "That's going to be the same pattern for every single eval": get runs, evaluate, log back ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Structured inputs make code evals easy (52:33): because the agent's input is JSON, the eval knows which field is the ticker; with free text "you're going to have to get another LLM involved" to parse the input first ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Result (53:39): it ran "almost instantly" with 15 passes and 2 failures, Tesla and Amazon; the Amazon report covered only AWS (same failure as in June). Code evals can query a database, check tool calls or call a price API; "anything that gives the same answer for the same input every time can become a code eval"; grade the outcome, not the path, with trajectory evals "a very different kettle of fish" (54:32–55:51) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

### Built-in judges: correctness, faithfulness, tool selection

- Phoenix's built-in evals (57:08): correctness, faithfulness, completeness, hallucination, refusal, PII, toxicity, and for agents tool selection, tool invocation and tool response handling; "not magical", just "prompts that we've already written and battle tested" (vendor description). The correctness template's rubric (frame 00:17:56): correct = accurate and complete with no factual errors, addresses all parts, logically consistent, precise terminology, no ambiguous language ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Judge model (58:06): Phoenix's TypeScript evals call models through the Vercel AI SDK, so any model it supports can judge; Sonnet 5.5 judges Haiku, because "you want your judge to be more capable than the agent", or better a model from another provider, since Claude has "same model bias". Forgetting telemetry suppression on the judge filled his seed traces with the judge's own calls (59:00) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Correctness failed all 16 reports (1:00:30): Claude's knowledge cutoff is "something like January", so October stock data looks like hallucination. New nuance: "the eval is half wrong and half right": 7 of 16 explanations complain the judge cannot verify fresh data, but many also flag real problems such as numbers that do not add up or contradictory dates. A score of zero across the board says the eval is the wrong choice ([1:01:24](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=3684s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-02-38.jpg]]

- Faithfulness asks a better question (slide 1:02:38: correctness "Is this true?" with no context; faithfulness "Does this match what the agent found?" with the research). His first version gave the judge only the research notes, and the judge flagged found numbers as made up; the fix passes the raw search results plus the notes as context (1:02:38–1:03:27) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-03-26.jpg]]

- Faithfulness result (1:05:20): 14 of 16 reports unfaithful (June: 7 of 13), with useful explanations: the Microsoft report adds claims such as "Azure is the number two cloud provider" and fabricated 2027 targets; the Nvidia one "conflates two different data points" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Tool selection, new in this workshop (1:05:47–1:09:12): it takes what the agent was asked, which tools it could have used and which it picked; the trace records only the tools called, so the available list is written by hand. 13 of 16 writing turns tried to save a file; the judge failed six that tried twice and passed seven, and only one explanation said the user never asked for a file. The judge sided with the agent because the write prompt is "genuinely ambiguous": "what you're telling the agent to do and what you're telling the eval to do interact with each other" ([1:08:39](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=4119s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Eval results attach to spans (root for actionability and correctness, the turn for tool selection); filter by any eval, sort by score, click "from score to cause in one click". Lesson, as in June: "choosing the right eval beats tuning it" (1:09:37–1:10:31) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

### A custom judge: five parts, and a test of examples

- The rubric now has five parts (1:11:13; June: the AX docs' four plus examples): (1) role and context, slide "You are evaluating a financial report. Your job is to decide whether it gives actionable investment guidance, not just a summary of data." ("telling it it's an expert ... also seems to make a difference", but the context matters most); (2) explicit criteria; (3) XML tags around each piece of data, with `{{double curly braces}}` template variables (also "helps against prompt injection"); (4) labeled examples; (5) a constrained answer, defined in the judge's tool call, not as a string in the prompt ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-12-24.jpg]]

- Criteria (slide 1:12:24): ACTIONABLE, the report makes a specific recommendation (buy / hold / sell or equivalent), names concrete risks with supporting data, looks forward not just back, explains *why* it recommends what it does; NOT ACTIONABLE, it only summarizes data with no interpretation, makes no recommendation or next step, mentions risks with no evidence, only describes the past. "Your criteria come from your error analysis" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Examples, measured (1:14:23–1:17:30): he still likes labeled examples but calls them controversial and says to test with and without. With examples the judge agreed with his labels 15, 15 and 15 of 16 in three runs; without them 16, 16 and 15. The difference was one Microsoft report that said buy but listed no risks: he labelled it actionable, while the examples (and the rubric) required risks, so the judge said not actionable. He calls it "genuinely an open question" who was right: "The judge was being very strict and I was being loosey goosey" ([1:15:15](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=4515s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Treat eval prompts as code, measured (1:22:19–1:23:11): with his examples as plain text the judge returned "a string of not actionable"; wrapping only the examples in XML tags made "everything suddenly ... actionable", with the same data and instructions. Version, check and test eval prompts ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Wiring (1:19:16): a classification evaluator with name, model, template and choices `actionable` = 1, `not actionable` = 0. Result: 5 of 16 reports actionable and 11 not, "one of the most useful types of evals you can get", a hill to climb; the explanations repeat one problem (JPM, Rivian, Nvidia's "risk level is moderate", Meta's "position is solid"): no concrete buy, sell or hold (1:20:22–1:21:47) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- God evaluator and guardrails vs north stars, as in June; the north-star example is now "suggests other stocks worth a look" (1:23:38–1:24:36) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

### Testing the judge with real labels

- He labelled all 16 reports himself through a "human actionable" annotation, "against the same criteria that I gave the judge", and ships them in the seed project (1:25:42–1:26:08). Fatigue is "your enemy": "50 really well-labeled examples" beat "a hundred where you were just clicking through"; keep adding tricky production cases to the golden set (1:27:03–1:27:34) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- His own labelling error: he broke his rule "must include risks" on the Microsoft report, "and I feel like the judge was actually more correct than I was" (1:27:03) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- A deterministic split (1:28:40–1:29:59): "Don't tune on your test set"; the script makes a Phoenix dataset of human-labelled reports (input = report, expected output = human label), sorts by span ID and sends every fourth example to the test split, the rest to dev, so a report always lands in the same split and links back to its trace. An experiment then runs the judge as the task over the dev split, with a tiny code eval `agrees_with_human` as evaluator (`npm run meta`). With 16 labels the test split has only four ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Result (frame 1:30:50): experiment `judge-vs-human-dev` on dataset `actionability-golden`, 12 examples; human fail / judge fail 9, human pass / judge pass 3, no disagreements; agreement, precision and recall 100%. "Read that as ... no sign of a problem yet"; production needs a larger test set ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-30-50.jpg]]

- The borderline cases agree too (1:31:20–1:32:46): Coca-Cola ("ideal for conservative income-oriented portfolios") flips between runs for the judge as it did in his own head; Microsoft (buy, reasons, time horizon, no risks) the judge passes as "weak on risks ... clears the bar ... though not by much", matching his call "including the ambiguity" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Tightening can make a judge worse (1:33:12): adding "a report is actionable only if it meets all four criteria" dropped dev agreement from 12/12 to 11/12 (Microsoft) and broke Apple in the test split; "I could change my rubric and make my eval worse ... even though I'm trying to be specific" ([1:33:41](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=5621s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Precision and recall, recall usually first (a false alarm "costs you a minute or two", a miss reaches a customer); judge biases (slide 1:35:32: position, length, confidence, self-preference; swap option order against position bias); human Cohen's kappa "often as low as 0.2 or 0.3", so the bar is "a judge that does better than another human" (1:34:08–1:36:48) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). Same as June.

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-35-32.jpg]]

- "Failures should seem fair", now with Anthropic's CORE-Bench case (1:37:14): Claude Opus 4.5 first scored 42% on CORE-Bench (reproducing scientific papers); reading transcripts showed the test expected more digits of precision than Claude's correct answer gave, with ambiguous and unreproducible tasks; after fixes it scored 95%. SWE-bench and other benchmarks get new versions for the same reason, so "you need to be constantly re-evaluating your test set" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Agent Benchmarks]].

### Experiments, repetitions and the model upgrade

- "A prompt change that you haven't measured is just a vibe" (1:39:20); filter to not-actionable runs, add them to a dataset, and run changes against it rather than the full set ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- The fix maps each change to a finding (1:40:36, slide "Fix what the evals found"): the write prompt now says "The report MUST be actionable: Make an explicit buy / hold / sell recommendation, with reasons; Name concrete risks, with supporting data; Look forward, not just back; If there are several tickers, include a section comparing them; Only use numbers that appear in your research; Return the report as your reply. Don't write it to a file." "We're not guessing here." Unlike June, he writes the fix from the findings himself; no coding agent rewrites the prompt ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-40-36.jpg]]

- "An experiment is a dataset, a task, and evaluators" (1:41:26, slide): `runExperiment({ experimentName: "improved-prompts", dataset: { datasetName: "financial-agent-regressions" }, task: async (example) => financialReport(example.input), evaluators: [asExperimentEvaluator({ name: "actionability", kind: "LLM", ... }) /* ...and the same for mentions_ticker and faithfulness */], repetitions: 1, concurrency: 5 })`; each evaluator gets a small wrapper that picks out its fields, and faithfulness gets the research as context ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-41-26.jpg]]

- How many examples (1:42:20, slide): "Today: 10-20 examples → a direction"; "Shipping decisions: hundreds"; halving the error bars needs four times the examples, so 25 → 100 is worth it and 100 → 400 is where "you're never going to bother" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-42-20.jpg]]

- Three repetitions because the agent is non-deterministic (1:42:52–1:44:20): pass@k (succeeds at least once in k tries) rises with k, pass^k (passes every time in k tries) falls; a coding assistant that is right on the second try is fine (pass@k), but a support bot wrong one time in five, or a financial analyst with inaccurate recommendations, needs pass^k ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Evaluation Engineering]].
- Order of operations (1:44:31): data quality, then prompts, then model choice ("a lot of leverage, but it also changes a whole bunch of stuff at the same time", and usually costs more), and hyperparameters last; he says they are "so useless" that "you can't pass temperature to modern Claude models" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Results with the improved prompts, 3 repetitions (1:45:53–1:47:10): actionability 5/16 → 48/48 and (Inference: the ticker check) 15/16 → 48/48; the five reports that passed before still pass; but faithfulness went from 2/16 to 3/48 "even though the prompt literally says only use numbers that appear in your research". "We fixed what we measured in a single line of the prompt" but not "the agent making things up" ([1:46:45](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=6405s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- The 5/11 actionability split was a capability eval; once it passes reliably it becomes a regression eval for CI, not thrown away (1:47:38) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Haiku 4.5 → Haiku 5.5 (1:48:30–1:50:24; 3 repetitions took 13 minutes, results pre-run, not shown as a frame): faithfulness "more than three times better" but "still terrible"; a consistent-call check improved; cost four times as much. The consistency came from caution: Haiku 5.5 "just says hold all the time" (spoken "41 of out of uh 45 calls" [?]), "perfectly consistent between runs ... by just picking the same answer every single time", which he judges "probably worse". "The cycle is where the value is, not anyone's score"; "from I think it works to I can show you it works" ([1:49:28](https://www.youtube.com/watch?v=SHMCGrNJJGc&t=6568s)) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

### Evals in CI

- Eval-driven development (1:50:55): "more and more teams that ship AI quickly write the eval before the feature", e.g. a support agent that must check who the customer is before a refund ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]). See [[Test-Driven Development]].
- "Evals are tests, so run them like tests" (1:51:26, slide): `agent.eval.ts` imports `@arizeai/phoenix-client/vitest` as `px`; `px.describe("financial agent", ...)` with `px.test.each(regressionQueries)` (Coca-Cola, Apple vs Microsoft, Rivian, ZZZQ) runs the agent, `px.logOutput(report)`, then `px.evaluate(mentionsTicker)` and `px.evaluate(actionability, ...)`, the same evals as before, with `acceptanceCriteria` at the end ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-51-26.jpg]]

- Gates (1:52:18): `mentions_ticker` is a guardrail (must pass); actionability is a target gated on the average, "0.8 or better", "because an LLM judge can be a bit noisy on a single report". Red build (slide 1:52:48): "financial agent 4/4 passed · 1 miss", mentions_ticker 1.00, actionability 0.75, "✗ report for RIVN actionability 0 · The report is data-rich and forward-looking...", "✗ acceptance actionability average 0.750 (need mean >= 0.800 ...)". A failed build carries the judge's explanation, not just a red cross ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-52-48.jpg]]

- The suite runs with `npm test` (about four minutes) and in GitHub Actions with Phoenix as a service container; do not run the whole agent on every commit ("a really long time and cost you a whole bunch of money"). Anyone who knows what good looks like (product, support, sales) can describe it and hand it to a coding agent to write the evals (1:53:17–1:54:24) ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).
- Not built in the session (1:54:48, slide "Once you're live, keep evaluating"): "Run evals on a sample of live traffic"; "Alert on trends, not on single failures" (one failure is noise); "Feed production failures back into your datasets" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/01-54-48.jpg]]

- Start on Monday (1:55:25): instrument the agent and read 12 traces; "build from there" ([[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]).

## Entities

- [[Laurie Voss]]: speaker, head of developer relations at Arize AI, npm co-founder.
- [[Arize AI]]: the company; presented the session.
- [[Arize Phoenix]]: the open-source, local observability and evals platform used throughout (tracing, annotations, built-in and custom evaluators, datasets with splits, experiments, Vitest integration, Claude Code plugin and error-analysis skill).
- [[Claude Agent SDK]]: framework of the demo agent; TypeScript instrumentation gotcha and isolation from Claude Code.
- [[Claude Code]]: coding agent that runs the error analysis through the Phoenix plugin.
- [[Anthropic]]: Haiku 4.5 and 5.5 as agent, Sonnet 5.5 as judge; τ²-bench and CORE-Bench stories, transcript reading.
- Passing mentions: Vercel AI SDK, Mastra, LangChain, OpenAI Agents SDK (other instrumented frameworks), Cursor and Codex (plugin targets), OpenAI (suggested judge), Vitest, GitHub Actions, SWE-bench.

## Concepts

- [[Evaluation Engineering]]: the whole loop; capability vs regression evals; pass@k vs pass^k; model upgrade with evidence; evals in CI.
- [[Agent Observability]]: five-line TypeScript tracing; what traces show that outputs hide.
- [[Error Analysis]]: a coding agent doing open and axial coding, checked by sampling; the 116% reasoning error.
- [[LLM-as-Judge]]: correctness vs faithfulness vs tool selection; five-part rubric; examples and XML tags measured; real human-label check; tightening that made the judge worse.
- [[Eval Datasets]]: deterministic dev/test split by span ID; quality over quantity in labels; regression queries in CI.
- [[Agent Benchmarks]]: τ²-bench and CORE-Bench as eval-design lessons.
- [[Test-Driven Development]]: eval-driven development, evals run as Vitest tests.

## Notable Quotes

- "Looks good to me is not a test suite." (06:17)
- "Rubric just means rules. Why do we have a special word for it?" (09:48)
- "The answer was wrong is a symptom. It's not a cause." (44:22)
- "Choosing the right eval beats tuning it." (1:10:04)
- "The judge was being very strict and I was being loosey goosey." (1:16:37)
- "I could change my rubric and make my eval worse." (1:33:41)
- "A prompt change that you haven't measured is just a vibe." (1:39:20)
- "We fixed what we measured in a single line of the prompt." (1:46:45)
- "The cycle is where the value is, not anyone's score." (1:50:24)

## Transcript Corrections

- 00:12 "Lauri Voss" → "Laurie Voss" (title, description)
- 00:12 and throughout "Arise AI", "Aris's", "arise" → "Arize AI", "Arize's" (title, slides, VOCABULARY.md)
- 01:36, 38:50 "localhost 606" → "localhost:6006" (slide 00:39:18)
- 03:36 "put it into npmci" → "put it into CI" (Inference: context, "running as a test suite with npm test")
- 08:17 "Claude 4.5" → "Claude Haiku 4.5" (description, 22:17)
- 08:56 and throughout "Kodi valal", "Kodi val", "Kodval", "Kod valves", "Kodi valves" → "code eval(s)" (VOCABULARY.md)
- 09:18, 09:48, 46:36 "LLM is a judge", "L&M judges", "LM judges", "LLM judgy valves" → "LLM-as-a-judge", "LLM judges", "LLM judge evals" (chapter title, VOCABULARY.md)
- 09:48 "because the LLM judge isn't itself an LLM" → "is itself an LLM" (context: the sentence explains why judges share LLM flaws)
- 12:26 "Ta2 bench" → "τ²-bench" (VOCABULARY.md, wiki page Agent Benchmarks)
- 13:05, 1:45:25 "cloud" → "Claude" (context)
- 17:20 "Fenix" → "Phoenix" (slides)
- 19:22, 23:11, 38:24 "clawed code", "claw code", "cloud code" → "Claude Code" (slide 00:38:24, VOCABULARY.md)
- 19:49 "Versel AI SDK" → "Vercel AI SDK" (VOCABULARY.md)
- 20:15 "Phoenix hotel package" → "`@arizeai/phoenix-otel`" (slide 00:20:14)
- 20:15 "open telemetry", "open inference" → "OpenTelemetry", "OpenInference" (VOCABULARY.md)
- 21:13 "manually instrument" → "`manuallyInstrument`" (slide 00:20:14)
- 21:13, 23:11 "cloud agent SDK", "cloud SDK" → "Claude Agent SDK" (slide 00:19:22, VOCABULARY.md)
- 22:17 "Haiku F 4.5" → "Haiku 4.5" (context)
- 22:44 "permission mode don't ask" → permission mode `dontAsk` (Inference: Claude Agent SDK option name; not on a slide)
- 38:24 "cursor and codecs" → "Cursor and Codex" (VOCABULARY.md)
- 32:18, 41:14 "ZZQ", "ZZZQ" → "ZZZQ" (slide 00:32:16)
- 46:04 "failure nodes" → "failure modes" (context)
- 46:36 "a model barred from the security world" → "borrowed" (context)
- 48:39 "aial coding" → "axial coding" (VOCABULARY.md)
- 53:39 "15 fastes" → "15 passes" (Inference: context, "15 ... and two failures")
- 55:51 "ticket check" → "ticker check" (context)
- 1:00:30, 1:52:18 "mention sticker" → "mentions_ticker" (slides 01:41:26, 01:52:48; VOCABULARY.md)
- 1:04:22 "implied FY202 targets" → "FY2027 targets" (Inference: he then says "the 2027 targets are fabricated")
- 1:09:12 "citing with the agent" → "siding with the agent" (context)
- 1:18:50 "evalactionability.ts" → "`evals/actionability.ts`" (Inference: the repo's `src/evals` folder, frame 00:17:56)
- 1:29:59 "devs split" → "dev split" (frame 01:30:50)
- 1:36:21 "02 or.3" → "0.2 or 0.3" (Cohen's kappa; earlier workshop slide)
- 1:37:14 "Corebench" → "CORE-Bench" (wiki page Agent Benchmarks, Anthropic eval guide)
- 1:37:48 "a researcher ran the actual transcripts" → "read the actual transcripts" (Inference: context, transcript reading)
- 1:38:13 "SWEBench" → "SWE-bench" (VOCABULARY.md)
- 1:43:22 "pass at K", "pass to the K" → "pass@k", "pass^k" (VOCABULARY.md, Anthropic eval guide)
- 1:43:50 "wrong runtime in every five" → "wrong one time in every five" (context)
- 1:47:38 "the 56 the 511 split" → "the 5/11 split" (context: 5 of 16 actionable, 11 not)
- 1:51:26 "VEST", "Fenix" → "Vitest", "Phoenix" (slide 01:51:26, VOCABULARY.md)
- 1:52:18 "08 or better", "came out at 75" → "0.8", "0.75" (slide 01:52:48)
- 1:49:55 "41 of out of uh 45 calls ... 41% of the on 41 of the times" → unclear [?]

## Open Questions

- "41 of out of uh 45 calls" [?] (1:49:55): how often Haiku 5.5 said hold is garbled, and 45 does not match 16 queries × 3 repetitions = 48. No frame shows the Haiku 4.5 vs 5.5 table, so the "three times better" faithfulness and "four times" cost figures are spoken only.
- 15 passes and 2 failures on the ticker check (53:39) make 17 runs, against 16 runs elsewhere; then 15/16 → 48/48 (1:45:53). Inference: his live project held one more run than the seed data.
- Examples in the judge prompt, first measurement: without examples the judge agreed with him 16, 16, 15 of 16, with examples 15, 15, 15 (1:15:15); the one difference was his own lenient label. This is a single 16-report case and the labeller and rubric author are the same person, so it does not settle the June question ([[2026-10-05 From Vibes to Production]]).
- 100% judge agreement: Voss reads 12/12 on dev as "no sign of a problem yet" (1:30:50), while [[Tejas Kumar]] treats 100% agreement as overfitting and targets 80-85% ([[2026-10-05 Evals in AI a Deep Dive]]). Inference: Voss tuned on dev and holds out 4 test labels, Kumar iterates on all labels, so the two readings may fit their setups; 12 examples cannot separate them.
- Faithfulness after the fix fell from 2/16 to 3/48 (12.5% → 6%), with a prompt line forbidding unsourced numbers; Voss says only that it "didn't fix the agent making things up". Inference: either the agent ignores the instruction, or the faithfulness judge (same context, Sonnet 5.5) is too strict; the workshop does not check the judge's faithfulness labels against humans as it does for actionability.
- Consistency by degeneration: Haiku 5.5 improved a consistent-call metric by saying hold nearly always (1:49:28). No eval in the demo measures whether "hold" was the right call, so actionability (any explicit call passes) cannot catch it. Inference: a decision-quality eval would need ground truth the demo lacks.
- Who reads traces? In June he warned that automating before understanding measures "what's easy" and did the reading by hand ([[2026-10-05 From Vibes to Production]]); here a coding agent does the open and axial coding and humans sample-check it (38:00). [[Vivek Trivedy]] goes further and points agents at traces first ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[Error Analysis#Open Questions]]. The May version already allows an LLM to run through traces and annotate them via Phoenix APIs, while doing the reading by hand ([[2026-05-14 Ship Real Agents]]), so June's warning is the outlier.
- Who rewrites the prompt? June hands failing traces and explanations to Claude or a coding agent; October has the presenter map each finding to a prompt line. Not a stated change of view; Inference: time or the smaller demo.
- Origins of terms: he calls open coding "another term borrowed from ML" (45:34); the June workshop attributes open and axial coding to qualitative research ([[2026-10-05 From Vibes to Production]]), which is the usual attribution (Inference).
- Three faithfulness results for one design: 13/13 faithful in May ([[2026-05-14 Ship Real Agents]]), 7 of 13 unfaithful in June, 14 of 16 here, all with a Sonnet judge and the research turn as context. Inference: the context given to the judge (his first October version flagged found numbers) and run variance swing the verdict; no version validates the faithfulness judge against human labels.
- Output format: May asks the judge for "one word" in the prompt ([[2026-05-14 Ship Real Agents]]); June and October define the label in the judge's tool call. Not measured in any version.
- Speaker slips, not recognition errors: Nikola Tesla is called an "18th century inventor" (12:00; he lived 1856–1943), and Rivian is called "not a public company" (32:18) while the slide uses its ticker RIVN. Neither affects the method.
- "You can't pass temperature to modern Claude models" (1:45:25) is a claim about Anthropic's API with no other source in the wiki.
- Two Claude Codes cooperating to "cheat the eval" (19:22) is asserted without an example; it may be a case for [[Reward Hacking]] or simply configuration leakage between harnesses.
