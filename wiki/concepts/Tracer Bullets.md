---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]"]
related: ["[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Test-Driven Development]]", "[[Spec-Driven Development]]", "[[Orchestration Engineering]]", "[[Wayfinding]]", "[[Long-Running Agents]]", "[[Phase Boundaries]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[12-Factor Factories]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Matt Pocock]]", "[[Feedback Loops]]", "[[Ralph Loop]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Leading Words]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, planning]
aliases: [vertical slices, vertical slicing, tracer-bullet tickets, thin vertical slice, horizontal slicing, Kanban board of tickets]
---

Splitting work into narrow end-to-end slices that cut through every layer (schema, API, UI, tests), each one demoable or verifiable on its own and sized to one fresh agent context ([[2026-11-27 Matt Pocock Skills Repository]]). [[Matt Pocock Skills]] calls them tracer bullets; [[Addy Osmani Agent Skills]] calls them thin vertical slices ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Explanation

### Pocock's tracer-bullet tickets

- `to-tickets` cuts each slice as a narrow but complete path through schema, API, UI and tests, demoable or verifiable alone, sized to one fresh context window; prefactoring comes first ("Make the change easy, then make the easy change") ([[2026-11-27 Matt Pocock Skills Repository]]).
- Each ticket declares its blocking edges; the frontier is any ticket whose blockers are done ([[2026-11-27 Matt Pocock Skills Repository]]).
- Wide refactors are the exception: expand (add the new form beside the old), migrate call sites in batches sized by blast radius, then contract (delete the old form) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Tickets avoid file paths and code snippets, except decision-rich snippets from a prototype ([[2026-11-27 Matt Pocock Skills Repository]]).
- In the April 2026 workshop the same rules sat in `prd-to-issues`: "Break the PRD into **tracer bullet** issues. Each issue is a thin vertical slice that cuts through ALL integration layers end-to-end, NOT a horizontal slice of one layer"; slices are HITL or AFK ("Prefer AFK over HITL where possible"); "Prefer many thin slices over few thick ones" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Why, per Pocock: "AI loves to code horizontally" (all the schema, then all the API, then the front end), so it gets no feedback on the integrated system until the last phase and is "coding blind"; a vertical first slice (schema change, new service, minimal UI) gives feedback in phase one ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- The image: tracer rounds glow, so an anti-aircraft gunner at night sees where the stream goes; the diagram reads "Integrate early. Seek feedback often." ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Even with the skill the agent proposed a service-only first slice; one line, "The first slice is too horizontal", got "award points for lesson completion visible on dashboard" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Reviewing the slices is cheap, so a human does it.
- The slices with their blocking edges form a Kanban board (a DAG), which parallel agents can work, unlike a numbered multi-phase plan that "can really only be picked up by one agent" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Orchestration Engineering]].
- In `tdd`, horizontal slicing (writing all the tests first) is an anti-pattern; each test is a tracer bullet that responds to what the last cycle taught ([[2026-11-27 Matt Pocock Skills Repository]]).

### agent-skills' vertical slices

- `planning-and-task-breakdown` works in read-only plan mode with a dependency graph and vertical slices; tasks carry acceptance criteria and verification, with checkpoints, in `tasks/plan.md` and `tasks/todo.md` ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Task sizes run XS to XL; "An agent performs best on S and M tasks"; split a task when its title contains "and"; checkpoint every two or three tasks; "Never overwrite an incomplete plan" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- `incremental-implementation` builds one thin vertical slice at a time (implement, test, verify, commit), with contract-first and risk-first slicing ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The skill-pack talk names "small vertical slices" as part of the good practice all three packs teach ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Examples

- Anthropic's long-running harness has the coding agent work on one feature per session and leave a clean state with a commit ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). Inference: one feature per session is a vertical slice sized to one context window.
- "Vertical slice" is Pocock's main example of a [[Leading Words|leading word]] (June 2026): agents code layer by layer (database, schemas, API endpoints, front end), and instead of "don't code layer by layer" the skill repeats "vertical slice", which triggers the agent's priors; it works when the reasoning traces say "we're going to do this as a thin vertical slice" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Pocock's [[Wayfinding]] sizes decision tickets to one 100K-token session in the same way ([[2026-11-27 Matt Pocock Skills Repository]]).

## Related Ideas

- Naming: "tracer bullets" is Pocock's term and stresses that each slice is fired end to end to see where it lands, including inside TDD; "vertical slices" is the term in agent-skills and the talk, and stresses task size and one commit per slice ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Pocock confirms the image comes from *The Pragmatic Programmer* ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]) (this replaces an earlier inference on this page).
- [[Test-Driven Development]]: one test per slice, not all tests first ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Spec-Driven Development]]: slices are cut from the spec in both packs ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[Orchestration Engineering]]: blocking edges and a frontier let several agents take ready tickets ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Phase Boundaries]]: each `implement` run on a ticket starts with a fresh context ([[2026-11-27 Matt Pocock Skills Repository]]).
