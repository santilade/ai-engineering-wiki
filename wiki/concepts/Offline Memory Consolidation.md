---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]"]
related: ["[[Memory Engineering]]", "[[Letta]]", "[[Loop Engineering]]", "[[LLM Wiki]]", "[[Anthropic]]", "[[Self-Improvement Loop]]", "[[2026-11-30 Memory Engineering Research]]", "[[Inner Loop and Outer Loop]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Continual Learning]]", "[[Oracle]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Dreaming, Sleep-Time Compute, Sleep-Time Agents]
---

A second, offline process that reviews an agent's logs and memory between tasks to fix wrong notes, write new ones, build structured representations and decide what to preload next time ([[2026-11-30 Memory Engineering Research]]). [[Letta]] calls it sleep-time agents; [[Anthropic]] calls it "dreaming" ([[2026-11-30 Memory Engineering Research]]).

## Explanation

- Letta shipped sleep-time agents in April 2025 (blog post 2025-04-21): a second agent edits shared memory blocks in the background ([[2026-11-30 Memory Engineering Research]]).
- Anthropic (November 2026): in "dreaming" the agent reviews its logs offline to fix errors, write notes, build representations and decide what to preload ([[2026-11-30 Memory Engineering Research]]).
- It is a second, offline loop next to the task loop ([[2026-11-30 Memory Engineering Research]]).
- Advice: focus consolidation on facts that are likely to change, and tune its frequency to how often memory is read ([[2026-11-30 Memory Engineering Research]]).

## Examples

- In a Pokémon test, dreaming corrected a wrong landmark note against the transcript, and only the corrected run reached Cerulean City ([[2026-11-30 Memory Engineering Research]]).
- Over 128 dreaming sessions, wiki-only accuracy rose from 13% to 48% ([[2026-11-30 Memory Engineering Research]]).
- On Letta's FrontierMemory benchmark the top score was Letta Dream at 73.3%; this is Letta's own benchmark ([[2026-11-30 Memory Engineering Research]]).
- [[Nick Nisi]] (April 2026) plans to add memory pruning to [[Case Harness|Case]] "like that auto dream thing that Claude is now doing where it can kind of prune its memory over time" ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]). Inference: this is the Claude Code form of Anthropic's dreaming.

- Scheduled promotion ([[Ignacio Martinez]], [[Oracle]], 2026): a scratchpad on the filesystem holds short-term working memory and "a scheduled pipeline promotes what is worth keeping into long-term memory in tables"; the semantic-layer catalog is likewise refreshed on a schedule so it tracks drift ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Inference: this is consolidation as a batch job rather than an agent that reviews its own logs.
- Workflow promotion: a long successful workflow is distilled into an improved SKILL.md and the old version retired ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). See [[Continual Learning]].

## Related Ideas

- [[Memory Engineering]]: consolidation is one of its techniques, aimed at drift and staleness ("memory rots") ([[2026-11-30 Memory Engineering Research]]).
- [[Loop Engineering]]: consolidation adds an outer, offline loop ([[2026-11-30 Memory Engineering Research]]).
- [[LLM Wiki]]: the wiki's lint pass (contradictions, stale claims, orphans) plays a similar maintenance role for a human-curated knowledge base. Inference.
- [[Self-Improvement Loop]]: both turn past runs into better future behaviour; consolidation edits memory, while self-improvement loops usually edit prompts, skills or the environment. Inference.

## Open Questions

- All evidence comes from the vendors who sell the feature (Anthropic, Letta) ([[2026-11-30 Memory Engineering Research]]).
- Visibility: [[Ben Holmes]] ([[Warp]]) argues that with memory and dreaming "it's very invisible what the agent actually decided or what takeaways that it got", and prefers scoring with a dashboard plus PRs a human reviews ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
