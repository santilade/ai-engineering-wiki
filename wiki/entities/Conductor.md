---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-01-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-10-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-14-00.jpg]]"]
related: ["[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[Claude Code]]", "[[Codex]]", "[[Worktree Isolation]]", "[[Agent Sandboxing]]", "[[Long-Running Agents]]", "[[Orchestration Engineering]]", "[[Orca]]", "[[Software Orchestra]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[AI Slop]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Sampled Review]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, developer-tools, agent-orchestration]
aliases: [Conductor App, conductor.build, Conductor Internal Agent, CIA]
---

Conductor (https://www.conductor.build) is "a desktop app for managing a team of coding agents all at the same time": one interface instead of a terminal window per [[Claude Code]] or [[Codex]] session. Until June 2026 each task ran in a git worktree; the version announced then moves tasks into cloud sandboxes and adds real-time collaboration and an API for starting agents ([[2026-09-27 Orchestras Not Factories]]). Co-founded by [[Charlie Holtz]] (CEO).

## Details

### Product

- Layout (frame, 01:54): repositories in a sidebar, each with workspaces (one branch each, with lines changed and status such as "Ready to merge" or "Merge conflicts"), agent chat in the middle, and changes, PR status and a terminal on the right ([[2026-09-27 Orchestras Not Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-01-54.jpg]]

- Origin: built as an internal tool by heavy Claude Code users who cloned their repo five times, then found worktrees ([[2026-09-27 Orchestras Not Factories]]). See [[Worktree Isolation]].
- Cloud version (announced at AI Engineer World's Fair, June 2026, "coming out this week"): each workspace shows the sandbox it runs in, agents keep running when the laptop closes, and every task moved from a git worktree to a cloud sandbox ([[2026-09-27 Orchestras Not Factories]]). The frame shows "Running in cloud" over a `vercel-sandbox` prompt (10:48) ([[2026-09-27 Orchestras Not Factories]]). See [[Agent Sandboxing]], [[Long-Running Agents]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-10-48.jpg]]

- Collaboration: workspaces are listed by teammate across the org; anyone can open a teammate's workspace, watch it live, review its changes and chat into it with the teammate seeing the message in real time ([[2026-09-27 Orchestras Not Factories]]).
- API: an outside agent (Holtz's OpenClaw bot) can list, create and rename workspaces, start sessions and send messages that kick off agent tasks, so work can start from a phone, Telegram or Slack; per the bot it could not yet stop sessions, delete workspaces or push files ([[2026-09-27 Orchestras Not Factories]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl/00-14-00.jpg]]

### How the Conductor team works

- Slop-free zones: CI requires human review of any change to the migrations file; Slack is assumed human-written; docs, CLAUDE.md files and skills get careful work. The team says it rewrote its whole app "a couple of times" before adopting this ([[2026-09-27 Orchestras Not Factories]]). See [[AI Slop]].
- The Conductor Internal Agent ("the CIA") saves every Slack message, Discord bug report and recorded meeting to Postgres for agents to query ([[2026-09-27 Orchestras Not Factories]]). See [[Memory Engineering]].
- Real alpha: as a chat app it must render very long chats fast, so it invests in optimizing React queries ([[2026-09-27 Orchestras Not Factories]]).

## Relationships

- Runs [[Claude Code]] and [[Codex]] sessions side by side; [[Orchestration Engineering]] across human-started sessions rather than subagents.
- Inference: [[Orca]] is a similar worktree-per-task desktop tool in this wiki.
- [[Jason Liu]] ([[OpenAI]], July 2026) named Conductor as a competitor he had not tried ([[2026-07-24 Setting Yourself Up for Success]]).
- See also: [[Context Engineering]], [[Sampled Review]], [[Software Factory]].

## Open Questions

- All of the above is the founder's own account and demo; no usage or quality numbers are given.
