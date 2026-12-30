---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/cognition-dont-build-multi-agents]]"]
related: ["[[Cognition]]", "[[Multi-Agent Systems]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Context Compaction]]", "[[Claude Code]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[OpenAI]]", "[[Microsoft Agent Framework]]", "[[Worktree Isolation]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[Agent Conflict Resolution]]", "[[Walden Yan]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, context-engineering, agents]
---

Cognition blog post ([[Walden Yan]], 2025-06-12) arguing against multi-agent architectures: reliability comes from context engineering, and two principles (share full traces; actions carry implicit decisions) rule out parallel subagents in favor of a single-threaded linear agent ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).

## Key Points

- No approach to building agents is standard yet; the author believes libraries such as OpenAI Swarm and Microsoft AutoGen push the wrong way: multi-agent architectures ([[Multi-Agent Systems]]) ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Long-running agents must contain compounding errors to stay reliable; the core of reliability is [[Context Engineering]] ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Context engineering is the next level of [[Prompt Engineering]]: doing it automatically in a dynamic system; effectively the #1 job of engineers building agents ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- The common split-work-to-subagents-then-combine architecture is tempting for parallel tasks but fragile ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Flappy Bird example: one subagent builds a Super Mario style background, another a bird that does not match; the final agent must combine miscommunications. Copying the original task to subagents is not enough, because real systems are multi-turn and earlier tool calls shape interpretation ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Principle 1: share context, and share full agent traces, not only individual messages ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Even with shared context, parallel subagents cannot see each other's work and make inconsistent choices from conflicting, unstated assumptions ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Principle 2: actions carry implicit decisions, and conflicting decisions carry bad results ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- By default rule out architectures that violate either principle; the simplest compliant one is a single-threaded linear agent with continuous context ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- For tasks that overflow the window, an extra LLM can compress the history into key details, events and decisions ([[Context Compaction]]); this is hard, and [[Cognition]] fine-tuned a smaller model for it ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Every agent action should be informed by all relevant decisions made elsewhere in the system; limited windows force a complexity-vs-reliability trade-off ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- [[Claude Code]] (June 2025) spawns subtasks but never works in parallel with them, and the subagent usually only answers a question rather than writing code, because it lacks the main agent's context; the benefit is keeping investigation out of the main history ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- 2024 edit-apply models (a large model wrote markdown edit explanations, a small model rewrote files) were faulty because the small model misread slight ambiguities; now one model usually decides and applies edits in one action ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- Letting agents "talk" to resolve conflicts does not yet work: in 2025 multi-agent collaboration gives fragile systems because decisions are too dispersed and context is not shared enough ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).
- The author expects cross-agent context passing to be solved as single-threaded agents get better at communicating with humans, unlocking more parallelism; the principles may change ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).

## Entities

- [[Cognition]], [[Claude Code]]; OpenAI Swarm and Microsoft AutoGen in passing ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).

## Concepts

- [[Multi-Agent Systems]], [[Context Engineering]], [[Prompt Engineering]], [[Context Compaction]] ([[raw/software-factories/web/cognition-dont-build-multi-agents]]).

## Notable Quotes

- "At the core of reliability is Context Engineering." ([[raw/software-factories/web/cognition-dont-build-multi-agents]])
- "Share context, and share full agent traces, not just individual messages" ([[raw/software-factories/web/cognition-dont-build-multi-agents]])
- "Actions carry implicit decisions, and conflicting decisions carry bad results" ([[raw/software-factories/web/cognition-dont-build-multi-agents]])
- "it is evident that in 2025, running multiple agents in collaboration only results in fragile systems." ([[raw/software-factories/web/cognition-dont-build-multi-agents]])

## Open Questions

- [[2025-06-13 How We Built Our Multi-Agent Research System]] reports multi-agent beating single-agent by 90.2% on breadth-first research, a domain with read-only parallel subtasks. Inference: the two views may agree once task type (parallel read-only research vs. coding with shared decisions) is considered. See [[Multi-Agent Systems]].
