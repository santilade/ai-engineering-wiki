---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]"]
related: ["[[2026-07-13 From Fork to Fleet]]", "[[OpenAI]]", "[[Codex]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-11-30 Harness Engineering Research]]", "[[Anthropic]]", "[[Durable Execution]]", "[[Harness Engineering]]", "[[Long-Running Agents]]", "[[Reward Hacking]]", "[[Worktree Isolation]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-sandboxing, openai]
aliases: [Abhishek]
---

Abhishek Bhardwaj works on agent and reinforcement-learning infrastructure at [[OpenAI]]: the infra for large-scale RL training environments and the sandboxes that run untrusted code for ChatGPT and Codex web "securely and reliably at scale" ([[2026-07-13 From Fork to Fleet]]).

## Details

- Background (talk description): before OpenAI he created Arrakis, an open-source sandbox for AI agents; he worked at Google on ChromeOS and microVM technology, and at Replit on core infrastructure and early versions of Replit Agent ([[2026-07-13 From Fork to Fleet]]).
- At Google his team wrote crosvm, which he calls the first Rust VMM, to run Linux VMs on Chromebooks ([[2026-07-13 From Fork to Fleet]]).
- July 2026 talk "From fork() to Fleet: Designing an Agent Sandbox Cloud" (AI Engineer World's Fair, Track 1 "Sandbox & Platform Engineering"), a sequel to his 2025 talk "How to build an AI sandbox from scratch" ([[2026-07-13 From Fork to Fleet]]).
- His positions: use microVMs from the start rather than containers or gVisor, because "systems tricks can recover performance; they cannot undo a security breach"; disk persistence is "the next unlock" for agents; agents will move from always-open laptops to the cloud ([[2026-07-13 From Fork to Fleet]]). See [[Agent Sandboxing]] and [[Sandbox Persistence]].

## Relationships

- Works at [[OpenAI]] on the infrastructure behind [[Codex]] web and ChatGPT tool execution ([[2026-07-13 From Fork to Fleet]]).
- See also: [[2026-11-30 Harness Engineering Research]], [[Anthropic]], [[Durable Execution]], [[Harness Engineering]], [[Long-Running Agents]], [[Reward Hacking]], [[Worktree Isolation]].

## Open Questions

- His view that containers leave the security boundary "unresolved" sits beside [[OpenHands#Robert Brennan|Robert Brennan]]'s rating of Docker and Kubernetes pods as "Full" isolation between agents ([[2026-10-12 Sandboxes Aren't Optional]]); see [[Agent Sandboxing]] Open Questions.
