---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]"]
related: ["[[Anthropic]]", "[[CJ Avilla]]", "[[Claude Managed Agents]]", "[[Brain and Hands Separation]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Claude Code]]", "[[Orchestration Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, anthropic]
aliases: [HarrisonStall]
---

Harrison Stall is a Member of Technical Staff at [[Anthropic]] (X: @HarrisonStall) who works on [[Claude Managed Agents]] ("all I think about every day of my life basically for the past year or so"). At AI Engineer New York (12 Oct 2026) he introduced Flows, ran the console demo, answered most API questions, and presented the safety half of the workshop with [[CJ Avilla]] ([[2026-10-16 Why One AI Agent Isn't Enough]]).

## Details

- Introduced Flows as "the next version of multi-agent orchestration, where you can let Claude fully orchestrate the entirety of its own multi-agent topology", generalized from Claude Code's dynamic workflows to an API you can trigger from schedules, webhooks or CI ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Claude Managed Agents]].
- Called agent safety "frankly the most important thing" when running many agents, and presented six risks (prompt injection, credential leakage, exfiltration, overreach, missing visibility) and Anthropic's answer, declare, contain, detect ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Agent Sandboxing]] and [[Agent Permissions]].
- Explained the brain and hands split: the agent loop and session state run apart from the sandbox, and credentials in the sandbox are placeholders substituted at the egress proxy ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Brain and Hands Separation]].
- On budgets: the model is not told its budget, because "Claude can get a little bit anxious" ([[2026-10-16 Why One AI Agent Isn't Enough]]).

## Relationships

- Colleague and co-presenter of [[CJ Avilla]] at [[Anthropic]] ([[2026-10-16 Why One AI Agent Isn't Enough]]).
