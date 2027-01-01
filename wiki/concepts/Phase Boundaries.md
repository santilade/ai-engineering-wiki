---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]"]
related: ["[[Matt Pocock Skills]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Context Rot]]", "[[Orchestration Engineering]]", "[[Grilling]]", "[[Prototyping]]", "[[Human-in-the-Loop]]", "[[One-Way and Two-Way Doors]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Tracer Bullets]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Dex Horthy]]", "[[Matt Pocock]]", "[[Code Review Agents]]", "[[HumanLayer]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[Multi-Agent Systems]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Research Plan Implement]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, coding-agents]
aliases: [context hygiene, smart zone, clear vs compact vs handoff, dumb zone, smart zone and dumb zone]
---

The decision points between phases of an agent session (for example grilling, implementation, QA) where the user chooses how to carry context forward: continue, clear, hand off, use a subagent, or compact ([[2026-11-27 Matt Pocock Skills Repository]]). The idea comes from [[Matt Pocock Skills]].

## Explanation

- Five options, checked top to bottom; the first yes wins ([[2026-11-27 Matt Pocock Skills Repository]]):
  1. Continue: the next phase needs this one as a primary source, or there is room left in the smart zone.
  2. `/clear`: the context is irrelevant to what comes next.
  3. `/handoff`: only for a new harness, a new directory, a colleague, or forking a side task.
  4. Subagent: the task can run AFK.
  5. `/compact` with an instruction: the default fallback, not the first thing to reach for.
- Smart zone: about 150k tokens on state-of-the-art models, within which the model still reasons sharply ([[2026-11-27 Matt Pocock Skills Repository]]).
- In April 2026 Pocock put the line at "around 40%", or "around 100K is kind of my new marker", whatever the window size; the diagram says LLMs have "a smart zone (the early part of the context window) and a dumb zone (the later part)". He credits the idea to [[Dex Horthy]] of [[HumanLayer]] and explains it by attention: each added token adds relationships "quadratically", like matches when a team joins a football league ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- The 1M-token window "shipped a lot more dumb zone": good for retrieval, "less good for coding" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- The second constraint: LLMs are "like the guy from Memento", so every session runs system prompt, exploration, implementation, testing; keep the always-loaded system prompt "tiny", and watch a token-count status line on every session ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- He prefers clearing to compacting, because the cleared state "is always the same every time" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Context Compaction]].
- Review in a fresh context: a reviewer in the same session works in the dumb zone and is "dumber than the thing that actually implemented it" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Code Review Agents]].
- Context budget per role (September 2026): an implementer's single window must hold exploration, file changes and debugging, so "implementation is overloaded" and coding standards make it "perform worse"; a reviewer in its own subagent has only light exploration, so review is "underloaded" and can carry the standards ([[2026-09-26 Fixing the PR Bottleneck]]). See [[Code Review Agents]].
- Every move except Continue turns a primary source into a lossy secondary source; clearing a relevant context loses the why, and that cost cannot be undone ([[2026-11-27 Matt Pocock Skills Repository]]).
- Decide only at a boundary; in the middle of a phase, continue or split work into subagents; compacting mid-phase loses the thread ([[2026-11-27 Matt Pocock Skills Repository]]).
- `handoff` writes a document to the OS temp directory with "suggested skills", references existing artifacts, and redacts secrets; it buys portability, not compression ([[2026-11-27 Matt Pocock Skills Repository]]).

## Examples

- In Pocock's main flow, [[Grilling]], spec and tickets stay in one unbroken window until after `to-tickets`; each `implement` run then starts fresh ([[2026-11-27 Matt Pocock Skills Repository]]).
- A [[Prototyping|prototype]] detour is bridged by `/handoff` in both directions ([[2026-11-27 Matt Pocock Skills Repository]]).
- Every skill that dispatches subagents asks for a fresh context window, because Codex forks the parent conversation by default ([[2026-11-27 Matt Pocock Skills Repository]]).

- Skill boundaries are a related lever: Pocock split plan mode into `grill-with-docs` and then `to-prd` so the agent "only sees one step at a time" and does more legwork on the questions ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). Inference: this hides the next phase's instructions, not its context; it fits the main flow's single unbroken window from grilling to tickets. See [[Grilling]].
- Asked about the smart zone and dumb zone, Anthropic's speakers (May 2026) said that with 1M context GA and Opus 4.6 they moved their harness from fresh sessions to one continuous session with compaction, but that fresh sessions vs one session is "still up to your use case and your evals"; [[Ash Prabaker]] sees context rot as a temporary model failing ([[2026-05-18 Build Agents That Run for Hours]]).
- Phases as a tool ([[Tejas Kumar]], November 2026): instead of compacting one long run, a lead agent splits the job and each phase starts on an empty context with a brief and ends with a five-line note, so the boundary between phases is where context is shed and only the note crosses it ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Multi-Agent Systems]].
- One default habit instead of a decision list ([[Kilo Code]]'s Brendan O'Leary, April 2026): one task per session; watch the meter and wrap up or restart past 50%; when something feels off, "don't debug the AI", have the agent summarize the session for a new agent, read the summary, and start fresh with it. Slide: "Frequent new sessions aren't a sign of confusion — they're a sign of discipline" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Research Plan Implement]], which fixes the boundaries at research, plan and implement.
- "The SDLC is not five steps" (Ona slide, April 2026): Review alone holds three micro-steps with gates (PR description clear? trade-offs noted? reviewer assigned?); "a human does this implicitly. An agent needs a gate at every step" ([[2026-05-23 The Missing Primitive for Agent Swarms]]).

## Related Ideas

- [[Context Engineering]], [[Context Compaction]] and [[Context Rot]]: phase boundaries are a user-level rule for when to compact or clear. Inference: the smart zone is Pocock's practical answer to context rot.
- [[Orchestration Engineering]]: the subagent option moves work out of the main context ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[One-Way and Two-Way Doors]]: Pocock treats losing the why as a one-way cost ([[2026-11-27 Matt Pocock Skills Repository]]).

## Open Questions

- Smart zone size: about 100k tokens in the April 2026 workshop ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]), about 150k in the 2026-11-27 repository ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: a revised estimate as models improved, which Pocock said he expected; not a contradiction between two current claims.
- O'Leary (April 2026) puts the dumb zone at about 50% of the window ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]), against Pocock's "around 40%" in the same month ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). Both are practitioner rules of thumb.
