---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.33.png]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]"]
related: ["[[Agent Verification]]", "[[Grilling]]", "[[Tracer Bullets]]", "[[Ubiquitous Language]]", "[[Pathfinder]]", "[[Constraint-Driven Development]]", "[[Agent Loop]]", "[[Agent Skills]]", "[[Software Factory]]", "[[Warp Factories]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[Superpowers]]", "[[poteto]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[Agent Orchestration Patterns]]", "[[Anti-Rationalization Tables]]", "[[Context Engineering]]", "[[Loop Contracts]]", "[[Matt Pocock]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[Decision Log]]"]
supersedes: []
superseded_by: []
tags: [software-factories, specs, planning, agent-skills]
aliases: [SDD, spec-first]
---
Agents work from a written, human-approved spec with checkable acceptance criteria, and their changes are verified against it. Most sources use it (Osmani, Pocock, Warp, the vault owner's POC designs); pstack rejects spec-first planning and says "the best spec is code".

## Explanation

### The chain from idea to tickets

- **Osmani**: gated SPECIFY, PLAN, TASKS, IMPLEMENT, with human review after each phase ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). The spec covers six areas: objective, commands, structure, code style, testing strategy, and boundaries (Always / Ask first / Never) ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). The agent must stop its turn after it saves the spec; approval comes in a later turn ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- **Pocock**: grilling, then `to-spec` (synthesis, no interview), then `to-tickets`, then `implement` or `implement-spec` ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]). The spec template has Problem Statement, Solution, a long user-story list, Implementation Decisions, Testing Decisions, Out of Scope and Further Notes, with no file paths or code ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- **[[Warp Factories]]**: a spec agent "writes and drives approval of specifications"; humans review the spec in the loop ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- **The vault owner's POCs**: the factory POC chain (as of 2026-11-22) goes from request to plan (human gate) to spec to tickets; spec and tickets share four sections: Why, What, Acceptance criteria, Out of scope ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]). The kitchen POC's planner (as of 2026-10-16) enters through `grill-with-docs` then `to-spec`, `pathfinder` then `to-spec`, or `to-spec` alone, and writes a `plan.json` contract ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]). The kitchen POC chose to replace Pocock's user stories with acceptance criteria ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).

### Criteria must be checkable

- In the factory POC (as of 2026-11-22), each acceptance criterion is a checkbox with a concrete check line ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]); in the Stage 3 design (2026-11-14), verification level 3 needs evidence per criterion ([[2026-11-14 Stage 3 Factory Design#Verification]]).
- In the kitchen POC (as of 2026-10-16), criterion ids thread through slices, briefs, tests, the drift check and the MR ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- Osmani reframes vague goals as measurable criteria ("faster" becomes LCP < 2.5 s) ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Pocock agrees test seams before writing the spec; the ideal number is one ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Warp recommends testing that changes adhere to a spec as the answer to PR pile-up ([[2026-11-28 Warp Cloud Software Factories Talk#Q&A]]).

### Specs as versioned documents

- The factory POC (as of 2026-11-22) references plans and specs by hash; the approval names the hash, so a later edit invalidates it ([[2026-11-22 Factory Project Docs Snapshot#Run lifecycle and runner]]). The kitchen POC's `approval.json` (as of 2026-10-16) does the same ([[2026-10-16 AI Kitchen Operating Model#Intake loops and plans]]).
- Osmani versions specs (V1), keeps an Out of Scope (Deferred) list, writes delta specs `SPEC-<change>.md` after shipping and folds them back ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). `SPEC.md`, `tasks/plan.md` and `tasks/todo.md` are the cross-session handoff ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]).
- Pocock writes a spec only for multi-session work: "the tickets are disposable and the spec is not"; after shipping the spec goes stale, while the glossary and ADRs last ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- The Stage 3 design (2026-11-14) proposes a judge that scores a produced spec against the approved one ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]); the dashboard prototype (2026-11-28) shows a main route with a Write spec loop followed by a gate where a person approves ([[2026-11-28 Factory Dashboard Design#Factory definition]]), and a Spec completeness judge scores it ([[2026-11-28 Factory Dashboard Design#Scores]]).

### The dissent: pstack

- pstack: "i don't believe in planning. the best spec is code." Prototypes settle open questions; a plan comes only after the design settles ([[2026-11-26 pstack Repo#Philosophy]]).
- The comparison video's "no planning skills" is accurate but partial: pstack has no up-front planning skill and relies on Cursor's plan mode, yet its Multi-phase plan playbook writes a plan once prototypes settle the design ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]], [[2026-11-26 pstack Repo#Philosophy]]). This is nuance, not a contradiction. Adversarial review of an abstract plan with no code behind it "invents risks that will never happen" ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]).
- For shared code pstack still writes the README or tutorial first, as a target the agent checks itself against ([[2026-11-26 pstack Repo#Workflow from understanding to shipping]]).

## Examples

- Pocock's `implement-spec` runs tickets as a task graph with parallel implementer subagents in worktrees onto one integration branch ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- Osmani's Phase 0 capability map (stable module ids, one-way dependencies, build order) when one request bundles independent capabilities ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- The Stage 3 design (2026-11-14) proposes planning loops (pathfinder, to-spec, create-tickets) as the fix for the factory POC's weakest point, input quality ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Kitchen POC Jira tickets (as of 2026-11-28): generated tickets carry the plan's acceptance criteria ids, a behaviour title and a provenance footer ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-6 Jira Loop]]). Target dates show order of work and per-person load, never estimates or deadlines, and a Story spans its Sub-tasks ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-6 Jira Loop]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).
- Factory POC planning (as of 2026-11-22): a Documents tab holds versioned PRDs, tech specs and specs, with diffs between versions, section comment threads and colleague review; the flow is PRD, then tech spec ("Create tech spec"), then tickets ("Create tickets") ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]). The Stage 3 design calls planning the only part that needs a person while it works ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).
- Factory POC (as of 2026-11-22): there is no knowledge base and no conflict check yet, so conflict checks that could block an approval wait until a knowledge base exists ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]). See [[Decision Log]].

## Related Ideas

- [[Grilling]] and [[Pathfinder]]: how the spec's content is gathered.
- [[Tracer Bullets]]: how the spec is cut into tickets.
- [[Agent Verification]]: what checks the result against the spec.

## Open Questions

- Pocock is described as anti-framework about Spec-Kit, BMAD and Superpowers ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]) and his README positions his skills against Spec-Kit as a process-owning framework ([[2026-11-27 Matt Pocock Skills Repo#Philosophy]]), yet his main flow writes specs. Inference: the objection is to frameworks that own the process, not to specs.
- The vault owner's deck (2026-11-25) says a custom factory must study the team's current practices and align them with SDD ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]). Which SDD variant (Osmani's gates, Pocock's chain, or the owner's own POC chain) is not settled.
