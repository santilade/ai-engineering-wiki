---
type: concept
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]"]
related: ["[[Evaluation Engineering]]", "[[Error Analysis]]", "[[LLM-as-Judge]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Data Flywheel]]", "[[Skill Evals]]", "[[Sandipan Bhaumik]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[Arize AI]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[Zubin Aysola]]", "[[2026-10-05 From Vibes to Production]]", "[[Laurie Voss]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, software-factories]
aliases: [Eval Dataset, Eval Set, Evaluation Dataset, Golden Dataset, Golden Set, Golden Data Set, Test Case Library, Eval Suite, Living Eval Set, Eval Tasks, Benchmark Tasks]
---

An eval dataset is the set of saved cases (input, expected outcome or pass/fail criteria, sometimes a reference answer) that an eval runs a system against. The sources agree it should start small and come from real usage, and that it is never finished: production failures keep adding cases, so it needs an owner like any other asset ([[2026-06-18 The Production AI Playbook]]) ([[2026-01-09 Demystifying Evals for AI Agents]]).

## Explanation

### Where cases come from

- Real failures and real logs: "20-50 simple tasks drawn from real failures is a great start" (manual checks, bug trackers, support queues), with balanced sets that test when a behavior should and should not happen ([[2026-01-09 Demystifying Evals for AI Agents]]). "Pull 20 real examples from your use case logs", anonymise them and write pass/fail criteria for each; "20 is enough to start. You'll grow to 200" ([[Sandipan Bhaumik]]) ([[2026-06-18 The Production AI Playbook]]).
- Domain experts: ask what a human support agent would answer, including gray areas and edge cases ([[2026-06-18 The Production AI Playbook]]); one domain expert as "benevolent dictator" decides quality ([[2026-09-18 AI Evals FAQ]]).
- Error analysis first: build a trace dataset, code failures into a taxonomy, and write evaluators for the errors found ([[2026-09-18 AI Evals FAQ]]). See [[Error Analysis]].
- Human labels as ground truth: [[Uber]] collects a representative set across geographies, dish types and image quality and has it labeled against an objective guideline, "the golden source of truth" ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Filtered spans: [[SallyAnn DeLucia]] ([[Arize AI]], October 2026) builds the dataset by choosing the span the criterion is about (root spans to compare input with the final itinerary, one tool's spans to test that tool), filtering traces to it and saving a handful of matching spans; "Start small": 20 traces, one dimension, one judge ([[2026-10-25 How to Write Your First AI Eval]]). The same dataset later gets human labels to align the judge.
- Production traces, misses and wins: at [[Weights & Biases]] "every production miss or every production goodness as well" becomes a task, because "it's useful to hill climb in a positive direction"; ARIA itself turns a production trace into a regression task ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- Simulated users: some W&B tasks are a single instruction; others give a language model a user persona and a question order to simulate multi-turn interactions ([[2026-09-26 How We Built an Agent That Improves Itself]]). Bakaus uses a simulated user for skill evals ([[Skill Evals]]).
- Historical incidents: [[Greptile]] replays historical PRs with known bugs from the incident log ([[2026-10-26 How to Build an AI Code Review Agent]]); "Mine production failures — they're your best eval data" ([[Patrick Debois]]) ([[2026-05-03 Context Is the New Code]]).
- Synthetic first, then real ([[Laurie Voss]], [[Arize AI]], 2026): before production, LLM-generated queries that vary phrasing, intent and complexity ("Research Tesla financial performance", "Yo, is Tesla a buy right now"), reviewed by a domain expert because generated queries "cluster around obvious phrasings", plus edge cases (non-existent tickers, multi-part questions, jailbreaks); after production, real queries from traces. "Your test data should look like production data, not what you wish production looked like." ([[2026-10-05 From Vibes to Production]])

### A living system

- "Your evaluation data set is a living system" ([[Sandipan Bhaumik]]): an answer rated below threshold goes to a human, the fix ships with a new test case, and the set grows. His bank chatbot went from 200 to 340 cases in six months, "each addition was bought with a real failure" ([[2026-06-18 The Production AI Playbook]]).
- Production failures feed the CI dataset; online monitoring finds them ([[2026-09-18 AI Evals FAQ]]). The same loop in the research notes: online finds issues, they become offline cases, offline checks the fixes ([[2026-11-30 Evaluation Engineering Research]]).
- Sets go stale: Greptile's must keep updating because new agents make new mistakes ([[2026-10-26 How to Build an AI Code Review Agent]]); at the bank, three test cases were "silently wrong for two months after a policy change" because "nobody owned maintenance" ([[2026-06-18 The Production AI Playbook]]).

### Maintaining it

- Give the test case library an owner: "Assign a human. Put it in the sprint." Categorize rows (for example a security category for "the agent did not ask for login credentials") so a change can be compared with the problems it relates to ([[2026-06-18 The Production AI Playbook]]).
- Protect it: keep it out of training data (password gates, canary strings, contamination tests), and avoid an eval set unlike production (one of OpenAI's listed anti-patterns) ([[2026-11-30 Evaluation Engineering Research]]).
- Budget for running it: behavioural cases replay full agent runs; at 340 cases on every PR the cost was 3x what Bhaumik's team expected, so run a subset on each prompt change and the full suite on merge to main ([[2026-06-18 The Production AI Playbook]]). Debois runs a fast subset locally and the full suite in CI ([[2026-05-03 Context Is the New Code]]).
- Two sets from one filter (Voss): filter traces to failing evaluations and save them as a failure dataset to run fixes against (faster, cheaper), and save the passing ones as a regression dataset to check less often; "the union of your failure cases and your passing cases is what people call your golden data set". Human annotations on spans form the judge's ground truth; split them about 75/25 into development and held-out test ([[2026-10-05 From Vibes to Production]]).
- Write unambiguous tasks (Voss slide): a consistent 0% pass rate means "broken task, not broken agent"; each task needs a reference solution that passes all graders; test both when a behavior should occur and when it should not ([[2026-10-05 From Vibes to Production]]).

## Examples

- Bank chatbot ([[Databricks]] engagement, vendor-reported): weeks 1–2 built 200 anonymised cases from real call logs before any model was chosen; in weeks 7–8 the same 200 cases compared Claude Sonnet (87%) and GPT-4 (83%) and the model was picked in a day. A week-6 incident (stale policy embeddings) added 3 cases ([[2026-06-18 The Production AI Playbook]]).
- The AI Engineering Disciplines deck scores four system versions on the same 200 real past tickets ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Uber's router is scored on precision and recall against a human-labeled golden set, and a tuned config ships once it passes the golden set ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- Skill evals start with 10-20 prompts per skill ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals]].

- W&B's WBAF benchmark (vendor talk, July 2026): 886 tasks in 29 eval suites scored by 10 scorer types. Each task is a YAML file with a starting condition (environment, user configuration) and an ending condition; tasks are categorized by levels and exposed to the product team to judge whether they "reflect things that we care about"; nightly CI runs them on the production agent and candidate variants ([[2026-09-26 How We Built an Agent That Improves Itself]]).

## Related Ideas

- [[Evaluation Engineering]]: the method that runs and scores the dataset.
- [[Agent Observability]]: traces are the raw material for new cases.
- [[Self-Improvement Loop]] and [[Data Flywheel]]: production signal turned into improvements; an eval dataset that grows from incidents is the evaluation side of the same loop (Inference).
- [[LLM-as-Judge]]: judges need their own labeled sets (train, dev, test) to be validated ([[2026-09-18 AI Evals FAQ]]).

## Open Questions

- How big? Starter sets of 20-50 cases ([[2026-01-09 Demystifying Evals for AI Agents]]) ([[2026-06-18 The Production AI Playbook]]) are below the sample sizes at which simple error bars hold ([[2026-11-30 Evaluation Engineering Research]]); 200 cases separated two models by 4 points with no error bar shown ([[2026-06-18 The Production AI Playbook]]). See [[Evaluation Engineering#Open Questions]].
- Write cases for imagined failures? Anthropic recommends evals for planned capabilities ([[2026-01-09 Demystifying Evals for AI Agents]]); Husain and Shankar say "Write evaluators for errors you discover, not errors you imagine" ([[2026-09-18 AI Evals FAQ]]); Bhaumik starts from real logs but defines success metrics before any code ([[2026-06-18 The Production AI Playbook]]).
- Who owns it? Bhaumik assigns a named human; Uber's tuner promotes configs against the golden set with no human approving ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). No source describes who reviews new cases for being wrong.
- Failures only, or wins too? Bhaumik's set grows from failures ("each addition was bought with a real failure") ([[2026-06-18 The Production AI Playbook]]) and Husain and Shankar build evaluators for discovered errors ([[2026-09-18 AI Evals FAQ]]); W&B also adds production successes so it can "hill climb in a positive direction" ([[2026-09-26 How We Built an Agent That Improves Itself]]). No source measures whether success cases catch regressions that failure cases miss.
- Who reviews the cases? W&B exposes its tasks to the product team for review ([[2026-09-26 How We Built an Agent That Improves Itself]]), a third model next to Bhaumik's named owner and Uber's golden set.
- How big, a third figure: [[Laurie Voss]] says 12–20 examples give "directional signal" and shipping decisions want about 200–400, with diminishing returns (four times the samples to halve the margin of error) ([[2026-10-05 From Vibes to Production]]).
