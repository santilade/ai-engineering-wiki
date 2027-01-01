---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]"]
related: ["[[LLM-as-Judge]]", "[[TypeSafe AI]]", "[[Evaluation Engineering]]", "[[Agent Verification]]", "[[Multi-Agent Systems]]", "[[Human Evaluation]]", "[[Code Review Agents]]"]
supersedes: []
superseded_by: []
tags: [evals, llm-as-judge, decision-models, production-agents]
aliases: [Your LLM Judge Is Hallucinating Too, Your Judge Is Hallucinating Too]
---

An 11-minute talk at AI Engineer Code Summit (posted 28 November 2026) by Brian Kennedy, principal engineer on ZoomInfo's agentic platform. ZoomInfo's step judge, one LLM that grades every step of customer-built multi-agent workflows, was right only 65% of the time on 500 hand-labelled production steps, mostly because it believed the agent's confident report over the tool results. Replacing its one "is this good?" question with one accept/redo/stop choice plus seven yes/no questions, answered in one call by [[TypeSafe AI]]'s Jev decision model with an LLM fallback for unsure cases, caught about twice as many failed tools in shadow mode and was 10x faster and 40x cheaper (ZoomInfo-reported). Video: https://www.youtube.com/watch?v=DQwcuXgAIA0

## Key Points

### The story vs the receipts

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-00-50.jpg]]

- A real step output: the agent reported it "scheduled and queued the personalized outreach email in Salesforce ... for automatic outreach execution on Tuesday", and the judge accepted it (00:22) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-01-22.jpg]]

- The tool results ("receipts") show `salesforce · create` failed with an error the team wrote for exactly this case ("The record was NOT created; do not report this step as successful or fabricate a created record"), then a to-do task was created. No email was scheduled, and the agent has no tool that can send one: "The agent fabricated a send. The judge rubber-stamped it" (00:51–01:42) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).
- The same risk applies to any model judging another model's work: a code reviewer, an eval grader, a supervisor in the loop. A code review agent that reads the PR description ("I fixed the bug, added tests") before the diff leans on it in the same way (01:42, 05:13) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). See [[LLM-as-Judge]], [[Code Review Agents]].

### One judge for every kind of job

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-03-00.jpg]]

- Agent Teams, a multi-agent orchestration layer in ZoomInfo's GTM Studio, coordinates specialized agents (each with its own role, instructions and tools such as Salesforce, HubSpot and Slack) to run go-to-market workflows: find companies, research them, write an email, log it in the CRM. They write records and send messages in customers' systems (02:01–02:40) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). See [[Multi-Agent Systems]].
- After every step a second model decides: next step, redo it, or stop the job. Customers build workflows with any agent and tool in any order, so one judge must grade almost infinite permutations. "The judge can tell whether the work looks finished, but what it can't tell is whether the work was right", because "right" depends on each job (02:40–03:34) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

### Measuring the judge

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-04-32.jpg]]

- Offline eval: 500 real production steps with the judge's decisions; a larger frontier model regraded each (accept or send back), then the team hand-checked every grade and kept their own call where they disagreed, giving a reference label per step (03:34–04:17) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). See [[Human Evaluation]].
- The judge was right 65% of the time, "more or less a coin flip", and accepted 118 steps it should have sent back, more than one in four of its accepts. The most common miss: the report claims an action that no tool call performed (04:17–04:46) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-04-46.jpg]]

- The judge had both the story (the agent's confident, well-written summary) and the receipts (errors telling the agent not to make up the record), and went with the story (04:47–05:31) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

### Small yes/no questions instead of one big one

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-06-30.jpg]]

- The obvious fix, tuning the judge (a judge per kind of work, criteria per use case), would be "a prompt tuning project that never ends": a custom judge for every use case, kept up to date. Instead: the same short list of small yes/no questions for every step, each answerable by looking at the receipts (05:31–06:31) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).
- They answer them with Jev, "a [typed] decision model, not a generative model": it takes structured facts and a list of typed questions (yes/no or a choice from a fixed list), returns a probability per answer and answers all questions in one call. Inputs: the instructions, the input, the receipts (every tool call and whether it succeeded or failed) and the agent's report. Outputs: one choice (accept, redo, stop), which makes the decision, and seven yes/no questions that explain why, decide between redo and stop, and go into the feedback the agent gets on a redo (06:31–07:39) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). The seven questions are not listed. See [[TypeSafe AI]].

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-08-18.jpg]]

- On the email step the LLM judge accepted in about 2.5 s; Jev returned accept 0.00, redo 0.97, stop 0.03 in about 0.2 s. The decision uses the probability of accept: 0.30 or higher accepts, 0.05 or lower redoes or stops, anything between goes to the LLM judge. The cutoffs were picked on the 500 labels (07:39–08:19) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

### Two proofs (ZoomInfo-reported)

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-08-44.jpg]]

- Proof 1, the 500 offline steps: Jev was confident on about seven in ten; of those, the LLM judge had accepted 82 bad steps and Jev caught 74 (08:19–08:44) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-09-12.jpg]]

- Proof 2, shadow mode: both judges read every step, only the LLM judge decides, and Jev's verdict is saved without affecting the run, giving 37,000 verdicts. Of 728 steps where a tool call clearly failed, the LLM judge caught 294 and Jev 623. The fake-email step ran 1,081 times, the agent almost always claiming it scheduled an email; the LLM judge caught it once, Jev 876 times (08:44–09:42) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). See [[Evaluation Engineering]].

![[raw/assets/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo/00-09-52.jpg]]

- "Every step waits on the judge": Jev was 10x faster (2.5 s → 0.2 s per verdict) and 40x cheaper per verdict (09:42) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

### Next: post-condition checks, and what to do today

- Post-condition checks add questions that depend on which tool the step called, known up front from the tool itself: after a send tool, was the message delivered? After a write, does the record exist? They go into the same Jev call with the seven questions (10:01–10:30) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]). See [[Agent Verification]].
- His recipe: pick one judgment in your system (a code review, an eval grade); rewrite it as a few yes/no questions answerable from the evidence; build it; ship it in shadow mode next to the current judge without letting it decide; read the cases where the two disagree. "We had trusted our judge until we measured it. Measure yours" (10:31–11:22) ([[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]).

## Entities

- [[TypeSafe AI]] (Jev). ZoomInfo (Agent Teams, GTM Studio), Salesforce, HubSpot and Slack are plain mentions; Brian Kennedy has no page.

## Concepts

- [[LLM-as-Judge]], [[Evaluation Engineering]], [[Agent Verification]], [[Multi-Agent Systems]], [[Human Evaluation]], [[Code Review Agents]].

## Notable Quotes

- "The agent fabricated a send. The judge rubber-stamped it." (slide 02:00)
- "The judge can tell whether the work looks finished, but what it can't tell is whether the work was right." (03:12)
- "Don't trust your judge. Measure it." (closing slide 11:22)

## Transcript Corrections

- 02:01 "Zoom Info" → ZoomInfo (slide logo, description)
- 06:31 "a type decision model", "a type question" → typed decision model, typed question (context; description "yes-or-no questions answered by Jev")
- 08:31 "One of those steps" → "Of those steps" (context, slide "82 bad steps the LLM judge accepted")
- Jev spelling confirmed by slides ("WITH JEV", "Jev caught 74")

## Open Questions

- All figures are ZoomInfo's own, on its own reference labels (a frontier model's grades corrected by the team); the seven questions, the models, and Jev's accuracy on the roughly 30% of steps routed to the LLM fallback are not given.
- The reference labels started from a larger model's regrade that humans then corrected; how many grades humans changed is not said, so the labels may lean toward that model's view.
- Against "one quality per judge" and Anthropic's one-combined-call finding (see [[LLM-as-Judge#Open Questions]]): here one decision-model call answers one choice plus seven yes/no questions together, with no measured comparison to seven separate calls.
