---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-30-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock/01-32-30.jpg]]", "[[raw/software-factories/repos/mattpocock-skills]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Ralph Loop]]", "[[Orchestration Engineering]]", "[[Worktree Isolation]]", "[[Agent Sandboxing]]", "[[Code Review Agents]]", "[[Multi-Agent Systems]]", "[[Human-in-the-Loop]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, orchestration, tool]
aliases: [sandcastle, "@ai-hero/sandcastle", mattpocock/sandcastle]
---

[[Matt Pocock]]'s TypeScript library for running coding agents AFK in loops: each run gets its own git worktree inside a Docker sandbox, and a deterministic script, not an agent, decides the orchestration ([[2026-04-24 Full Walkthrough Workflow for AI Coding]], [[2026-11-27 Matt Pocock Skills Repository]]).

## Details

- Pocock built it in "maybe a week or so" (before April 2026) because he was unhappy with the options for running agents AFK ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- A `run` function creates a worktree, sandboxes it in a Docker container and runs a prompt inside it; the worktree is a git branch that can be merged later. It makes it simple to parallelize across agents ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Imported as `@ai-hero/sandcastle`; the repository is github.com/mattpocock/sandcastle ([[2026-04-24 Full Walkthrough Workflow for AI Coding]], [[2026-11-27 Matt Pocock Skills Repository]]).

### The loop in course-video-manager (April 2026)

`.sandcastle/main.ts`, shown in the workshop ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]):

1. An outer loop of up to `MAX_ITERATIONS = 10`.
2. Planner: `sandcastle.claudeCode("claude-opus-4-6")` with `plan-prompt.md` and no worktree; it reads the backlog (GitHub issues), works out the blocking relationships and returns the issues to run in parallel inside `<plan>` tags.
3. For each issue, a sandbox runs an implementer with `implement-prompt.md` and the issue number, title and branch.
4. If the implementer made commits, a Reviewer (`claude-opus-4-6`, `review-prompt.md`) runs in the same sandbox.
5. A merger agent takes the branches and issues, merges them and fixes type and test failures.

- Pocock uses Sonnet for implementation and Opus for review; the reviewer gets the coding standards pushed into its prompt, while the implementer may pull them ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]). See [[Code Review Agents]].
- It is the parallel successor to his sequential [[Ralph Loop]] scripts (`once.sh` and an AFK loop in Docker) ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### Later position

- The skills repository's `implement-spec` FAQ (2026-11) says the skill does not replace Sandcastle: for truly AFK work a deterministic loop ("Sandcastle, a shell script, a CI job") is "faster, cheaper, and more reliable, because no agent makes the orchestration decisions"; `implement-spec` instead puts an agent in charge of orchestration inside one session you can watch and steer ([[2026-11-27 Matt Pocock Skills Repository]]).

## Relationships

- Author: [[Matt Pocock]]; used with [[Matt Pocock Skills]].
- An example of [[Worktree Isolation]] plus [[Agent Sandboxing]] for parallel agents, and of deterministic [[Orchestration Engineering]] ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- See also: [[Claude Code]].

## Open Questions

- The workshop shows Sandcastle's own planner as an agent (Opus) choosing which issues run in parallel, while the later FAQ stresses that "no agent makes the orchestration decisions" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]], [[2026-11-27 Matt Pocock Skills Repository]]). Inference: the loop and the sandboxes are deterministic code, and the agent only picks issues; the library may also have changed between April and November 2026.
