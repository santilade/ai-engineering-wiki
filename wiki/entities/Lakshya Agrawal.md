---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]", "[[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]"]
related: ["[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[Automatic Prompt Optimization]]", "[[2026-11-30 Prompt Engineering Research]]", "[[Post-Training]]", "[[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, person, prompt-optimization, software-factories, evals]
aliases: [Lakshya A. Agrawal, LakshyAAAgrawal]
---

Creator of GEPA, the reflective prompt optimizer, and a PhD student at UC Berkeley's Sky Computing Lab; first author of the GEPA paper (Agrawal et al., July 2025, ICLR 2026 oral) ([[2026-11-30 Prompt Engineering Research]]) and speaker at the AI Engineer World's Fair 2026 on GEPA and `optimize_anything` ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).

## Details

- Thesis: RL with verifiable rewards keeps only an O(1) score per rollout; reflecting on the full trace in text space and editing a prompt is far more sample-efficient, and a Pareto pool of candidates keeps the search out of local optima ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]). See [[Automatic Prompt Optimization#GEPA and optimize_anything]].
- Extends the method to any text artifact with a score (`optimize_anything`), to agent skills (gskill) and to co-optimizing weights and prompts (fast-slow learning) ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).
- Positions: prompt optimization matters more, not less, as models improve, because better instruction followers profit more from precise task descriptions; for subjective tasks, learn the judge from about 50 annotated production traces first ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).
- Handles (talk description): x.com/LakshyAAAgrawal, lakshyaaagrawal.github.io ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]).
- GEPA's `optimize_anything` in a practitioner's hands: Mahmoud Mabrouk (Agenta) calibrates a policy judge with it, rewriting the default reflection template, and reports 62.5% → 76.8% validation accuracy (April 2026) ([[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]).

## Relationships

- [[Automatic Prompt Optimization]]: GEPA is its main research example.
- [[Post-Training]]: positions GEPA as an alternative to GRPO when rollouts are scarce.
