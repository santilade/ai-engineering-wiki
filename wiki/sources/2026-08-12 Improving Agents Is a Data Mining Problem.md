---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-02-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-03-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-08-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-10-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-12-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-15-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-18-48.jpg]]"]
related: ["[[Vivek Trivedy]]", "[[LangChain]]", "[[LangSmith]]", "[[LangChain Deep Agents]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[Error Analysis]]", "[[Self-Improvement Loop]]", "[[LLM-as-Judge]]", "[[Harness Engineering]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Context Compaction]]", "[[Offline Memory Consolidation]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Automatic Prompt Optimization]]", "[[Self-Hosted Inference]]", "[[Human-in-the-Loop]]", "[[Reward Hacking]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[Harvey]]", "[[Inference Economics]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, continual-learning, llm-as-judge, fine-tuning, talk]
aliases: [Improving Agents is a Data Mining Problem, Vivek Trivedy LangChain Talk]
---

A 20-minute talk by [[Vivek Trivedy]] (leads applied research at [[LangChain]]) in the Memory & Continual Learning track of AI Engineer World's Fair (1 July 2026; posted 12 August 2026). His argument: improving agents is a data mining problem, because the traces agents leave are the only real record of what they did; observability and continual learning are therefore the same problem, and the work is to send agents to read other agents' traces at scale, cheaply, and turn what they find into fine-tuning data, evals and summaries for humans ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). Video: https://www.youtube.com/watch?v=CvRngaQZQ3Y

LangChain sells this loop as LangSmith Engine and offers fine-tuning of open models as a service, so the cost and performance numbers are vendor-reported; the product pitch is left out here except for one line.

## Key Points

### A recipe for continuously improving agents

Slide "A Recipe for Continuously Improving Agents" (02:20) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]):

1. Build a v1 agent and start running it: shipping is the first step, because only in a real environment does the agent get feedback (00:56).
2. Collect lots of traces: tool calls, output messages, API and CLI calls, "maybe gigabytes, maybe terabytes" (01:28).
3. Curate the trace data, "hello data mining" (01:54).
4. Run experiments on your data: is a new prompt, tool, orchestration or loop "actually improving things based on the previous traces that I've seen?" (01:54).

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-02-20.jpg]]

### Observability and continual learning are one problem

- Slide "Observability ↔ Continual Learning" (03:08): observability "capture[s] every trace", continual learning "learn[s] from every trace"; "Every Continual Learning Company Is an Observability Company." Agents in environments produce trace data, and continual learning (for agents as for humans) is acting, reflecting on what you did and updating your knowledge in response to feedback ([02:44](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=164s)) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Continual Learning]] and [[Agent Observability]].
- Why traces rather than code (03:25–04:36): you can read a Python function and roughly reason about what it does; an agent has prompts, tools, skills, hooks, middlewares and sub-agents in swarms, and how a prompt change affects behavior at scale is "really, really hard for humans to reason about", and differs by domain (medical vs legal). Since ChatGPT "we've started trading determinism for autonomy", so tools are needed to understand agents operating autonomously ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-03-08.jpg]]

### Agents reading other agents' traces

- LangChain's practice (04:36): centralize traces in a tracing project (per agent or across all agents), then "send agents to read traces from other agents" with questions ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]):
  - find good and bad interactions, "where like users got upset or like users are like really happy" (05:05);
  - a technical question: agents now run for millions of tokens, so "Does the agent get really dumb after the first compaction? After the second compaction?" ([05:15](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=315s)); see [[Context Compaction]];
  - counterfactuals: "I ran GPT-5.5 for this ... What happens if I run GLM 5.2 for this task, and how do I compare them?" (05:44).
- The trace level captures "the actual behavior that users see", at fine-grained scale (05:44) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- Growth claim: today's agent data is "the smallest that humans have ever seen", because agents will soon produce more data than humans have in a lifetime, on yearly, then monthly, then daily scales (06:00–06:29) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

### Two problems: cost and context

- Reading traces at scale is expensive: cost ≈ input token price × number of traces × average trace size, with millions of traces of millions of tokens each (06:29) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- A long session with a coding agent (Claude Code, Codex, [[LangChain Deep Agents|Deep Agents]]) does not fit in the reading agent's context, so the trace must be treated "as like an external object" the agent queries into; "it's no longer as simple as just like feeding the data into context" ([07:09](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=429s)) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). He promises "tricks" for this but does not describe them. Inference: the same pattern as agentic search over a file rather than loading it.

### Open models as trace judges (Harvey LAB)

- Minimum intelligence per task (07:36): open models "hit an inflection point in intelligence" in the last six months, so LangChain does not reach for frontier models every time. In practice they start with Opus or GPT-5.5 to learn whether the task is possible at all, then look back at those traces to see whether an open model can do the same ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Open-Weight Models]].
- With Harvey on its LAB legal benchmark (08:17): can an open, cheaper model match Opus's trace-judging capability? "Roughly yes at like an order or like two orders of magnitude cheaper" ([08:24](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=504s)) (vendor-reported) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[LLM-as-Judge]].
- How: try many models and do harness engineering informed by reading the traces, for example noticing how Opus reasons and giving the weaker open model "a little bit more guidance" to reach the same level at lower cost (08:24) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- Slide "Open Models Are Cost-Efficient Trace Judges" ("Verifiers on Harvey's LAB Benchmark"; "Experiments on Harvey's LAB benchmark show open models can judge traces well with good rubrics"). The chart plots "Label drift vs Opus per-criterion" against cost per 1,000 criteria (log scale); arrows go from per-criterion to batch judging for the same model; footer "Open models + batching cut verification cost ~100×" ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]):

| Condition | Cost per 1k criteria | Label drift vs Opus per-criterion |
|---|---|---|
| DeepSeek batch | $0.09 | 6.2% |
| Haiku batch | $0.86 | 9.2% |
| DeepSeek per-criterion | $1.62 | 4.3% |
| Sonnet batch | $2.49 | 5.8% |
| GPT-5.5 batch | $3.50 | 5.3% |
| Opus batch | $4.21 | 5.8% |
| Haiku per-criterion | $13.53 | 12.1% |
| Sonnet per-criterion | $39.18 | 4.9% |
| GPT-5.5 per-criterion | $58.66 | 4.3% |

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-08-24.jpg]]

- Inference from the table: DeepSeek per-criterion matches GPT-5.5 per-criterion drift (4.3%) at about 1/36 of the cost; DeepSeek batch is about 1/47 of Opus batch. "Drift" is disagreement with Opus's own per-criterion labels, not with human labels, so the chart measures how well a cheap judge imitates Opus, not judge accuracy. Batching (all criteria in one call) raised drift for DeepSeek, Sonnet and GPT-5.5 but lowered it for Haiku (12.1% → 9.2%). The DeepSeek version is not named.

### When harness engineering stops paying

- Harness engineering gives instant feedback on your evals, but "eventually ... you hit a threshold of intelligence" where more prompt tweaks add little; then consider fine-tuning on your domain-specific task (09:02) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Harness Engineering]] and [[Fine-Tuning]].
- Narrow verticals: customers "don't really care about the entire variance of tasks", only their customers' tasks; on that narrow set, fine-tuned base models "reach and then also go beyond frontier performance" (09:27–09:40) (vendor claim, no numbers shown) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- From token costs to hardware costs (09:40–10:17): fine-tuning lets you move from paying per million tokens to paying for a cluster; "for like very high inference workloads, we find it to be way cheaper just to like run a cluster", with unlimited inference and the option to spin it down ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Self-Hosted Inference]].
- The rule is speed of feedback (16:01): "the best thing that you can do is collect feedback as quickly as possible", from human labels or by letting agents run; harness engineering answers in "maybe 2 minutes". Saturate the harness ceiling first, fine-tune "to sort of like break through that ceiling", then do more harness engineering: a "sandwich". Many teams stop at harness engineering because it solves their use case, and LangChain recommends it ([16:27](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=987s)) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

### What trace mining produces

- LangSmith Engine (10:28), LangChain's product for this loop (slide: "Build an agentic system to regularly mine your traces for issues and make evals from them"); the slide's example issue is "Agent stuck in retriever tool-call loop, hitting max_iterations", with about 20 traces in a week showing repeated `search_docs` calls with overlapping queries ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[LangSmith]].

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-10-28.jpg]]

- Three outputs of trace mining (10:53–12:46) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]):
  - **Distillation and fine-tuning**: if GLM 5.2 does a task well, take its good traces into a dataset and fine-tune a 9B or 13B model to "mimic behavior" (distillation, SFT).
  - **Evals in environments**: "you can basically define agent behavior by showing the evals that you ran on it", because the agent "literally like hill climbs those evals" and you change it until they pass (11:34–12:10). See [[Evaluation Engineering]].
  - **Content for humans**: people are still in the loop and need to know customers are happy, but lack the bandwidth to read traces, so summaries for review matter most in high-trust domains like legal and medical (12:10–12:37). See [[Human-in-the-Loop]].

### Model, harness, task fit

- scikit-learn as the analogy (12:48): it is "a bunch of helpers to fit learning systems to data"; classical ML principles "still apply to this agent-first world" as "model harness task fit": take data, a harness and a model and fit them together "to make sure that all of my tasks pass" ([13:28](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=808s)) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- The two jobs (14:07): find good fit functions (autoresearch; RL methods such as OPD, OPSD and "trySFT" [?]) and find good data; together that is "the applied or just overall research question that every team has to make their agents better" ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-12-46.jpg]]

- Slide "Fit Functions" (15:02): harness engineering with auto-research ("propose · measure · read traces · repeat") and model fine-tuning (RL, SFT, DPO, etc.), next to an autoresearch progress chart ("83 Experiments, 15 Kept Improvements", validation BPB falling). If you have a score, "agents are pretty good at making that number go up. They might cheat a little bit and you need to like check them" (14:34) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Automatic Prompt Optimization]] and [[Reward Hacking]].
- LangChain ran this on Terminal-Bench "even before the term auto research came out": an agent read its traces, proposed experiments and tried fixes (15:02) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). Inference: probably the Deep Agents harness-engineering work that raised Terminal Bench 2.0 from 52.8% to 66.5% ([[LangChain Deep Agents]]); the talk gives no numbers.

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-15-02.jpg]]

### Dense feedback

- Terminal-Bench's output "is just a number ... did you pass or did you not pass?"; after a long task, pass/fail gives no signal about what to do next. "Densifying feedback is [a] really good way to improve agents, and like traces are the substrate that hold that feedback", and agents are good at reading traces to decide what to do next ([15:24](https://www.youtube.com/watch?v=CvRngaQZQ3Y&t=924s)) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Agent Benchmarks]].

### Continual learning across three axes

- Slide "Continual Learning" (18:48): "CL is integrating the information that agents produce through action back into the agentic system." The agent takes actions; its traces feed three updates ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]):
  - **Training data**: "good & bad trajectories become SFT / RL data".
  - **Harness updates**: "learning skills, adding tools, updating prompts". Harnesses (Codex's, Claude Code's, LangChain's) look the way they do because models are trained in them and because of their real-world tasks, and evolving them over time "is going to be super important" (17:22).
  - **Memory**: "learning to store & organize experiences for contextual retrieval". "We humans ... are not append-only logs of information"; agents working with us on year-to-lifetime scales cannot append everything to one big file and search it; memory files must be updated over time (18:06).
- Slide caption: "Scaling Sleep Time Compute & Dreaming": read all the traces over the agent's life cycle, then update agent state (18:34) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]). See [[Offline Memory Consolidation]].
- What this looks like today is "slightly unclear", but he expects all three axes to be needed (17:22) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

![[raw/assets/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang/00-18-48.jpg]]

### Takeaways

- "Mining traces gives you signals to hill climb on"; the easiest first step: "just turn on tracing and point an agent at it" (18:49) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).
- Open models, fine-tuned, make agents "smarter and cheaper"; continual learning is operating in environments and integrating that data back into agent state (19:17) ([[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]).

## Entities

- [[Vivek Trivedy]]: speaker, leads applied research at LangChain.
- [[LangChain]]: his employer; runs this loop for customers.
- [[LangSmith]]: LangChain's tracing platform; LangSmith Engine mines traces.
- [[LangChain Deep Agents]]: named as a long-running coding agent whose traces exceed context.
- Claude Code and Codex: named in passing as long-running coding agents and as harnesses that evolve.
- Harvey: legal AI company; partner on the LAB legal benchmark (plain mention, no page).

## Concepts

- [[Agent Observability]], [[Continual Learning]], [[Error Analysis]], [[Self-Improvement Loop]], [[LLM-as-Judge]], [[Harness Engineering]], [[Fine-Tuning]], [[Open-Weight Models]], [[Context Compaction]], [[Offline Memory Consolidation]], [[Evaluation Engineering]], [[Agent Benchmarks]], [[Automatic Prompt Optimization]], [[Self-Hosted Inference]], [[Human-in-the-Loop]], [[Reward Hacking]].

## Notable Quotes

- "Every Continual Learning Company Is an Observability Company." (slide, 03:08)
- "We send agents to read traces from other agents." (04:36)
- "Does the agent get really dumb after the first compaction? After the second compaction?" (05:15)
- "I think you can basically define agent behavior by showing the evals that you ran on it." (11:34)
- "Densifying feedback is [a] really good way to improve agents, and like traces are the substrate that hold that feedback." (15:24)
- "We humans are like really good at like remembering stuff over time, but we are not append-only logs of information." (18:06)

## Transcript Corrections

- 07:48 "we start with 55" → "we start with GPT-5.5" (VOCABULARY.md; slide lists GPT-5.5)
- 06:54, 17:22 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 07:09 "deep agents" → "Deep Agents" ([[LangChain Deep Agents]] wiki page; context: a LangChain coding-agent harness)
- 08:17 "Harvey and then their lab legal benchmark" → "Harvey and their LAB legal benchmark" (slide "Harvey's LAB benchmark")
- 10:28 "LangSwith engine" → "LangSmith Engine" (slide)
- 10:28 "e-vals" → "evals" (VOCABULARY.md)
- 14:07, 15:02 "auto research" → "autoresearch" (slide; VOCABULARY.md)
- 14:07 "trySFT" kept as "trySFT" [?] (no slide match; the slide lists RL, SFT, DPO)
- 15:02, 15:24 "terminal benches", "terminal bench" → "Terminal-Bench" (VOCABULARY.md)
- 18:34 "sleep time compute" → "sleep-time compute" (slide "Scaling Sleep Time Compute & Dreaming"; wiki alias on [[Offline Memory Consolidation]])

## Open Questions

- "trySFT" [?] (14:07): an RL or fine-tuning method named next to OPD and OPSD; the slide does not show it.
- Which "tricks" let an agent read a trace that does not fit in its context (07:09)? The talk promises them but does not describe them.
- The Harvey LAB chart measures agreement with Opus per-criterion labels, not human labels; whether Opus itself agrees with Harvey's lawyers is not shown. Batch vs per-criterion results differ by model (see table), which bears on the one-criterion-per-judge advice on [[LLM-as-Judge#Open Questions]].
- Fine-tuned base models "go beyond frontier performance" on narrow verticals (09:40): no task, model or number is given.
- Does agents reading traces replace or complement humans reading traces ([[Error Analysis]])? Trivedy keeps humans as reviewers of prepared summaries because they "can't read it all" (12:37).
