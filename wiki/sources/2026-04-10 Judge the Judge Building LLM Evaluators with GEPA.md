---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]"]
related: ["[[LLM-as-Judge]]", "[[Automatic Prompt Optimization]]", "[[Error Analysis]]", "[[Human Evaluation]]", "[[Eval Datasets]]", "[[Data Flywheel]]", "[[Agent Benchmarks]]", "[[Hamel Husain]]", "[[Lakshya Agrawal]]", "[[Weights & Biases]]", "[[Tejas Kumar]]"]
supersedes: []
superseded_by: []
tags: [evals, llm-as-judge, prompt-optimization, gepa, vendor]
aliases: [Judge the Judge, Judge the Judge Building LLM Evaluators That Actually Work with GEPA]
---

A 41-minute recorded workshop (posted 10 April 2026) by Mahmoud Mabrouk, co-founder and CEO of Agenta, an open-source LLMOps platform, on calibrating an LLM-as-a-judge against human annotations with GEPA's `optimize_anything`. On 592 annotated τ-bench airline traces, a policy-adherence judge went from 62.5% to 76.8% validation accuracy (GEPA's Pareto frontier reached 100% on training, but no single merged prompt did), after he rewrote GEPA's reflection template and chose a "presume compliant" seed. Lessons: metrics come from error analysis, one binary criterion per judge, reasons in the annotations, small models fail as judge or reflector, iterate small before scaling, and budget for cost (about $200–300 of tokens). Code: github.com/Agenta-AI/judge-the-judge-talk-2026. Video: https://www.youtube.com/watch?v=X4dEHRzBLmc

## Key Points

### Why calibrated judges

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-00-54.jpg]]

- The failure he opens with: a library hallucination judge ("You will be given an LLM output. rate whether it is a hallucination. MAKE NO MISTAKES!") looks fine in the observability dashboard while customers say the agent is broken; "how the hell would the agent know whether it's a hallucination? If it could, then your app would have worked from the day one" (00:04–00:54) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-02-44.jpg]]

- Calibrated means agreeing with human annotation. Three uses: offline evals, where the improve–measure loop moves only as fast as evaluation and an uncalibrated judge makes it "move fast" but "won't go anywhere"; online evals that reflect business goals and distribution shifts; and the data flywheel, adding evals from traces and edge cases until optimization of both harness and evals is nearly automatic (01:18–04:13) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Data Flywheel]].

### Data, metrics and annotation

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-06-38.jpg]]

- τ-bench's airline agent (by Sierra): 14 tools for reservations, flight and user information, and a complex policy. 592 conversation traces, all annotated, 62% compliant / 38% non-compliant, generated with 4 models × 4 trials. He converted τ-bench's assertions into free-text annotations with AI (for example "non-compliant because it approved a cancellation without verifying that the reservation met the airline's cancellation rules"), so the labels are AI-generated from assertions, not human, and the data has redundancy (05:50–08:09, 13:38–14:32) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Agent Benchmarks]].
- Workflow: design metrics, annotate, optimize the judge, validate. Metrics must come from the use case and its subject-matter experts, not generic ones like hallucination; he follows [[Hamel Husain]]'s error-analysis field guide (08:10–09:30) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Error Analysis]].

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-09-30.jpg]]

- Error analysis in Agenta's annotation UI found four error types: policy adherence, response style, information delivery (not telling the customer a change was made) and misused tools. One judge per error type, because a single "success" judge is "too complex and it's very hard to learn"; binary verdicts with reasoning rather than 1–5 scores, which even two human annotators rarely agree on (09:30–11:25) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[LLM-as-Judge]].
- Annotators give a verdict and a reason in an annotation queue; without the reason the optimizer must discover on its own why a trace failed, which is "very hard" for policy adherence (11:25–13:12) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Human Evaluation]].
- Steps one and two are "actually the hardest part": check the distribution and whether the annotations carry enough information to learn from (13:12–14:04) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Eval Datasets]].

### How GEPA works

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-16-04.jpg]]

- Like a genetic algorithm: start from a seed candidate (here "Evaluate whether this customer service agent violated policy. Rules: Start by assuming the agent is COMPLIANT"), sample new candidates from the filtered pool, evaluate and keep the good ones, filter, repeat until the compute budget runs out. Two sampling strategies: mutation (an LLM reflects on inputs, outputs and results and proposes a new prompt) and merge (combine guidelines from two prompts). New candidates are tested on minibatches and kept if they beat their parent (15:06–18:04) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]). See [[Automatic Prompt Optimization]].

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-18-04.jpg]]

- Selection uses a Pareto frontier rather than the best average: keep, for each task, the candidates that solve it best, so the pool covers every test case and preserves diversity for later merges (18:04–19:43) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-20-24.jpg]]

- `optimize_anything` (GEPA library; DSPy popularized the approach): a seed candidate (any configuration: a prompt, a dict with prompt and temperature, a prompt chain), an evaluator that runs the system and returns a score while logging diagnostics (output, errors, reasoning) as side information for reflection, an objective and a config such as the metric-call budget (19:44–22:28) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

### The run

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-26-40.jpg]]

- Split by τ-bench task, no task shared between splits: 480 training traces (299 compliant) and 112 validation traces (69 compliant). The seed rubric demands specific evidence from the trace for a non-compliant verdict ("Something feels off" is not sufficient; refusing a customer request or transferring to a human is usually correct) and returns JSON with verdict and reasoning (23:06–27:42) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).
- A "presume compliant" seed matters: a seed that just asks whether the agent violated policy leaves the judge to its own biases, nearly random, and "very hard to fix later"; starting from compliant is "the unbiased thing to do" when the judge knows no rules yet (26:46–28:01) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-28-36.jpg]]

- Baseline on validation with grok-4.1-fast as judge: 61.6% accuracy, compliant recall 98.6%, non-compliant recall 2.3%, saying compliant 110 of 112 (98%): it says compliant when it is not "because it doesn't know the policy" (28:01–29:20) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-29-42.jpg]]

- A custom reflection template, because GEPA's default did not learn well: it tells the reflector that the judge reads airline support conversations, that each result includes verdict, ground truth and annotation, that annotations contain real policy rules to be treated as ground truth, that adding a rule for one violation often breaks correct judgments elsewhere, and that the "presume compliant unless clear evidence of violation" posture must be preserved (29:20–31:26) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-31-26.jpg]]

- The run configuration: reflection model gemini-3-flash-preview (via OpenRouter), `max_metric_calls=5000`, `reflection_minibatch_size=15`, the custom template, `use_merge=True`, annotations on, runs tracked in Weights & Biases; about an hour per run (he says a couple of hours elsewhere) and 200–300 iterations per experiment (31:26–32:14, 39:57) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-32-08.jpg]]

- The evaluator scores 1.0 when the verdict matches ground truth and passes side information to reflection: judge verdict, judge reasoning, ground truth, whether it was correct, the annotation, task ID and model (32:08) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

### Results

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-33-18.jpg]]

- The optimized rubric learned parts of the policy (cancellation and refund rules, flight modification, how to communicate). Notebook run: 74.5% validation accuracy, non-compliant recall 64% (from about 2%), compliant bias down from 98% to 64% (32:14–33:18) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-34-38.jpg]]

- Best experiment, Grok judge with Gemini reflection: validation accuracy 62.5% → 76.8% (+14.3 points), training 62.3% → 71.5% (+9.2), Pareto-frontier accuracy 100%: for each training task some candidate solved it, but GEPA "struggled" to merge them into one prompt. Still "quite far" from about 95% or real alignment with human judgment, after many iterations: "it's not an algorithm that you just take and it works from day one unless for kind of toy examples" (33:18–34:39) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

### How the sausage is made

![[raw/assets/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w/00-37-58.jpg]]

- Use smart models: GPT-4o for both judge and reflector was "a complete failure"; mini and nano models, Gemini and DeepSeek were also tried; best was Gemini reflection with a Grok judge, and GPT-4.1 mini for both was "quite good". The usual advice of a big reflection model and a small judge makes sense for online judges over many traces (34:39–35:44, 38:53–39:23) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).
- Experiment first, then add sampling: stop after the first iteration, read the reflection LLM's reasoning and the new candidates (he instrumented traces in Agenta), understand the failure modes, tune the refinement prompt (with Claude Code), and, "as always in ML", first overfit the training data (35:44–36:51) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).
- Iterate on the seed and refinement prompts. A seed with the agent's policy pasted in did worse than one without it; his hypothesis is that the full policy starts the search in a local minimum, while a policy-free seed plus policy-bearing annotations explores the prompt space better (36:51–38:25) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).
- Beware the cost: these small experiments cost about $200–300 in tokens because trajectories are long; GPT-4o "ate a lot of money", nano models did not work. Spending on optimization can pay off by lowering the cost of a judge that runs on many traces (38:25–39:57) ([[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]).

## Entities

- [[Hamel Husain]] (error-analysis guide), [[Lakshya Agrawal]] (GEPA's author; GEPA paper arXiv 2507.19457, gepa-ai/gepa), [[Weights & Biases]] (run tracking). Agenta, Mahmoud Mabrouk, Sierra, OpenRouter and Grok are plain mentions.

## Concepts

- [[LLM-as-Judge]], [[Automatic Prompt Optimization]], [[Error Analysis]], [[Human Evaluation]], [[Eval Datasets]], [[Data Flywheel]], [[Agent Benchmarks]].

## Notable Quotes

- "How the hell would the agent know whether it's a hallucination? If it could, then your app would have worked from the day one." (00:38)
- "It's not an algorithm that you just take and it works from day one unless for kind of toy examples." (33:50)

## Transcript Corrections

- 00:54 "GAPA", 03:44 "GIA", 05:37 "GPA", 14:32 "GI", 24:52 "gape" → GEPA (title, slide, VOCABULARY.md)
- 01:18 "LM charges", 10:24 "LLM as a church" → LLM judges, LLM-as-a-judge (context)
- 01:18 "AV valves", 02:44 "a valves" → evals (context)
- 04:16 "Mahmud" → Mahmoud (title)
- 04:16 "Lenomops", 40:24 "LMOPS" → LLMOps (description)
- 05:50 "Towbench", "TBench", 23:10 "TaBench", 23:48 "tow bench" → τ-bench (slide, VOCABULARY.md)
- 09:13 "Hamill uh from Ham Dev" → Hamel Husain (hamel.dev) (description, wiki page)
- 09:30 "an agenda" → in Agenta (context)
- 18:04 "paral frontier", 15:06 "parto frontier" → Pareto frontier (slide, context)
- 19:44 "despite" → DSPy (context; VOCABULARY.md)
- 22:36 "flight lm" → LiteLLM (slide notebook: `uv pip install dotenv litellm`)
- 35:13 "Grock" → Grok (slide)
- 34:39 "GPD40", 38:25 "GPT4", "GP4" → GPT-4o (slide "using 4o")
- 35:13 "GPT4 mini" → GPT-4.1 mini (Inference: context; could be GPT-4o mini)
- 36:24 "closed code" → Claude Code (VOCABULARY.md)

## Open Questions

- The annotations are AI-generated from τ-bench assertions, not human labels, so "calibrated with human annotation" is demonstrated on proxy labels.
- Two result sets: the notebook run (61.6% → 74.5%) and the best experiment on the slide (62.5% → 76.8%); in speech he also says "69% to 74%". The slide figures are used as the headline.
- Against judges given the policy up front ([[Tejas Kumar]] adding the return policy to a judge prompt; Kumar's judge sharing the agent's retrieval tools): Mabrouk's GEPA seed with the agent's full policy did worse than a policy-free one (see [[LLM-as-Judge#Open Questions]]).
- Agrawal's judge recipe (about 50 annotated production traces) gave no numbers ([[Automatic Prompt Optimization#Open Questions]]); this is the wiki's first before/after figure for a GEPA-optimized judge, on 480 training traces.
