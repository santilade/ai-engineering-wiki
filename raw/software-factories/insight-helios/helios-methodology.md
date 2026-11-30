# Insight Helios: method and philosophy

Intake notes written on 2026-11-29. Two kinds of input:

- **Told by the vault owner**, who saw the Insight demo of Helios. Marked [told].
- **Seen in the screenshots** (see `helios-interface.md` and `raw/assets/software-factories/helios/`). Marked [seen].

Statements marked [inferred] come from neither. They are the note writer's reading of the two.

## What Helios is

- Helios is the software factory of Insight (www.insight.com). It is unreleased and internal only. [told]
- The product brand on screen is "InsightAI™ — Agentic Engineering", and the browser tab says "AI Project Management". [seen]
- It runs as a web app on Azure Container Apps (North Europe), in a UAT environment called "helios-shell-uat". [seen]
- The org-level navigation has "Clients" and "Projects". [seen] So Insight may use Helios to deliver client projects. [inferred]

## Philosophy

- Coding is no longer the bottleneck of a software company. Insight wants the same agility for product, design and QA that agents gave to coding. [told]
- Helios covers all of these: product, design, delivery, release and QA. [told] The project navigation shows this: Steering Documents, Planning Studio (epics, kanban, milestones, roadmap, reports), Release Management (pipelines, pull requests), QA Center (bugs, test cases, test runs). [seen]
- The work is still done "manually", AI assisted, on the developer's laptop. Helios is not a set of unattended cloud loops that write code. [told]
- A VS Code integration lets a developer take a ticket from Helios and start to work on it. [told]
- The Library holds "human-sourced inputs that ground AI outputs in reality — research, observation, benchmarks, and field findings deposited before each gate". [seen] So people supply the evidence, the agents draft from it, and the process has gates. [inferred]

## Documents

- One document of each kind for the whole project (repo): one Product Brief, one PRD, one Architecture Document. [told, seen] Not one document per feature.
- The PRD holds the epic list and the epic details. [seen]
- Each document follows a fixed template of numbered sections. [seen]
- The agent guides the person through the writing with questions, section by section. [told] When all sections are drafted, it offers a status list, a refine, a focused review, a completeness validation and a challenge. [seen]
- Git-like approach to documents. [told] Exact model (branches, versions, merge requests) not known.
- There can be no conflicts and no contradictions in the documents. A person cannot merge a change until the conflicts and contradictions are solved. The agent guides the person through the solution, the same way it guides the writing with questions. [told]
- Helios uses ontology engineering. [told] How it uses the ontology is not known. [inferred: a shared vocabulary of the project lets the agent find contradictions between sections and documents.]

## Agents

- Helios has a set of named agents with roles. [seen] The Agent Hub prototype shows nine: Amdaris (Orchestrator), Derek (DevOps), Alex (Product Manager), Sarah (Business Analyst), Margarita (Delivery Lead), John (Software Architecture), James (Writing Assistant), Casper (Projects Assistant), Remy (Report Assistant). [seen]
- The vault owner assumes that some agents are simple assistants and some are closer to loops or full pipelines. [told, as an assumption, not confirmed by Insight]
- Reading of the descriptions [inferred]:
  - Pipeline-like or stage agents: Amdaris (coordinates every agent and stage), Derek (builds, deployments, checks before production), Margarita (milestone monitoring, automated reporting), Sarah (PRD to epics and stories).
  - Document co-authors in the editor: Alex (brief, PRD), John (architecture).
  - Simple assistants: James (writing), Casper (tasks, action items), Remy (reports).
- One agent can have more than one capability. Alex shows "Project scoping, stakeholder identification" in the Product Brief and "Requirements analysis, user stories" in the PRD. [seen]

## The chain, as the screens suggest it [inferred]

1. People add research and findings to the Library.
2. Alex (Product Manager) and the person write the Product Brief.
3. Alex and the person write the PRD: requirements (FR1, FR2, ...; non-functional), UI goals, technical assumptions, epic list, epic details.
4. John (Software Architect) and the person write the Architecture Document.
5. Sarah (Business Analyst) breaks the PRD into epics and stories with acceptance criteria. The project shows these under Epics and Kanban.
6. A developer takes a story into VS Code and builds it on the laptop with AI help. [told]
7. Pull Requests, Pipelines and Branches are in Helios, so code review and CI status come back into it. Derek (DevOps) handles builds and deployments.
8. QA Center holds bugs, test cases and test runs. Margarita (Delivery Lead) and Remy (Reports) report on milestones and risks.
9. Amdaris (Orchestrator) moves the project from stage to stage.

## Similarity to known methods [inferred]

- The section lists of the PRD (Goals and Background Context, Requirements, User Interface Design Goals, Technical Assumptions, Epic List, Epic Details) and of the Architecture Document (Introduction to Next Steps, with a Tech Stack table of Category, Technology, Version, Purpose, Rationale) are the same as the templates of the open-source BMAD Method. BMAD also uses named persona agents (analyst, product manager, architect, product owner, scrum master, developer, QA). This is the note writer's general knowledge, not something Insight said.
- "Steering Documents" is also the name that AWS Kiro gives to its project-level context files. General knowledge, not from the demo.
- "Amdaris", the name of the orchestrator agent, is also the name of a software company that Insight acquired. General knowledge, not from the demo.

## Open questions

- What does "git-like" mean in practice: branches of a document, change requests, versions with diffs?
- How does Helios find a contradiction: by the ontology, by an LLM check, or both?
- Which agents run on their own (loops, pipelines) and which only answer in chat?
- What does the VS Code integration give the developer: the story text only, or also the PRD and architecture as context?
- How is the one-document-per-project model kept small when the project grows?
