---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]"]
related: ["[[Anthropic]]", "[[Harrison Stall]]", "[[Claude Managed Agents]]", "[[Claude Code]]", "[[Context Failure Modes]]", "[[Code Review Agents]]", "[[Automatic Prompt Optimization]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Long-Running Agents]]", "[[Generator-Evaluator Loop]]", "[[Agent Permissions]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, anthropic]
aliases: [CJ, cjav_dev]
---

CJ Avilla is a Member of Technical Staff at [[Anthropic]] (X: @cjav_dev) who co-presented the Flows workshop on [[Claude Managed Agents]] with [[Harrison Stall]] at AI Engineer New York (12 Oct 2026). He framed agent orchestration as a repeat of software's organizational history (Unix, OS/360, the Linux maintainer tree) and presented the three Flow templates, the single-agent failure modes and the budget, reviewer and auto-mode controls ([[2026-10-16 Why One AI Agent Isn't Enough]]).

## Details

- Organizational framing: Ken Thompson's Unix had "conceptual integrity" (one head holds the project); Brooks's surgical team scaled that to one lead with specialists; Linux in 1998 showed "Linus doesn't scale" until it became a tree of trusted maintainers. People managing many agents now "might start to feel this feeling of ... being the bottleneck" ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Orchestration Engineering]].
- Named the three failure modes of one agent on a big job: agentic laziness, self-preferential bias and goal drift, each with a Flow-based fix ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Context Failure Modes]] and [[Generator-Evaluator Loop]].
- Presented the watchlist scanner, Bug Hunter ("no agent reviews its own finding") and Explainer Studio templates and their internal head-to-head numbers ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Code Review Agents]].
- Helps with Anthropic's ClaudeDevs account, whose animated launch videos are mostly made with an Explainer Studio flow ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Started a 1,000-agent flow to build a Unix-compatible operating system with a Python interpreter; after about 85 hours it had about 1,000 commits and was not done ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Long-Running Agents]].
- Uses Claude Code to drive the Claude API ("spin up a managed agent that does X") rather than the console, and the hill-climb skill to tune prompts ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Automatic Prompt Optimization]].

## Relationships

- Colleague and co-presenter of [[Harrison Stall]] at [[Anthropic]] ([[2026-10-16 Why One AI Agent Isn't Enough]]).
