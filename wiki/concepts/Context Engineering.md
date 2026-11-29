---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/demo]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/factory-repo/factory.yaml]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-03-own-your-context-window]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-10-small-focused-agents]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/appendix-13-pre-fetch]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[AI Engineering Disciplines]]", "[[Retrieval-Augmented Generation]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[Agent Orchestration Patterns]]", "[[Code Review Agents]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Assistance vs Automation]]", "[[Harness Engineering]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[pstack]]", "[[Warp Factories]]", "[[TypeSafe AI]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Encode Lessons in Structure]]", "[[Honcho]]", "[[Tracer Bullets]]", "[[Ubiquitous Language]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Pathfinder]]", "[[ai-code-review]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-25 Software Factory Deck]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]", "[[Dex Horthy]]", "[[Andrej Karpathy]]"]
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
- [[12-Factor Agents]] (factor 3): "Everything is context engineering"; LLMs are stateless functions, so the best outputs need the best inputs (prompt, retrieved documents, past tool calls and results, memory, output instructions). [[Dex Horthy]] says the term became popular about two months after his guide, citing [[Andrej Karpathy]] ([[2025-09-21 12-Factor Agents Repo#The 12 factors]], [[2025-09-21 12-Factor Agents Repo#Context engineering]]).

### Keep it small and ordered

- Osmani's hierarchy: rules files, then spec, source files, error output, conversation history. Keep under 2,000 lines of focused context per task; more than 5,000 lines of non-task context loses focus. Put task-critical content last (lost in the middle) ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Pocock's information hierarchy: in-file steps, in-file reference, disclosed reference; progressive disclosure and co-location; sprawl is the failure ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). He separates two budgets: context load (the agent's tokens) and cognitive load (the human as index) ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).
- Prune no-ops, duplication and sediment. The environment is a source of truth; restating it in a doc is a cache ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]).
- The vault owner's factory POC (as of 2026-11-22) prefers a check to a doc sentence because a check uses no context ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]). poteto's verification CLI exists partly to save context ([[2026-10-13 Michelin Kitchen Not Software Factory#Verification first]]).
- 12-Factor Agents: own the context format. A custom dense format (the whole event history as XML-like blocks in one user message) can use fewer tokens and less attention than the standard message format; hide resolved errors and filter sensitive data ([[2025-09-21 12-Factor Agents Repo#The 12 factors]]). Small focused agents keep the window small: "you'll ALWAYS get better results with a small, focused prompt and context" ([[2025-09-21 12-Factor Agents Repo#Notable Quotes]]).

### Pointers, not pastes

- Pocock's context pointer: an in-context reference that names out-of-context material and the condition for reaching it; its wording decides whether the agent reaches it ([[2026-11-27 Matt Pocock Skills Repo#Writing for agents]]). CLAUDE.md or AGENTS.md hold navigation pointers and little else; judgement rules go to a CODING_STANDARDS.md that the reviewer reads ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]).
- pstack's Guard the Context Window principle: route bulk work to subagents and keep summaries in the main thread ([[2026-11-26 pstack Repo#Skills]]). Subagent briefs pass file pointers, not inlined context ([[2026-11-26 pstack Repo#poteto-mode router]]).
- The vault owner's kitchen POC (as of 2026-10-16): "pointers over pastes" ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- 12-Factor Agents' factor 13 pre-fetches: when the model will very likely call a tool, call it in code first and put the result in the context, saving a round trip ([[2025-09-21 12-Factor Agents Repo#Factor 13: pre-fetch context]]). Inference: this pastes small, certainly needed data; it does not conflict with pointers for large reference material.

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
- POC lesson (kitchen, 2026-10-23): an explanation written from the diff got the what and the why wrong; the `explain-work` skill now writes the claim from the plan and checks it against the diff, and the schema requires a plan reference and the step's position ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).
- Factory POC chat pathfinder (as of 2026-11-22): it reads only the issue and the README and sends each research node to a `path-research` run that returns a gist, so the chat context stays clean ([[2026-11-22 Factory Project Docs Snapshot#Chat tools and approvals]]). See [[Pathfinder]].
- POC lesson (factory, 2026-11-16): the design file recorded "one pod per run" as the recommendation, the chat agreement on a fixed worker group was not written down, and the build agent built pod per run from the file ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]). The factory POC then switched to a fixed worker group, recorded as decided by 2026-11-22 ([[2026-11-22 Factory Project Docs Snapshot#Architecture]]). Inference: an agent builds from what is written, not from what was said in chat.
- ai-code-review relay branch (2026-11-20): `develop` keeps only the promotion cap, the decision line, the size note, the tree-sitter code graph and quote repair, and has no relay, notes or context cutting ([[2026-11-20 AI Code Review Repo Docs Snapshot#Verifier]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Collect Stage]]). Per the 2026-11-20 session, the relay branch (one run: 1,764 model requests, about 20 min) was dropped because whole-file reading in a tool loop without the diff was the root cause.
- POC preference (ai-code-review, 2026-11-18, restated 2026-11-20): size review chunks to stay in the first 50-60% of the context window, and let a run go past it rather than stop or hand off (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Chunks Sized to the First 60 Percent of the Window]]).


## Related Ideas

- [[Retrieval-Augmented Generation]]: one technique for filling the window.
- [[Agent Skills]]: progressive disclosure keeps only skill descriptions in context.
- [[Agent Orchestration Patterns]]: subagents are a context tool.
- [[Assistance vs Automation]]: Diego Almeida of [[TypeSafe AI]] says agent designs are limited by "the tyranny of the KV cache" and asks why memory is O(N) and why parallel agents cannot share state ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]). [[Warp Factories]] keeps agent memory in a vector store ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
