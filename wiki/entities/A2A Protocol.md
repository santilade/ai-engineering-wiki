---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]"]
related: ["[[Agentic AI Foundation]]", "[[Model Context Protocol]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Ontology Engineering]]", "[[Graph Engineering]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-10 Your Sub-Agents Are a Distributed System]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[Agent Tool Protocols]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[Agents as Distributed Systems]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-standards, orchestration-engineering, security, tools]
aliases: [A2A, Agent2Agent]
---

The A2A (Agent2Agent) Protocol is an open standard for agent discovery, task delegation and result exchange between agents. It reached v1.0 in March 2026 and joined the [[Agentic AI Foundation]] in August 2026 ([[2026-11-30 Orchestration Engineering Research]]).

## Details

- v1.0 (March 2026) added multi-protocol bindings, version negotiation, multi-tenancy and signed agent cards ([[2026-11-30 Orchestration Engineering Research]]).
- On 2026-04-09 the Linux Foundation reported 150+ supporting organizations ([[2026-11-30 Orchestration Engineering Research]]).
- On 2026-08-17 A2A joined the [[Agentic AI Foundation]] next to MCP, AGENTS.md, goose and agentgateway ([[2026-11-30 Orchestration Engineering Research]]).
- Scope: agent discovery, task delegation and result exchange ([[2026-11-30 Orchestration Engineering Research]]).
- A2A task states (completed, failed, canceled, rejected, input-required, auth-required) give sub-agent hand-offs an explicit outcome slot, though an agent can still report completed while its text says otherwise (Girish Konda, November 2026) ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).
- Security view: "A2A scares me a lot" (Andrey Rybka, Bloomberg, October 2026), because a low-privilege agent talked a powerful one into copying data; he asks for agent-to-agent mutual authentication and scoped credentials ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- Named among the backers of an AI catalog JSON file by which a site exposes its agent resources (Liad Yosef's account, June 2026) ([[2026-09-16 Rebuilding the Web for Agents]]).

## Relationships

- [[Model Context Protocol]] connects agents to tools; A2A connects agents to each other. Both connect agents but give them no shared meaning of terms ([[2026-11-30 Orchestration Engineering Research]]) ([[2026-11-30 Ontology Engineering Research]]).
- The notes' author infers that no agent-protocol standard carries shared meaning, and that an IETF draft exists because that gap is open ([[2026-11-30 Ontology Engineering Research]]).
- MCP and A2A standardize tool and agent connections, not step order; no graph-format standard exists (inference by the notes' author) ([[2026-11-30 Graph Engineering Research]]).
- A2A is part of the toolset of [[Orchestration Engineering]], next to the MCP Tasks extension for long-running calls ([[2026-11-30 Orchestration Engineering Research]]).
- See also: [[Agents as Distributed Systems]].
