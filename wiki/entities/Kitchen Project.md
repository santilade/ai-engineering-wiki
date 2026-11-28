---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/SNAPSHOT]]", "[[raw/software-factories/factory-repo/AGENTS]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/factory-repo/templates/project.yaml]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/factory-repo/docs/dashboard-and-chat]]", "[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Factory Project]]", "[[Michelin Kitchen]]", "[[Software Factory]]", "[[Progressive Autonomy]]", "[[Sampled Review]]", "[[One-Way and Two-Way Doors]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Agent Verification]]", "[[Agent Orchestration Patterns]]", "[[Inner Loop and Outer Loop]]", "[[Retrospective Loop]]", "[[Gardening Loops]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Code Review Agents]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[Pathfinder]]", "[[Grilling]]", "[[AI Engineering Disciplines]]", "[[Ontology Engineering]]", "[[Hermes]]", "[[OpenCode]]", "[[Honcho]]", "[[ai-code-review]]", "[[Claude Code]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Matt Pocock]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Agent Gateway]]", "[[Benny]]", "[[Factory Engineering]]", "[[Harness Engineering]]", "[[LiteLLM]]", "[[Loop Contracts]]", "[[Project Readiness]]", "[[Test-Driven Development]]"]
supersedes: []
superseded_by: []
aliases: [Kitchen, kitchen, AI Kitchen, kitchen repository, kitchen package]
tags: [software-factories, michelin-kitchen, operating-model, agent-orchestration, poc]
---
The vault owner's `kitchen` repository and Python package, a proof of concept (POC): the shared "chain" tier of the "AI Kitchen" operating model, which runs agent roles locally at the review-every-MR stage ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]). None of its choices are final; this page records them as dated POC choices. Later documents call it the Stage 2 local tool that the cloud [[Factory Project]] replaces, while the factory keeps the `kitchen` name for its CLI and the `KITCHEN.md` project file ([[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]]; [[2026-11-22 Factory Project Docs Snapshot#Entities]]).

## Details

### Origins: metaphor and research (October 2026)

- The name comes from poteto's [[Michelin Kitchen]] metaphor: the chef (tech lead) designs how the room runs, not every dish; sous chefs are sub-agents; own knives are own skills; tasting is review by sampling; once one kitchen runs without the chef, open the next restaurant ([[2026-10-13 Michelin Kitchen Not Software Factory#The Michelin Kitchen metaphor]]).
- "Fix the kitchen, not the cook": repeated agent mistakes mean amending skills, constraints, lint and types ([[2026-10-13 Michelin Kitchen Not Software Factory#Review by sampling, doors, verifiability]]). See [[Encode Lessons in Structure]].
- The workbook (2026-10-13) frames the kitchen as a deliberate counter-metaphor to both the dark factory and the agent factory ([[2026-10-13 Modern AI Engineering Workbook#Three competing metaphors]]), and proposes a first-week order for a skills repo: `verify-<app>` on day 1, then model routing, principle skills, tdd and code-review, and a PR-body skill with Door, Blast Radius and Evidence ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- The [[AI Engineering Disciplines]] deck supplies the layer labels that the kitchen POC later puts on every failure ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]; [[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).

### The operating model (16 Oct 2026, revised 23 Oct)

The operating model is the kitchen POC's plan as of 2026-10-16 (revised 2026-10-23). It builds on both October documents and overrides them: "When a reference disagrees with it, this document wins" ([[2026-10-16 AI Kitchen Operating Model#Summary]]).

**Three tiers.** For the kitchen POC (as of 2026-10-16), the vault owner extends poteto's "chain of restaurants" and "bring your own knives" into three tiers ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]):
- Chain = the versioned `kitchen` repository: operating model, workflow contract, role skill templates, schemas, the `kitchen` package (typed agents, CLIs), harness adapters. The team edits it by MR.
- Restaurant = each project repo: AGENTS.md, `.agents/skills/`, verify skill and feature map, lint rules and ratchets, one-way-door paths, plans, a pinned `kitchen` version, and `KITCHEN.md` as the handover document.
- Chef = each person's harness home (`~/.hermes` or `~/.config/opencode`, plus `~/.config/kitchen`): config, SOUL.md, routing, memory, personal skills and guard rules.
- In the plan, project skills shadow local, which shadow external. Procedures are copied by `kitchen init`, not linked; `kitchen upgrade` shows the diff. The chef tier learns freely; shared rules change only by promotion through an MR ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- The plan uses onboarding in five steps under an hour as the test of whether the tiers leak ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).

**CLIs and harnesses.** Planned CLIs (as of 2026-10-16): `kitchen init`, `upgrade`, `setup`, `doctor` (`--project` runs the verify skill once), `kitchen-guard`, `wt` (worktree per ticket), `plan`, `explain` ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]; [[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]). In the POC plan, guards are pure functions with verdicts allow, ask or block, served by one `kitchen-guard` executable to every harness ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]). As of 2026-10-16 the kitchen POC runs on [[Hermes]]; [[OpenCode]] is the second harness; [[Claude Code]] is not a target ([[2026-10-16 AI Kitchen Operating Model#Summary]]; [[2026-10-16 AI Kitchen Operating Model#Decisions]]).

**Four runtimes.** The POC's rule (as of 2026-10-16): code does everything it can and a model gets only the judgement, in the least powerful runtime that works: Script, Typed agent (pydantic-ai, read-only tools, typed output), Headless worker, Persistent session. "Crons watch, models act" ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]). See [[Deterministic Agent Guardrails]].

**Gates and roles.** The kitchen POC plans three human gates (as of 2026-10-16): plan approval, dispatch approval (the WIP limit), merge approval (the first to move to sampled review, per risk tier) ([[2026-10-16 AI Kitchen Operating Model#Stages and gates]]). The plan lists sixteen roles, from Planner and Slice writer through Coordinator, Implementer, App verifier, Code reviewer ([[ai-code-review]]), Drift checker, Risk scorer and MR writer to Debt scanner and Transcript miner ([[2026-10-16 AI Kitchen Operating Model#Roles]]).

**Implementation loop.** The POC plan (as of 2026-10-16): one slice per implementer in a fresh worktree; three independent checks, none by the implementer; budgets and stuck detection enforced in the Loop runner, not in skills; the Coordinator is a fresh typed call per decision whose only memory is the coordinator log ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]). See [[Agent Orchestration Patterns]] and [[Context Engineering]].

**Risk score.** The POC plan (as of 2026-10-16) uses three axes (reversibility, entanglement, impact), each 1-3; tier = highest axis; any 3 means full review; all 1s is the first sampled-review candidate ([[2026-10-16 AI Kitchen Operating Model#Risk score]]). See [[Sampled Review]] and [[One-Way and Two-Way Doors]].

**Improvement.** In the POC plan (as of 2026-10-16), the guardrail loop, "the quietest and most important", turns banned patterns, debt, review misses, drift, reverts and Transcript-miner findings into the highest-layer fix; every new check must fail on a real past instance ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]). See [[Retrospective Loop]] and [[Gardening Loops]].

**Build order and status.** The planned build order (as of 2026-10-16): foundations in the `kitchen` repo first, then [[ai-code-review]] as the first project (`verify-acr`), then guardrail loop, Confluence drift, alert intake, merge queue; Slack and email intake last, because an outer loop multiplies bad MRs until the inner loop is trusted ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]). As of 2026-10-16 the repo stays local, and the POC accepted step 1 ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).

**Borrowed skills.** Skill matches read [[Matt Pocock Skills]] at `49dd158` and [[pstack]] at `f713f14`; they are "ideas, not imports". In the POC plan, planning skills keep Pocock's names (grilling, domain-modeling, grill-with-docs, to-spec), and pathfinder is adapted from his ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]; [[2026-10-16 AI Kitchen Operating Model#Decisions]]). Clashes: Pocock's to-spec and to-tickets mark work ready on their own, and pstack orchestrate runs the coordinator as one long session; the kitchen POC chose dispatch approval and fresh typed calls instead (as of 2026-10-16) ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).

### Confirmed POC choices (2026-10-25 to 2026-11-10)

On 2026-11-28 the vault owner confirmed these kitchen POC choices from past sessions. Each one is a POC choice at its date, not a final decision.

- Layers (as of 2026-11-01): the kitchen POC is layered cockpit > guard > loops > clients > core, enforced by import-linter. Loops never import each other; clients (Jira, GitLab, git) are shared by use-case loops; core is stdlib-only formats and pure derivations; the guard is one central rules table ([[2026-11-28 Confirmed Past Session Conclusions#Layered Kitchen With Import Contracts]]).
- State (as of 2026-11-01): loop state is plain committed files in `.kitchen/` (JSON for machine facts, markdown for human facts, one writer per file). SQLite and Obsidian as a store were declined, because the guard protects files by path and plans are reviewed as git diffs ([[2026-11-28 Confirmed Past Session Conclusions#Plain Kitchen Files Not a Database]]).
- Grants (as of 2026-11-01): unattended runs use person-written grant files in `.kitchen/grants/` (scope plus expiry of at most 7 days) that turn guard asks into allow; a grant never waives a block, a plan approval or a grant write, and agent roles cannot use grants ([[2026-11-28 Confirmed Past Session Conclusions#Scoped Expiring Grants]]). See [[Progressive Autonomy]].
- Memory stores (as of 2026-11-03): project files hold codebase facts, MEMORY.md machine facts, USER.md the person's ways of working, and [[Honcho]] is an inbox that only [[Hermes]] writes ([[2026-11-28 Confirmed Past Session Conclusions#Memory Store Roles]]).
- CI standard (as of 2026-11-10): team repos share one pipeline skeleton (quality, test, review, release); the [[ai-code-review]] component runs last and reads test artifacts; kitchen's gitflow, push-gate and mr-loop skills and the project templates ship the standard ([[2026-11-28 Confirmed Past Session Conclusions#Review Stage Runs Last in the CI Standard]]).
- Board (as of 2026-10-25): a read-only `/board` Hermes overlay over all plans and worktrees, with `implement status` as the text view ([[2026-11-28 Confirmed Past Session Conclusions#Read-only Board Overlay]]). See [[Agent Orchestration Patterns]].
- Planning sessions (as of 2026-10-25 and 2026-11-03): the agent closes one [[Pathfinder]] node and waits for the person before the next; [[Grilling]] asks through the harness question tool, and round 1 asks what the change applies to and leaves alone ([[2026-11-28 Confirmed Past Session Conclusions#One Pathfinder Node at a Time]]; [[2026-11-28 Confirmed Past Session Conclusions#Grilling Round 1 Asks Scope]]).
- Quality (as of 2026-10-25): a patterns record in three layers (public standards in tools, kitchen standards in the package, project patterns in the project file) and a guardrail ladder (architecture, check, test, text) with grandfathered breaks whose counts only go down ([[2026-11-28 Confirmed Past Session Conclusions#Patterns Record in Three Layers]]; [[2026-11-28 Confirmed Past Session Conclusions#Guardrail Ladder]]). See [[Encode Lessons in Structure]].
- Ontology (as of 2026-10-30 to 2026-10-31): implementers add new terms in the same commit, and checks warn on missing or stale terms ([[2026-11-28 Confirmed Past Session Conclusions#Ontology Upkeep in the Loops]]). See [[Ontology Engineering]].
- Survey (2026-10-29 to 2026-10-31): the first architecture survey, on ai-code-review, gave 19 findings and 8 were approved; fan-in hubs were noise, so tech-debt issues now open with a summary paragraph. This is evidence from one survey run on one repository ([[2026-11-28 Confirmed Past Session Conclusions#Survey Lessons on ai-code-review]]). See [[Gardening Loops]].

### After the factory (November 2026)

- The Stage 3 design (2026-11-14) treats the kitchen period as Stage 2: loops on a laptop, every MR reviewed by a person ([[2026-11-14 Stage 3 Factory Design#Goal and stages]]).
- In the Stage 3 design (2026-11-14), the factory POC CLI keeps the name `kitchen`, with commands `login`, `take`, `check`, `init`; `kitchen login` connects a local agent to the factory gateway with the same connectors as cloud agents ([[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]]; [[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- In that design, `KITCHEN.md` stays the project knowledge file in each repo ([[2026-11-14 Stage 3 Factory Design#Data and context (layer 01)]]).
- The design carries the kitchen pathfinder map format (`map.md`, one file per node, `plan map --json` version 3) into the factory [[Pathfinder]] ([[2026-11-14 Stage 3 Factory Design#Orchestration (layer 05)]]).
- The design moves the kitchen guard into the factory gateway; the laptop runs no loops and no guard ([[2026-11-14 Stage 3 Factory Design#Policy]]; [[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- The factory POC docs (2026-11-22) call the factory the successor of the Stage 2 local tool kitchen ([[2026-11-22 Factory Project Docs Snapshot#Entities]]).
- The deck's "Phase 2, first automations (WIP)" describes "the state today, as an experiment" ([[2026-11-25 Software Factory Deck#Three phases (slide 3)]]); the operating model itself says the deck's phase 2 is its stage ([[2026-10-16 AI Kitchen Operating Model#Summary]]).

### How the framing changed

| Source | Frame for the vault owner's setup |
| --- | --- |
| [[2026-10-13 Michelin Kitchen Not Software Factory]] | poteto's kitchen with a dimmer switch, against "factory" |
| [[2026-10-13 Modern AI Engineering Workbook]] | One of three competing metaphors; research and blueprint |
| [[2026-10-16 AI Kitchen Operating Model]] | "AI Kitchen": chain, restaurant, chef; local, Hermes, review every MR |
| [[2026-11-14 Stage 3 Factory Design]] | Stage 2 tooling; name kept for CLI and `KITCHEN.md` |
| [[2026-11-22 Factory Project Docs Snapshot]] | Predecessor of the factory |
| [[2026-11-25 Software Factory Deck]] | Phase 2, first automations |

## Relationships

- Predecessor and naming source of [[Factory Project]].
- Named after [[Michelin Kitchen]] ([[poteto]]'s metaphor); builds on [[Progressive Autonomy]] and [[Sampled Review]].
- Runs on [[Hermes]] and [[OpenCode]]; personal memory in [[Honcho]] ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- First project: [[ai-code-review]].
- Borrows from [[Matt Pocock Skills]] and [[pstack]].

## Open Questions

- The operating model does not relate the `kitchen` repo to the factory; only the later factory documents call it Stage 2 and the predecessor ([[2026-10-16 AI Kitchen Operating Model#Open Questions]]; [[2026-11-22 Factory Project Docs Snapshot#Entities]]). Whether the `kitchen` repository still exists beside the factory is not stated.
- Why the agent driver was removed from kitchen on 2026-11-02, and whether a project rule may permit what the kitchen guard blocks, are "to check" items ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]).
- Stage numbering: the operating model's three stages and the deck's three phases match only by inference ([[2026-10-16 AI Kitchen Operating Model#Open Questions]]).
- The operating model's own open items: backup of the Coordinator workspace, starting thresholds for budgets and the sampled-review test, when the Debt triager becomes an agent ([[2026-10-16 AI Kitchen Operating Model#Open Questions]]).
