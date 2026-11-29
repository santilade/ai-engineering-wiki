# Ontology

The words the kitchen uses for how a team works with agents. The operating
model's "Names" section is the long form; this table is what checks read.

## Terms

| Term | Meaning | Avoid | In code |
| --- | --- | --- | --- |
| Chain | The `kitchen` repository and package: standards and tooling shared by every project | framework, platform | `kitchen` |
| Restaurant | One project repository, with its own `.kitchen/KITCHEN.md` and project skills | | `ProjectConfig` |
| Chef | One person's harness home and personal setup | | `paths.hermes_home`, `paths.opencode_home` |
| Harness | The agent runtime a person uses: Hermes or OpenCode | agent framework | `HERMES`, `OPENCODE` |
| Guard | The hook that judges every tool call before it runs | firewall, filter | `kitchen.guards` |
| Verdict | The guard's answer for one call: allow, ask or block | judgement, ruling | `Verdict` |
| Rule | One owner-written guard rule: a glob on tool, command or path, plus a decision | policy entry | `Rule` |
| Plan | One idea's agreed work: problem, solution, acceptance criteria, test seams, risk; approved by a person, with its breakdown into slices on a project tracked in Jira | spec, PRD, design doc | `plan.json` |
| Acceptance criterion | One observable behaviour a plan promises, with an id (AC-1) that follows it into tests and the MR | requirement, user story | `acceptance_criteria` |
| Test seam | The highest place a test can prove the change from outside | test point | `test_seams` |
| Plan decision | An agreed choice of how to build the plan, naming modules and interfaces rather than files | | `implementation_decisions` |
| Testing decision | An agreed choice of how the plan is tested: what a good test is, which modules, the prior art | | `testing_decisions` |
| Exclusion | Something the plan leaves out on purpose | | `out_of_scope` |
| Open question | A question the plan has not answered yet | | `open_questions` |
| Locked decision | A decision that outlives the plan, recorded as an ADR | | `docs/adr/` |
| Explanation | The record of how a Jira ticket's work was solved, rendered as a deck | walkthrough doc | `explain.json` |
| Architecture explanation | The record of how a system works, or will work after a plan: its components, three to six flows of steps between them and the files each step passes through, rendered as one page that plays the flows on the canonical map | architecture overview | `architecture.json` |
| Flow | One scenario of an architecture explanation, named after what the caller wants, as ordered steps from one component to another | journey, use case | `flows` |
| Presentation | A talk's slides kept as one record and rendered as an editable PowerPoint file on the person's template | slideshow | `deck.json` |
| Slide map | A presentation's plan before any slide is written: sections, slide ranges, and each slide's message, layout, device and build steps; approved by the person | outline, storyboard | `slides map` |
| Slide message | The one statement a slide makes, in one sentence | key point, takeaway | `message` |
| Device | The one thing a slide shows besides its title: text, a native diagram, an image diagram or a table | widget, visual | `device` |
| Native diagram | A diagram drawn as PowerPoint shapes and connectors, editable in PowerPoint | | `diagram.kind: native` |
| Image diagram | A diagram kept as an SVG source next to the presentation and placed as a picture | screenshot | `diagrams/<slide-id>.svg` |
| Build step | One click on a slide that reveals the next part of it | animation step | `builds` |
| Slide template | The person's PowerPoint template (.potx) whose layouts every slide uses | | `slides template` |
| Pull | Reading the person's text edits in the PowerPoint file back into the presentation record | | `slides pull` |
| Pathfinder map | The index of an effort too big for one session: destination, decisions so far, not yet specified, out of scope | decision map, roadmap | `map.md` |
| Destination | What reaching the end of a pathfinder map looks like: a plan or a locked decision (ADR) | goal, end state | `## Destination` |
| Path node | One question on a pathfinder map, typed grilling, research, prototype or task; resolved by an answer, never by building | decision ticket | `nodes/NN-name.md` |
| Answer | What closes a path node: the decision or finding it settles | | `## Answer` |
| Open node | A path node a session can take now: unresolved, unblocked and unclaimed | frontier, backlog, queue | `plan nodes` |
| Planning branch | The `plan/<slug>` branch where planning happens; the guard allows writes only to `.kitchen/`, the ontology and ADRs there | | `plan/*` |
| Canonical map | The project's own architecture diagram, which explanations are cut from | architecture card | `architecture_map` |
| Breakdown | A plan cut into slices under one Epic, written into `plan.json` before approval and approved with the plan | work breakdown | `slices`, `jira.epic` |
| Slice | One vertical, demoable piece of a plan that one working session finishes, with an id (S-1), what to build, plan AC ids, blockers and a size; becomes a Jira Sub-task under the plan's Story, or the Story itself in a one-slice plan | work item | `slices[]` |
| Size | A slice's load: S, M or L, 1, 2 and 4 units and as many working days | story points | `size` |
| Batch | A plan of kind batch: several Jira Stories (ST-1, ST-2, ...) with their slices, drafted from notes; no test seams, touched modules or risk | bulk import | `"kind": "batch"`, `stories` |
| Jira ticket | Any Jira issue: an Epic, Story, Sub-task or Task. The only use of the word ticket in kitchen's planning vocabulary | | `issues` |
| Jira record | The file next to `plan.json` that holds only what Jira cannot: the translation of Story and slice ids to Jira keys, and the history Jira does not keep (starts, and Target date writes with old values). Current state (summaries, assignees, links, statuses, dates) is read from Jira | | `jira.json` |
| Plan record | The file next to `plan.json` in a plan without Jira that holds what the approved plan cannot: the done marks of non-code slices with their evidence | | `plan slice done` |
| Target dates | A slice's or Jira ticket's working-day start and end in the schedule window; they show order of work and load, never a deadline | deadline, due date | `start`, `end`, `jpo-issue-properties` |
| Schedule window | The working days, Monday to Friday, a schedule splits slices or Jira tickets into, shaped by the person's constraints | sprint | `jira schedule --from --to --weeks` |
| Instance facts | One Jira instance's field ids, issue types, link type, transitions, initiative map and drift ignore list, or one GitLab instance's URL, review bot user, review job name and bot note markers; a project's `KITCHEN.md` `jira` or `gitlab` block overrides them | jira config, gitlab config | `~/.config/kitchen/jira/<instance>.yaml`, `~/.config/kitchen/gitlab/<instance>.yaml` |
| Drift finding | One place where work and Jira are out of step, such as work without a Jira ticket or a merged Jira ticket not Done | alert | `jira drift` |
| Proposals file | The changes a session drafts from drift findings; `jira apply` makes the standard ones (create, transition, comment) after one approval | | `jira apply` |
| Push gate | The checks every push passes, in order: the project's checks, branch rules, commit hygiene, then the review bot locally while no MR is open; it pushes only when they pass, never forced | pre-push hook | `mr push`, `push-gate` |
| MR loop | What the agent runs when the person asks for it: the push gate, the MR, then waiting for CI, fixing failed jobs and review rounds until the MR is done or stuck, ending with a hand-off report in the session | MR babysitting | `mr-loop` |
| Review round | One review by the review bot of one head commit: locally before the MR exists, at most 3, and in CI once it is open, at most 3, each finding fixed, declined with a reason or noted | review cycle | `rounds review`, `address-review` |
| CI-fix round | One push that fixes a CI job failed on the commit before it; at most 2 per MR. Retries and review-job recoveries are not CI-fix rounds | | `rounds ci-fix` |
| Stuck report | What the agent hands the person when a loop cannot go on (the same failure twice, a round with no new diff, a declined finding raised again, a budget spent): what was tried, the last failing output, what the person needs to decide | | `stuck` |
| Slice kind | What kind of work a slice is: `code` (the default), `release`, `docs` or `other`; a code slice is built on a branch and goes through the MR loop, the others are a person's work | | `kind` |
| Quality loop | What keeps a project's code good over time: the design check in planning, the design review in the MR loop, the retro and the tech-debt loop | | `quality` |
| Patterns record | A project's written list of how it builds things, only what is specific to that project; read from develop by every loop | coding standards, style guide | `.kitchen/patterns.md`, `patterns:` |
| Pattern | One entry of a patterns record: a kind of task, its one supported way, its best example, what not to do, what enforces it, why, and its status | convention | `## <pattern>` |
| Kitchen standards | The patterns record and guardrails the kitchen package ships, inherited by every project unless KITCHEN.md switches one off with a reason | | |
| Alternatives considered | The designs a plan weighed and why one won; required when a plan adds a module, changes a public interface or introduces a pattern | | `alternatives_considered` |
| Quality signal | One sign that something went wrong, captured quietly at a loop's hand-off: a stuck report, a declined finding, a failed check, a doubt | | `journal.jsonl` |
| Signal journal | The local file quality signals are captured into, read by the retro with the review bot's ledgers | | `<git-common-dir>/kitchen/quality/journal.jsonl` |
| Lesson | Quality signals the retro groups under one name; a lesson seen in two MRs or slices gets a retro proposal | | `lessons` |
| Retro | What groups quality signals into lessons and writes retro proposals; run on request | postmortem | `retro` |
| Retro proposal | A guardrail proposed for a lesson seen twice, with its signals as evidence; the person accepts, backlogs or rejects it | | proposals file |
| Guardrail | What keeps a lesson from happening again, at the highest guardrail level that works | | `Enforced by` |
| Guardrail level | Where a guardrail sits, preferred in this order: architecture (an import contract or a refactor), check (a ruff check, a type, an `ast` check), test, text | | |
| Grandfathered breaks | The code that already breaks a guardrail when it starts, counted per file and tolerated until fixed; the counts only go down | | `.kitchen/grandfathered.yaml` |
| Architecture survey | What measures a project's codebase on request and writes architecture findings | audit | `survey` |
| Architecture finding | One problem the architecture survey found, with its evidence | | |
| Artifact contract | The shape of a file or folder that one side writes and another reads; a judged architecture finding when one side goes through a typed model and the other through raw dict or JSON access, so they can drift apart | schema drift | `artifact-contract` |
| Fake drift | A test fake or stub of an outside API whose shape no recorded real response or real type backs, so its tests pass against a shape the real API does not return; a judged architecture finding | | `fake-drift` |
| Survey exclude | A glob of paths the architecture survey leaves out, measured and judged: fixture folders and eval cases' repositories by default, plus KITCHEN.md `survey_exclude` | | `survey_exclude` |
| Tech-debt issue | A GitLab issue labelled `tech-debt`, from an architecture finding, a retro proposal or a person | | `tech-debt` label |
| Evidence re-check | What tech-debt intake does with each tech-debt issue's evidence: every file, line and symbol it names is here, moved or gone in the code now | | `kitchen.quality.evidence` check |
| Tech-debt intake | What groups and ranks the open tech-debt issues and picks a group with the person, run on request; a picked group becomes a plan | backlog grooming | `intake` |
| Pattern switch | Replacing one pattern with another: an ADR, one plan that migrates every use, then a guardrail that forbids the old one | | |

## Relations

- [[Chain]] has many [[Restaurant]]
- [[Restaurant]] has many [[Rule]]
- [[Chef]] has many [[Rule]]
- [[Guard]] has many [[Verdict]]
- [[Explanation]] is about one [[Restaurant]]
- [[Plan]] has many [[Acceptance criterion]]
- [[Acceptance criterion]] is about one [[Test seam]]
- [[Explanation]] is about one [[Plan]]
- [[Presentation]] has one [[Slide map]]
- [[Presentation]] has one [[Slide template]]
- [[Slide map]] has many [[Slide message]]
- [[Pathfinder map]] has many [[Path node]]
- [[Pathfinder map]] has one [[Destination]]
- [[Destination]] is about one [[Plan]]
- [[Plan]] has many [[Plan decision]]
- [[Plan]] has many [[Testing decision]]
- [[Plan]] has many [[Exclusion]]
- [[Plan]] has many [[Open question]]
- [[Plan]] has many [[Locked decision]]
- [[Path node]] has one [[Answer]]
- [[Plan]] has one [[Breakdown]]
- [[Breakdown]] has many [[Slice]]
- [[Slice]] has one [[Size]]
- [[Slice]] has one [[Target dates]]
- [[Slice]] is about one [[Jira ticket]]
- [[Batch]] has many [[Slice]]
- [[Plan]] has one [[Jira record]]
- [[Plan]] has one [[Plan record]]
- [[MR loop]] has many [[Review round]]
- [[MR loop]] has many [[CI-fix round]]
- [[MR loop]] has one [[Stuck report]]
- [[Slice]] has one [[Slice kind]]
- [[Quality loop]] has one [[Retro]]
- [[Quality loop]] has one [[Architecture survey]]
- [[Quality loop]] has one [[Tech-debt intake]]
- [[Restaurant]] has one [[Patterns record]]
- [[Patterns record]] has many [[Pattern]]
- [[Chain]] has one [[Kitchen standards]]
- [[Plan]] has one [[Alternatives considered]]
- [[Signal journal]] has many [[Quality signal]]
- [[Lesson]] has many [[Quality signal]]
- [[Retro]] has many [[Retro proposal]]
- [[Retro proposal]] is about one [[Lesson]]
- [[Guardrail]] has one [[Guardrail level]]
- [[Guardrail]] has many [[Grandfathered breaks]]
- [[Pattern]] has many [[Guardrail]]
- [[Architecture survey]] has many [[Architecture finding]]
- [[Tech-debt intake]] has many [[Tech-debt issue]]
- [[Pattern switch]] is about one [[Pattern]]

## Not ours

- Epic, Story, Sub-task, Task, Initiative: Jira's terms, used as Jira
  defines them. A Slice is ours: the plan's unit of work that becomes a
  Sub-task, or a Story in a one-slice plan.
