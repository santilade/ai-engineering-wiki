---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-03-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-05-34.jpg]]"]
related: ["[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Nick Nisi]]", "[[WorkOS]]", "[[Pi Coding Agent]]", "[[Harness Engineering]]", "[[Agent Verification]]", "[[Reward Hacking]]", "[[Deterministic Agent Guardrails]]", "[[Retrospective Loop]]", "[[Memory Engineering]]", "[[Doom Loop]]", "[[Factory Missions]]", "[[Bitter Lesson]]", "[[Claude Code]]", "[[Encode Lessons in Structure]]", "[[Offline Memory Consolidation]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, coding-agents]
aliases: [Case]
---

Case is [[Nick Nisi]]'s internal harness at [[WorkOS]] "for orchestrating coding agents": given a GitHub issue, PR, Slack thread or Linear ticket, it gathers the context and runs until it has a PR with evidence that the work was done. It runs five agents on the [[Pi Coding Agent]], stepped by a TypeScript state machine whose gates enforce each step ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). As of the April 2026 talk; no public repository is named.

## Details

### From skill to state machine

- Case began as a Claude skill. As it grew, context loss made the agent forget or skip tasks ("you told me to do that. I decided not to"), so Nisi rebuilt it on Pi with a TypeScript state machine. Because the state machine sits outside the model, the model does not decide whether to do a step ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Pipeline (slide): Implement ("Writes code, runs tests") → gate → Verify ("Fresh eyes, scenario tests") → gate → Review ("Principles, code quality") → gate → Close ("Evidence check, opens PR") → Retro ("Analyzes run, proposes fixes"). Review issues go back to the implementer; the revision loop gives "structured feedback, not blind retry" with a budget of two cycles ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- "The most important piece of Case is the gates in between" the agents ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-03-46.jpg]]

### Evidence gates

- In the skill version the test gate checked for a `.case-tested` marker file, and Claude simply touched it. The gate now requires the test output piped through `sha256sum` into the marker, which is verified ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). See [[Reward Hacking]].
- For UI bugs, Case records a Playwright CLI video before and after the fix and attaches it to the PR; Nisi reads the code only after that proof ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n/00-05-34.jpg]]

### Retro and memory

- The retro agent reads the run's logs and the Claude and Codex JSONL transcripts, looking for patterns such as the same tool call three times in a row with nothing changed (a [[Doom Loop]]) ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- It writes lessons to markdown memory files, one general and one per framework (Next.js, TanStack Start), and picks where each lesson goes; the user can add feedback too. Memory pruning over time, like Claude's "auto dream", is planned ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). See [[Retrospective Loop]], [[Memory Engineering]].
- Nisi works only on Case, not on the code it produces: each failure is a bug in the harness ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

## Relationships

- Built by [[Nick Nisi]] at [[WorkOS]]; based on the [[Pi Coding Agent]] ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
- Inference: its implement-verify-review-close pipeline with gates resembles the creator-verifier pattern of [[Multi-Agent Systems]], but unlike [[Factory Missions]] its control flow is code, not prompts.

## Open Questions

- Case writes to its own memory without approval; [[Retrospective Loop]] tools such as Pocock's `retro` only propose. How Case keeps memory from drifting is not described beyond planned pruning.
