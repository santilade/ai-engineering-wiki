# Don’t Build Multi-Agents

- URL: https://cognition.ai/blog/dont-build-multi-agents
- Author / org: Walden Yan, Cognition
- Published: 2025-06-12
- Fetched: 2026-11-29

## Key points
- No single approach to building agents has become standard yet. The author believes libraries such as OpenAI Swarm and Microsoft AutoGen push the wrong way of building agents: multi-agent architectures.
- For long-running agents to be reliable and keep coherent conversations, you must contain compounding errors; the core of reliability is context engineering.
- Context engineering is the next level of prompt engineering: doing it automatically in a dynamic system. The author calls it effectively the #1 job of engineers building AI agents.
- A common architecture breaks work into parts, starts subagents on the parts and combines the results. It is tempting for tasks with parallel components but fragile.
- Flappy Bird example: subagents misread their subtasks (a Super Mario style background, a bird that does not match), leaving the final agent to combine miscommunications. Copying the original task to subagents is not enough because real systems are multi-turn and earlier tool calls shape interpretation.
- Principle 1: share context, and share full agent traces, not just individual messages.
- Even with shared context, parallel subagents cannot see each other's work and make inconsistent choices (for example, different visual styles) based on conflicting, unstated assumptions.
- Principle 2: actions carry implicit decisions, and conflicting decisions carry bad results.
- By default, rule out architectures that violate either principle. The simplest compliant architecture is a single-threaded linear agent with continuous context.
- For very long tasks that overflow the context window, one option is an extra LLM that compresses the history of actions and conversation into key details, events and decisions. This is hard to get right; Cognition has fine-tuned a smaller model for it.
- Every action of an agent should be informed by the context of all relevant decisions made by other parts of the system; limited context windows force a trade-off between complexity and reliability.
- Claude Code (as of June 2025) spawns subtasks but never works in parallel with them, and the subagent usually only answers a question rather than writing code, because it lacks the main agent's context. The benefit is keeping investigative work out of the main agent's history.
- Edit apply models (2024): a large model wrote markdown edit explanations and a small model rewrote files. These were faulty because the small model misread slight ambiguities; today one model usually decides and applies edits in one action.
- Letting agents "talk" to resolve conflicts, as humans do, does not yet work: in 2025, running multiple agents in collaboration gives fragile systems because decision-making is too dispersed and context is not shared thoroughly enough.
- The author expects the cross-agent context-passing problem to be solved as single-threaded agents get better at communicating with humans, which would unlock more parallelism. The principles are expected to change as the field advances.

## Quotes
- "At the core of reliability is Context Engineering."
- "It takes more nuance and is effectively the #1 job of engineers building AI agents."
- "Share context, and share full agent traces, not just individual messages"
- "Actions carry implicit decisions, and conflicting decisions carry bad results"
- "The simplest way to follow the principles is to just use a single-threaded linear agent"
- "it is evident that in 2025, running multiple agents in collaboration only results in fragile systems."
- "The decision-making ends up being too dispersed and context isn’t able to be shared thoroughly enough between the agents."
