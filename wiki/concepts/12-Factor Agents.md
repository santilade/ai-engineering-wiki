---
type: concept
created: 2026-11-29
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/humanlayer-12-factor-agents/README]]"]
related: ["[[2025-09-21 12-Factor Agents Repo]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Agent Loop]]", "[[Context Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Inner Loop and Outer Loop]]", "[[Progressive Autonomy]]", "[[One-Way and Two-Way Doors]]", "[[Harness Engineering]]", "[[Agent Orchestration Patterns]]", "[[Run Record]]", "[[Assistance vs Automation]]", "[[Software Factory]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agents, context-engineering, human-in-the-loop]
aliases: [12 Factor Agents, Twelve-Factor Agents, 12-factor agents, Micro Agents, Small Focused Agents, Stateless Reducer, Contact Humans with Tool Calls]
---
[[Dex Horthy]]'s twelve (plus one) principles for LLM software good enough for production customers, modelled on 12 Factor Apps. The thesis: good agents are mostly deterministic software with small LLM steps; the team owns prompts, context, control flow and state instead of handing them to a framework ([[2025-09-21 12-Factor Agents Repo#Summary]]). Only one source (the guide itself) supports this page.

## Explanation

### The thesis

- Production "AI agents" are mostly deterministic code with LLM steps at chosen points ([[2025-09-21 12-Factor Agents Repo#Summary]]).
- The naive loop (prompt, tools, loop until done) fails past 10-20 turns because a long context makes the agent lose focus and repeat broken approaches ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]]).
- What works is micro agents: small loops of 3-10, maybe 20 steps, inside a deterministic DAG ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]], [[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
- An agent is four parts the team owns: prompt, switch statement, accumulated context, for loop ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]]).

### The factors, grouped

Inference: the grouping below is this page's, not the guide's.

- Own the inputs: own your prompts (2), own your context window (3), compact errors into context (9), pre-fetch context the model will need (13) ([[2025-09-21 12-Factor Agents Repo#The 12 factors]], [[2025-09-21 12-Factor Agents Repo#Factor 13: pre-fetch context]]).
- Own the outputs: natural language to tool calls (1), tools are just structured outputs (4) ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
- Own the flow and state: unify execution and business state (5), launch, pause, resume with simple APIs (6), own your control flow (8), stateless reducer (12) ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
- People and scope: contact humans with tool calls (7), small focused agents (10), trigger from anywhere (11) ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).

### Human in the loop as a tool call

- Asking a person is one more structured intent. The loop saves the thread, notifies the person and exits; a webhook appends the reply and resumes. Pausing between tool selection and tool invocation lets a person approve high-stakes calls ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]).
- [[HumanLayer]]'s draft A2H protocol standardises this as `HumanContact` and `FunctionCall` objects ([[2025-09-21 12-Factor Agents Repo#A2H draft protocol]]).

## Examples

- Deploybot: deterministic code deploys to staging and tests; the agent proposes production deploys; a person approves or redirects each one; code tests production and hands failures to a rollback agent ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]]).

## Related Ideas

- [[Context Engineering]]: factor 3 says "everything is context engineering".
- [[Deterministic Agent Guardrails]]: same move of pushing mechanical work into code (determinism gradient).
- [[Agent Loop]]: error caps and the spin-out failure.
- [[Inner Loop and Outer Loop]]: Horthy's "outer loop agents" are a different use of the term.
- [[Progressive Autonomy]], [[One-Way and Two-Way Doors]]: approval for high-stakes calls.
- [[Run Record]]: the unified event thread.
- [[Harness Engineering]]: owning control flow instead of a framework.
- [[Agent Orchestration Patterns]]: micro agents in a deterministic DAG.

## Open Questions

- Inference: the guide targets customer-facing LLM features, not coding agents; how far its 10-20 turn limit applies to coding agents with tests as feedback is not stated.
