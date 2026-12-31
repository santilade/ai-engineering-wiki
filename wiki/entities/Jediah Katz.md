---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-01-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-13-30.jpg]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]"]
related: ["[[2026-10-19 Is the Agent Harness Dead]]", "[[SpaceX AI]]", "[[Cursor]]", "[[Grok Bot]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Context Engineering]]", "[[Progressive Disclosure]]", "[[Prompt Caching]]", "[[poteto]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-08-10 How Codex Works]]", "[[Agent Sandboxing]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[Stephanie Jarmak]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Codex]]", "[[Philipp Schmid]]", "[[Stanislav Zmiev]]", "[[Thariq Shihipar]]", "[[Agent Benchmarks]]", "[[Agent Permissions]]", "[[Bash Is All You Need]]", "[[Bitter Lesson]]", "[[Deterministic Agent Guardrails]]", "[[Gardening Loops]]", "[[Long-Running Agents]]", "[[Orchestration Engineering]]", "[[Prompt Engineering]]", "[[Software Factory]]", "[[Tool Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness]
aliases: [Jediah, "@jediahkatz", jediahkatz]
---

Jediah Katz is an agent-harness engineer at [[SpaceX AI]] (slide: "Agent Harness, SpaceX Super Intelligence") who joined [[Cursor]] early in 2025 and calls himself its longest-tenured engineer on the agent harness; he moved to SpaceX with its acquisition of Cursor and works on the [[Grok Bot]] harness ([[2026-10-19 Is the Agent Harness Dead]]).

## Details

- Talk "Is the Agent Harness Dead?" (slide title "The Model Ate the Coding Harness. Now What?") at AI Engineer New York, 14 Oct 2026: harnesses no longer add coding intelligence because of the [[Data Flywheel]], but the harness still opens new frontiers and owns infrastructure, trust and efficiency ([[2026-10-19 Is the Agent Harness Dead]]). See [[Harness Engineering]].
- Works mainly in the harness's context and orchestration layer (prompts, tools, memory, compaction, model routing, guardrails) ([[2026-10-19 Is the Agent Harness Dead]]).
- With a colleague (Stefan), wrote about removing guardrails from Cursor's harness that had patched model gaps, such as a small apply-edit model and coding-specific instructions ([[2026-10-19 Is the Agent Harness Dead]]).
- Spent about a month (September 2026) on Grok Bot harness efficiency: routing, caching, dynamic context usage and token efficiency gave 10% more effective usage on average (up to 35% for heavy users), and Grok Bot became "3x faster" (time to reply down 65% at P50, 72% at P90), per his tweets on the slide ([[2026-10-19 Is the Agent Harness Dead]]). See [[Prompt Caching]].
- Author of Cursor's "dynamic context discovery" post (2026-01-06): long tool outputs written to files, MCP tool descriptions synced to a folder, on-demand MCP loading that cut tokens by 46.9% ([[2026-11-30 Context Engineering Research]]). See [[Progressive Disclosure]].
- On X as @jediahkatz ([[2026-10-19 Is the Agent Harness Dead]]).

## Relationships

- Colleague of [[poteto]], who also works on [[Grok Bot]] ([[2026-10-19 Is the Agent Harness Dead]], [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- See also: [[2026-10-26 The Bitter Lesson Ate Your AI Factory]], [[Codex]], [[Stanislav Zmiev]], [[Thariq Shihipar]], [[Agent Benchmarks]], [[Agent Permissions]], [[Bash Is All You Need]], [[Bitter Lesson]], [[Deterministic Agent Guardrails]], [[Gardening Loops]], [[Long-Running Agents]], [[Orchestration Engineering]], [[Prompt Engineering]], [[Software Factory]], [[Tool Engineering]].

## Open Questions

- The colleague's name is heard as "Stefan"; the joint post is not linked or ingested.
- [[Philipp Schmid]] (November 2026) tests Katz's bash-only thought experiment: his bash-only harness scored highest on 350+ tasks, though plain bash only was also the most expensive harness per task ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Harness Engineering#Open Questions]].
- Harness effect: [[Stephanie Jarmak]] (October 2026) shows a third-party chart where swapping only the harness (OpenHands vs "PI") flipped the ranking of Claude Opus 5 and GPT-6 Astra on 63 no-GPU coding tasks, a 30-point gap, against Katz's studies in which harness choice "barely moved" scores ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]). The benchmarks and models differ, and her chart has one run per cell.
