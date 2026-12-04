---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]"]
related: ["[[OpenAI]]", "[[Human-in-the-Loop]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Orchestration Engineering]]", "[[Loop Engineering]]", "[[Memory Engineering]]", "[[Graph Engineering]]", "[[LangChain]]", "[[Letta]]", "[[Claude Agent SDK]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, llm-agents]
aliases: [Agents SDK]
---

The OpenAI Agents SDK is [[OpenAI]]'s agent framework for Python and JavaScript, with guardrails, handoffs, agents-as-tools and human approval ([[2026-11-30 Validation Engineering Research]]; [[2026-11-30 Orchestration Engineering Research]]).

## Details

- Guardrails: input guardrails run only for the first agent, output guardrails only for the agent that gives the final output, and tool guardrails wrap single function tools. A triggered tripwire raises an exception and halts the run; guardrails can run in parallel or blocking ([[2026-11-30 Validation Engineering Research]]).
- Human approval: a tool with `needsApproval: true` does not run; the run returns `interruptions` and a resumable `state`, and the app approves or rejects and resumes the same run, even much later ([[2026-11-30 Validation Engineering Research]]). See [[Human-in-the-Loop]].
- Orchestration: handoffs and `Agent.as_tool()`; the runner switches agents after handoffs and pauses for approval ([[2026-11-30 Orchestration Engineering Research]]).
- Loop end: the run ends when the model "produces text output with the desired type, and there are no tool calls". Over `max_turns` the runner raises `MaxTurnsExceeded`; a handler can return a controlled final output. A third-party reference lists the default `max_turns` as 10 ([[2026-11-30 Loop Engineering Research]]).
- Harrison Chase ([[LangChain]]) calls it an agent abstraction, not an orchestration layer ([[2026-11-30 Graph Engineering Research]]).
- On Letta's own FrontierMemory 1.0 benchmark (15 tasks) it scored 40%, vs 73.3% for Letta Dream; one task moves a score about 6.7 points ([[2026-11-30 Memory Engineering Research]]).

## Relationships

- Made by [[OpenAI]] ([[2026-11-30 Orchestration Engineering Research]]).
- A reference design for approval gates in [[Human-in-the-Loop]] and guardrails in [[Validation Engineering]] ([[2026-11-30 Validation Engineering Research]]).
- Compared with [[Letta]] on a Letta-run memory benchmark ([[2026-11-30 Memory Engineering Research]]).
