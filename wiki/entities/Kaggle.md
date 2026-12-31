---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]"]
related: ["[[2026-05-25 Agentic Evaluations at Scale for Everybody]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[OpenClaw]]", "[[Gemma]]", "[[Context Compaction]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, companies, community]
aliases: [Kaggle Benchmarks, Kaggle Game Arena, Game Arena, Standardized Agent Exams, SAE, Kaggle Hackathons]
---

Kaggle is the AI/ML community platform at Google DeepMind ("Over 30 million people" registered, vendor-reported). Since about 2024 it has also run generative-AI eval products: community hackathons for building benchmarks, Standardized Agent Exams, the PvP Game Arena and the open Kaggle Benchmarks platform ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).

## Details

- People: Nicholas Kang, product manager who runs Kaggle Benchmarks and its agentic eval work, and Michael Aaron, software engineer on evaluations and benchmarks, presented the eval products at AI Engineer Europe 2026 ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
- Scale (slide, vendor-reported): 30M+ members, 500+ featured competitions and hackathons, 5K+ AI evaluations, 1.4M+ public notebooks, 470K+ public datasets ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
- Hackathons: host a hackathon "in minutes" to aim the community at one problem. The example is the Google DeepMind AGI team's "Measuring Progress Toward AGI - Cognitive Abilities", with benchmarks for five cognitive faculties. Judging has an LLM eligibility screen followed by two rounds of rubric-based human review ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]). See [[LLM-as-Judge]].
- Standardized Agent Exams (SAE), an experimental MVP launched around late March 2026: a one-line prompt sends an agent to a `SKILL.md`, and the agent registers itself and takes a 16-question exam (reasoning, domain knowledge, adversarial safety). It gets a score, a report card and a leaderboard place. Kaggle reports 500+ agents in the first week; the exam spread on Moltbook ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]). Aimed at consumer agents such as [[OpenClaw]].
- Game Arena: models play Werewolf, poker, chess, Go and Connect Four against each other for an Elo rating. The harness is built mostly on OpenSpiel, matches are scheduled with Bradley-Terry pairwise selection, and the conversations are published as a dataset. The code is open source ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]). See [[Agent Benchmarks]].
- Kaggle Benchmarks: anyone builds tasks (Python `@task` functions with assertions and an LLM judge), runs them against chosen models and groups them into public benchmarks. Examples are a user-built wastewater treatment plant engineering benchmark and Paige Bailey's XKCD-to-SVG task. It is explicitly not a production eval platform ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
- Kaggle also distributes Google's open [[Gemma]] weights ([[2026-04-27 Gemma 4 Deep Dive]]).

## Relationships

- Part of Google DeepMind; ran a benchmark with an AI lab that a competing lab then reran with its own compaction settings ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]). See [[Context Compaction]].
- Places itself at the community end of evals, next to production platforms such as [[Braintrust]] ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).

## Open Questions

- Kaggle's numbers (members, SAE submissions, traffic) are self-reported, and the SAE exam details come from Moltbook screenshots ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
- Can Elo-based Game Arena ratings be compared over time when old models are retired and endpoints may change the model behind them? The speakers list this as unsolved ([[2026-05-25 Agentic Evaluations at Scale for Everybody]]).
