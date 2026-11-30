# Insight Helios: interface notes from the demo screenshots

Intake notes written on 2026-11-29 from five screenshots of a demo by Insight (www.insight.com) of their internal software factory "Helios". Helios is unreleased and internal only. The clock on the screenshots shows 23/11/2026, 12:47 to 12:51.

These notes describe the interface and the method only. They leave out the content of the sample project that the demo used.

Screenshots (in `raw/assets/software-factories/helios/`):

| File | Screen |
| --- | --- |
| `helios-01-project-library.png` | Project workspace, Library page (light theme, running app) |
| `helios-02-product-brief-editor.png` | Document editor: Product Brief, with the Product Manager agent |
| `helios-03-prd-editor.png` | Document editor: PRD, with the Product Manager agent |
| `helios-04-architecture-document-editor.png` | Document editor: Architecture Document, with the Software Architecture agent |
| `helios-05-ai-agent-hub-figma.png` | AI Agent Hub (dark theme, a Figma prototype) |

## 1. The running app and where it is deployed

- Browser tab title: "Insight AI - AI Project Management".
- URL host: `helios-shell-uat.<id>.northeurope.azurecontainerapps.io`. So the app runs on Azure Container Apps, region North Europe, in a UAT environment. The app shell is called "helios-shell".
- URL path: `/projects/<uuid>/library`. Each project has a UUID. Each project page is a sub-path.
- Brand in the top bar: "InsightAI™" and the product line "Agentic Engineering".

## 2. Project workspace (screenshot 01)

### Top bar

- Global search: "Search epics, stories, notes ...".
- Notifications bell (11 unread in the demo).
- "Submit suggestion" button (feedback to the Helios team).
- User avatar (initials).

### Left icon rail

- Collapse button, Home, Projects (selected), a people icon, a chat icon. A user avatar at the bottom.

### Project navigation (second column)

A project selector (dropdown) is at the top. Under it, the navigation has these groups and items:

| Group | Items |
| --- | --- |
| (none) | Dashboard, Library, Steering Documents, Notes (count 1), Team Members |
| Planning Studio | Epics (count 4), Kanban, Milestones, Roadmap, Report Hub (has a sub-menu) |
| Release Management | Pipelines, Pull Requests |
| QA Center | Bug registration, Test Cases, Test Runs |
| Settings | Service Connections, Branches (the list may continue below the screen) |

So Helios covers product (steering documents, planning studio), delivery (kanban, milestones, roadmap, reports), release (pipelines, pull requests, branches) and QA (bugs, test cases, test runs) in one project workspace.

### Library page

- Title "Library". Subtitle: "The collection of human-sourced inputs that ground AI outputs in reality — research, observation, benchmarks, and field findings deposited before each gate."
- Button "Add resource".
- Search box "Search resources ...". List view and grid view toggle.
- Count line: "1 Attached Resource".
- Table columns: Name, Category, Type, Uploaded by, Uploaded date, Size. Each column can sort. Each row has a "more" menu.
- The demo resource has Category "Uncategorised" and Type "File". So resources have categories, and there are types other than file (inferred).
- The chat composer in the editors says "use @ to add a file from the library". So library files are the context that the agents can read.

## 3. Document editor (screenshots 02, 03, 04)

The three planning documents use the same editor.

### Layout

- Header: a document icon, the document title (for example "Product Brief"), and a status badge "Draft". On the right: "Save", a "..." menu, and a round AI button (sparkle icon) that opens the agent panel.
- Left column: a round back button, then a numbered list of the sections of the document. The selected section has a coloured outline. Each section name ends with "*", except a few. Possible meaning: "*" marks a required section of the template (not confirmed).
- Centre: the text of the document, one section after the other, with a line between sections. Rich text: headings, sub-headings, bullet lists, bold labels, tables.
- Right: the agent panel.

### Agent panel

- Header: "<agent name> • <role>", and a line under it with what the agent does in this document. A reset button (circular arrow) and a close button.
- The same agent shows different lines in different documents:
  - Product Brief: "Alex • Product Manager", "Project scoping, stakeholder identification".
  - PRD: "Alex • Product Manager", "Requirements analysis, user stories".
  - Architecture Document: "John • Software Architect", "System design, technical decisions".
- Under the header: the current section of the document (for example "1. Executive Summary*"). So the chat knows which section the person looks at.
- Empty state: "Hi, I'm Alex" and "Let's work on your Product Brief together".
- Composer: "Ask anything, use @ to add a file from the library." A "+" button (attach). A model picker that shows "GPT-5.1 default".
- Footer: "Insight AI can make mistakes. Review important information."

### What the agent says when the draft is done

- It gives a status list of all sections with a check mark each ("Here's your PRD status:", "Here's your Architecture Document status:").
- PRD agent: "All sections have been drafted. You can ask me to refine any section (e.g., tighten Requirements, simplify Epic stories, or align more closely with how you plan to build), or we can run a focused review on one area such as:" and then three review questions, then "Tell me which section (or epic) you'd like to polish first."
- The three review questions are of these kinds: are the functional and non-functional requirements precise enough to drive implementation; is the scope of one epic right for the MVP; are the stories the right size for a single developer who uses Insight AI agents.
- Architecture agent: "All sections have been drafted. You can edit any section or validate for completeness." and "Which section would you like to refine or challenge first?"
- So the agent drafts section by section, then offers refine, focused review, validation for completeness and challenge.

### Section templates

Product Brief (15 sections):
1. Executive Summary
2. Problem Statement
3. Proposed Solution
4. Market Opportunity
5. Target Users & Personas
6. Goals & Success Metrics
7. MVP Scope Definition
8. Post-MVP Roadmap & Vision
9. Technical Considerations
10. Constraints & Assumptions
11. Risks & Mitigation
12. Go-To-Market Strategy
13. Team & Resource Requirements
14. Appendices (no "*")
15. Next Steps

PRD (6 sections):
1. Goals and Background Context
2. Requirements: sub-sections "Functional" and "Non-functional". Functional requirements are numbered FR1, FR2, ... and written as "The app shall ...".
3. User Interface Design Goals
4. Technical Assumptions
5. Epic List
6. Epic Details

So the PRD holds the epics and their stories. There is no separate epic document at this step.

Architecture Document (16 sections):
1. Introduction
2. High Level Architecture
3. Tech Stack: sub-sections such as "Cloud Infrastructure" (Provider, Key Services, Deployment Regions) and a "Technology Stack Table" with the columns Category, Technology, Version, Purpose, Rationale.
4. Data Models
5. Components
6. External APIs
7. Core Workflows
8. REST API Spec (no "*")
9. Database Schema (no "*")
10. Source Tree
11. Infrastructure and Deployment
12. Error Handling Strategy
13. Coding Standards
14. Test Strategy and Standards
15. Security
16. Next Steps

There is one document of each kind for the whole project: one Product Brief, one PRD, one Architecture Document. Not one document per feature.

## 4. AI Agent Hub (screenshot 05)

- This screen is a Figma prototype, not the running app: a Figma bar at the bottom says "Press § to show the Figma UI again" and "Copy sharing link", and each card says "Active X min ago" (placeholder text).
- Dark theme. Its navigation is at organisation level: Home, Projects, Clients, Users & Permissions, AI Agent Hub. Footer: "Insight AI", "34 Members".
- Title "Ai Agent Hub", subtitle "A single place to view agent goals, tasks, and activity history."
- Nine agent cards (the list may continue below the screen). Each card has a name, a role and a description:

| Name | Role | Description (verbatim) |
| --- | --- | --- |
| Amdaris | Orchestrator Agent | Coordinates every agent and stage, ensuring the right step happens at the right time so projects move through the process without drifting. |
| Derek | DevOps Agent | Manages builds, deployments, and infrastructure across the Helios workflow, ensuring every release moves through the right checks before reaching production. |
| Alex | Product Manager Agent | Helps structure ideas into actionable product briefs and PRDs, ensuring clear objectives, requirements, and alignment before delivery begins. |
| Sarah | Business Analyst Agent | Bridges product and delivery. Breaks PRDs into epics and stories with crisp acceptance criteria, and predicts the requirements no one wrote down. |
| Margarita | Delivery Lead Agent | Keeps delivery on track through milestone monitoring, risk management, and automated reporting, ensuring visibility and alignment across stakeholders. |
| John | Software Architecture Agent | Shapes the technical foundation of the product by defining architecture, documenting decisions, and ensuring engineering teams stay aligned throughout delivery. |
| James | Writing Assistant Agent | Drafts and refines project notes, meeting summaries, and written content, improves clarity and structure, and helps maintain consistent communication across teams. |
| Casper | Projects Assistant Agent | Supports project coordination by organizing tasks, tracking progress, managing action items, and helping teams stay aligned on priorities, timelines, and deliverables. |
| Remy | Report Assistant Agent | Drafts, structures, and refines reports, summaries, and project documentation, improving clarity, accuracy, and consistency while helping communicate key insights effectively. |

- The descriptions name "stage", "the Helios workflow" and "the right checks before reaching production". So the agents work in a staged workflow with checks.

## 5. Open points that the screenshots do not answer

- What "*" after a section name means.
- Whether the Agent Hub is built or only designed.
- How Steering Documents differ from the planning documents.
- What the people icon and the chat icon of the left rail open.
- Whether a person picks the model per chat (the picker says "default").
