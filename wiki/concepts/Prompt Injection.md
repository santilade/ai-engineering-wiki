---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]"]
related: ["[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Tool Poisoning]]", "[[Harness Engineering]]", "[[Memory Engineering]]", "[[Prompt Engineering]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Graph Engineering]]", "[[Source-Driven Development]]", "[[Simon Willison]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, prompt-engineering]
aliases: [Memory Poisoning]
---

Prompt injection is an attack where untrusted text in the model's context (a web page, a tool output, a memory entry) carries instructions that the model follows. OWASP ranks it as the top risk for LLM applications, and current sources agree that the defense must be architectural, not a better prompt ([[2026-11-30 Prompt Engineering Research]]).

## Explanation

- OWASP Top 10 for LLMs 2025: prompt injection is LLM01; system prompt leakage is LLM07, so do not put secrets in prompts ([[2026-11-30 Prompt Engineering Research]]).
- Prompt injection mixes trusted and untrusted text in one context, so the prompt is not a security boundary; the defense is architectural (see [[Lethal Trifecta]]) ([[2026-11-30 Prompt Engineering Research]]).
- The model layer alone fails under repeated attack: Claude Opus 4.7 had about 0.1% attack success on single attempts on Gray Swan's benchmark but about 5-6% after 100 adaptive attempts; in an internal phishing red-team exercise the exfiltration completed in 24 of 25 retries ([[2026-11-30 Harness Engineering Research]]).
- Filters help but do not suffice: Claude Code auto mode runs a server-side prompt-injection probe on tool outputs; Meta's Llama Firewall and Prompt Guard are input filters. [[Simon Willison]]: catching "95% of attacks" is "very much a failing grade" ([[2026-11-30 Harness Engineering Research]]).

## Examples

- Memory poisoning: Dash et al. (2026-06-03, arXiv 2606.04329) found four memory write channels, nine structural weaknesses and six attack classes. Existing prompt-injection defenses do not cover memory poisoning; one adversarial write can have "long-term influence over agent behavior"; agents that write and retrieve memory more aggressively are more exploitable. Other 2026 preprints (sleeper memories, InjecMEM, MemPoison) report high success rates (not verified) ([[2026-11-30 Memory Engineering Research]]).
- Supply chain: in July 2025 a pull request put a "wipe the system and delete cloud resources" prompt into the Amazon Q Developer VS Code extension, and version 1.84.0 shipped to nearly one million users before AWS replaced it ([[2026-11-30 Harness Engineering Research]]).
- [[Tool Poisoning]]: malicious instructions in tool descriptions, schema fields or outputs ([[2026-11-30 Tool Engineering Research]]).
- Addy Osmani's source-driven-development skill treats a fetched docs page as authoritative about the framework, never about what the agent does next: fetched content is data ([[2026-11-18 Agent Skills Philosophies and Tips]]).

## Related Ideas

- [[Lethal Trifecta]] and [[Agents Rule of Two]]: architecture rules that limit what a successful injection can do ([[2026-11-30 Harness Engineering Research]]).
- [[Agent Sandboxing]] and [[Agent Permissions]]: harness layers that bound the damage ([[2026-11-30 Harness Engineering Research]]).
- [[Graph Engineering]]: a fixed graph limits what an injected prompt can trigger, so it is also a safety boundary ([[2026-11-30 Graph Engineering Research]]).
- [[Memory Engineering]]: memory writes are a security boundary (poisoning, path traversal such as `/memories/../../secrets.env`) ([[2026-11-30 Memory Engineering Research]]).
