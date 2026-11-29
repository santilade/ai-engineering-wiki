---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Agent Loop]]", "[[Code Review Agents]]", "[[Inner Loop and Outer Loop]]", "[[Michelin Kitchen]]", "[[Context Engineering]]", "[[AI Engineering Disciplines]]", "[[Doubt-Driven Development]]", "[[Spec-Driven Development]]", "[[Decision Log]]", "[[Software Factory]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Claude Code]]", "[[Cursor]]", "[[poteto]]", "[[Matt Pocock]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Addy Osmani]]", "[[Gardening Loops]]", "[[Kitchen Project]]", "[[Progressive Autonomy]]", "[[Retrieval-Augmented Generation]]", "[[Warp Factories]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Factory Project]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
supersedes: []
superseded_by: ["[[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]"]
tags: [software-factories, agents, orchestration]
aliases: [Agent Orchestration, Coordinator Agent, Orchestration Engineering, Multi-Agent Orchestration, persona fan-out, chief of staff]
---
How several agents work as one team: who delegates, who reviews, how results merge and what each agent may see. The sources split into two camps: Osmani and Pocock keep the person (or deterministic code) as the orchestrator and allow only shallow fan-out, while poteto runs coordinator agents that supervise many agents at once.

## Explanation

### Definition

- The AI Engineering Disciplines deck says orchestration starts when one node of the graph is itself a whole agent; its question is "Who does which part?" ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]). The symptom of bad orchestration: agents duplicate or undo each other's work ([[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).

### Camp 1: the person orchestrates, fan-out stays shallow

- Osmani's pack has three layers: skill = how, persona = who, command = when ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). Endorsed patterns: direct invocation, single-persona command, parallel fan-out with merge, user-driven sequential pipeline, research isolation (an Explore subagent) ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). Agent Teams only for teammates that challenge each other with competing hypotheses ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Orchestration patterns]]).
- Anti-patterns: a router meta-orchestrator, a persona calling a persona, a paraphrasing sequential orchestrator, deep persona trees ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). [[Claude Code]] enforces part of this: subagents cannot spawn subagents and teams do not nest ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
- The person is the orchestrator: a full-lifecycle LLM orchestrator loses nuance, skips human checkpoints and uses about twice the tokens ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]], [[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
- Pocock says deterministic loops (his Sandcastle tool) beat agent orchestration for truly unattended work ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]). His `implement-spec` still runs tickets as a task graph with parallel implementer subagents in worktrees onto one integration branch ([[2026-11-27 Matt Pocock Skills Repo#How the workflow skills work]]); subagents always start with a fresh context ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).

### Camp 2: coordinator agents

- A Cursor Project is a cloud coordinator with its own computer. It does no implementation and picks a topology for a batch of work ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]]). Batching related issues under one coordinator lets it see the higher-level problem ("forest and trees") ([[2026-10-13 Michelin Kitchen Not Software Factory#Inner loop, outer loop, chief of staff]], [[2026-10-13 Michelin Kitchen Not Software Factory#Gardening and buffers]]).
- poteto runs more than 10 coordinators at once ([[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). Grok Bot's outer loop runs projects that orchestrate hundreds or thousands of agents ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]).
- pstack's "fearless parallelism": first trust one agent to write verifiable code, then run many in parallel ([[2026-11-26 pstack Repo#Philosophy]]). Its briefs pass file pointers, not inlined context, and fresh subagents get the original brief plus the prior report ([[2026-11-26 pstack Repo#poteto-mode router]]).

### The vault owner's POC choices

> [!warning] Superseded (2026-11-02): see [[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]. The kitchen POC removed its implement driver on 2026-11-02 and ships no driver; the person's session is the cockpit.
- The kitchen POC (as of 2026-10-16) tried a Coordinator that is a typed agent on the strongest model, called fresh for each decision. It writes briefs, splits slices and picks the next step after a failure; its memory is the coordinator log ([[2026-10-16 AI Kitchen Operating Model#Implementation loop]]).
- This POC choice clashes with pstack's `orchestrate`, which runs the coordinator as one long session ([[2026-10-16 AI Kitchen Operating Model#Future, build order, skill matches]]).
- Kitchen POC board (as of 2026-10-25): research found no board in the Hermes TUI, Matt Pocock using GitHub Issues as his board, and poteto using one chat channel per agent instead of a web kanban; the kitchen POC got a read-only `/board` [[Hermes]] overlay over all plans and worktrees, with `implement status` as the text view ([[2026-11-28 Confirmed Past Session Conclusions#Read-only Board Overlay]]).
- Kitchen POC choice (as of 2026-11-28): the person's harness session is the cockpit. Loops start only from it (by hand, a Hermes cron or a requested sequence), a loop reads the files that exist and never requires another loop to have run, and nothing decides what runs next; a sequence stops at the first failure or unanswered ask ([[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]).
- The kitchen POC removed its implement driver (Coordinator, implementer and MR-agent roles, board) on 2026-11-02 ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]; [[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-8 Implementation Loop]]). Work on a slice starts by hand with `wt new` and `jira start`, and any future driver imports the loops while nothing imports it ([[2026-11-28 Kitchen Repo Docs Snapshot#Architecture Layers]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).
- Factory POC (Stage 3 design, 2026-11-14): no factory-wide assumption about small models; each loop decides how its agents split and orchestrate the work ([[2026-11-14 Stage 3 Factory Design#Vocabulary]]), and an experiment overlay can change one agent's skills, so a benchmark can settle questions such as skill length ([[2026-11-22 Factory Project Docs Snapshot#Improvement and benchmarks]]).
- Factory POC (as of 2026-11-22): only the code dispatcher picks the next loop, from routes in `factory.yaml`; the implement loop is not built ([[2026-11-22 Factory Project Docs Snapshot#Loops and the chain]]). An LLM coordinator above the dispatcher stays parked until real runs show the need (decision of 2026-11-15, session only).


## Examples

- Market-report example: a planner, three parallel workers with their own context, and a reviewer that sees only summaries and sends weak sections back ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- Contract example: a deep-research agent delegates to a separate retriever agent; an intent router picks the path ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]).
- Code-review example: seven reviewers in parallel lanes, with a merge stage that removes duplicates ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).
- Osmani's `/ship`: parallel Agent calls in one turn, merge in the main context, GO/NO-GO with a rollback plan ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
- [[12-Factor Agents]]: micro agents inside a deterministic DAG; deterministic code runs staging, tests and rollback hand-off, and a small deploy agent handles only the human-in-the-loop steps ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]]).

## Related Ideas

- [[Inner Loop and Outer Loop]], [[Michelin Kitchen]]: the coordinator as executive chef.
- [[Context Engineering]]: fresh contexts and pointer briefs are what make fan-out work.
- [[Code Review Agents]]: the most common fan-out.

## Where They Differ

- Autonomy: Osmani keeps the person as orchestrator, with a human checkpoint at each phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]); poteto's Grok Bot orchestrates hundreds of agents and auto-merges after verification ([[2026-11-28 Poteto Slop Into Gold Talk#From foundations to a factory]]). The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other. The sources do not say which works better at what scale.

## Open Questions

- Long-session coordinator (pstack) vs fresh typed calls (the vault owner's kitchen POC, as of 2026-10-16): no source compares results. The kitchen POC dropped its Coordinator on 2026-11-02, so its own trial ended without a comparison ([[2026-11-14 Stage 3 Factory Design#Open decisions and checks]]).
- Osmani's repo is inconsistent on whether `/review` wraps the code-reviewer persona ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
