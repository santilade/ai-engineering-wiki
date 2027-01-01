---
type: entity
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/insight-helios]]", "[[raw/software-factories/warp]]"]
related: ["[[Software Factory]]", "[[Spec-Driven Development]]", "[[Ontology Engineering]]", "[[Orchestration Engineering]]", "[[Assistance vs Automation]]", "[[Kiro]]", "[[Warp Factories]]", "[[Human-in-the-Loop]]", "[[2026-11-23 Insight Helios Demo]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]"]
supersedes: []
superseded_by: ["[[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]]"]
tags: [software-factories, spec-driven-development, multi-agent, product-management]
aliases: [Helios, InsightAI Agentic Engineering]
---

Insight Helios is the internal software factory prototype of Insight (www.insight.com): a web app where named role agents help people write a project's Product Brief, PRD and Architecture Document from human-sourced research, then feed planning, release and QA views. Coding stays AI-assisted on the developer's laptop ([[2026-11-23 Insight Helios Demo]]).

## Details

### Status

- As of 2026-11-30: a prototype, internal only for now, already developed and used internally on Insight projects. Insight considered offering it to other companies, but that is not the plan now ([[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]]).

> [!warning] Superseded (2026-11-30): see [[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]].

- The 2026-11-29 intake notes inferred from a "Clients" item in the navigation that Insight may use Helios to deliver client projects ([[2026-11-23 Insight Helios Demo#Status and Use]]).

### What it is

- On-screen brand "InsightAI™ — Agentic Engineering"; browser tab "Insight AI - AI Project Management". It runs on Azure Container Apps (North Europe) in a UAT environment, with an app shell called "helios-shell" ([[2026-11-23 Insight Helios Demo]]).
- Philosophy (told at the demo): coding is no longer the bottleneck; Insight wants the same agent-driven agility for product, design and QA. Helios covers product, design, delivery, release and QA ([[2026-11-23 Insight Helios Demo]]).
- Coding is still done "manually", AI-assisted, on the developer's laptop; Helios is not a set of unattended cloud loops that write code. A VS Code integration lets a developer take a ticket from Helios ([[2026-11-23 Insight Helios Demo]]). See [[Assistance vs Automation]].

### Workspace and documents

- Project navigation: Dashboard, Library, Steering Documents, Notes, Team Members; Planning Studio (Epics, Kanban, Milestones, Roadmap, Report Hub); Release Management (Pipelines, Pull Requests); QA Center (Bug registration, Test Cases, Test Runs); Settings (Service Connections, Branches) ([[2026-11-23 Insight Helios Demo]]).
- The Library holds "human-sourced inputs that ground AI outputs in reality — research, observation, benchmarks, and field findings deposited before each gate"; agents can pull Library files into chat with "@" ([[2026-11-23 Insight Helios Demo]]).
- One Product Brief (15 sections), one PRD (6 sections, with functional requirements FR1, FR2... written as "The app shall ...") and one Architecture Document (16 sections, including a Tech Stack table of Category, Technology, Version, Purpose, Rationale) per project, not per feature ([[2026-11-23 Insight Helios Demo]]). See [[Spec-Driven Development]].
- The agent guides writing with questions, section by section. When all sections are drafted, it offers a status list, refinement, a focused review, a completeness check and a "challenge" of a section ([[2026-11-23 Insight Helios Demo]]).
- Documents are "git-like": a change cannot merge until conflicts and contradictions are solved, with the agent guiding the fix; the exact model is unknown ([[2026-11-23 Insight Helios Demo]]).
- Helios uses [[Ontology Engineering]] (told); the mechanism is unknown. The note writer guesses that a shared project vocabulary lets the agent find contradictions ([[2026-11-23 Insight Helios Demo]]).
- The editor's model picker shows "GPT-5.1 default" ([[2026-11-23 Insight Helios Demo]]).

### Agents

- Nine named role agents appear on an AI Agent Hub screen, which is a Figma prototype, not the running app: Amdaris (Orchestrator), Derek (DevOps), Alex (Product Manager), Sarah (Business Analyst), Margarita (Delivery Lead), John (Software Architecture), James (Writing Assistant), Casper (Projects Assistant), Remy (Report Assistant) ([[2026-11-23 Insight Helios Demo]]). See [[Orchestration Engineering]].
- One agent can have several capabilities: Alex shows "Project scoping, stakeholder identification" in the Brief and "Requirements analysis, user stories" in the PRD ([[2026-11-23 Insight Helios Demo]]).

### Similar methods (note writer's inference)

- The section templates match the open-source BMAD Method; "Steering Documents" is also the term [[Kiro]] uses; "Amdaris" is also the name of a company Insight acquired. These come from the note writer's general knowledge, not from the demo ([[2026-11-23 Insight Helios Demo]]).

## Relationships

- An example of a document-first [[Software Factory]] close to [[Spec-Driven Development]] (Inference, as on the source page).
- Contrast with [[Warp Factories]]: Warp moves implementation into sandboxed cloud agents, while Helios keeps implementation on the laptop with a [[Human-in-the-Loop]] (Inference from [[2026-11-09 How to Build a Software Factory That Improves Itself]] and [[2026-11-23 Insight Helios Demo]]).

## Open Questions

- Whether "Insight projects" include work Insight delivers for clients, which the "Clients" navigation item may point to, is not stated ([[2026-11-23 Insight Helios Demo]]).
- Helios is said to be built and in use, but the Agent Hub screenshot is a Figma prototype, so it is unclear which agents exist in the running app ([[2026-11-23 Insight Helios Demo]]).
- What "git-like" means; how contradictions are found (ontology, LLM check, or both); which agents run on their own; what the VS Code integration passes as context; how one document per project scales ([[2026-11-23 Insight Helios Demo]]).
