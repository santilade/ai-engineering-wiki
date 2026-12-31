---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/00-35-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-02-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-05-22.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-09-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-12-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-23-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-35-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-41-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-43-42.jpg]]"]
related: ["[[Laurie Voss]]", "[[Arize AI]]", "[[Arize Phoenix]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Anthropic]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Agent Benchmarks]]", "[[Test-Driven Development]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[LlamaIndex]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, workshop]
aliases: [Ship Real Agents, Hands-On Evals for Agentic Applications, Laurie Voss AI Engineer Europe Workshop]
---

The earliest of [[Laurie Voss]]'s three two-hour evals workshops for [[Arize AI]]: "Ship Real Agents: Hands-On Evals for Agentic Applications" at AI Engineer Europe (frames: "AI Engineer Europe" stage branding, notebook "AIE Europe: Ship Real Agents - presentation version", demo runs dated 21 March 2026; posted 14 May 2026). It is a Python Colab notebook on the hosted free tier of [[Arize Phoenix]] (Phoenix Cloud), with the same [[Claude Agent SDK]] financial analyst, 13 traces, ticker code eval, correctness and faithfulness judges, actionability rubric, random human labels and one-shot prompt fix that the June World's Fair version on Arize AX repeats ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). Video: https://www.youtube.com/watch?v=Xfl50508LZM

Most of the content is the method already compiled from the later versions, so it is only pointed to here: [[2026-10-05 From Vibes to Production]] (June, Arize AX) for the shared material and [[2026-10-17 How to Know If Your AI Agent Is Any Good]] (October, local Phoenix, TypeScript) for the later changes. This page keeps what is different or new in May: the demo's numbers, the rubric's output rule, the confidence-interval arithmetic, a closing tour of techniques not built in the session, the Phoenix vs AX list and the Q&A. Product claims are vendor descriptions; setup and UI click-through are left out.

## Key Points

### May vs June vs October at a glance

| | Europe (May 2026, this page) | World's Fair (June 2026) | New York (October 2026) |
|---|---|---|---|
| Platform | Phoenix Cloud (hosted Phoenix), Python Colab | Arize AX, Python Colab | Local Phoenix, TypeScript |
| Tracing | `phoenix.otel` `register(..., auto_instrument=True)` | `register(...)` + `ClaudeAgentSDKInstrumentor().instrument()` | `register` + `manuallyInstrument` |
| Judge | `claude-sonnet-4-6` (frame) | `claude-sonnet-4-6` | Sonnet 5.5 |
| Ticker check | 11/13 (Tesla, Amazon fail) | 12/13 (AWS query fails) | 15 pass, 2 fail |
| Correctness | 0/13 | 0/13 | 0/16 |
| Faithfulness | 13/13 faithful | 7 unfaithful, 6 faithful | 14/16 unfaithful |
| Rubric output | one word, asked for in the prompt | label via the judge's tool call | label via tool call |
| Human labels | 6, random, 2 disagree | 13, random, 46% agreement | 16, real, 12/12 on dev |
| Experiment | 6 failures, all actionable after one rewrite | same, average actionability 1 | 3 repetitions, regressions checked |
| Ending | tour of techniques; closed loop "on the horizon" | coding agent fixes from online evals | evals in CI |

Sources: ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]), [[2026-10-05 From Vibes to Production]], [[2026-10-17 How to Know If Your AI Agent Is Any Good]].

### Shared material, compiled elsewhere

- Evals as tests and traces as logs, the vibes problem, three grader kinds, cascading failures (Tesla the inventor), capability vs regression evals, score, label and explanation, the two-turn agent wrapped in one `financial_report` span, test data and edge cases, requirements first, reading traces, root causes, severity × frequency, the Swiss cheese model, grade the outcome, the god evaluator, guardrails vs north stars, "your judge is a classifier", unambiguous tasks with reference solutions, the 75/25 label split, precision and recall, judge biases, controlled experiments and the impact hierarchy are all in [[2026-10-05 From Vibes to Production]], often in the same words ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- The root-cause frequency table (47:44) is the same as June's (12 traces, 58% failure rate); here he does not say the codes were random, as he does in June ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

### Claims stated differently in May

- Model drift (09:26): "a prompt that works for Sonnet 4.5 does not work for Sonnet 4.6", so without evals each upgrade means retesting everything by hand; later, regression evals tell you "within a couple of minutes" whether a new model is safe (1:45:42) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Agents fail most often on vocabulary their builders did not expect: users phrase requests with words the agent is not prepared for (07:25) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Human reviewers: "they're going to get it wrong 50% of the time" because fatigue makes them miss things (13:47), a stronger form of June's "miss up to 50% of defects"; no study named ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- An explanation example (19:36): a judge failed a Tokyo budget-travel answer because it gave recommendations without prices, "a really subtle distinction". With a thousand explanations, "you get a third LLM involved" to categorise them, "LLMs all the way down" (20:32) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- LLM help with error analysis is already allowed in May: "you can use an LLM to run through all of your traces", annotate them and find patterns, through Phoenix APIs (47:10). He still reads the traces by hand in the demo ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[Error Analysis]].
- Judge choice (58:22): use a more capable model than the agent; if the agent already runs on Opus "there is nothing better than Opus" to judge with ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Human agreement (1:30:16): inter-rater reliability "often as low as 0.2 or 0.3", so a judge that reaches 0.4 consistency with you "is doing really, really well" ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- CORE-Bench with the number (1:30:42): the grader expected 96.12 and Claude answered 96.124991; after the eval was fixed Opus went from 42% to 95% ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[Agent Benchmarks]].
- Eval-driven development in practice (slide 1:43:42): "Claude Code evolved this way — evals before capabilities"; "Non-engineers can define evals too". He says Anthropic built capability evals as hills for Claude Code and, when a new model dropped, ran the suite to see which bets paid off; like TDD, "everyone says it's a good idea and few people actually do it" ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[Test-Driven Development]].

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-43-42.jpg]]

- Data flywheel and moat (1:44:44): expert judgment grows the golden set, each iteration compounds, and the resulting eval data is "a moat": "Nobody has your evals but you" ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

### The demo, May numbers

- The 12 test queries (frame 00:35:44): AAPL (revenue growth and services), NVDA (AI chip demand and valuation), AMZN (AWS performance and profitability), GOOGL (advertising revenue and AI strategy), MSFT (cloud computing), META (metaverse investments and ad revenue), TSLA (vehicle deliveries and margins), RIVN (financial health and future growth), AAPL + MSFT (comparative analysis), NVDA (competitive landscape), KO (dividend yield and stability), AMZN (profitability trends); plus the first Tesla run, 13 traces ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/00-35-44.jpg]]

- What reading found (43:06–46:17): the Apple run did all the research, then tried to write the report to a markdown file "cuz it thought it was Claude Code" and failed (no write permission in a notebook); the write failure recurs across traces, a "systemic" failure from the vague "write a report". Apple and Nvidia reports were thorough but gave no buy or sell call. Rivian's "62,000 to 67,000 vehicle deliveries" is "suspiciously ... accurate" for a company with little public data ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Ticker check 11/13 (52:40): Tesla failed because its run wrote to disk, Amazon because the report covered only AWS ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). Code evals can also parse flexibly, accepting "2 hours", "120 minutes" or the seconds equivalent (54:36).
- Correctness 0/13 (59:48): the Sonnet judge thinks it is 2025 and cannot check 2026 figures ([59:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=3588s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Faithfulness 13/13 (1:02:46), with the research turn's output as context: "we've managed to, you know, one-shot our faithfulness". The notebook's printout reads `{'faithful': 13}`, followed by its fixed message "Faithfulness gives us a meaningful split — choosing the right eval matters more than tuning it", which this run's all-pass result does not show; the video description repeats 0/13 vs 13/13 ([1:02:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=3766s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-02-46.jpg]]

### The rubric's fifth part: output in the prompt

- Slide "Five parts of a good eval prompt" (1:05:22): define the judge's role; explicit CORRECT / INCORRECT criteria; present the data clearly; add labeled examples; constrain the output labels ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-05-22.jpg]]

- Present the data (1:07:22): Phoenix's built-in evals mark data with `[BEGIN DATA]` / `[END DATA]` and asterisk separators (slide); with Claude, XML tags work well ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Constrain the output (slide 1:09:00, "Based on the criteria above, is this financial report ACTIONABLE or NOT ACTIONABLE?"): "Output one word is the thing that your rubric should nearly always have", no long explanation, no JSON; binary by default, three categories (incorrect, partially correct, correct) if needed, never a 1–10 score ([1:09:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=4140s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). In June the advice reverses: do not ask for a specific string, let the judge return the label through a tool call ([[2026-10-05 From Vibes to Production]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-09-00.jpg]]

- Labeled examples are "by far the most useful thing that you can add ... if you take one thing away" (1:07:54), with no mention yet of the controversy he raises in June or the test he runs in October ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- He recommends chain of thought for judges, and an attendee noticed the template does not ask for it: "I told you you should and then I didn't. Well spotted." (1:12:18) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Actionability run (frame 1:12:36): `ClassificationEvaluator` with choices `{"actionable": 1.0, "not actionable": 0.0}`, judge model `claude-sonnet-4-6`; the first ten rows show 6 actionable and 4 not; six failures in all went into the dataset. Besides labels, Phoenix filters by latency, tokens and cost, which finds runs that get the right answer expensively ("a hundred web searches") (1:13:48) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-12-36.jpg]]

### Meta-evaluation on six random labels

- He labelled six spans "kind of at random" (1:23:27); the side-by-side (frame 1:23:26) shows 4 agreements and 2 disagreements (AAPL + MSFT and NVDA competitive landscape: human not actionable, judge actionable). Precision was 100% and recall "really bad" (1:27:14); Inference from the frame: the judge called one report not actionable, correctly, and missed two of three, so recall is 1/3. "With such a small sample, these numbers are basically useless"; a real set is 20 to 200 ([1:23:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=5007s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-23-26.jpg]]

- To spot biases, track judge accuracy across input categories: always passing long answers and failing short ones means length bias (1:29:14) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

### The prompt fix and experiment

- He rewrote both prompts by hand, each change mapped to a judge explanation (frame 1:35:52). Research: "You MUST include: Specific financial ratios (P/E, P/B, debt-to-equity, ROE); News from the last 6 months; Current stock price or recent performance data; Competitive context and market positioning". Write: "The report MUST be actionable", with explicit buy/sell/hold and reasons, concrete risks with data, forward-looking analysis, the why of each recommendation, and a comparison section for several tickers ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). Unlike October's fix it does not tell the agent to reply instead of writing a file, nor to use only researched numbers ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-35-52.jpg]]

- The experiment on the 6-example "AIE financial agent failures" dataset made all six actionable, "one-shotted ... because ... it's already been 90 minutes"; in production expect small changes and marginal gains over a thousand cases (1:36:29–1:37:34). Repetitions for non-determinism (pass@k) are mentioned but not run (1:39:06) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Closed-loop evaluation, handing eval output to [[Claude Code]] to improve the app, is "very exciting and it's definitely going to happen as the models get better", not shown (1:39:38). Asked about DSPy and Karpathy-style automated research loops, he says closed-loop self-improving software "is very much the frontier", "very difficult to get to work right now", and invites people to the World's Fair, "where we've actually made that work" ([2:03:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=7394s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). The June workshop then ends on a coding agent fixing failure themes ([[2026-10-05 From Vibes to Production]]). See [[Self-Improvement Loop]].

### Sample size as a confidence interval

- Worked example (1:40:36): aiming for under 5% failures, 200 samples at a 3% defect rate give a 95% confidence interval of 0.6% to 5.4%, which still crosses 5%; 400 samples give 1.3% to 4.7%, "constantly below the 5% threshold and you can ship" (slide 1:41:42 "Double to 400 samples → 95% CI: 1.3%–4.7%; Halving margin of error requires 4x the samples"). Doubling the samples doubles the labelling effort, so it is a cost-benefit call; 12–20 examples give direction, 200–400 suit shipping decisions ([1:40:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=6036s)) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). Inference: these match the normal approximation, 3% ± 1.96 × √(0.03 × 0.97 / n). See [[Evaluation Engineering]].

![[raw/assets/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau/01-41-42.jpg]]

### Beyond the workshop: the closing tour

Not built in the session; "what to Google" (1:46:09) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]):

- Production monitoring (slide 1:46:18): evals on sampled live traffic, alerts on sustained score drops, production failures routed back into the test suite. It catches quality drops "without a model change", adversarial attacks and drift; an emphasis of Arize's enterprise product rather than Phoenix.
- Cost-aware evaluation (1:47:12): tiered model selection (cheap models for "what are your hours", expensive ones for comparing five semiconductor P/E ratios) and cost-normalised accuracy, accuracy divided by cost: 92% at 2 cents a query may be better value than 95% at 15 cents.
- Pairwise evaluation (slide 1:48:10): "Is A better than B?" is more reliable than a 1–10 score; run twice with the order swapped against position bias; useful for A/B testing prompts or model upgrades.
- Reliability scoring (1:48:39): pass@k rises toward 100% and pass^k falls toward zero as k grows; a coding assistant suits pass@k, a support bot that fails every fifth try needs pass^k. October runs this with repetitions ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- Multi-judge systems (1:49:38): several judges at once, looking up facts and verifying claims, "the frontier".

### Phoenix vs Arize AX (vendor description)

- AX adds "enterprise-y things" (1:51:48): SOC 2 and other compliance, SAML and SSO for many teams, a storage technology for billions of traces (heard "Rise DB" [?]), session-aware agent tracing across a user's whole session, the Alyx assistant, graphs, metrics, dashboards and monitoring ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- Where evals run (1:53:22): in Phoenix, code and LLM evals run on the client and are relayed back to the server; in AX they can run online on the platform ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[Arize Phoenix]].

### Q&A

- Eval cost (1:55:58–1:57:30): a suite of 100 regression evals and one capability eval spends most of its money on regression; "you can throw, you know, 80% of them out and still have a representative sample". Spend on capability evals, where the agent improves, and do not run capability evals on live traces, "because it's not changing" ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- One bundled judge or eight single checks (1:57:57–1:59:21)? It depends on what stakeholders define as correct: if P/E ratios must appear every time, give them their own eval; if the goal is a buy/sell/hold call, a P/E ratio is "a contributor to correct", not the thing measured ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[LLM-as-Judge]].
- Build evals one at a time (2:00:14): start with the code eval, then one LLM judge, and hill-climb one capability eval at a time against trusted regression evals; adding several at once brings back the multi-prompt problem ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).
- After changing criteria (2:01:21): iterate on the small experiment set; when the climb plateaus or before shipping, rerun the full dataset to catch overfitting and regressions ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]). See [[Eval Datasets]].
- An attendee from a construction-compliance AI company uses consistency across 10 Claude Code scopings of the same task as a proxy for problem complexity; Voss relates it to meta-evaluation and to agents testing several prompt variants against an eval without a human (1:54:19–1:55:43) ([[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]).

## Entities

- [[Laurie Voss]]: speaker, head of developer experience (as he introduces himself here) at Arize AI, npm co-founder; seldo.com on Bluesky.
- [[Arize AI]]: the company; Phoenix vs AX list.
- [[Arize Phoenix]]: Phoenix Cloud, `phoenix.otel`, `phoenix.evals`, datasets and experiments in Python.
- [[Claude Agent SDK]]: the demo agent's framework (`ClaudeSDKClient`).
- [[Claude Code]]: the agent's Claude-Code-like file writing; target of future closed-loop fixes; built with evals first (as Voss tells it).
- [[Anthropic]]: Haiku as agent, Sonnet 4.6 as judge; Swiss cheese diagram, CORE-Bench, Claude Code's eval-driven development.
- Passing mentions: OpenAI and Gemini (supported, not shown), OpenAI Agents SDK, CrewAI, LangChain, Mastra, LlamaIndex (instrumented frameworks), Descript and Bolt (built evals), DSPy and Karpathy's autoresearch (from an attendee), Mythos ("maybe when they release Mythos suddenly it will automatically work").

## Concepts

- [[Evaluation Engineering]]: confidence-interval arithmetic for sample size; cost-normalised accuracy; trimming regression suites; one capability eval at a time.
- [[LLM-as-Judge]]: output constrained as one word in the prompt; examples as the top lever; pairwise and multi-judge; 0.4 agreement as "really, really well".
- [[Error Analysis]]: reading traces by hand, LLM categorisation allowed.
- [[Eval Datasets]]: failure dataset for experiments, full rerun at plateaus.
- [[Agent Observability]]: two-line auto-instrumentation; filtering by cost and latency.
- [[Self-Improvement Loop]]: closed-loop evaluation presented as near-future.
- [[Test-Driven Development]]: eval-driven development, Claude Code as the example.
- [[Agent Benchmarks]]: CORE-Bench 96.12 vs 96.124991.

## Notable Quotes

- "A prompt that works for Sonnet 4.5 does not work for Sonnet 4.6." (09:26)
- "Output one word is the thing that your rubric should nearly always have." (1:09:00)
- "I told you you should and then I didn't. Well spotted." (1:12:18)
- "An eval that you haven't validated is just a fancy way of being wrong at scale." (1:15:47)
- "Nobody has your evals but you." (1:45:16)
- "The closed-loop autonomous self-improving software is something we can see on the horizon." (2:03:14)

## Transcript Corrections

- 01:37, 04:31 and throughout "Arise", "Rise AX", "a Rise AX", "ARISE" → "Arize", "Arize AX" (title, VOCABULARY.md)
- 03:32, 29:14 "Open AR" → "OpenAI" (context: "OpenAI or Gemini")
- 07:00 "AI valves" → "AI evals" (VOCABULARY.md)
- 09:54 "Dscript" → "Descript" (VOCABULARY.md, June workshop)
- 09:54, 1:39:38 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 22:58, 27:52 "Open Inference Instrumentation Cloud Agent SDK", "Cloud Agent SDK", "Cloud SDK client" → "openinference-instrumentation-claude-agent-sdk", "Claude Agent SDK", "`ClaudeSDKClient`" (frame 01:35:52, VOCABULARY.md)
- 25:34 "Crew AI, LangChain, Master, Llama Index" → "CrewAI, LangChain, Mastra, LlamaIndex" (VOCABULARY.md; June workshop)
- 26:18 "app.phoenix/s/yourusername" → "app.phoenix.arize.com/s/<username>" (frame 01:23:26 tabs; experiment URL in the notebook)
- 28:46 "Hotel" → "OTel" (VOCABULARY.md, context "OpenTelemetry, also called ...")
- 50:23 "AIA cloud financial agent" → "aie-claude-financial-agent" (browser tab, frame 01:23:26)
- 51:54 "mention sticker", "evaluate data frame" → "mentions_ticker", "`evaluate_dataframe`" (VOCABULARY.md)
- 57:51 "log span annotations data frame" → "`log_span_annotations_dataframe`" (frame 01:02:46)
- 1:07:22 "Cloud really loves XML" → "Claude" (context)
- 1:11:00 "begin date and an end date" → "BEGIN DATA and END DATA" (slide "Part 3: Present the data")
- 1:14:54 "not lacto concrete by sell by sell hold" → "lacks a concrete buy, sell, hold" (context: explanation at 1:13:48)
- 1:24:25 "LM as a judge" → "LLM-as-a-judge" (VOCABULARY.md)
- 1:30:42 "CoreBench" → "CORE-Bench" (VOCABULARY.md)
- 1:47:38 "a Google phrase" → "a Googleable phrase" (Inference: context, "just so you can Google it")
- 1:48:39 "pass at K", "pass to the power of K" → "pass@k", "pass^k" (VOCABULARY.md)
- 1:52:18 "Alex" → "Alyx" (VOCABULARY.md)
- 1:52:54 "Blue Sky" → "Bluesky" (context)
- 1:53:22 "Cody bells", "LLM bells", "e-bells" → "code evals", "LLM evals", "evals" (VOCABULARY.md)
- 2:02:25 "auto research" → "autoresearch" (Andrej Karpathy's project; wiki page Andrej Karpathy)
- 1:52:18 "Rise DB" → unclear [?]

## Open Questions

- Faithfulness across versions: 13/13 faithful in May, 7 of 13 unfaithful in June, 14 of 16 unfaithful in October, with the same agent design and a Sonnet judge each time ([[2026-10-05 From Vibes to Production]]) ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). The notebook's printed "meaningful split" message contradicts its own 13/13 output. Inference: the verdict depends heavily on which context the judge gets (October's first version, with research notes only, flagged found numbers as made up) and on run-to-run variance; no version checks the faithfulness judge against human labels.
- Output format for judges: May says to ask for one word in the prompt (1:09:00); June says asking for a specific string "is more likely to confuse it" and uses a tool call ([[2026-10-05 From Vibes to Production]]). No source in the wiki measures the difference.
- "If it achieves 0.4, it's doing really, really well" (1:30:16) compares a judge's agreement "with you" to human-human kappa; kappa and raw agreement are different measures, and October's judge reached 12/12 raw agreement on dev ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]). See [[Evaluation Engineering#Open Questions]].
- Actionability counts are spoken inconsistently: "six, I think" actionable (1:12:36), then "six times when our actionability eval failed" (1:33:32) and "five out of the 13" (1:36:29); the dataset frame says 6 examples (Inference: 7 actionable, 6 not).
- "Rise DB" [?] (1:52:18): the name of AX's storage technology for billions of traces is garbled; no slide shows it.
- Venue date: the frames show AI Engineer Europe and demo runs dated 21 March 2026; Inference: the same April 2026 event as Dat Ngo's talk ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]), not stated in the video.
- Possible new line: the attendee's consistency-as-complexity proxy (1:54:19) is a one-off idea with no source behind it.
