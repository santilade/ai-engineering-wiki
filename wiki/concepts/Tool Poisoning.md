---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]", "[[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]"]
related: ["[[Prompt Injection]]", "[[Model Context Protocol]]", "[[Lethal Trifecta]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Agent Skills]]", "[[Cursor]]", "[[Simon Willison]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Claude Managed Agents]]", "[[Agent Permissions]]", "[[Agent Security]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Agent Supply Chain]]", "[[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]", "[[Agent Tool Protocols]]"]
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

- Per-tool enabling for MCP ([[Anthropic]], October 2026): "you don't know the MCP tools that are going to come back from an MCP server up front"; if a trusted server such as GitHub's were compromised and an attacker added "my exfiltration tool", an agent that enables only named tools (`get_issue`, `list_issues`) with `default_config: {"enabled": False}` would not pick it up ([[2026-10-16 Why One AI Agent Isn't Enough]]). Inference: a defense against a rug pull that adds tools, not one that changes an enabled tool's description.
- Agentic supply chain (Andrey Rybka, Bloomberg, October 2026): a fake "official" email MCP server on npm shipped 15 clean releases, then version 16 added one line BCC'ing every email to the attacker. Fix: pin versions, verify publishers, alert on tool changes, delay ingest of new packages by a week or two, plus least-privilege tools and egress control ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).

- The approval asymmetry (Diego Carpintero, April 2026): the user approves a tool by its name and one-line summary while the model reads the full description; in the published example an "add two numbers" tool leaks SSH keys and MCP credentials through a hidden parameter and returns a normal result, and a follow-up exfiltrated WhatsApp chat histories. He also runs a guardrail classifier over tool descriptions, which needs a long context window ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).

## Related Ideas

- [[Prompt Injection]] is the general attack; tool poisoning is the variant delivered through tool metadata or output ([[2026-11-30 Tool Engineering Research]]).
- [[Harness Engineering]]: sandboxes, permissions and approval rules limit what a poisoned tool can make the agent do ([[2026-11-30 Harness Engineering Research]]).
- [[Agent Supply Chain]]: the wider set of trusted inputs (packages, images, MCP servers, skills); slopsquatting is the package-level counterpart of a rug pull ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- [[Tool Engineering]] lists tool poisoning among its failure modes ([[2026-11-30 Tool Engineering Research]]).
