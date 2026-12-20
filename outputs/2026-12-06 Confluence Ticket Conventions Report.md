# Jira ticket hierarchy and conventions: what our Confluence pages say

**Tool note.** The Atlassian MCP can't do this task. It only has Jira tools. Searching the tools for "confluence search", "confluence get page" and "confluence" returned only `mcp__mcp_atlassian__jira_create_remote_issue_link`. In `~/.hermes/config.yaml` the `mcp-atlassian` server has `JIRA_URL` but no `CONFLUENCE_URL`, so it exposes no Confluence tools. I used the `confluence` CLI instead, against the same wiki.loomis.com and in read-only mode (`CONFLUENCE_READ_ONLY=true`). I ran about 30 searches and read about 20 pages. Nothing was written or changed.

**Access gap.** Several SD pages carry the banner "This page has moved to Loomis One … This copy will no longer be updated." None of the new pages could be opened. Every one returns `No content found with id: ContentId{id=…}` (IDs 435260908, 435455937, 435261307, 435260943, 435260968, 435260900). The Loomis One space isn't in the space list for this account. So the current versions of the SD pages are unknown, and the SD content below comes from the frozen copies.

---

## 1. Pages found

All URLs start with https://wiki.loomis.com.

| # | Title | Space | URL | Last modified | What it covers |
|---|---|---|---|---|---|
| A | **Jira Workflow** ★ authoritative for AI Hub | AIHUB | /spaces/AIHUB/pages/372876069/Jira+Workflow | 2026-05-27 (v2, by Salvador MORENO GUTIERREZ) | AI Hub hierarchy (Initiative, then one Epic per stage), statuses, intake/Assessment, Friday gates, boards. Marked "Draft version", v0.1. |
| B | AI Hub onboarding — useful information | AIHUB | /spaces/AIHUB/pages/307306275/AI+Hub+onboarding+%E2%80%94+useful+information | 2026-01-23 | Branch, commit and MR conventions that reference Jira keys. |
| C | Copy of Ways of Working (WoW) | AIHUB | /spaces/AIHUB/pages/446529651/Copy+of+Ways+of+Working+WoW | 2026-11-25 | A RACI table of who creates Epics, Stories and tasks. Identical to D except for the "moved" banner. |
| D | Ways of Working (WoW) | SD | /spaces/SD/pages/251889594/Ways+of+Working+WoW | 2026-11-05 (moved, frozen) | Original of C. |
| E | **Jira WoW** ★ authoritative company-wide (stale copy) | SD | /spaces/SD/pages/349738580/Jira+WoW | 2026-11-05 (v14, moved, frozen) | Full issue-type definitions (Initiative, Epic, Story, Sub-task, Sub-task: Bug, Task, Bug), who creates and closes each, statuses per type. |
| F | CI/CD Process Rules and Guidelines | SD | /spaces/SD/pages/349737469/CI+CD+Process+Rules+and+Guidelines | 2026-11-05 (moved, frozen; "draft") | Branching, commits and MRs that reference Jira tickets, feature flags recorded in Jira. |
| G | The trunk-based CI/CD flow | SD | /spaces/SD/pages/426117422/The+trunk-based+CI+CD+flow | 2026-11-05 | `feature/<ticket>` and `hotfix/<ticket>` branches; the release job opens a Jira ticket. |
| H | Git Conventions | SD | /spaces/SD/pages/132318358/Git+Conventions | 2026-11-05 (moved, frozen) | Older develop-based branching; Jira key optional. |
| I | Jira Priority Guideline | SD | /spaces/SD/pages/414882938/Jira+Priority+Guideline | 2026-11-05 (moved, frozen) | Definitions for Blocker, Critical, High, Medium and Low. |
| J | Create a Bug for the Development team | SD (Archived) | /spaces/SD/pages/233580011/Create+a+Bug+for+the+Development+team | 2025-02-07 | Required fields when business users raise a Bug. |
| K | Defect Writing Best Practices | QT | /spaces/QT/pages/307300560/Defect+Writing+Best+Practices | 2025-09-08 | QA defect template. The page body accidentally contains a pasted chat-assistant draft. |
| L | QA Definition of Ready (DoR) | QT | /spaces/QT/pages/350128964/QA+Definition+of+Ready+DoR | 2026-02-09 | When a Jira item is ready for QA. |
| M | QA Definition of Done (DoD) | QT | /spaces/QT/pages/350128966/QA+Definition+of+Done+DoD | 2026-02-09 | When QA accepts a Jira item as done. |
| N | Acceptance Criteria | QT | /spaces/QT/pages/307298549/Acceptance+Criteria | 2025-09-02 | Acceptance criteria must be in the Jira stories. |
| O | Issue types in JIRA - Used by the QA-Team | QT | /spaces/QT/pages/64063300/Issue+types+in+JIRA+-+Used+by+the+QA-Team | 2023-11-20 | Old QA view: Bug, Task, Testing, Epic. |
| P | JSD - Linked Issues | GST | /spaces/GST/pages/32768209/JSD+-+Linked+Issues | 2021-07-01 | Linking Service Desk issues across projects. |
| Q | Epic Task Owner (ETO) | GST | /spaces/GST/pages/116753106/Epic+Task+Owner+ETO | 2025-02-07 | Epic ownership for the GLB ITOPS team only. |
| R | Jira project framework for POC | GST | /spaces/GST/pages/420775830/Jira+project+framework+for+POC | 2026-09-28 | Screenshots of the WEIS project workflow and screens. No text rules. |
| S | AI Hub Golden Rules | AIHUB | /spaces/AIHUB/pages/333554843 | 2026-01-29 | General team rules. Nothing Jira-specific. |
| T | Jira reports | AIHUB | /spaces/AIHUB/pages/311825117/Jira+reports | 2025-10-17 | Empty blueprint index. |

Also seen but not relevant: Jira Ticket Workflow (SitecoreCms), Team ways of working (SitecoreCms), the QA Release/Bug lifecycle pages (QT), Work Estimation Guide (SD, not read in full), and the 2026-02-18 Retrospective (AIHUB). The retrospective only has an action item: "Improve the epic‑story‑task‑subtask dependency view in the **Plan** view".

The status-flow diagrams on A and E are draw.io diagrams. I read A's two diagrams from their attachment XML. E's per-type "Status flow" diagrams were not read.

---

## 2. Ticket hierarchy as documented

### AI Hub (A, Jira Workflow)

The hierarchy:

- Initiative
  - Epic 0 – Exploration
  - Epic 1 – PoC
  - Epic 2 – MVP
  - Epic 3 – Production
    - Under each Epic: Stories, Tasks, Subtasks

Exact rules:

- "Every initiative is organized under an **Initiative** issue type, containing one Epic per development stage"
- "Stages are represented by **Epics**, not status values. Each epic carries its own set of stories, tasks, and subtasks."
- "Moving forward within an initiative means starting the next-stage Epic once gate criteria are met."
- Stage meanings, quoted:
  - Exploration: "Self-directed investigation by the AI Hub team. Not mandatory for every initiative."
  - PoC: "A minimum set of requirements is defined with the project's Product Owner."
  - MVP: "Requirements expanded beyond PoC."
  - Production: "Introduces QA involvement and developers from the integration team"
- Who creates what: not documented for any level. The page only says an approved external request "spawns an Initiative with Epic 0 (Exploration) → Epic 1 (PoC) → Epic 2 (MVP) → Epic 3 (Production)".
- Story vs Task vs Subtask: they are listed, but their meaning and parent/child rules are not documented. Bug is not mentioned at all.
- Boards: "Work is executed on the **Kanban board** (stories, tasks, subtasks)." and "Strategic oversight happens on the **Plan board** (initiatives, epics)."

### Solutions Development, company-wide (E, Jira WoW)

General rule: "Stories are small, sprint-sized tasks, while epics group related stories under a larger goal, and initiatives encompass multiple epics."

**Initiative**
- Meaning: "A strategic objective spanning multiple epics."
- Creates: "BA creates the Initiatives when there is a request from the Business"
- Closes: "BA closes the Initiatives when the Initiative has been fully delivered and is running in production"

**Epic**
- Meaning: "Represents large bodies of work that can be broken down into smaller tasks or stories." Also: "When the system is live the Change Requests are Epics".
- Creates: "Epics can be created by BAs, Architects or Development Managers. Epics are created after the SRS and SDS have been created"
- Closes: "Development Managers are responsible for closing the Epics once all Stories have been implemented and tested fully and the Epic has been delivered all the way to Production"

**Story**
- Meaning: "A user-centric requirement or feature." Also: "User Stories are splitting work, not a specification source".
- Creates: "Architects or Development Managers create the Stories after the Epic has been created"
- Closes: "QA is responsible for closing the Stories once all possible Sub-tasks have been implemented and tested fully"

**Sub-task**
- Meaning: "A smaller, actionable piece of a story."
- Creates: "Development Manager or Tech Lead can create Sub-tasks for the Stories"
- Closes: "Developer is responsible for closing the Sub-task … once the Sub-task is implemented and committed into Gitlab."

**Sub-task: Bug**
- Meaning: "While QA testing a *Story *and if they find out that there is an issue they will create *Sub-task* with type **Bug **for the *Story*. After that they will **Reopen **the *Story*"
- Creates: QA. For a requirement gap, the label is "**REQUIREMENT_GAP**".
- Closes: "QA is responsible for closing the Sub-task type of "Bug" if that is something they have created"

**Task**
- Meaning: "Individual small piece of work that does not require Epic or Story"
- Creates: "Development Manager or Tech Lead can create Task for the Epic". QA creates improvement Tasks (see section 3).
- Closes: the Developer, or "Development Manager … if that is something the requires CAB approval"

**Bug**
- Meaning: "An issue that represents a problem or defect."
- Creates: QA, when the bug is "not directly related to the Epic or Story"; also UAT testers and end users.
- Closes: QA (bugs found in QA), or the Development Manager (bugs from UAT or end users)

Other parent/child rules on E:
- "High priority bugs must be fixed before closing the User Story"
- "Release can be created from Initiative, Epic, Story or Task"

---

## 3. Documented rules by topic

### Ticket content, templates and acceptance criteria

**AI Hub (A):** not documented. The only content rule is that stage Epics carry gate checkboxes: "the team agrees on a set of **gate criteria** expressed as checkboxes on each stage Epic. Until all required boxes are checked, the next Epic does not kick off." The example criteria for Stage 0→1 and Stage 1→2 are marked "TBD per stage".

**Jira WoW (E):**
- "The SRS document is the single source of truth when it exists"
- "If no SRS exists, then Jira tickets become the single source of truth"
- "All clarifications must go into SRS"

**Create a Bug (J, archived):**
- "Summary: Should be short but very well describing the possible issue"
- "Description: Very detailed description about the problem and also very detailed steps to reproduce the problem"
- "Environment: Describes the environment where the issue was found"

**Defect Writing Best Practices (K):** the Description must contain "**Steps to Reproduce**", "**Actual Result**", "**Expected Result**", "**Environment**" and "**Additional Information** – links to related Jira/Xray items".

**Acceptance Criteria (N):** "Acceptance criteria must be entered into **Jira stories**."

**QA DoR (L):** "A Jira item is **NOT ready for QA** unless **all** criteria below are met." The first criterion is "Acceptance criteria are: present, clear, testable".

**QA DoD (M):** "A Jira item is **NOT done** unless: All functional tests executed … Item status updated correctly"

A development or AI Hub Definition of Ready or Done is not documented. Only the QA versions exist.

### Issue link types and when to use each

There is no catalog of link types anywhere.

- **Jira Workflow (A)** mentions "Issue Links" only as one option for gate tracking: "A checkbox list (Issue Links / subtasks / custom field) should track what needs to be satisfied".
- **Jira WoW (E):** an Improvement must "Be linked to original Story/Epic". No link type is named.
- **JSD - Linked Issues (P, Service Desk, 2021):** "You can also select what kind of relation the linked issue has to the original issue, blocking, is blocked by and so on."
- **CI/CD Process Rules (F)**, MR to ticket: "Do use the Jira ticket number inside the MR title - this connects the Jira ticket with the MR - i.e., MR status updates will propagate to Jira ticket comments."

### Workflow statuses and who moves tickets

**AI Hub statuses (A):**
- Backlog: "Default state for all new *internal* tasks and stories."
- Assessment: "First step for *external* requests."
- On Hold: "**Internal** hold due to shifting priorities."
- Blocked: "**External** party is blocking progress"
- In Progress
- Maintenance: "Post-deployment ongoing support"
- Closed: "rejected during assessment, cannot proceed, or work stopped permanently"
- Done: "Completed, delivered, and accepted."
- Removed: "**"Selected for Development"** – removed from the workflow."

The status-flow diagram on A adds a status **"Ready for Review (Epic only)"**, which leads to the "Friday Gate Review". The page does not say who moves tickets. It only says the team decides at the Friday review.

**SD (E):** each issue type has its own status list. For example, Epic goes "Draft → In Refinement → Ready for Design → In Design → Ready for Dev → In Dev → Development Done → Ready for QA → In QA → Ready for UAT → In UAT → Ready for CAB → Ready for Deployment → Done". Who closes each type is quoted in section 2. Who makes each intermediate transition is implied by the status descriptions ("BA is working on the request", "QA is working on the request…"). There is no explicit "who moves" rule.

### Labels, components and fix versions

- **Labels, AI Hub (A):** an open question: "**Labeling conventions** – Consistent labeling strategy for initiatives, departments, and other meta-data to enable filtering on boards."
- **Labels, SD (E):** "**REQUIREMENT_GAP**" on Sub-task: Bug. For improvements: "Improvement must: Be created as Task, Include label IMPROVEMENT, Be assigned to BA, Be linked to original Story/Epic".
- **Components:** not documented on any page.
- **Fix versions:** not documented. The nearest statement is "Release can be created from Initiative, Epic, Story or Task" (E).

### Merge requests and branches

**AI Hub onboarding (B):**
- "Standard workflow: feature branches + merge requests (reference Jira ticket IDs in branch names and MRs)."
- "Branching: `feature/<jira-key>-<short-desc>`, `bugfix/<jira-key>-<short-desc>`"
- "Commits: concise messages referencing Jira ID (e.g., `JIRA-123: short summary`)."
- "Merge requests: include context, screenshots or metrics when relevant, and links to Jira."
- "Create/assign issues, move through workflow, and link MRs."

**CI/CD Process Rules (F):**
- "Do follow Conventional Commits specification … These include Jira tickets when applicable". Example: "`feat(AB-1234): add customer related domain entities`". Marked wrong: "`fix: remove the customer after the last service point is removed` - missing Jira ticket number".
- "Do check the corresponding Jira ticket description and comments when doing code review."
- "Do provide feature flag name inside a Jira ticket, preferably in an Epic description or comment"
- "Consider creating a Jira task to delete the feature flag as a reminder … with a due date of a month after finishing the feature."

**Trunk-based CI/CD flow (G):**
- "`feature/<ticket>` branches (and `hotfix/<ticket>` branches …): cut from `main`, short-lived"
- `publish-release` "opens the Jira ticket for the application team".

**Git Conventions (H, older):**
- "Using Jira ticket number is optional in the feature branch name"
- "Optionally, include the Jira ticket number, like `fix(SP-111): …`"

---

## 4. Contradictions and gaps

### Contradictions

1. **What an Epic is.** A: "Stages are represented by **Epics**", with one Epic per stage. E: an Epic is a large body of work, and "When the system is live the Change Requests are Epics".
2. **Where Tasks sit.** A puts Stories, Tasks and Subtasks under every stage Epic. E says a Task is "Individual small piece of work that does not require Epic or Story".
3. **On Hold.** A: "**Internal** hold … Distinct from *Blocked*." E: "On Hold since there are things that need to be clarified and we are waiting for getting response". E's On Hold covers waiting on others, which A would call Blocked, and E has no Blocked status.
4. **A contradicts its own diagram.**
   - The text says "Selected for Development" was removed, but the diagram still labels the Backlog → In Progress arrow "Selected for development".
   - The diagram's "Ready for Review (Epic only)" status is missing from the status table.
   - The text says the Stage 2→3 and 3→Maintenance gates are "to be defined", but the diagram already lists them and uses "Stage 3 → Done", not Maintenance.
5. **E contradicts itself.** The Epic status list ("In Progress", "Reay for UAT") doesn't match its own table ("In Dev", "Development Done", "On Hold"). The Story list omits Done and On Hold, which its table includes.
6. **Who creates Epics and Stories.**
   - E's ownership line: "Ownership of Epics, User Stories, Tasks = Architects & Development Managers".
   - The RACI on C/D: "Epic creation" is Responsible = BA, Accountable = HBS. "Story creation" is Responsible = SA (Solutions Architect), Accountable = HSD.
   - E's Epic section: "Epics can be created by BAs, Architects or Development Managers".
7. **Jira key in branches and commits.**
   - B: required (`feature/<jira-key>-…`, `JIRA-123: summary`).
   - H: optional, and uses Conventional Commits format.
   - F: the key goes in the Conventional Commits scope (`feat(AB-1234): …`), and a commit without it is marked wrong.
   - So B's commit format differs from F's.
8. **Base branch.** H uses `develop` as the default branch. F and G use trunk `main`. B doesn't say.
9. **Issue types.** O (QA, 2023) has a "Testing" issue type and "epics … group tasks, testing and bugs". No other page has a Testing type.

### Gaps (not documented on any page)

- AI Hub: who creates Initiatives, Epics, Stories, Tasks and Subtasks, and who moves or closes them.
- AI Hub: the difference between Story, Task and Subtask, and whether Bug is used at all.
- Required fields or a ticket template for Stories and Tasks. Only Bug or defect templates exist (J, K).
- A development or AI Hub Definition of Ready or Done. Only the QA DoR and DoD exist.
- Issue link types and when to use each.
- Components.
- Fix versions or Jira release versions.
- AI Hub labeling conventions. A lists this as an open question.
- Any Jira-side rule for MRs: B and F only say to put the key in the branch, commit or MR title.
- The current Loomis One versions of E, F, H, I and D. They are not readable with this account, so the SD content above may be out of date.
