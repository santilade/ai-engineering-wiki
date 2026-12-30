---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]"]
related: ["[[Warp]]", "[[Warp Factories]]", "[[Ben Holmes]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Skill Evals]]", "[[Agent Skills]]", "[[LLM-as-Judge]]", "[[Claude Code]]", "[[Codex]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, evals]
aliases: [Skill Doctor, skill-doctor]
---

Warp Skill Doctor is a free agent skill from [[Warp]] (warp.dev/skilldoctor) that crawls a developer's local agent conversations (Claude Code, Codex, Pi and others), grades them once against scorer rubrics, and writes an "Agent Skill Report" with findings and proposed skill edits. It is the one-off, single-player version of the continuous loop in [[Warp Factories]] ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Details

- Scorers are markdown rubrics inside the skill (`.agents/skills/skill-doctor/scorers/efficiency.md`), each with labels and scores (for efficiency: 1, 0.8, 0.4, 0.2) and a pass line ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[LLM-as-Judge]].
- A run spawns an orchestrator and several scorer subagents that grade condensed transcripts in batches to save tokens, then a self-improvement step reads the scorers' notes and proposes skill changes; the run offers to apply them ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- The demo report (one project, harness Codex, 12 conversations, 19 skills installed, 16 used): grade B, overall 83, with sub-scores for efficiency, code quality, procedure compliance, verbosity and skill coverage. Findings included pushes to the wrong PR branch, skills that existed but did not trigger, and UI defects found by the user after the agent said it was done ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).
- Each suggested change cites failed session IDs and the failing scorer, then shows a diff: a new `push-to-pr` skill, rewritten trigger descriptions for `writing-tests` and `changelog`, and port handling for parallel worktrees in `test-desktop-app` ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Skill Evals]].
- Holmes calls the one-shot run a source of "low-hanging fruit" and says it should really run continuously; the report links to Warp Factories for "continuous scoring · continuous skill tuning" ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]).

## Relationships

- Made by [[Warp]]; presented by [[Ben Holmes]]. A transcript-mining tool in the family of the [[Retrospective Loop]], scoped to skills.

## Open Questions

- Same name, different tool? The workbook lists a Claude Code `/skill-doctor` that finds never-invoked skills ([[2026-10-13 Modern AI Engineering Workbook]]); Warp's Skill Doctor grades transcripts and proposes edits. The sources do not say whether they are related.
