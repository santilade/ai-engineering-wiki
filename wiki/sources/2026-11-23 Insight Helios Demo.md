---
type: source
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/insight-helios]]"]
related: ["[[Insight Helios]]", "[[Software Factory]]", "[[Spec-Driven Development]]", "[[Ontology Engineering]]", "[[Orchestration Engineering]]", "[[Assistance vs Automation]]", "[[Warp Factories]]", "[[Kiro]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]"]
supersedes: ["[[2026-11-23 Insight Helios Demo#Status and Use]]", "[[Insight Helios#Status]]"]
superseded_by: ["[[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]]"]
tags: [software-factories, agentic-engineering, spec-driven-development, multi-agent, product-management]
aliases: [Helios Demo]
---

Intake notes on [[Insight Helios]], the internal software factory prototype of Insight (www.insight.com), from a demo on 2026-11-23. The notes combine what the vault owner was told at the demo, five screenshots, and two later follow-up answers from the vault owner (2026-11-29 and 2026-11-30). Helios is a web app that takes a project from human-sourced research through a Product Brief, a PRD and an Architecture Document, written with named role agents, then into planning, release and QA views; coding stays AI-assisted on the developer's laptop ([[raw/software-factories/insight-helios/helios-methodology]]).

## Summary

- The source is a folder of four notes: `helios-methodology.md` (method and philosophy), `helios-interface.md` (interface notes from five screenshots), and two short follow-ups ([[raw/software-factories/insight-helios/helios-methodology]]).
- Input kinds are marked in the notes: [told] by the vault owner who saw the demo, [seen] in the screenshots, and [inferred] by the note writer ([[raw/software-factories/insight-helios/helios-methodology]]). This page keeps those marks where it matters.
- The screenshots show the clock at 23/11/2026, 12:47 to 12:51 ([[raw/software-factories/insight-helios/helios-interface]]).

## Key Points

### What Helios is

- Helios is the software factory of Insight; it is unreleased and internal only [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- The on-screen brand is "InsightAI™ — Agentic Engineering"; the browser tab says "Insight AI - AI Project Management" [seen] ([[raw/software-factories/insight-helios/helios-interface]]).
- It runs on Azure Container Apps, region North Europe, in a UAT environment; the app shell is called "helios-shell", and each project has a UUID with sub-paths such as `/projects/<uuid>/library` [seen] ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-01-project-library.png]]).

### Philosophy

- Coding is no longer the bottleneck of a software company; Insight wants the same agility for product, design and QA that agents gave to coding [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- Helios covers product, design, delivery, release and QA [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- The work is still done "manually", AI-assisted, on the developer's laptop. Helios is not a set of unattended cloud loops that write code [told] ([[raw/software-factories/insight-helios/helios-methodology]]). See [[Assistance vs Automation]].
- A VS Code integration lets a developer take a ticket from Helios and start work on it [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- The Library holds "human-sourced inputs that ground AI outputs in reality — research, observation, benchmarks, and field findings deposited before each gate" [seen]. The note writer reads this as: people supply evidence, agents draft from it, and the process has gates [inferred] ([[raw/software-factories/insight-helios/helios-methodology]]).

### Project workspace (screenshot 01)

- Top bar: global search "Search epics, stories, notes ...", a notifications bell, a "Submit suggestion" button for feedback to the Helios team, and a user avatar ([[raw/software-factories/insight-helios/helios-interface]]).
- Project navigation, under a project selector ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-01-project-library.png]]):

| Group | Items |
| --- | --- |
| (none) | Dashboard, Library, Steering Documents, Notes, Team Members |
| Planning Studio | Epics, Kanban, Milestones, Roadmap, Report Hub |
| Release Management | Pipelines, Pull Requests |
| QA Center | Bug registration, Test Cases, Test Runs |
| Settings | Service Connections, Branches (list may continue) |

- The Library page lists resources with columns Name, Category, Type, Uploaded by, Uploaded date, Size, and an "Add resource" button. The editor chat composer says "use @ to add a file from the library", so Library files are context the agents can read ([[raw/software-factories/insight-helios/helios-interface]]).

### Documents

- One document of each kind for the whole project (repo): one Product Brief, one PRD, one Architecture Document; not one per feature [told, seen] ([[raw/software-factories/insight-helios/helios-methodology]]).
- Each document follows a fixed template of numbered sections [seen]. Most section names end with "*"; possible meaning is "required section", not confirmed ([[raw/software-factories/insight-helios/helios-interface]]).
- Product Brief, 15 sections: Executive Summary, Problem Statement, Proposed Solution, Market Opportunity, Target Users & Personas, Goals & Success Metrics, MVP Scope Definition, Post-MVP Roadmap & Vision, Technical Considerations, Constraints & Assumptions, Risks & Mitigation, Go-To-Market Strategy, Team & Resource Requirements, Appendices (no "*"), Next Steps ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-02-product-brief-editor.png]]).
- PRD, 6 sections: Goals and Background Context; Requirements (Functional, numbered FR1, FR2, ... written as "The app shall ...", and Non-functional); User Interface Design Goals; Technical Assumptions; Epic List; Epic Details. The PRD holds the epics and their stories; there is no separate epic document at this step ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-03-prd-editor.png]]).
- Architecture Document, 16 sections: Introduction, High Level Architecture, Tech Stack (Cloud Infrastructure; a Technology Stack Table with columns Category, Technology, Version, Purpose, Rationale), Data Models, Components, External APIs, Core Workflows, REST API Spec (no "*"), Database Schema (no "*"), Source Tree, Infrastructure and Deployment, Error Handling Strategy, Coding Standards, Test Strategy and Standards, Security, Next Steps ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-04-architecture-document-editor.png]]).
- The agent guides the person through the writing with questions, section by section [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- Documents use a "git-like" approach [told]; the exact model (branches, versions, merge requests) is not known ([[raw/software-factories/insight-helios/helios-methodology]]).
- There can be no conflicts and no contradictions in the documents. A person cannot merge a change until conflicts and contradictions are solved; the agent guides the person through the solution with questions [told] ([[raw/software-factories/insight-helios/helios-methodology]]).
- Helios uses [[Ontology Engineering]] [told]. How it uses the ontology is not known. The note writer guesses that a shared project vocabulary lets the agent find contradictions between sections and documents [inferred] ([[raw/software-factories/insight-helios/helios-methodology]]).

### Document editor (screenshots 02 to 04)

- Layout: header with title, a "Draft" status badge, "Save", a "..." menu and an AI button; a numbered section list on the left; the rich-text document in the centre; the agent panel on the right ([[raw/software-factories/insight-helios/helios-interface]]).
- The agent panel header shows "<agent name> • <role>" and a capability line that changes per document: Product Brief "Alex • Product Manager / Project scoping, stakeholder identification"; PRD "Alex • Product Manager / Requirements analysis, user stories"; Architecture Document "John • Software Architect / System design, technical decisions" ([[raw/software-factories/insight-helios/helios-interface]]).
- The panel shows the current section, so the chat knows which section the person looks at. The composer has a "+" attach button and a model picker that shows "GPT-5.1 default". Footer: "Insight AI can make mistakes. Review important information." ([[raw/software-factories/insight-helios/helios-interface]]).
- When all sections are drafted, the agent gives a status list with a check per section, then offers to refine a section, run a focused review, validate for completeness, or "refine or challenge" a section ([[raw/software-factories/insight-helios/helios-interface]]).
- The PRD agent's three focused-review questions are of these kinds: are the functional and non-functional requirements precise enough to drive implementation; is the scope of one epic right for the MVP; are the stories sized for a single developer who uses Insight AI agents ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-03-prd-editor.png]]).

### Agents (screenshot 05)

- The AI Agent Hub screen is a Figma prototype, not the running app (a Figma bar and placeholder "Active X min ago" text). Its organisation-level navigation is Home, Projects, Clients, Users & Permissions, AI Agent Hub; subtitle "A single place to view agent goals, tasks, and activity history." ([[raw/software-factories/insight-helios/helios-interface]]; [[raw/assets/software-factories/helios/helios-05-ai-agent-hub-figma.png]]).
- It shows nine named role agents ([[raw/software-factories/insight-helios/helios-interface]]):

| Name | Role | What it does (from the card) |
| --- | --- | --- |
| Amdaris | Orchestrator | Coordinates every agent and stage so projects move through the process without drifting |
| Derek | DevOps | Builds, deployments, infrastructure; every release moves through the right checks before production |
| Alex | Product Manager | Structures ideas into product briefs and PRDs |
| Sarah | Business Analyst | Breaks PRDs into epics and stories with acceptance criteria; predicts unwritten requirements |
| Margarita | Delivery Lead | Milestone monitoring, risk management, automated reporting |
| John | Software Architecture | Defines architecture, documents decisions |
| James | Writing Assistant | Project notes, meeting summaries, written content |
| Casper | Projects Assistant | Tasks, progress, action items |
| Remy | Report Assistant | Reports, summaries, project documentation |

- One agent can have more than one capability: Alex shows different capability lines in the Product Brief and the PRD [seen] ([[raw/software-factories/insight-helios/helios-methodology]]).
- The vault owner assumes some agents are simple assistants and some are closer to loops or full pipelines; Insight did not confirm this ([[raw/software-factories/insight-helios/helios-methodology]]).
- The note writer's reading [inferred]: pipeline or stage agents are Amdaris, Derek, Margarita and Sarah; document co-authors are Alex and John; simple assistants are James, Casper and Remy ([[raw/software-factories/insight-helios/helios-methodology]]). See [[Orchestration Engineering|Agent Orchestration Patterns]].

### The chain the screens suggest [inferred]

The note writer reconstructs this flow from the screens; Insight did not present it as such, except step 6 ([[raw/software-factories/insight-helios/helios-methodology]]):

1. People add research and findings to the Library. ([[raw/software-factories/insight-helios/helios-methodology]])
2. Alex and the person write the Product Brief. ([[raw/software-factories/insight-helios/helios-methodology]])
3. Alex and the person write the PRD (requirements, UI goals, technical assumptions, epic list, epic details). ([[raw/software-factories/insight-helios/helios-methodology]])
4. John and the person write the Architecture Document. ([[raw/software-factories/insight-helios/helios-methodology]])
5. Sarah breaks the PRD into epics and stories with acceptance criteria (Epics, Kanban). ([[raw/software-factories/insight-helios/helios-methodology]])
6. A developer takes a story into VS Code and builds it on the laptop with AI help [told]. ([[raw/software-factories/insight-helios/helios-methodology]])
7. Pull Requests, Pipelines and Branches live in Helios, so review and CI status come back into it; Derek handles builds and deployments. ([[raw/software-factories/insight-helios/helios-methodology]])
8. QA Center holds bugs, test cases and test runs; Margarita and Remy report on milestones and risks. ([[raw/software-factories/insight-helios/helios-methodology]])
9. Amdaris moves the project from stage to stage. ([[raw/software-factories/insight-helios/helios-methodology]])

This is a document-first chain close to [[Spec-Driven Development]] (Inference).

### Similarity to known methods [inferred]

- The PRD and Architecture Document section lists match the templates of the open-source BMAD Method, which also uses named persona agents (analyst, product manager, architect, product owner, scrum master, developer, QA). This is the note writer's general knowledge, not something Insight said ([[raw/software-factories/insight-helios/helios-methodology]]).
- "Steering Documents" is also the name AWS Kiro gives to its project-level context files (general knowledge, not from the demo) ([[raw/software-factories/insight-helios/helios-methodology]]).
- "Amdaris", the orchestrator's name, is also the name of a software company that Insight acquired (general knowledge, not from the demo) ([[raw/software-factories/insight-helios/helios-methodology]]).

### Status and Use

> [!warning] Superseded (2026-11-30): see [[2026-11-23 Insight Helios Demo#Status as of 2026-11-30]].

- The org-level navigation has "Clients" and "Projects" [seen]; the 2026-11-29 intake notes inferred from this that Insight may use Helios to deliver client projects [inferred] ([[raw/software-factories/insight-helios/helios-methodology]]).
- 2026-11-29 follow-up: Helios is unreleased and internal, but already built and working; Insight uses it today on its own internal projects ([[raw/software-factories/insight-helios/helios-followup-2026-11-29]]).

### Status as of 2026-11-30

- Helios is a prototype, internal only for now, already developed and in use internally on Insight projects ([[raw/software-factories/insight-helios/helios-followup-2026-11-30]]).
- Insight considered offering Helios to other companies, but that is not the plan now ([[raw/software-factories/insight-helios/helios-followup-2026-11-30]]).
- Vault owner's words: "helios is a prototype, internal only for now, already developed and being used internally on insight projects, they considered offering the solution to other companies but it is not the case now" ([[raw/software-factories/insight-helios/helios-followup-2026-11-30]]).

## Entities

- [[Insight Helios]]: the factory prototype itself.
- BMAD Method: open-source method whose templates the note writer says Helios matches (inferred).
- Passing mentions: Insight (the company, www.insight.com), Azure Container Apps, VS Code, Figma, GPT-5.1, AWS Kiro, Amdaris (company).

## Concepts

- [[Software Factory]]: Helios is Insight's software factory.
- [[Spec-Driven Development]]: one Product Brief, PRD and Architecture Document per project drive stories.
- [[Ontology Engineering]]: Helios uses it, mechanism unknown.
- [[Orchestration Engineering|Agent Orchestration Patterns]]: one orchestrator agent plus stage and assistant role agents.
- [[Assistance vs Automation]]: coding stays human-driven and AI-assisted on the laptop.

## Notable Quotes

- Library subtitle: "The collection of human-sourced inputs that ground AI outputs in reality — research, observation, benchmarks, and field findings deposited before each gate." ([[raw/software-factories/insight-helios/helios-interface]])
- Sarah's card: "Breaks PRDs into epics and stories with crisp acceptance criteria, and predicts the requirements no one wrote down." ([[raw/software-factories/insight-helios/helios-interface]])

## Open Questions

- What "git-like" means in practice: branches of a document, change requests, versions with diffs ([[raw/software-factories/insight-helios/helios-methodology]])?
- How Helios finds a contradiction: by the ontology, by an LLM check, or both ([[raw/software-factories/insight-helios/helios-methodology]])?
- Which agents run on their own (loops, pipelines) and which only answer in chat ([[raw/software-factories/insight-helios/helios-methodology]])?
- What the VS Code integration gives the developer: the story text only, or also the PRD and architecture as context ([[raw/software-factories/insight-helios/helios-methodology]])?
- How the one-document-per-project model stays small when the project grows ([[raw/software-factories/insight-helios/helios-methodology]]).
- Interface points the screenshots do not answer: the meaning of "*" after a section name, whether the Agent Hub is built or only designed, how Steering Documents differ from the planning documents, and whether a person picks the model per chat ([[raw/software-factories/insight-helios/helios-interface]]).
- The 2026-11-30 answer says "Insight projects" and rules out offering Helios to other companies for now. It does not say whether "Insight projects" include projects Insight delivers for its clients, which the "Clients" navigation item may point to (Inference).
