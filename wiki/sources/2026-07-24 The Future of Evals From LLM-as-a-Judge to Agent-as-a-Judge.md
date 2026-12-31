---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]", "[[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-01-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-02-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-03-58.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-05-20.jpg]]"]
related: ["[[Arize AI]]", "[[LLM-as-Judge]]", "[[Evaluation Engineering]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Continual Learning]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-06-07 LLM Observability Evaluation Experimentation Platform]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, observability, talk]
aliases: [The Future of Evals, Aparna Dhinakaran Agent-as-a-Judge Talk]
---

A six-minute keynote by Aparna Dhinakaran, co-founder and chief product officer of [[Arize AI]], opening the Evals track at the AI Engineer World's Fair (posted 24 July 2026; [video](https://www.youtube.com/watch?v=q2JrUKBMf0w)). Her argument: agents moved from answering a prompt to running sub-agents over long horizons, so they now fail along whole trajectories, and fixed-rubric LLM judges miss those failures; the future of evals is three kinds side by side, code evaluators, classic LLM-as-a-judge and agent-as-a-judge, where another agent reviews the whole trajectory ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).

This is a vendor talk that ends in a product launch (Arize Signal). The three-way split and the failure examples carry over; usage numbers and Signal's abilities are vendor-reported, and the closing booth and party logistics are left out.

## Key Points

### Evals on production traces (vendor-reported numbers)

- Arize sees "not just" pre-ship evals but the evals teams run on their live production agents via traces. Slide "Evals are growing quickly" (01:09): 100M evals run every month, 3,800+ eval jobs run by the top AI teams, 12.3 eval jobs the average team runs, next to customer logos (Reddit, Booking.com, Uber, Tripadvisor, Atlassian, Wayfair, DoorDash, Klaviyo, PagerDuty, Typeform, Priceline, Handshake). In speech she says the top teams run "over 3,800 different evaluators" ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).
- Offline and online evals "each have their own place", but her focus is evals on traces: they show what works, catch failures and are "the type of data you need to fuel your continual learning loops" (01:20) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]). See [[Continual Learning]] and [[Agent Observability]].
- Industry consensus as she tells it (01:48): the CPOs of Anthropic and OpenAI, Greg Brockman and Garry Tan ("Evals are everything you need") all back evals. The slide then asks whether evals catch all the failures: her answer is no ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).

![[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-01-20.jpg]]

### The thing being evaluated changed underneath the evals

- Slide "Agents got more complex" (02:06, [video](https://www.youtube.com/watch?v=q2JrUKBMf0w&t=126s)), task complexity over time: answer a prompt (GPT-4, 2023); call functions and run code (function calling, Code Interpreter); use tools and browse the web (Claude tool use, GPT-4o, 2024); reason step by step (o1, MCP); operate a computer (Operator, computer use, 2025); research and code on their own (Deep Research, Claude Code); run sub-agents over long horizons (GPT-5.6, dynamic workflows, 2026). Each step was "a massive jump in complexity" and "a fundamentally different type of problem": as systems grew more complex, so did the way they fail ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).

![[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-02-38.jpg]]

- Arize's own agent, Alyx, got each new frontier capability (longer memory, dynamic UIs, search across very large volumes of traces) and with it new failures: it forgot context, did not know when a task was done and got stuck in loops (02:38). Classic LLM-as-a-judge evals "just weren't" able to catch these, because every user interaction produced a new UI and so a different trajectory, unlike a deterministic flow (03:05) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).

### Different evals for different failures

- "The best way to evaluate an agent is another agent" (03:50). That does not retire deterministic evals or LLM-as-a-judge; it adds a different tool for a different problem ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).
- Slide "Different Evals for Different Failures" (03:58, [video](https://www.youtube.com/watch?v=q2JrUKBMf0w&t=238s)) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]):

| Failure | Eval | How |
|---|---|---|
| Deterministic code | Code evaluators | Unit tests, assertions, rules (`valid_json(output)`, `status == 200`, `has_required_fields()`, `no_pii_leaked(text)`) |
| Prompt hallucinations | Classic LLM-as-Judge | Score a known, well-defined failure: input, output and criteria into an LLM, out comes label, score, explanation |
| Trajectory and harness failures | Agent-as-Judge | Another agent reviews the whole trajectory, reading traces, filesystem, tools, skills and subagents, and returns insights, failure modes and evidence |

![[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-03-58.jpg]]

- The difference she draws: LLM-as-a-judge "gives you a fixed rubric with these fixed scores"; agent-as-a-judge "is about adaptive dynamic analysis", needed when the agent takes a completely different trajectory for each user input (04:00). "Most teams today are doing the first two, but the future of evals is actually having all three" (04:27) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).

### Arize Signal (vendor-reported)

- Arize released Signal as its agent-as-a-judge: "a long-running agent that can read traces sent in, discover patterns of issues", including problems a fixed-rubric judge would "never" find (04:38, [video](https://www.youtube.com/watch?v=q2JrUKBMf0w&t=278s)). Failures it found that "you wouldn't even think of" writing a check for: something going round a loop several times, the same tool called repeatedly for a long time, an inefficient trajectory. With that analysis it can open a PR with a fix (05:13) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]).
- The slide's example issue (05:20): "todo_update retry loop on already-in-progress todo causes stream cancellation", with an overview, evidence traces, a proposed fix and next steps "Add to Dataset", "Create Evaluator" and "Open PR"; a second issue reads "ROUTER-HOME_PAGE generates over-verbose responses causing 20–75s latency" (33 matching traces) ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]). The full workflow is on [[2026-10-26 Agents That Self-Improve While You Sleep]].

![[raw/assets/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge/00-05-20.jpg]]

## Entities

- [[Arize AI]]: Dhinakaran's company; maker of Alyx and Signal.
- Aparna Dhinakaran (co-founder and chief product officer, Arize AI; on-screen title) has no page of her own: this short talk is the only source.
- The Evals track lineup she names: speakers from Terminal-Bench, Uber and Snorkel (see [[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).

## Concepts

- [[LLM-as-Judge]]: the classic fixed-rubric judge, and agent-as-a-judge as its extension to whole trajectories ([[LLM-as-Judge#Agent-as-a-Judge]]).
- [[Evaluation Engineering]]: the three-kind split of evals.
- [[Agent Observability]]: evals on production traces.
- [[Self-Improvement Loop]]: Signal finds issues and opens fix PRs.
- [[Continual Learning]]: evals on traces as the data that feeds it.

## Notable Quotes

- "The best way to evaluate an agent is another agent." (slide, 03:50)
- "Agent as a judge is about adaptive dynamic analysis. LLM as a judge just gives you a fixed rubric with these fixed scores." (04:00)
- "Most teams today are doing the first two, but the future of evals is actually having all three." (04:27)
- "We didn't just make the problem harder, we actually got a fundamentally different type of problem." (02:30)

## Transcript Corrections

- 00:01 "Term Bench" → "Terminal-Bench" (context: a benchmark team speaking on the evals track; Agent Benchmarks alias). Inference: probable.
- 01:48 "GDB" → Greg Brockman (context: "gdb" is his handle; the 01:48 slide of quoted posts, pruned as a meme frame, appeared to show his name next to Garry Tan's, too small to read with certainty). Inference: probable.
- 02:38 "Alex" → "Alyx" (VOCABULARY.md, [[Arize AI]] alias)
- 04:38 "signal" → "Signal" (slide "Arize Signal")

## Open Questions

- Evaluators or eval jobs? The slide says the top teams run 3,800+ eval jobs; the speech says "over 3,800 different evaluators" (01:09). Which unit is meant is unclear.
- Is Signal a judge or a reviewer? Dhinakaran presents Signal as Arize's agent-as-a-judge ([[raw/evals/ai-engineer/2026-07-24-the-future-of-evals-from-llm-as-a-judge-to-agent-as-a-judge]]); Fuad Ali's later workshop lists agent-as-a-judge as one of four evaluator kinds (scoring the whole span tree) and treats Signal as a separate managed agent that files issues ([[2026-10-26 Agents That Self-Improve While You Sleep]]). Inference: Arize uses the term both for a per-trace evaluator and for an open-ended trace-mining agent.
- Can fixed-rubric judges grade trajectories? Dhinakaran says classic LLM judges could not catch Alyx's trajectory failures; other Arize staff run LLM judges at trajectory or trace scope with fixed labels, for example [[Dat Ngo]]'s trajectory scope ([[2026-06-07 LLM Observability Evaluation Experimentation Platform]]) and Sofia Jakovcevic's trace-level task-completion judge ([[2026-10-24 Your Agent Fix Just Broke Something Else]]). Inference: her line falls between known failures (a rubric can be written) and unknown ones (only discovery finds them), not between span and trajectory.
- No numbers on Signal: how often its issues are real, its cost per trace, or how its PRs fare are not given.
