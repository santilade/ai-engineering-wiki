---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/dex-horthy]]"]
related: ["[[Context Engineering]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Ralph Loop]]", "[[Prompt Caching]]", "[[Claude Code]]", "[[Codex]]", "[[Cognition]]", "[[Google ADK]]", "[[Claude Agent SDK]]", "[[Phase Boundaries]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[poteto]]", "[[LangChain]]", "[[Anthropic]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[Multi-Agent Systems]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Factory AI]]", "[[2026-12-06 Why Software Factories Fail]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Compaction, Auto-Compact, Context Compression, Frequent Intentional Compaction]
---

Replacing older turns of an agent's conversation with a summary once a threshold is reached, so a long-running agent stays inside its context window ([[2026-11-30 Context Engineering Research]]). It is the standard way to keep a single agent loop alive, but it is lossy, and several sources prefer a fresh window rebuilt from files ([[2026-11-30 Loop Engineering Research]]; [[2026-11-30 Claude Prompting Best Practices]]).

## Explanation

- Anthropic: summarize near the limit and restart with the summary. [[Claude Code]] keeps architectural decisions, unresolved bugs, implementation details and the five most recent files. Tune the summary prompt for recall first, then precision. Clearing old tool results is the lightest form ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[LangChain]]: Claude Code auto-compacts after 95% of the window; other forms are recursive or hierarchical summarization and trimming by heuristics or trained pruners such as Provence ([[2025-07-02 LangChain Context Engineering for Agents]]).
- [[Cognition]] uses a fine-tuned small model to compress history into key details, events and decisions, and says this is hard to get right ([[2025-06-12 Don't Build Multi-Agents]]).
- Vendor APIs: Anthropic server-side compaction (beta `compact_20260112`), which Anthropic docs prefer over client-side SDK compaction; the OpenAI Responses API `context_management` with `compact_threshold`, and a stateless `/responses/compact` endpoint that returns an encrypted compaction item ([[2026-11-30 Context Engineering Research]]).
- [[Google ADK]] compacts asynchronously over a sliding window and writes the summary back to the session log; OpenAI advises compacting "after major milestones" ([[2026-11-30 Context Engineering Research]]).
- [[Codex]] compacts automatically when tokens pass `auto_compact_limit`; the [[Claude Agent SDK]] compacts as the limit nears ([[2026-11-30 Loop Engineering Research]]).

## Examples

- HumanLayer (Dex Horthy, 2025-08), "frequent intentional compaction": a research-plan-implement workflow built around context, with window use kept at 40-60% and progress written to a markdown file between phases. Horthy said the phase sequence may change, but compaction and avoiding overloaded windows are lasting principles ([[2026-11-30 Context Engineering Research]]).
- "However, compaction isn't sufficient": Anthropic's long-running coding agent also needed an initializer agent, a `claude-progress.txt` log and git history so each fresh session could recover state ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Tell the model if the harness compacts, or it may wrap up early near the limit. Consider a fresh window instead of compaction, since recent models rediscover state from files and git ([[2026-11-30 Claude Prompting Best Practices]]).
- [[poteto]]: compaction used to be poor ("an agent went stupid after its first summary"); harnesses summarize better now, but a clean window still helps ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Cursor mitigates lossy compaction with a pointer to the full chat-history file ([[2026-11-30 Context Engineering Research]]).

## Related Ideas

- [[Memory Engineering]] preserves what compaction would lose ([[2026-11-30 Memory Engineering Research]]).
- [[Loop Engineering]]: compaction thresholds are loop events, and stop-hook loops in one session can degrade through repeated compaction ([[2026-11-30 Loop Engineering Research]]).
- [[Ralph Loop]] and other fresh-restart loops avoid compaction by starting each cycle with an empty window ([[2026-11-30 Loop Engineering Research]]).
- [[Context Failure Modes]]: repeated summarization causes context collapse and brevity bias ([[2026-11-30 Context Engineering Research]]).
- [[Phase Boundaries]]: HumanLayer writes progress to a file between phases ([[2026-11-30 Context Engineering Research]]), and Osmani restarts "at a completed task boundary, not a token count" ([[2026-11-18 Agent Skills Philosophies and Tips]]). Inference: both treat the boundary, not the threshold, as the moment to shed context.
- [[HumanLayer]] and [[Dex Horthy]]: the source of "frequent intentional compaction" ([[2026-11-30 Context Engineering Research]]). HumanLayer joined [[Factory AI|Factory]] in late 2026 ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Open Questions

- One long compacted context (Codex, Claude Agent SDK) vs a fresh restart each cycle (Ralph, Cursor): no head-to-head comparison exists ([[2026-11-30 Loop Engineering Research]]).
- Compress (HumanLayer, vendor APIs) vs grow detailed playbooks (ACE) ([[2026-11-30 Context Engineering Research]]).
- Is compaction memory? Anthropic excludes it from memory; Google ADK writes compaction summaries into the durable session ([[2026-11-30 Memory Engineering Research]]).
