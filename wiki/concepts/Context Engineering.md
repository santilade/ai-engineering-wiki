---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[AI Engineering Disciplines]]", "[[Retrieval-Augmented Generation]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[Agent Orchestration Patterns]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Assistance vs Automation]]", "[[Harness Engineering]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[Warp Factories]]", "[[TypeSafe AI]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Encode Lessons in Structure]]", "[[Honcho]]", "[[Tracer Bullets]]", "[[Ubiquitous Language]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context, agents, prompting]
aliases: [context pointers, writing for agents, guard the context window]
---
Choosing which facts, documents, history and tool results fill an agent's context window, how out-of-context material is reached, and when to reset the context. Every skill pack and both of the vault owner's POC designs treat the window as a scarce budget: keep it small and focused, pass pointers instead of pastes, and prefer a fresh context to a compacted one.

## Explanation

### Definition

- The AI Engineering Disciplines deck: decide which facts, documents, history and tool results fill the window and which stay out, using retrieval, memory, summarization and ordering. Its question: "What does it need to know?" ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]). A failure where the prompt was fine but information was missing or noisy is a context problem; the symptom is that the agent "makes up facts it should have known" ([[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).
- Osmani: "the context window is a working desk" ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (context, doubt, build)]]).

### Keep it small and ordered

- Osmani's hierarchy: rules files, then spec, source files, error output, conversation history. Keep under 2,000 lines of focused context per task; more than 5,000 lines of non-task context loses focus. Put task-critical content last (lost in the middle) ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Pocock's information hierarchy: in-file steps, in-file reference, disclosed reference; progressive disclosure and co-location; sprawl is the failure ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). He separates two budgets: context load (the agent's tokens) and cognitive load (the human as index) ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).
- Prune no-ops, duplication and sediment. The environment is a source of truth; restating it in a doc is a cache ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).
- The vault owner's factory POC (as of 2026-11-22) prefers a check to a doc sentence because a check uses no context ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]). poteto's verification CLI exists partly to save context ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]).

### Pointers, not pastes

- Pocock's context pointer: an in-context reference that names out-of-context material and the condition for reaching it; its wording decides whether the agent reaches it ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). CLAUDE.md or AGENTS.md hold navigation pointers and little else; judgement rules go to a CODING_STANDARDS.md that the reviewer reads ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- pstack's Guard the Context Window principle: route bulk work to subagents and keep summaries in the main thread ([[2026-11-26 pstack Repo#Skills]]). Subagent briefs pass file pointers, not inlined context ([[2026-11-26 pstack Repo#poteto-mode router]]).
- The vault owner's kitchen POC (as of 2026-10-16): "pointers over pastes" ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).

### Fresh context over compaction

- Pocock's smart zone is about 150k tokens: keep grill, spec and tickets in one window, then a fresh window per implementation ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]). At a phase boundary the choices are Continue, `/clear`, `/handoff`, a subagent or `/compact`, which is the default but not the first reach ([[2026-11-27 Matt Pocock Skills Repo#The main flow: idea to ship]]).
- The kitchen POC plan (as of 2026-10-16) uses fresh calls instead of long sessions; persistent sessions restart at half the window; a slice gets about 100k tokens in a ~260k window; compaction signals that the slice was too big ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]). Compaction was poor in late 2025, per poteto ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]).
- The factory POC (as of 2026-11-22) sets a context budget per agent: the harness estimates tokens before each request and runs a finishing step at 80%; chat compaction at 50% cuts tool results first; the system prompt stays stable for prompt caching; tool outputs are hard-capped ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- Osmani: compact before the host limit, compress before dropping; persist scope, task status, tree state, verification results and open questions before switching sessions ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]). Files carry the work across sessions ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).

### The codebase as context

- poteto: the codebase is the largest input, and directory structure is a way to give context ([[2026-11-28 Poteto Slop Into Gold Talk#Codebase as a garden]]).
- Osmani's brownfield adoption starts with context engineering ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]).

## Examples

- Support-bot example: keep the last 3 orders, today's delay notice and the last 5 messages (older ones summarized); drop the 80-page policy PDF and other customers' data ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- Code-review example: diff, code graph, CI results, team conventions, MR description; untrusted text wrapped as data ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).
- Pocock's leading words (tracer bullets, fog of war, tight, red) anchor behaviour; a negation makes the forbidden behaviour more available ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).
- In phase 1 of the vault owner's factory POC plan (deck, 2026-11-25), the person manages the agent's context ([[2026-11-25 Software Factory Deck#Three phases (slide 3)]]).
- Kitchen POC memory stores (as of 2026-11-03): one role per store, so each fact has one home. Project files hold codebase facts, MEMORY.md machine facts, USER.md the person's ways of working, and [[Honcho]] is an inbox that only [[Hermes]] writes ([[2026-11-28 Confirmed Past Session Conclusions#Memory Store Roles]]).


## Related Ideas

- [[Retrieval-Augmented Generation]]: one technique for filling the window.
- [[Agent Skills]]: progressive disclosure keeps only skill descriptions in context.
- [[Agent Orchestration Patterns]]: subagents are a context tool.
- [[Assistance vs Automation]]: Diego Almeida of [[TypeSafe AI]] says agent designs are limited by "the tyranny of the KV cache" and asks why memory is O(N) and why parallel agents cannot share state ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]). [[Warp Factories]] keeps agent memory in a vector store ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
