---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-26-collaborative-ai-engineering-one-dev-two-dozen-agents-zero-a]]"]
related: ["[[2026-04-26 Collaborative AI Engineering]]", "[[Maggie Appleton]]", "[[Concurrent Delivery]]", "[[Agent Sandboxing]]", "[[Sandbox Persistence]]", "[[Worktree Isolation]]", "[[Spec-Driven Development]]", "[[Cognitive Debt]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Patrick Debois]]", "[[Claude Tag]]", "[[2026-07-10 Understanding Is the New Bottleneck]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tools, multiplayer, collaboration, agent-sandboxing]
aliases: [Ace, Agent Collaboration Environment, GitHub Next Ace]
---

GitHub Ace ("Agent Collaboration Environment") is a research prototype from GitHub Next: a multiplayer environment where teammates and a coding agent share chat sessions, each backed by a cloud microVM on its own Git branch. As of April 2026 it was about to enter a technical preview with a few thousand people ([[2026-04-26 Collaborative AI Engineering]]). Not to be confused with ACE (Agentic Context Engineering), the context-playbook paper on [[Context Engineering]].

## Details

- Why: today's agents are "single-player interfaces", plans live in local plan mode, and team alignment piles up on the PR after implementation. Ace brings planning, context gathering, decisions and development "underneath one roof" so teams align before and while agents work ([[2026-04-26 Collaborative AI Engineering]]).
- **Sessions** are multiplayer chats like Slack channels, holding teammates and coding agents. The agent (invoked as @ace; banner "@ace is AI and is present in this channel. Check for mistakes.") reads the whole conversation as input, so any participant can discuss first and then say "@ace, do it". A composer toggles Chat mode and Ace mode, and has a model picker ([[2026-04-26 Collaborative AI Engineering]]).
- **One microVM per session**: a sandboxed cloud computer on its own Git branch. Everyone in the session sees the same live preview and terminal output; you can open a teammate's session, with its prompting history, instead of stashing changes or juggling local worktrees; the session keeps running when you close your laptop, and VS Code opens on it with real-time multiplayer editing ([[2026-04-26 Collaborative AI Engineering]]). See [[Agent Sandboxing]], [[Sandbox Persistence]], [[Worktree Isolation]].
- **Summary block** per session that tracks recent changes by anyone, for moving between many parallel sessions ([[2026-04-26 Collaborative AI Engineering]]).
- **Shared plans**: the agent writes a plan that the team edits together with live cursors before saying "@ace, do this" ([[2026-04-26 Collaborative AI Engineering]]). See [[Spec-Driven Development]].
- **Backwards-compatible PRs**: created from Ace as normal GitHub PRs whose description links back ("Created by GitHub Ace · View Session"), so only part of a team needs Ace ([[2026-04-26 Collaborative AI Engineering]]).
- **Dashboard**: a Monday-morning greeting with unfinished work and unmerged PRs to pick back up, and a "Team pulse" panel of agent-written summaries of each co-worker's recent work beside a raw activity feed. Appleton calls it a "first pass at trying to make agents proactive" ([[2026-04-26 Collaborative AI Engineering]]). See [[Cognitive Debt]].
- Planned: a mobile interface; proactive notifications about decisions and about someone extending a feature you built ([[2026-04-26 Collaborative AI Engineering]]).

## Relationships

- Built by GitHub Next; presented by [[Maggie Appleton]] ([[2026-04-26 Collaborative AI Engineering]]).
- An audience member at [[Patrick Debois]]'s December 2026 talk names a recent GitHub project "called Ace" as close to his multiplayer factory ([[2026-12-14 Multiplayer Software Factories]]). Inference: this is GitHub Ace; the audience member gives no details.
- Compared with Debois's [[Concurrent Delivery]] "one board": both put the agent in a team chat; Debois's agent lands state on a ticket and keeps Slack as the chat, while Ace replaces Slack with its own sessions ([[2026-12-14 Multiplayer Software Factories]]; [[2026-04-26 Collaborative AI Engineering]]).
- See also: [[2026-07-10 Understanding Is the New Bottleneck]].

## Open Questions

- Only the demo is in raw/: no data on the preview, pricing, or how many concurrent sessions or agents a team runs. Appleton promised early access "within a couple months" of April 2026 ([[2026-04-26 Collaborative AI Engineering]]).
