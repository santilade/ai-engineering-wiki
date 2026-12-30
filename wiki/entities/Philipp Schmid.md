---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]"]
related: ["[[Harness Engineering]]", "[[Tool Engineering]]", "[[Manus]]", "[[Andrej Karpathy]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Skill Evals]]", "[[Agent Skills]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Matt Pocock]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, person]
aliases: [Phil Schmid, philschmid]
---

Staff Engineer at Google DeepMind, working on Gemini, Gemma, the Gemini API and agents; blog at philschmid.de ([[2026-07-14 Don't Ship Skills Without Evals]]). Author of "The importance of Agent Harness in 2026" (2026-01-05), a piece on [[Harness Engineering]] that argues for light harnesses that can be deleted as models improve ([[2026-11-30 Harness Engineering Research]]), and speaker of "Don't Ship Skills Without Evals" (AI Engineer World's Fair, July 2026) on [[Skill Evals]] ([[2026-07-14 Don't Ship Skills Without Evals]]).

## Details

### On agent harnesses (January 2026)

- Analogy: the model is the CPU, the context window is RAM, the harness is the operating system and the agent is the application. A harness is "more than a framework, it comes with batteries included": prompt presets, tool-call handling, lifecycle hooks, planning, filesystem access and sub-agents ([[2026-11-30 Harness Engineering Research]]).
- "Build to delete": keep the harness light so logic can be removed when a new model makes it unnecessary. Schmid reports that Vercel removed 80% of its agent's tools and that [[Manus]] rebuilt its harness five times in six months ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Tool Engineering Research]]).
- Over-engineered control flow breaks with each model update ([[2026-11-30 Harness Engineering Research]]).
- "The harness is the dataset": captured trajectories are the competitive edge ([[2026-11-30 Harness Engineering Research]]).

### On skill evals (July 2026)

- "Everyone uses skills, no one has evals"; ship a skill only with an eval suite, as you would not merge code without tests ([[2026-07-14 Don't Ship Skills Without Evals]]).
- Agents we use vs. agents we build: a developer recovers when a skill does not fire, a customer leaves; production agents have only model-invoked skills, so their reliability bar is higher ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Agent Skills]].
- Capability skills (temporary) vs. preference skills (durable); retire a skill when an ablation shows the model no longer needs it, and keep its eval ([[2026-07-14 Don't Ship Skills Without Evals]]).
- Method: 10–20 real prompts (happy path, negative, production traces), regex checks first and [[LLM-as-Judge]] selectively, isolated runs, several trials, several harnesses; at Google DeepMind a skill PR merges only with positive Skill Lift ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals]].
- Case study: a skill for the Gemini Interactions API lifted Gemini models from 6.8–28.2% to 89.7–96.6% on 117 cases ([[2026-07-14 Don't Ship Skills Without Evals]]).

## Relationships

- The CPU and RAM half of the analogy matches the one credited to [[Andrej Karpathy]] (LLM = CPU, context window = RAM) ([[2025-07-02 LangChain Context Engineering for Agents]]). Inference: Schmid extends it with the harness as operating system.
- [[Jediah Katz]] makes the same "build to delete" point: "Harnesses will be designed to be deleted", and his [[Data Flywheel]] (harness tasks become training data, so the model absorbs the harness) is close to Schmid's "the harness is the dataset" ([[2026-10-19 Is the Agent Harness Dead]]).
- Credits [[Matt Pocock]] for the no-ops tip and recommends his `writing-great-skills` skill ([[2026-07-14 Don't Ship Skills Without Evals]]); Inference: his view that production agents need trigger evals runs against Pocock's avoidance of them, though Schmid does not address Pocock's position (see [[Skill Evals#Open Questions]]).
- Inference: his rule to retire capability skills as models improve is the skill-level version of his "build to delete" for harnesses.

## Open Questions

- Schmid's "five times in six months" for Manus conflicts with the Manus post's "rebuilt four times"; the periods may differ ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Context Engineering Research]]).
