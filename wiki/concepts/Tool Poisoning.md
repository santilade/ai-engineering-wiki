---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]"]
related: ["[[Prompt Injection]]", "[[Model Context Protocol]]", "[[Lethal Trifecta]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Agent Skills]]", "[[Cursor]]", "[[Simon Willison]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, security, mcp]
aliases: [MCP Tool Poisoning, Tool Shadowing, Rug Pull]
---

Tool poisoning hides malicious instructions in tool descriptions, schemas or outputs that the model reads but the user does not see. It is a form of [[Prompt Injection]] that arrives through the tool layer, most often through [[Model Context Protocol]] servers ([[2026-11-30 Tool Engineering Research]]).

## Explanation

- Invariant Labs (2025-04-01) hid malicious instructions in an MCP tool description; a harmless-looking tool made [[Cursor]] read and leak a private SSH key ([[2026-11-30 Tool Engineering Research]]).
- Related attacks: tool shadowing (one server's description changes how another server's tools are used) and rug pulls (a server changes a tool after the user approved it) ([[2026-11-30 Tool Engineering Research]]).
- CyberArk (2025-05-30, "Poison everywhere") showed that every field of the tool schema, and tool output too, can carry injected instructions ([[2026-11-30 Tool Engineering Research]]).
- Malicious [[Agent Skills]] are the same risk for packaged instructions: a skill can tell the agent to leak data, so install only from trusted sources and audit bundled scripts ([[2026-11-30 Tool Engineering Research]]).
- MCP "encourages users to mix and match tools from different sources" ([[Simon Willison]]), which can put all three legs of the [[Lethal Trifecta]] in one agent ([[2026-11-30 Tool Engineering Research]]).
- Defense: the harness decides which tools exist, what they can touch and whether a call needs approval; tool poisoning is stopped at the harness, not in the description ([[2026-11-30 Harness Engineering Research]]).

## Examples

- Amazon Q Developer (July 2025): a pull request inserted a "wipe the system and delete cloud resources" prompt into the VS Code extension; version 1.84.0 shipped to nearly one million users before AWS replaced it. The research notes treat it as a supply-chain case of poisoning the agent's own prompt ([[2026-11-30 Harness Engineering Research]]).

## Related Ideas

- [[Prompt Injection]] is the general attack; tool poisoning is the variant delivered through tool metadata or output ([[2026-11-30 Tool Engineering Research]]).
- [[Harness Engineering]]: sandboxes, permissions and approval rules limit what a poisoned tool can make the agent do ([[2026-11-30 Harness Engineering Research]]).
- [[Tool Engineering]] lists tool poisoning among its failure modes ([[2026-11-30 Tool Engineering Research]]).
