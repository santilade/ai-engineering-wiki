---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]"]
related: ["[[OpenSpec]]", "[[Delta Specs]]", "[[Spec Kit]]", "[[Kiro]]", "[[Superpowers]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[poteto]]", "[[Grilling]]", "[[Tracer Bullets]]", "[[Wayfinding]]", "[[Prototyping]]", "[[Constraint-Driven Development]]", "[[Test-Driven Development]]", "[[Definition of Done]]", "[[Context Engineering]]", "[[Agent Verification]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Insight Helios]]", "[[Ralph Loop]]", "[[Long-Running Agents]]", "[[Issue Triage]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-23 Insight Helios Demo]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[Geoffrey Huntley]]", "[[Matt Pocock]]", "[[Ontology Engineering]]", "[[Software Factory]]", "[[Spec Frameworks Compared]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[12-Factor Factories]]", "[[Dex Horthy]]", "[[2026-12-06 Why Software Factories Fail]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents]
aliases: [SDD, spec-first, Spec-Driven Workflow]
---

A way of working where the human and the agent first agree on the desired behavior in a written spec, then plan and implement against it, and check the result against the spec ([[2026-11-29 OpenSpec Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]). Sources agree on the goal but disagree on how heavy the spec should be, and one source rejects up-front specs ([[2026-11-26 pstack Repository Snapshot]]).

## Explanation

### What a spec is

- [[OpenSpec]]: a spec is "a behavior contract, not an implementation plan"; requirements state what (RFC 2119 SHALL, MUST, SHOULD, MAY) and scenarios give GIVEN/WHEN/THEN examples that could become tests ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec's test for spec content: if the implementation can change without changing externally visible behavior, it does not belong in the spec; class names, libraries and step plans go in design.md or tasks.md ([[2026-11-29 OpenSpec Repo]]).
- [[Addy Osmani Agent Skills]]: six spec areas (Objective, Commands with full flags, Project Structure, Code Style, Testing Strategy, Boundaries) plus Success Criteria, Out of Scope (Deferred) and Open Questions ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Boundaries come in three tiers: Always do, Ask first, Never do ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- agent-skills turns vague goals into measurable criteria: "Make the dashboard faster" becomes "Dashboard LCP < 2.5s on 4G connection" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[Matt Pocock Skills]]' `to-spec` synthesizes the conversation (no new interview) into Problem Statement, Solution, a long numbered list of user stories, Implementation Decisions, Testing Decisions, Out of Scope and Further Notes, with no file paths or code snippets ([[2026-11-27 Matt Pocock Skills Repository]]). Specs record decisions already made; they are not a place to make new ones ([[2026-11-27 Matt Pocock Skills Repository]]).

### The loop

- agent-skills: SPECIFY, PLAN, TASKS, IMPLEMENT, with a person reviewing at each gate; "Code without a spec is guessing"; "Waterfall in 15 minutes beats debugging in 15 hours." ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- agent-skills hard stop: save the spec, summarise, ask for approval, end the turn; never write spec and plan in the same turn ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- For large requests agent-skills first draws a Phase 0 capability map (module id, responsibility, dependencies, build order): "If two modules each need the other, they are one module" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- OpenSpec has two review moments: the plan after propose ("catching a wrong turn in a one-paragraph plan is nearly free") and the code after apply, using verify ([[2026-11-29 OpenSpec Repo]]). A PR reviewer reads the proposal (right problem?), then the delta specs (is "done" defined correctly?), then the code diff ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec: "Dependencies are enablers, not gates"; artifacts can be created in any useful order and updated during implementation, because "work isn't linear" ([[2026-11-29 OpenSpec Repo]]).
- Pocock's flow: [[Grilling]], then to-spec, then to-tickets as [[Tracer Bullets|vertical slices]], then implement per ticket ([[2026-11-27 Matt Pocock Skills Repository]]).

### Living specs

- OpenSpec merges each change into `openspec/specs/` on archive; before archive the specs must be made honest about what the code does, because archive makes them the truth of record ([[2026-11-29 OpenSpec Repo]]). See [[Delta Specs]].
- agent-skills uses versioned spec titles (V1) and delta specs (`SPEC-<change>.md`: Current Behavior, New Behavior, Success Criteria including what must not change) merged after release: "The original spec always describes the current system; delta specs describe transitions" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Spec and task files are the hand-off between sessions ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- OpenSpec maintainers frame the purpose with control theory: measure the current state, compare with the desired goal, act to reduce the difference ([[2026-11-29 OpenSpec Repo]]).

### Sizing

- agent-skills: use it when a task would take more than 30 minutes; a two-line spec is fine for small tasks ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- OpenSpec "progressive rigor": a lite spec by default; a full spec only for cross-team, API, migration, security or high-ambiguity changes ([[2026-11-29 OpenSpec Repo]]). A change is one intent you can say in a sentence; same intent with over 50% overlap means update, a changed intent or exploded scope means a new change ([[2026-11-29 OpenSpec Repo]]).
- The skill-pack talk: only a big or fuzzy feature warrants a spec and a phased plan ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Dex Horthy]] sizes the plan by expected pain: the chance that something must change times how hard the change is. Illustration: a 2-minute prompt has about a 50% chance of rework, a 5-hour spec about 10%. Six hours on a spec for a small change is too much ([[2026-12-06 12-Factor Factories and the War on Slop]]). See [[12-Factor Factories]].

### The counterpoint

- [[poteto]]: "personally, i don't believe in planning. the best spec is code"; [[pstack]] has no planning skill and relies on Cursor's Plan Mode if wanted ([[2026-11-26 pstack Repository Snapshot]]).
- pstack plans "through code": prototypes answer open questions, a README or tutorial sets the target for shared code, and the written plan comes last; adversarial review of an abstract plan "invents risks that will never happen" ([[2026-11-26 pstack Repository Snapshot]]).
- pstack's multi-phase plan playbook still plans, but only after design settles: one section per PR, each ending in proof (unit, live, perf), since tests alone are not sufficient ([[2026-11-26 pstack Repository Snapshot]]).

## Examples

- [[OpenSpec]]: CLI plus skills, specs folder as source of truth, delta specs per change ([[2026-11-29 OpenSpec Repo]]).
- [[Spec Kit]] (GitHub) and [[Kiro]] (AWS IDE), which OpenSpec describes as heavyweight and IDE-locked respectively ([[2026-11-29 OpenSpec Repo]]).
- [[Superpowers]]: Socratic brainstorming writes a dated spec before plans and subagent execution ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The talk lists it with BMAD as familiar spec-driven approaches ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Warp Factories]]: [[Zach Lloyd]] recommends spec-driven development so changes can be tested for adherence to a spec, as an answer to the pile-up of agent PRs; Warp's spec agent "Writes and drives approval of specifications" and the human reviews the spec in the factory loop ([[2026-11-30 Warp Factories Talk]]).
- [[Insight Helios]]: work starts from one Product Brief, one PRD (FR1.. requirements and epics) and one Architecture Document per project, co-written with agents, before stories go to developers; the PRD review asks whether requirements are precise enough to drive implementation ([[2026-11-23 Insight Helios Demo]]).
- [[Ralph Loop]]: specs come from a long conversation with the agent before implementation, one per file, loaded every loop with the plan; a wrong product means fix the specs, wrong patterns means fix the technical standard library ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- [[Long-Running Agents]]: Anthropic's initializer agent writes a comprehensive JSON feature list that acts as the spec ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).

## Related Ideas

- [[Grilling]] and agent-skills' interview-me produce the shared understanding that a spec then records ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Wayfinding]] handles efforts too foggy for one spec and hands off to `to-spec` when the map clears ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Constraint-Driven Development]] interviews for the quality bar next to the spec ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Test-Driven Development]]: OpenSpec scenarios "could become tests" ([[2026-11-29 OpenSpec Repo]]).
- [[Agent Verification]]: Warp pairs specs with computer-use verification ([[2026-11-30 Warp Factories Talk]]); OpenSpec's verify checks code against the spec ([[2026-11-29 OpenSpec Repo]]).
- [[Prototyping]] is pstack's substitute for a written spec ([[2026-11-26 pstack Repository Snapshot]]).

## Open Questions

- Spec first or code first? agent-skills and OpenSpec put the spec before code ([[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-29 OpenSpec Repo]]); pstack says "the best spec is code" ([[2026-11-26 pstack Repository Snapshot]]). OpenSpec's maintainers concede that "shared plan before code" is weak now that tools have plan mode ([[2026-11-29 OpenSpec Repo]]).
- Is SDD a process to own or a set of tools? Pocock rejects Spec-Kit and similar frameworks for owning the process, yet ships `to-spec` ([[2026-11-27 Matt Pocock Skills Repository]]).
- Still needed on frontier models? [[Stanislav Zmiev]] says GPT-5.4 tracked long task lists without plan mode, SDD or a [[Ralph Loop]], making all three unnecessary; only requirements gathering remains, better done with `/grill-with-docs` ([[Grilling]]) ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). OpenSpec, Spec Kit and Kiro treat the spec as the core.
