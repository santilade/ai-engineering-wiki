---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]"]
related: ["[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[LangChain]]", "[[LangSmith]]", "[[LangChain Deep Agents]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[Harness Engineering]]", "[[Fine-Tuning]]", "[[LLM-as-Judge]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[Agent Benchmarks]]", "[[Automatic Prompt Optimization]]", "[[Context Compaction]]", "[[Error Analysis]]", "[[Evaluation Engineering]]", "[[Human-in-the-Loop]]", "[[Offline Memory Consolidation]]", "[[Open-Weight Models]]", "[[Reward Hacking]]", "[[Self-Hosted Inference]]", "[[Self-Improvement Loop]]"]
supersedes: []
superseded_by: []
tags: [evals, observability, continual-learning, harness-engineering, people]
aliases: [Vivek, Vtrivedy10]
---

Vivek Trivedy leads applied research at [[LangChain]]. He argues that improving agents is a data mining problem: agents should read other agents' traces at scale, and what they find becomes fine-tuning data, evals and summaries for humans ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).

## Details

- Talk "Improving Agents is a Data Mining Problem" (AI Engineer World's Fair, Memory & Continual Learning track, 1 July 2026): "Every Continual Learning Company Is an Observability Company" (slide). Also: open models judging traces on Harvey's LAB legal benchmark at up to about 100x lower cost than frontier models (vendor-reported), the "sandwich" of harness engineering, fine-tuning and harness engineering again, dense feedback from traces, and continual learning across training data, harness updates and memory ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- Did his PhD on adding new algorithms to scikit-learn; he reads agent improvement as "model harness task fit", the ML fitting process carried over to agents ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- Author of the LangChain post "Improving Deep Agents with harness engineering" (2026-02-17): with the model fixed, [[LangChain Deep Agents]] rose from 52.8% to 66.5% on Terminal Bench 2.0 ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Loop Engineering Research]]). Inference: this is the Terminal-Bench trace-reading experiment his talk mentions without numbers ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- Online: https://x.com/Vtrivedy10, https://www.vtrivedy.com/ ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).

## Relationships

- Works at [[LangChain]]; presents [[LangSmith]] Engine, its trace-mining product ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- Positions: [[Agent Observability]] and [[Continual Learning]] are one problem; [[Harness Engineering]] before [[Fine-Tuning]]; open models as [[LLM-as-Judge|trace judges]] ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).
- See also: [[Agent Benchmarks]], [[Automatic Prompt Optimization]], [[Context Compaction]], [[Error Analysis]], [[Evaluation Engineering]], [[Human-in-the-Loop]], [[Offline Memory Consolidation]], [[Open-Weight Models]], [[Reward Hacking]], [[Self-Hosted Inference]], [[Self-Improvement Loop]].
