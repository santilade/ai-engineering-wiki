---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-13-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]"]
related: ["[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[Test-Driven Development]]", "[[Ubiquitous Language]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Feedback Loops]]", "[[Architecture Decision Records]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Spec-Driven Development]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-10-21 Does Code Quality Still Matter]]", "[[Disposable vs Durable Software]]", "[[Max Kanat-Alexander]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]"]
supersedes: []
superseded_by: []
tags: [software-factories, architecture, software-design]
aliases: [deep module, codebase-design, seam, deletion test, deepening, shallow modules, gray box modules, improve-codebase-architecture, locality, leverage]
---

Modules that hide a lot of behaviour behind a small interface at a clean seam, so that the interface is also the test surface (John Ousterhout's idea) ([[2026-11-27 Matt Pocock Skills Repository]]). [[Matt Pocock Skills]] uses them as the fix for the "ball of mud" that agents produce when they "accelerate software entropy" ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

- The problem: "We built a ball of mud"; the README quotes Ousterhout ("The best modules are deep") and Kent Beck ("Invest in the design of the system every day") ([[2026-11-27 Matt Pocock Skills Repository]]).
- Vocabulary in `codebase-design`: module; interface (everything a caller must know, including invariants, error modes and performance); implementation; depth (leverage at the interface); seam (from Michael Feathers); adapter; leverage (for callers); locality (for maintainers). Avoid the words component, service, API and boundary ([[2026-11-27 Matt Pocock Skills Repository]]).
- Principles: depth is a property of the interface; the deletion test (if deleting a module makes complexity vanish, it was a pass-through); the interface is the test surface; one adapter means a hypothetical seam, two adapters mean a real seam ([[2026-11-27 Matt Pocock Skills Repository]]).
- The skill rejects Ousterhout's depth as a line-count ratio, because it rewards padding ([[2026-11-27 Matt Pocock Skills Repository]]).
- Dependency categories: in-process, local-substitutable (for example PGLite), remote but owned (ports and adapters), true external (mock) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Testing rule "replace, don't layer": delete old unit tests of shallow modules once interface tests exist ([[2026-11-27 Matt Pocock Skills Repository]]).
- The workbook summarises the purpose: deep modules make the interface the test surface for agents ([[2026-10-13 Modern AI Engineering Workbook]]).

### In the April 2026 talk

The talk the day before the workshop gives the same argument in short; what it adds ([[2026-04-23 Software Fundamentals Matter More Than Ever]]):

- The slide's comparison: deep modules have lots of functionality, a simple interface and hide complexity; shallow modules have not much functionality, a complex interface and surface complexity. Ousterhout's goal: "relatively few large deep modules with simple interfaces" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Why it matters for agents: a codebase of "tiny little blobs" is "really hard for the AI to explore", the AI may not reach the right module in time or miss dependencies, and "AI is really good at creating codebases like this" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- Why it matters for tests: test decisions (unit size, what to mock, which behaviours) are interlinked and hard; "good codebases are easy codebases to test", and a deep-module codebase "rewards TDD" because you test at the interface ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). See [[Test-Driven Development]].
- Why it matters for the human: you ship more than ever and are "more tired than ... ever before", and a shallow codebase forces you to hold it all in your head. Gray boxes save "my brain", though not for critical code such as finance ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).
- The module map belongs in the [[Ubiquitous Language]] and in planning: the PRD says which modules change and how their interfaces change. Kent Beck's "Invest in the design of the system every day" is the core; specs to code is "divesting from it" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-13-02.jpg]]

### In the April 2026 workshop

- "Bad code bases make bad agents. If you have a garbage code base, you're going to get garbage out of the agent" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Shallow modules (many small files with tangled dependencies) are hard for the agent to navigate and hard to test: where do test boundaries go, and do you mock the neighbours? Bad AI tests mostly wrap each tiny function in its own boundary. A deep module takes one big test boundary that catches a lot ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- "Unaided ... it's going to produce a code base" of shallow modules, so the PRD names the modules to build or modify and their interfaces (the demo lists a "new, deep module" gamification service and thin wiring in the progress service and routes) ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Gray boxes: "design the interface for these modules, but then delegate the implementation". You know each module's shape and behaviour, not every line, which keeps your sense of the codebase while moving fast ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- `improve-codebase-architecture` on the demo repo returned deepening candidates, each with why the modules are coupled, a dependency category (local-substitutable: SQLite with an in-memory test DB) and the test gap; on his video editor it found a single module testable from the front end to the back end, "night and day" for the agent. "If you take one thing away from today, just try running this skill on your repo" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### In the September 2026 talk

- Bad tests are a design problem: "you can actually design your way out of these bad checks". Slide: "Deeper Modules = Fewer Structure-Sensitive Tests"; with more implementation hidden behind the interface, tests at the interface get better, and "your job here is to force the agents to use that little interface instead of reaching into the implementation" ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Test-Driven Development#Checks that lie]].
- `/improve-codebase-architecture` works even on "the crappiest code base"; the report shown (course-video-manager, 18 Sep 2026, scoped to a hot spot over the last ~40 commits, legend module, seam, leak, deep module) proposes "Give Course View Display Settings a predicate module instead of three inline copies" (STRONG): three components that each re-derive a visibility rule call one `visibility-predicates.ts` instead ([[2026-09-26 Fixing the PR Bottleneck]]).
- The candidate is argued in the shared vocabulary: Locality ("the gating rule lives in one module, testable without mounting three components"), Leverage ("one interface, three call sites"), and the deletion test ([[2026-09-26 Fixing the PR Bottleneck]]).
- Why a fixed vocabulary: advice on structure comes in "20 different approaches and they're all going to be called DDD", so `codebase-design` defines locality, leverage and seam for the team; both locality and leverage are "good for agents, too" ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Ubiquitous Language]].

![[raw/assets/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero/00-10-12.jpg]]

### Structure as the point of code quality (Kanat-Alexander)

- "The whole reason that we have code at all in the first place is for structure": a system like Chromium cannot be described as a whole, but its components (the URL parser) can. Readability and testability were proxies; "what actually mattered the most always was that the system had some sort of understandable structure" ([[2026-10-21 Does Code Quality Still Matter]]).

## Examples

- Design it twice: three or more parallel fresh subagents each design a radically different interface under a different constraint, then the designs are compared on depth, locality and seam placement ([[2026-11-27 Matt Pocock Skills Repository]]).
- `improve-codebase-architecture` surveys hot spots from recent commits (YAGNI scoping) for deepening opportunities and writes a Tailwind plus Mermaid HTML report with before and after diagrams; it never edits code: "a survey, not a rescue" ([[2026-11-27 Matt Pocock Skills Repository]]). Pocock runs it every few days ([[2026-10-13 Modern AI Engineering Workbook]]).
- `setup-ts-deep-modules` (beta) enforces package entry points with dependency-cruiser through four error rules (entry-point boundary, freedom inside a package, tests through entry points, no cycles), discourages barrel files, and proves each rule bites with a pass, fail, pass sequence ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- `to-spec` asks for the highest seam possible: "the ideal number is one" ([[2026-11-27 Matt Pocock Skills Repository]]).
- `codebase-design` on screen in June 2026: "Design **deep modules**: a lot of behaviour behind a small interface, placed at a clean seam, testable through that interface", aiming at "leverage for callers, locality for maintainers, and testability for everyone"; its glossary says "Use these terms exactly" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).

## Related Ideas

- [[Test-Driven Development]]: Pocock's `tdd` agrees the seams up front, and deep modules give it a stable interface to test through ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Feedback Loops]]: in `diagnosing-bugs`, "If no correct seam exists, that itself is the finding" ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]]: dependency-cruiser rules turn the design rule into a check that fails ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Ubiquitous Language]]: the skill fixes its own design vocabulary and bans vague words ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Architecture Decision Records]]: a rejected deepening candidate can get an ADR so later surveys do not suggest it again ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Disposable vs Durable Software]]: understandable structure matters for durable software and not for disposable software ([[2026-10-21 Does Code Quality Still Matter]]).
