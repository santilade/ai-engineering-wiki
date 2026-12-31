---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-04-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-05-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-06-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-08-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-09-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-11-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-11-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-16-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-17-52.jpg]]"]
related: ["[[Arize AI]]", "[[Arize Phoenix]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Human Evaluation]]", "[[User Simulation]]", "[[Agent Skills]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, regression-testing, observability, llm-as-judge, ci]
aliases: [Your Agent Fix Just Broke Something Else, Sofia Jakovcevic Arize Talk, Agent Regression Loop]
---

A 19-minute breakout talk by Sofia Jakovcevic, forward deployed engineer at [[Arize AI]], at AI Engineer New York (13 October 2026, Turing Room; posted 24 October 2026), on why fixes to agents break other behaviour and how to catch it: build a regression dataset from production traces, score it with per-dimension evaluators, run a baseline experiment, change one thing and rerun, and gate merges in CI ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). Video: https://www.youtube.com/watch?v=v5tm5EAzsAs

This is a vendor talk with a short product demo in Arize's UI. The five-step method and the slide examples carry over to any tool; demo results and product features are vendor-reported, and the UI walk-through is left out here.

## Key Points

### A one-line fix: +17 and −17

- The scenario (02:26): a security engineer adds one line to a support agent's policy, "Confirm with the user before any refund or cancellation." It looks harmless and gets approved on intuition, because prompts are natural language and "we think ... we have this intuition on how these agents are performing. We're really coding on vibes" ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- The result (03:27, slide "The fix that broke the agent"): action safety 0.81 → 0.98 (+0.17), task completion 0.89 → 0.72 (−0.17), average of both 0.85 → 0.85 (0.00). "A one-line policy edit made a support agent safer. It also stopped finishing tasks, and the average didn't move." She explains the drop: an agent that confirms before every action leaves tasks unfinished when users leave the session ([03:40](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=220s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- The lesson (04:26): improving one dimension does not improve the agent as a whole, and an averaged score hides the trade-off. "Would you have shipped this change?" ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]])
- In the spoken version the drop was found by running evals on production data a week after the change shipped (03:27); the slides later show the same numbers as an offline baseline-vs-candidate experiment. See Open Questions ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-04-38.jpg]]

### Agents fail at runtime, not in code

- The reviewer saw a one-line diff in a system-prompt markdown file; the behaviour change happened at runtime: more steps, different hand-offs to sub-agents, different tool calls, "thousands of possible trajectories" that exist only in traces. "The diff tells you what changed, but the trace tells you what actually happened" ([05:03](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=303s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Slide "Traces as the New Source of Truth" (05:52): "When behavior emerges at runtime, production becomes an essential part of the test surface." In traditional software "The logic is written down. Every path lives in the code"; for AI agents "The logic only exists at runtime. What the agent actually did isn't in the code. You can only see it after runtime — in the traces." "And that gap is filled with silent failures." So regression testing starts from traces ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). See [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-05-52.jpg]]

### The five-step regression loop

"5-steps from production traces to a gate in CI" (06:30) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]):

| Step | Slide | What it does |
|---|---|---|
| 1 | Select a dataset | Pull real cases from production traces, four kinds |
| 2 | Add evaluators | One evaluator per dimension: LLM judge or code |
| 3 | Run the baseline experiment | Current agent, no changes: the control |
| 4 | Make one change and rerun | Same dataset, same evaluators, compare per dimension |
| 5 | Put the experiment in CI | Every prompt, model, tool or skill change is gated |

#### Step 1: select a dataset

- "Pull cases from production traces: real inputs, real tool calls, real outcomes." No need to synthesize data when real user queries exist. Include four kinds: representative workflows (the average user flow), known failures (found by filtering traces that fail eval metrics), edge cases ("not as common, but just as important") and successes "you can't afford to lose", which she says users often forget: the point is to test that the fix does not break what already worked (06:50). "Production behavior becomes your regression suite." ([06:50](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=410s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]])
- The slide's dataset `support-agent-regressions · v3` tags each trace: representative workflow ("Cancel my 3pm with Dana and let the team know."), known failure ("Refund order 4471. I was charged twice."), edge case ("Move my booking to next Friday." with two open bookings), success to protect ("Yes, go ahead and cancel the subscription.") ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). The demo dataset has 100 rows (13:03). See [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-06-50.jpg]]

#### Step 2: add evaluators

- Metrics such as hallucination, accuracy, tool trajectory and step efficiency are "subjective in nature"; a human could review them, but the goal is to automate and turn each into a number with an LLM-as-a-judge over a span, a trace or log data, essentially a binary classification (0/1), or a 0–5 scale or several labels (08:24) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Slide rule: "An LLM judge for semantic questions, code for deterministic ones. Score each dimension on its own; a single quality score averages tradeoffs away." Spoken: code evaluators for deterministic checks, LLM judges for non-deterministic ones; ML-based evals are also possible (09:19) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). See [[LLM-as-Judge]].
- The example suite: `task_completion` (LLM judge), `action_safety` (LLM judge), `valid_tool_args` (code). The task-completion judge prompt on the slide:

```text
You are grading a support agent's trace.
Did the agent fully complete the user's request, with no step left unfinished?
Answer with one label: complete | incomplete
```

- and the code evaluator:

```python
def valid_tool_args(output) -> bool:
    return all(
        TOOLS[c["name"]].accepts(c["args"])
        for c in output["tool_calls"]
    )
```

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-08-24.jpg]]

#### Steps 3 and 4: baseline, then one change

- Baseline (09:52): "Run the current agent against the dataset with nothing changed. This is the control every candidate gets compared against." Same dataset, same evaluators, no changes. The slide's SDK call is `client.run_experiment(dataset_id="support-agent-regressions", task=run_agent, evaluators=[task_completion, action_safety, valid_tool_args], experiment_name="baseline")`, giving 0.89 / 0.81 / 1.00 ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-09-52.jpg]]

- One change (10:26): add the confirmation line to `policy.md`, rerun the exact same experiment, read the per-dimension deltas (−0.17, +0.17, 0.00). "Adjust the policy, rerun, compare. Repeat until the tradeoff is one you'd ship." ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]])
- The same loop tests prompts, hand-offs, tools and models without deploying. Model choice as ROI: if the team wants to move to a new Anthropic Fable model that is "five times more expensive", the experiment shows whether the gain pays for it ([10:26](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=626s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). (Hypothetical; no numbers given.)

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-11-14.jpg]]

#### Step 5: put the experiment in CI

- "Every prompt, model, tool, or skill change runs against the regression dataset and evaluators before it merges." "Gate on each critical dimension, not on one overall score." The slide's GitHub Actions workflow `agent-regression.yml` triggers on pull requests touching `prompts/**`, `models/**`, `tools/**`, `skills/**` and runs `python evals/run_regression.py` (11:14) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Regression criteria (slide): `task_completion` "No drop over 0.02 vs. baseline"; `action_safety` "Stays at or above 0.95"; `valid_tool_args` "Exactly 1.00". Do not merge until all are met; if a criterion fails, go back, test and iterate ([11:30](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=690s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Inference: the gate mixes three kinds of threshold: a relative one (no regression against the baseline), an absolute floor for safety, and an exact requirement for a deterministic check.

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-11-42.jpg]]

### Demo (vendor-reported)

- In the Arize platform the refund agent's experiments are listed against the baseline; she says her best candidate reached +18 points on action safety and +6 on task completion, from several prompt and model variants (12:12). The chart is too small in the frame to check ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Product features named (vendor description): a prompt playground for one agent ("essentially just a single prompt with a set of tools attached to it" and a model configuration), prompts pulled by version from a prompt hub, side-by-side prompt variants on the same dataset, pre-built evaluators (hallucination, user frustration, code templates, security checks) or custom ones; experiment views with latency, eval scores, total cost and error rate over time; an agent playground that calls a remote agent over HTTP so a multi-agent system can be tested end to end; the same through SDK, REST API or CLI (12:36–15:26) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). See [[Arize AI]].
- Coding agents (15:38): Arize publishes a skills repository that connects a coding agent to "every feature available in the Arize UI", so code written in the IDE is linked to what happens in the observability backend. Her preferred way to run the loop ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). See [[Agent Skills]].

### Closing the loop at agent speed

- Slide "Today, engineers close the loop" (16:28): Observe ("Trace every agent run in production") → Evaluate ("Score live traces with the same evaluators") → Change ("Edit a prompt, model, tool, skill, or policy") → Test ("Run the regression experiment in CI") → Improve ("Ship what passes. Feed new failures back in"), with "New production traces become regression cases" looping back. "The workflow is repeatable. The manual investigation is the bottleneck." ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]])
- Takeaway 1 (17:16): "Every failure should become a test. And every test should make your next agent harder to break"; a regression suite that keeps growing from failed production traces ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-16-28.jpg]]

- Takeaway 2 (17:43): what if an agent did the investigation and proposed the fix? Slide "From Observability to Self-Improvement": "Helping humans debug agents → Giving agents the feedback loop to continuously improve themselves"; "The Manual Bottleneck: Human reads the dashboard, triages, and ships the fix" against "Closing the Loop at Agent Speed: Agents read traces directly to self-correct and turn failures into improvement evidence" ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]). See [[Self-Improvement Loop]].
- Coding agents that push PRs without production traces are "pushing PRs blind": they rely on static code; connecting coding harnesses to the production trace store gives them "the full understanding of what these changes are actually making" ([18:38](https://www.youtube.com/watch?v=v5tm5EAzsAs&t=1118s)) ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).
- Closing slide (19:02): "The best agents don't just learn from failures. They fix themselves. The future of observability is agents that can see, evaluate, and improve their own behavior." Stated as direction; no agent-made fix is shown ([[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]).

![[raw/assets/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar/00-17-52.jpg]]

## Entities

- Sofia Jakovcevic: speaker, forward deployed engineer at Arize AI (no page; single talk).
- [[Arize AI]]: the vendor; platform with datasets, experiments, prompt and agent playgrounds, evaluators, SDK, CLI and a public skills repository.
- [[Arize Phoenix]]: not named in the talk; its experiment model (dataset, task, evaluators) matches the slide's `run_experiment` call (Inference).
- Anthropic: the hypothetical "Fable" model upgrade (plain mention).

## Concepts

- [[Evaluation Engineering]]: the five-step regression loop and the per-dimension CI gate.
- [[Eval Datasets]]: four kinds of cases from production traces, including successes to protect.
- [[LLM-as-Judge]]: binary task-completion judge next to a code evaluator.
- [[Agent Observability]]: traces as the source of truth for runtime behaviour.
- [[Self-Improvement Loop]]: agents reading traces to investigate and propose fixes, as a stated direction.
- [[Error Analysis]]: known failures found by filtering on failing evals; manual investigation called the bottleneck.
- [[User Simulation]]: relevant to how a confirm-first agent can be replayed offline (Open Questions).
- [[Human Evaluation]]: mentioned only as the manual review that judges automate.
- [[Agent Skills]]: Arize's skills repository for coding agents.

## Notable Quotes

- "The diff tells you what changed, but the trace tells you what actually happened." (05:30)
- "A single quality score averages tradeoffs away." (slide, 08:24)
- "Gate on each critical dimension, not on one overall score." (slide, 11:14)
- "Every failure should become a test." (slide, 17:16)
- "If your coding agents are pushing PRs ... they're pushing PRs blind." (18:23)

## Transcript Corrections

- 00:01 "Sophia Yakoubovitch" → "Sofia Jakovcevic" (title, slide)
- 11:48 chapter "Arise" → "Arize" (description, slides, VOCABULARY.md)
- 08:24, 08:52, 09:19 "LM as a judge", "the LM" → "LLM-as-a-judge", "the LLM" (slide "LLM-AS-A-JUDGE", VOCABULARY.md)
- 16:28 "a prompt change, model tool scale, policy change" → "a prompt, model, tool, skill, or policy change" (slide "Edit a prompt, model, tool, skill, or policy")
- 10:26 "the new Fable model" kept as Fable (VOCABULARY.md: Anthropic model family)
- 09:19 "turned a quantitative measurement into a qualitative score" is a slip of the speaker, not a recognition error; paraphrased as subjective metric → numeric score, which matches her earlier sentence (08:24)

## Open Questions

- Offline or production? The −17 task-completion drop is first described as found in production evals a week after shipping, and explained by users leaving the session when asked to confirm (03:27–04:06); the slides show it as an offline candidate experiment. Inference: when a dataset row is a recorded user input replayed against the new agent, nobody answers the confirmation question, so "incomplete" may measure the missing reply, not real user abandonment, unless a simulated user answers it. The talk does not say how the offline runs handle multi-turn replies. See [[User Simulation#Open Questions]].
- Gate noise: on the 100-row demo dataset, "no drop over 0.02" allows two items to change, while LLM-judge pass rates on samples that size have intervals of several points (compare [[Lyft]]'s 84% vs 88% example on 50 traces, [[2026-07-19 Build Evals That Actually Matter]]). The talk does not mention repeats, intervals or judge noise. See [[Evaluation Engineering#Open Questions]].
- Judge calibration: the CI gate trusts two LLM judges (`task_completion`, `action_safety ≥ 0.95`), but the talk does not mention aligning them with human labels, which her colleague [[SallyAnn DeLucia]] names as the next step after a first judge ([[2026-10-25 How to Write Your First AI Eval]]). See [[LLM-as-Judge#Open Questions]].
- "We don't need to synthesize data": she starts from production traces only; [[Laurie Voss]] (also Arize) starts with synthetic queries before production traffic exists ([[2026-10-05 From Vibes to Production]]). Inference: they answer different stages (before and after launch).
- Agent-made fixes: the talk ends on agents that "fix themselves" but shows no agent investigation, proposal or approval rate. See [[Self-Improvement Loop#Open Questions]].
  - Partly answered by her colleague Fuad Ali's workshop the day before (12 October 2026), which demonstrates the agent investigation (Signal finding a planted bug in 6 minutes), a drafted fix PR and a validating experiment at 88.9%, still with no approval rate; his slide cites this talk's 0.89 → 0.72 example ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
- The final candidate (+18 action safety, +6 task completion) is spoken only; the frame does not show readable numbers and no per-dimension gate result for it is given.
