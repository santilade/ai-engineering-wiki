---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-02-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-32-30.jpg]]", "[[raw/evals/ai-engineer/2026-11-05-how-netflix-evaluates-ai-when-theres-no-right-answer-cameron]]"]
related: ["[[2026-07-19 Build Evals That Actually Matter]]", "[[Evaluation Engineering]]", "[[User Simulation]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[Post-Training]]", "[[LangGraph]]", "[[LangSmith]]", "[[Multi-Agent Systems]]", "[[Uber]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]", "[[Human Evaluation]]", "[[Harness Engineering]]", "[[Human-in-the-Loop]]", "[[Self-Improvement Loop]]"]
supersedes: []
superseded_by: []
tags: [evals, enterprise, customer-support, llm-agents]
aliases: [Lyft Customer Care Agent, Lyft UserLM, Lyft Builder Platform]
---

Lyft, the ride-hailing company, appears in the wiki through its customer-support AI agents: a multi-agent system on [[LangGraph]], built for riders and drivers by its data science and ML teams for "a year [or] two" by mid-2026, and the eval lifecycle around it ([[2026-07-19 Build Evals That Actually Matter]]). Its description says these agents resolve about a third of all customer issues, "millions of conversations a month" (self-reported, not shown in the talk).

## Details

### Customer care agents (AI Engineer World's Fair, July 2026)

- Speakers: Nick Ung (data science manager, leads data science for safety and customer care) and Akshay Sharma (senior ML engineer, tech lead of the customer care agent architecture and of the Builder Platform he co-founded with Ung) ([[2026-07-19 Build Evals That Actually Matter]]).
- Agents are [[LangGraph]] graphs with context management, a RAG pipeline, tools and a system prompt, traced in [[LangSmith]]; online, LLM judges and human annotators grade production traces ([[2026-07-19 Build Evals That Actually Matter]]). See [[Agent Observability]].
- Offline evals before launch: a τ²-Bench-style simulator in which a user LLM with an intent, world state and persona talks to the agent; judges plus code assertions on tool calls (for example whether a concession was granted) grade the trajectories ([[2026-07-19 Build Evals That Actually Matter]]).
- The first simulated user, Claude, was "too nice" and gave "90%+" pass rates; Lyft fine-tuned a user model on Lyft user messages and added personas (bypasser, refund seeker, AI skeptic), which lowered scores, as intended ([[2026-07-19 Build Evals That Actually Matter]]). See [[User Simulation]].
- Judges: DeepEval's pre-built scalar metrics proved not actionable; Lyft moved to binary rubrics written with operations and quality teams (an "education rubric" on when to educate and when to escalate to a live agent), validated as classifiers on about 100 labels split 20/40/40 ([[2026-07-19 Build Evals That Actually Matter]]). See [[LLM-as-Judge]].
- Rules send failed production traces to an annotation queue where PMs and QA write free-form failure modes; an error-analysis loop runs weekly or bi-weekly ([[2026-07-19 Build Evals That Actually Matter]]). See [[Error Analysis]].
- Planned as of July 2026: a config-driven eval harness (tasks, datasets, personas, adapters, scorers) to replace scripts scattered across notebooks, run locally, in pre-commit hooks and in CI/CD; and post-training (SFT on excellent traces, RL with a reward model built from years of user signal) ([[2026-07-19 Build Evals That Actually Matter]]). See [[Continual Learning]], [[Post-Training]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-32-30.jpg]]

## Relationships

- A ride-hailing peer of [[Uber]], whose evals talk at the same conference covers a multimodal Uber Eats agent with auto-tuning and no human in the loop; Lyft keeps people in the tuning loop and puts more weight on simulation and statistics ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]) ([[2026-07-19 Build Evals That Actually Matter]]). Inference: the comparison is the wiki's, see [[2026-07-19 Build Evals That Actually Matter#Compared with Uber's closed-loop evals]].
- A Netflix counterpart: Cameron Wolfe's roadmap has the same offline → production loop but inserts a calibrated human evaluation step between offline judges and the A/B test ([[2026-11-05 How Netflix Evaluates AI When There's No Right Answer]]). See [[Human Evaluation]].
- See also: [[Harness Engineering]], [[Human-in-the-Loop]], [[Self-Improvement Loop]].

## Open Questions

- No production results: resolution rate, the pass rate after the fine-tuned user model, and judge precision and recall are not given ([[2026-07-19 Build Evals That Actually Matter]]).
- What is the Builder Platform? It is named only in the speaker bio ([[2026-07-19 Build Evals That Actually Matter]]).
