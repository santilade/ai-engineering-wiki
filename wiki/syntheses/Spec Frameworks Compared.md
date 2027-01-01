---
type: synthesis
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]"]
related: ["[[Spec-Driven Development]]", "[[Delta Specs]]", "[[OpenSpec]]", "[[Spec Kit]]", "[[Kiro]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[Grilling]]", "[[Wayfinding]]", "[[Prototyping]]", "[[pstack]]", "[[Insight Helios]]", "[[Ralph Loop]]", "[[Warp Factories]]", "[[Matt Pocock]]", "[[Feature Map]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-11-23 Insight Helios Demo]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Property-Based Testing]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents]
aliases: [Spec Framework Comparison, SDD Frameworks Compared]
---

The wiki's spec-driven approaches agree that human and agent must agree on behavior before or during the build, but they differ on when the spec is written, whether it lives on as the system's truth or is a one-time snapshot, what it contains, who writes it, and how code is checked against it ([[Spec-Driven Development]]). The range runs from [[OpenSpec]]'s living, brownfield-first delta specs to [[pstack]]'s "the best spec is code" ([[2026-11-29 OpenSpec Repo]], [[2026-11-26 pstack Repository Snapshot]]).

## Question

How do the spec-driven approaches in the wiki compare: [[OpenSpec]], [[Spec Kit]], [[Kiro]], [[Addy Osmani Agent Skills]] (`/spec`), [[Matt Pocock Skills]] ([[Grilling]], `to-spec`, [[Wayfinding]]), [[pstack]] ([[Prototyping]]), [[Insight Helios]], [[Ralph Loop]] specs and the spec agent of [[Warp Factories]]?

## Analysis

### Evidence quality

- [[Spec Kit]] is known only through competitors and critics ([[Spec Kit]]). [[Kiro]] was in the same position until Al Harris's workshop (November 2025) was ingested; its cells below now come from that vendor source {C}. Most Spec Kit cells are still "unknown".
- The [[Insight Helios]] flow is partly reconstructed by the note writer from screens, not presented as such ([[2026-11-23 Insight Helios Demo]]).
- The [[Warp Factories]] spec agent is known from one vendor talk with a one-line agent description ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).

### Overview

| Approach | Form | Spec unit | Core stance |
|---|---|---|---|
| [[OpenSpec]] | CLI plus agent skills, 30+ tools | One change (proposal, delta specs, design, tasks) merged into `openspec/specs/` | Spec is "a behavior contract, not an implementation plan" ([[2026-11-29 OpenSpec Repo]]) |
| [[Spec Kit]] | GitHub toolkit | Unknown | "Thorough but heavyweight", rigid phase gates, per OpenSpec ([[2026-11-29 OpenSpec Repo]]) |
| [[Kiro]] | AWS agentic IDE (Code - OSS fork) plus CLI | One spec per feature or problem area (requirements, design, tasks in `.kiro/specs/<name>/`) | Spec is a "control surface for mutating your software" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]); locked to its IDE, per OpenSpec ([[2026-11-29 OpenSpec Repo]]) |
| [[Addy Osmani Agent Skills]] | Skill pack, `/spec` command | `SPEC.md` plus `SPEC-<change>.md` deltas | "Code without a spec is guessing" ([[2026-11-18 Agent Skills Philosophies and Tips]]) |
| [[Matt Pocock Skills]] | Small composable skills | One spec per effort, from `to-spec` | Specs record decisions already made ([[2026-11-27 Matt Pocock Skills Repository]]) |
| [[pstack]] | Cursor plugin, playbooks | No spec; code and prototypes | "the best spec is code" ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | Web app with role agents | One Product Brief, PRD and Architecture Document per project | Document-first chain close to SDD, per the note writer (Inference on the source page) ([[2026-11-23 Insight Helios Demo]]) |
| [[Ralph Loop]] | Bash loop | One spec per file, plus `fix_plan.md` | Wrong product means fix the specs ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Warp Factories]] spec agent | Cloud factory agent | Unknown | Spec stage is cheaper than implementation; ask before moving to a costlier stage ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |

### When the spec is written

| Approach | Timing |
|---|---|
| [[OpenSpec]] | After propose (and optional explore), before apply; artifacts can be made in any useful order and updated during implementation, because "work isn't linear" ([[2026-11-29 OpenSpec Repo]]) |
| [[Spec Kit]] | Before code, behind rigid phase gates, per OpenSpec ([[2026-11-29 OpenSpec Repo]]) |
| [[Kiro]] | Before code, in a fixed order (requirements → design → tasks); users ask to start from a technical note instead, and the team is making the order more flexible ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Addy Osmani Agent Skills]] | SPECIFY is the first gate before PLAN, TASKS, IMPLEMENT; hard stop after the spec, never spec and plan in one turn; only for tasks over about 30 minutes ([[2026-11-18 Agent Skills Philosophies and Tips]]) |
| [[Matt Pocock Skills]] | After [[Grilling]] (and an optional prototype detour); `to-spec` only when the work is multi-session; for foggy efforts, after [[Wayfinding]] clears the map ([[2026-11-27 Matt Pocock Skills Repository]]) |
| [[pstack]] | Never as a separate step; prototypes answer open questions first, and a written plan comes last, only on request ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | Up front, per project: Brief, then PRD, then Architecture Document, before stories reach developers ([[2026-11-23 Insight Helios Demo]]) |
| [[Ralph Loop]] | Before the loop starts, after a long conversation with the agent about requirements ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Warp Factories]] | After triage, before implementation; work can enter at any stage ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |

- Sizing rules converge: OpenSpec defaults to a lite spec and keeps a full spec for cross-team, API, migration, security or high-ambiguity changes; agent-skills accepts a two-line spec for small tasks; the skill-pack talk keeps a spec and phased plan for big or fuzzy features ([[Spec-Driven Development]]).

### Lifetime: living truth or disposable snapshot

| Approach | Lifetime |
|---|---|
| [[OpenSpec]] | Living. `openspec/specs/` is the source of truth; each change's [[Delta Specs]] merge into it on archive, and specs must first be made honest about what the code does ([[2026-11-29 OpenSpec Repo]]) |
| [[Addy Osmani Agent Skills]] | Living. "The original spec always describes the current system; delta specs describe transitions"; spec and task files are living documents and the hand-off between sessions ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]) |
| [[Matt Pocock Skills]] | Snapshot per effort: published as `ready-for-agent`, then `implement` "never reopens the plan" ([[2026-11-27 Matt Pocock Skills Repository]]). The durable records are `GLOSSARY.md` and ADRs written by grill-with-docs ([[Grilling]]). Inference: the wiki shows no step that merges a spec back into a standing spec |
| [[pstack]] | The code is the spec. Inference: the nearest standing artefact is the project verification skill and [[Feature Map]], which `maintain-verification-skill` keeps in sync with the code ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | Living per project: one document of each kind for the whole project, with "git-like" changes that cannot merge until conflicts and contradictions are solved ([[2026-11-23 Insight Helios Demo]]) |
| [[Ralph Loop]] | Living during the build: specs are loaded every loop and fixed when the product is wrong ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Kiro]] | Living. A later change amends the existing spec, shown as a diff of requirements; the Kiro team replaced design docs with spec reviews; specs unlikely to be revisited are deleted ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Spec Kit]], [[Warp Factories]] | Unknown in the wiki |

- OpenSpec's maintainers now say the value is less "shared plan before code" and more matching intended to implemented behavior over time, with a "spec drift agent" planned ([[OpenSpec]]).

### Format

| Approach | Format |
|---|---|
| [[OpenSpec]] | Requirements with RFC 2119 keywords (SHALL, MUST, SHOULD, MAY) and GIVEN/WHEN/THEN scenarios; delta sections ADDED, MODIFIED, REMOVED, RENAMED; implementation detail goes to design.md or tasks.md ([[2026-11-29 OpenSpec Repo]], [[Delta Specs]]) |
| [[Addy Osmani Agent Skills]] | Six areas (Objective, Commands, Project Structure, Code Style, Testing Strategy, Boundaries) plus Success Criteria, Out of Scope and Open Questions; boundaries in three tiers; numeric criteria ("Dashboard LCP < 2.5s on 4G"); delta spec with Current Behavior, New Behavior and what must not change ([[Spec-Driven Development]]). Tasks in the plan carry acceptance criteria ([[2026-11-23 Addy Osmani Agent Skills Repo]]) |
| [[Matt Pocock Skills]] | Problem Statement, Solution, a long numbered list of user stories, Implementation Decisions, Testing Decisions (as few test seams as possible, "the ideal number is one"), Out of Scope; no file paths or code ([[2026-11-27 Matt Pocock Skills Repository]], [[Spec-Driven Development]]) |
| [[pstack]] | Prototypes, a README or tutorial as target for shared code; the multi-phase plan playbook writes one section per PR, each with unit, live and perf proof ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | PRD of six sections with functional requirements FR1, FR2 as "The app shall ..."; epics and stories in the PRD; a business-analyst agent breaks them into stories with acceptance criteria; a 16-section Architecture Document ([[2026-11-23 Insight Helios Demo]]). The section templates match the BMAD Method, per the note writer's general knowledge ([[Insight Helios]]) |
| [[Ralph Loop]] | One spec per file; the wiki gives no internal format ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Spec Kit]] | "A lot of Markdown", per OpenSpec ([[2026-11-29 OpenSpec Repo]]) |
| [[Kiro]] | User stories with EARS acceptance criteria ("WHEN ... THE ... SHALL"); a design doc with a testing strategy and correctness properties; a structured task list the UI builds on; project context in steering files ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Warp Factories]] | Unknown |

### Who writes it

| Approach | Author |
|---|---|
| [[OpenSpec]] | The agent through propose skills, with the human reviewing the plan before code; explore is a "thoughtful design partner" ([[2026-11-29 OpenSpec Repo]]) |
| [[Addy Osmani Agent Skills]] | The agent after interview-me and idea-refine, with a person approving at each gate ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]) |
| [[Matt Pocock Skills]] | The agent synthesizes the grilling conversation with no new interview; in grilling, facts are the agent's job and decisions are the user's ([[2026-11-27 Matt Pocock Skills Repository]]) |
| [[pstack]] | No spec author; the code and prototypes carry intent ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | The person with named role agents that guide section by section with questions, then offer review, completeness check and "challenge" of a section ([[2026-11-23 Insight Helios Demo]]) |
| [[Ralph Loop]] | The agent, from a long conversation with the human ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Warp Factories]] | A spec agent that "Writes and drives approval of specifications"; the human reviews the spec ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| [[Kiro]] | The agent, from the user's prompt, with approval at each phase; MCP servers can pull requirements from a tracker such as Asana ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Spec Kit]] | Unknown |

- Interview styles differ: Pocock asks the whole frontier of a round, numbered, each with a recommended answer; interview-me asks one question at a time and flags three or more questions in one message ([[Grilling]]).

### Brownfield support

| Approach | Brownfield |
|---|---|
| [[OpenSpec]] | Brownfield-first: "You write specs only for what you're about to change"; specs start nearly empty and grow ([[Delta Specs]]) |
| [[Addy Osmani Agent Skills]] | `/spec` writes a delta spec when `SPEC.md` exists; the adoption guide reaches the full lifecycle in about one quarter through four phases, with characterization tests before change ([[2026-11-23 Addy Osmani Agent Skills Repo]]) |
| [[Matt Pocock Skills]] | grill-with-docs is the default whenever a repo is present ([[Grilling]]); the pack fits a codebase you live with for years ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]) |
| [[pstack]] | Playbooks for investigation, refactoring and migrations ([[2026-11-26 pstack Repository Snapshot]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]) |
| [[Ralph Loop]] | Greenfield only; Huntley would not use it in an existing codebase ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Warp Factories]] | wilson runs on about 11 existing Warp repositories ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| [[Kiro]] | Reads the working tree at spec start; works well when modules are cohesive and tests reliable, worse with tech debt; the team built features in the Code - OSS codebase via specs ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Insight Helios]], [[Spec Kit]] | Unknown in the wiki |

### How code is checked against the spec

| Approach | Check |
|---|---|
| [[OpenSpec]] | Verify skill: Completeness, Correctness, Coherence, with CRITICAL, WARNING, SUGGESTION; advisory, so enforce in CI; REMOVED requirements invert the check; scenarios "could become tests" ([[2026-11-29 OpenSpec Repo]]) |
| [[Addy Osmani Agent Skills]] | `/build auto` needs a plan with a `Source spec:` line; thin slices of implement, test, verify, commit; `/ship` runs three reviewer personas to GO or NO-GO; acceptance criteria per task differ from a fixed Definition of Done ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]) |
| [[Matt Pocock Skills]] | `tdd` at the test seams agreed in the spec, regular typechecks, `code-review` at close ([[2026-11-27 Matt Pocock Skills Repository]]) |
| [[pstack]] | Proof after the fact: fresh verifier agents per PR, "Green CI and an approving bot review are not verdicts"; "Tests alone are not sufficient verification" ([[2026-11-26 pstack Repository Snapshot]]) |
| [[Insight Helios]] | A PRD review asks whether requirements are precise enough to drive implementation; a QA Center holds test cases and runs ([[2026-11-23 Insight Helios Demo]]). How code is traced back to the PRD is not described |
| [[Ralph Loop]] | Backpressure from types, tests, static analysers and security scanners, not a direct spec check ([[2025-07-14 Ralph Wiggum as a Software Engineer]]) |
| [[Warp Factories]] | Changes tested for adherence to a spec, plus computer-use verification that produces evidence from the user's view ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) |
| [[Kiro]] | Correctness properties derived from requirements and design, implemented as [[Property-Based Testing|property-based tests]]; requirements checked for ambiguity and conflicts with automated reasoning; optional test cases per task enforced by hooks ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) |
| [[Spec Kit]] | Unknown |

### Process ownership

- [[Matt Pocock]]'s README says GSD, BMAD and Spec-Kit "try to help by owning the process" but "take away your control and make bugs in the process hard to resolve"; the pack is small, composable and meant to be hacked ([[2026-11-27 Matt Pocock Skills Repository]]).
- OpenSpec positions itself as "fluid not rigid" against Spec Kit's phase gates and Kiro's IDE lock-in ([[2026-11-29 OpenSpec Repo]]).
- The skill-pack talk calls agent-skills "the most traditional to the software development life cycle" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Inference: the approaches sit on a scale of process ownership: Spec Kit, Insight Helios and Warp Factories own the flow; OpenSpec and agent-skills give a default flow with gates; Pocock's skills hint at a flow through a router that "never fires another skill" ([[Matt Pocock Skills]]); pstack routes by playbook and skips the spec.

## Conclusion

No approach wins on every dimension; each buys something and pays for it.

- Living specs ([[OpenSpec]], agent-skills, [[Insight Helios]]) give a reviewer and later agents a current behavior record, at the cost of keeping it honest; OpenSpec makes specs match the code before archive and plans a drift agent ([[2026-11-29 OpenSpec Repo]]).
- Per-effort specs ([[Matt Pocock Skills]], [[Ralph Loop]]) cost less to keep, but the durable knowledge must live elsewhere (glossary, ADRs, AGENT.md) ([[Grilling]], [[Ralph Loop]]).
- Code-as-spec ([[pstack]]) avoids planning risks that "will never happen", but moves the whole burden to proof after the fact ([[Spec-Driven Development]], [[2026-11-26 pstack Repository Snapshot]]).
- Behavior-only formats (OpenSpec scenarios, Pocock user stories) map well to tests; broad formats (agent-skills' six areas, Helios PRD plus architecture) also carry commands, style and stack, so they double as agent context ([[2026-11-29 OpenSpec Repo]], [[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-23 Insight Helios Demo]]).
- Interview-driven authoring ([[Grilling]]) targets misalignment before the spec exists; agent-driven authoring with approval gates (Warp, OpenSpec) targets the cost of a wrong PR, which Warp calls "the most expensive mistake the factory makes" ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- For brownfield work, delta specs are the only described mechanism for growing a spec change by change; Ralph is greenfield only ([[Delta Specs]], [[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Owned processes (Spec Kit, Helios, Warp) give predictability across a team; composable skills give control and easier debugging of the process ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Open Questions

- Spec first or code first? OpenSpec and agent-skills put the spec before code; pstack says "the best spec is code"; OpenSpec's maintainers concede the "shared plan before code" pitch is weak now that tools have plan mode ([[Spec-Driven Development]]).
- Does a prototype need a spec? agent-skills calls skipping `/spec` for a prototype a greenfield anti-pattern, while pstack uses prototypes instead of specs ([[Prototyping]]). Inference on that page: the two may mean different things by prototype.
- Process-owning or composable? Pocock rejects Spec-Kit and similar frameworks for owning the process, yet ships `to-spec`; the talk says the pack still follows the traditional SDLC ([[Spec-Driven Development]], [[Matt Pocock Skills]]).
- Spec granularity: one PRD and Architecture Document per project ([[Insight Helios]]) versus one change per intent with deltas ([[OpenSpec]]) versus one spec per effort ([[Matt Pocock Skills]]). The wiki does not say how one document per project scales ([[Insight Helios]]).
- Interview style: one question per message (interview-me) or a numbered round of the whole frontier (Pocock) ([[Grilling]]).
- Spec Kit claims come only from competitors and critics ([[Spec Kit]]). For Kiro, the "limited to Claude models" claim meets a November 2025 preview build that also offered "AGI Nova Beta 1M" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Is checking against the spec enough? OpenSpec verify is advisory and scenario-based ([[2026-11-29 OpenSpec Repo]]); pstack says tests and green CI are not verdicts ([[2026-11-26 pstack Repository Snapshot]]); Warp adds computer-use evidence ([[2026-11-09 How to Build a Software Factory That Improves Itself]]).
- Unknown in the wiki: Warp's spec format and lifetime; Helios brownfield support and how code is traced to the PRD; Ralph's spec format.
