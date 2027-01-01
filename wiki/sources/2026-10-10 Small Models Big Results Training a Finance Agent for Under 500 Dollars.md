---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-06-28.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-08-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-09-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-10-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-11-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-13-14.jpg]]"]
related: ["[[Snorkel AI]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Fine-Tuning]]", "[[Eval Datasets]]", "[[Agent Benchmarks]]", "[[Text-to-Query]]", "[[LLM-as-Judge]]", "[[Context Failure Modes]]", "[[Inference Economics]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-06-02 Task Fidelity Scaling Laws]]", "[[Document Parsing]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, reinforcement-learning, small-language-models, evals]
aliases: [Training a Finance Agent for Under 500 Dollars, rLLM-FinQA-4B]
---

A 17-minute World's Fair talk (Expo Stage, 30 June 2026; posted 10 October 2026) by Charles Dickens, research scientist at [[Snorkel AI]], on training Qwen3-4B with RL to beat Qwen3-235B-A22B on a financial table-QA agent benchmark, for under $500. Built with UC Berkeley's Sky Computing Lab on the open rLLM framework; the surprising findings are that simple single-table data and a binary reward beat curricula and rubric rewards, because the bottleneck was disciplined tool use, not reasoning depth. Vendor research, self-reported results; data and scripts are released open. Video: https://www.youtube.com/watch?v=TyPpSRXGhbc

## Key Points

### The claim

- For enterprise workloads, reliability and specialization can outweigh parameter scale, given high-quality data that matches the target domain and task distribution; the result is a small model at parity with frontier models at a fraction of the cost (00:32) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).
- What financial institutions mean by "how well does the agent reason" (slide 03:50): can it operate in their stack (messy schemas, legacy APIs, tech debt), can they trust it across 20-step workflows without silently compounding errors, and can a compliance officer audit every step (03:51–04:32). "The problem isn't intelligence and capacity to reason; it's reliability and specialization" (slide 04:54); you would not call Terence Tao for a tax audit (04:41) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

### Building FinQA from 10-K filings

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-06-28.jpg]]

- Stage 1, extraction (slide 05:34): Qwen3-30B-A3B with constrained decoding and programmatic methods parses raw HTML+XBRL from SEC 10-K reports (from EDGAR) into about 6,900 SQL tables with schemas and table descriptions (05:06) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Document Parsing]].
- Stage 2, QA generation (slide 05:58): each table plus a question taxonomy written with financial experts ("Financial Ratio - Composition", "Growth-YoY", "Net Change", "CAGR" and more) yields one QA pair with metadata (05:34) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).
- Stage 3, verification in three layers (slide 06:28): programmatic consistency checks of each pair against its metadata (lineage, table and column names) to catch hallucinated entries; two independent automated reviews by Qwen3-30B-A3B checking values, calculations, reasoning and quality (must pass both); expert review that verified or repaired all tasks (06:01) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Eval Datasets]].
- Result: realistic queries needing planning, tool calls and reasoning over one table, each with a single verifiable answer; about 4,000 train, 500 validation and 290 held-out benchmark items, split so no company appears in more than one split (06:29–07:08) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

### Where even frontier models fail

- "The discipline gap" (slide 07:08): **schema hallucination** (assuming tables or columns exist, as Qwen3-235B guessed table names and schemas instead of calling `get_table_names` and `get_table_info`, possibly a pretraining artifact); **context flooding** (queries such as `SELECT *` that flood the agent's own context); **poor error recovery** (repeating a failed strategy instead of reading the error) (07:16–07:58) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Text-to-Query]], [[Context Failure Modes]].
- The same failure modes appeared in insurance underwriting environments (Dsouza et al., "Benchmarking Agents in Insurance Underwriting Environments", CAIS 2026, on the slide at 07:58) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

### Training with rLLM

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-08-22.jpg]]

- rLLM (Berkeley Sky Computing Lab, github.com/rllm-org/rllm), "a framework for post-training language agents" (slide 08:22): works with any agent framework (LangGraph, SmolAgents, OpenAI Agents SDK); near-zero code changes by adding an `@rllm.rollout` decorator so rLLM traces every LLM call; CLI-first (`rllm eval gsm8k`, 50+ built-in benchmarks); built-in GRPO, REINFORCE, RLOO and rejection sampling; two training backends, verl for distributed multi-GPU and Tinker for single-machine or CPU setups. The slide also claims a 1.5B rLLM agent surpasses o1-preview on math (08:22–09:08) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-09-40.jpg]]

- Environment (slide 09:40): a ReAct loop of up to 20 steps with tools `get_table_names`, `get_table_info`, `sql_query` and `calculator`; the ~6,900 tables sit in an in-memory SQLite database to cut I/O latency; the reward is binary correctness judged by gpt-5-nano against the reference answer (09:16) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[LLM-as-Judge]], [[Post-Training#Agentic RL and environments]].
- Recipe: Qwen3-4B (Instruct-2507) base, GRPO with the binary reward, about 1,000 concurrent environments generating trajectories, eight H100s; total under $500, about $420 compute and $40 judge API (09:41–10:20) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

### Results

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-10-20.jpg]]

- FinQA pass@1 on the 290 held-out items (slide 10:20): o3-mini 63.8%, GPT-4.1 62.7%, Gemini 2.5 Pro 60.6%, rLLM-FinQA-4B 59.7%, Qwen3-235B-A22B 51.4%, gpt-5-nano 50.0%, Qwen3-4B base 27.9%. Training more than doubled the base model and passed the 235B sibling, though frontier API models stay ahead (10:21–10:55) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-11-36.jpg]]

- Transfer to harder questions: FinQA-Reasoning needs 2 to 5 tables and computes 10 to 20 metrics (991 train, 126 validation, 79 benchmark on the slide; spoken as about 1,000, 120 and 80). With no multi-table training, rLLM-FinQA-4B scored 26.6% vs 13.9% base and 18.9% for Qwen3-235B-A22B; GPT-4.1 led at 37.9% (10:56–12:00) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).
- General tool use held: on BFCL overall accuracy rose slightly, with minor gains on multi-turn and memory, so "specialization for financial analysis did not erode the model's broader tool-use competence" (12:05–12:32) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Agent Benchmarks]].

### Ablations: simpler won twice

- Data mixture: FinQA only, single plus multi-table, or a single-then-multi curriculum; training on the simple set alone gave the most lift. "The bottleneck was never reasoning depth, it was just tool use"; once the fundamentals are reliable, the model composes them (12:35–13:18) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under/00-13-14.jpg]]

- Rewards (slide 13:14, validation data): binary correctness 66.3% pass@1; binary plus an expert-designed multi-table rubric (data retrieval, calculated metrics, reasoning, consistency, completeness, structure) 61.6%; partial credit (0.2 × table access + 0.8 × correctness) 54.0%. "Despite an investment in reward design, partial reward variants underperformed the simplest possible reward" (13:20–14:00) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Post-Training#Reward design]].

### Blueprint and evaluation axes

- Blueprint (slide 14:02): efficiency over scale; deployment economics (a 4B model runs on one GPU while 235B models need multi-node clusters); repeatable, with the same approach applied to healthcare, law and insurance (14:02–14:38) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]). See [[Small Language Models]], [[Inference Economics]].
- Snorkel's axes for evaluating agents (slide 14:38): environment complexity (how realistic and dynamic), autonomy horizon (tested at the horizons people actually want, making safe decisions alone, improving judgment over time) and output complexity (how sophisticated the deliverable is; under-explored, since most benchmarks still grade text) (14:45–15:42) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).
- The project was funded by Snorkel's Open Benchmarks Grants, described as a multi-million-dollar commitment (15:45) ([[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]).

## Entities

- [[Snorkel AI]] (speaker's employer). UC Berkeley Sky Computing Lab and its rLLM framework, Qwen3 models, gpt-5-nano (judge), and BFCL appear without pages of their own.

## Concepts

- [[Post-Training]], [[Small Language Models]], [[Fine-Tuning]], [[Eval Datasets]], [[Agent Benchmarks]], [[Text-to-Query]], [[Context Failure Modes]], [[LLM-as-Judge]], [[Document Parsing]], [[Inference Economics]].

## Notable Quotes

- "The bottleneck was never reasoning depth, it was just tool use." (13:01)
- "You wouldn't call Terence Tao for a tax audit." (04:41)

## Transcript Corrections

- 00:14 speaker "Charles" → Charles Dickens (title slide, description; the Dickens reference at 03:51 is a joke on his own name)
- 03:22, 08:16 "RLLM", "R LLM" → "rLLM" (slide 08:22, description)
- 07:45 "3235" → "Qwen3-235B" (slide 07:08, context)
- 08:48 "reinforce RL, OOO" → "REINFORCE, RLOO" (slide 08:22)
- 15:45 "a lot of success agent, last exam, judgment bench" → unclear benchmark names; left out [?]

## Open Questions

- The slide at 13:14 gives validation scores (binary 66.3%), the chart at 10:20 benchmark scores (59.7%); no variance or seed count is shown for either, so a 5-point ablation gap may be noise.
- Simple binary reward beat an expert rubric here, while DR Tulu trains deep-research policies on evolving rubrics ([[Post-Training#Reward design]]): Inference: binary works when a single verifiable answer exists, which FinQA was built to guarantee.
- 15:45: the grant-funded benchmarks named are garbled ("success agent, last exam, judgment bench" [?]).
