---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]"]
related: ["[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Prompt Injection]]", "[[Agent Sandboxing]]", "[[Loop Engineering]]", "[[Agent Skills]]", "[[Model Context Protocol]]", "[[Context Rot]]", "[[Memory Engineering]]", "[[Agent Verification]]", "[[StrongDM]]", "[[Dark Factory]]", "[[Software Factory]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Harness Engineering]]", "[[Tool Poisoning]]", "[[Evaluation Engineering]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Cognitive Debt]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-09-14 Agents Without Code]]", "[[2026-04-17 State of the Claw]]", "[[2026-05-03 Context Is the New Code]]", "[[Agent Security]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, people, security]
aliases: [Willison]
---

Simon Willison is a developer and blogger whose posts shape much of the vocabulary on LLM agents: the [[Lethal Trifecta]], the definition of an agent as tools in a loop, and commentary on skills, memory and agent-written code ([[2026-11-30 Harness Engineering Research]], [[2026-11-30 Loop Engineering Research]]).

## Details

### Security

- Coined the "lethal trifecta" (2025-06-16): private data, untrusted content and external communication in one agent; remove one leg ([[2026-11-30 Harness Engineering Research]], [[2026-11-30 Prompt Engineering Research]]).
- On injection filters: catching "95% of attacks" is "very much a failing grade" ([[2026-11-30 Harness Engineering Research]]).
- Vendors build on his term: [[Coder]]'s talk "The Lethal Trifecta Is Already on Your Laptops" (July 2026) links his 2025-06-16 post and frames laptop coding agents as having all three legs ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Calls Meta's [[Agents Rule of Two]] the best practical advice available (2025-11-02) ([[2026-11-30 Harness Engineering Research]]).
- Observed that [[Model Context Protocol]] "encourages users to mix and match tools from different sources", which can create the trifecta ([[2026-11-30 Tool Engineering Research]]).
- Three options for running coding agents: a sandbox (Docker, Apple containers), someone else's machine (prefers GitHub Codespaces), or accept the risk; use test or staging credentials and tight budgets ([[2026-11-30 Harness Engineering Research]]).

- [[Peter Steinberger]] shows Willison's lethal-trifecta post as the honest risk of [[OpenClaw]] (April 2026); swyx credits Willison with coining "prompt injection" and with the dual-LLM approach ([[2026-04-17 State of the Claw]]).

### Loops, tools, context and memory

- Agent definition: "An LLM agent runs tools in a loop to achieve a goal." ([[2026-11-30 Loop Engineering Research]])
- "Designing agentic loops" (2025-09-30): called it "a critical new skill"; "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it"; gave a test agent a Fly.io organisation with a $5 budget ([[2026-11-30 Loop Engineering Research]]).
- Called Claude Skills "maybe a bigger deal than MCP" (2025-10-16) ([[2026-11-30 Tool Engineering Research]]).
- Placed the [[Context Rot]] decline around 100k tokens for Gemini 2.5 ([[2026-11-30 Context Engineering Research]]).
- Objected to ChatGPT's memory "dossier" (2025-05-21: a pelican image picked up a "Half Moon Bay" sign from memory); later welcomed project-only memory ([[2026-11-30 Memory Engineering Research]]).
- Commented on OpenAI's GPT-5.5 prompting guide (2026-04-25) ([[2026-11-30 Prompt Engineering Research]]).
- Noted that the Claude Code team ships to employees first and keeps features that show retention (2026-07-21) ([[2026-11-30 Evaluation Engineering Research]]).
- [[Philipp Schmid]] opens his July 2026 talk with the same definition as "my favorite definition of what is an agent" ([[2026-09-14 Agents Without Code]]).

### Software factories

- Called "how agents prove code works without humans reviewing every line" the most consequential question in software development (2026-02-07) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Relayed [[StrongDM]]'s software factory and estimated its cost at about $20,000 per month per engineer ([[2026-10-13 Modern AI Engineering Workbook]]).
- By May 2026 treats agent code like another team's internal service, inspecting code only when problems appear ([[2026-10-13 Modern AI Engineering Workbook]]).
- Blogged about "cognitive debt", according to [[Geoffrey Litt]], who credits the term to Margaret-Anne Storey ([[2026-07-10 Understanding Is the New Bottleneck]]). See [[Cognitive Debt]].

## Relationships

- Originator of the [[Lethal Trifecta]]; endorser of the [[Agents Rule of Two]] ([[2026-11-30 Harness Engineering Research]]).
- Frequently cited on [[Loop Engineering]], [[Agent Skills]], [[Memory Engineering]] and [[Agent Verification]] ([[2026-11-30 Loop Engineering Research]], [[2026-11-30 Tool Engineering Research]], [[2026-11-30 Memory Engineering Research]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Commentator on [[StrongDM]], [[Dark Factory]] and [[Software Factory]] practice ([[2026-10-13 Modern AI Engineering Workbook]]).
