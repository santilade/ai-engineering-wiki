---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]"]
related: ["[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[OpenCode]]", "[[Hermes Agent]]", "[[Worktree Isolation]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Inner Loop and Outer Loop]]", "[[Harness Engineering]]", "[[Agent Instruction Files]]", "[[2026-11-30 Orca Repo]]", "[[Context Engineering]]", "[[Human-in-the-Loop]]", "[[Ratchet]]", "[[Helios vs Warp Factories]]", "[[Skill Libraries Compared]]", "[[Computer Use]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Conductor]]", "[[OpenClaw]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, worktrees, multi-agent]
aliases: [Orca IDE, Orca ADE, stablyai/orca]
---

Orca is an open-source (MIT) desktop "agent IDE" from the stablyai GitHub organization. It runs any CLI coding agent side by side, each task in its own git worktree, and adds orchestration, bots, remote runtimes, a mobile companion and a scriptable CLI. It brings no model of its own: users "bring your own everything", including their own [[Claude Code]] or [[Codex]] ([[2026-11-30 Orca Repo]]).

## Details

### What it is

- Snapshot commit b130676b (2026-11-30). Runs on macOS, Windows and Linux, with an iOS and Android companion; on Linux the CLI is `orca-ide` because `/usr/bin/orca` is GNOME's screen reader ([[2026-11-30 Orca Repo]]).
- Tagline "Bots inside your agent IDE." It is for people who "want to use AI as leverage, not as a replacement" and who read diffs ([[2026-11-30 Orca Repo]]).
- Not a model, not a git replacement (every worktree is a real git worktree), not a hosted VPS; remote compute uses machines and cloud accounts the user controls ([[2026-11-30 Orca Repo]]).

### Worktree-native parallel agents

- Every task gets its own git worktree, agent terminal and browser tab. Core flow: add repo, create worktree, pick agent, watch, review the diff, ship ([[2026-11-30 Orca Repo]]). See [[Worktree Isolation]].
- Works with "any CLI agent"; preconfigured agents include Claude Code, Claude Agent Teams, Codex, Grok, GitHub Copilot CLI, [[OpenCode]], Pi, Antigravity, Aider, Cursor CLI and [[Hermes Agent]] ([[2026-11-30 Orca Repo]]).
- The "first 3-agent session" races Claude Code, Codex and Cursor CLI on the same prompt, then keeps the winner: "Different agents make different mistakes... Where three agents agree, the answer is probably right" ([[2026-11-30 Orca Repo]]).
- Orca launches agents with their permission-bypass flags by default (`--dangerously-skip-permissions`, `--dangerously-bypass-approvals-and-sandbox`, `--yolo`); a Settings switch flips all to Manual. The docs warn: "A worktree is an isolated checkout, not a security sandbox" ([[2026-11-30 Orca Repo]]). See [[Agent Permissions]] and [[Agent Sandboxing]].
- Agent state (working, waiting, done, blocked, idle) comes from terminal OSC titles and agent hooks; notifications fire on working to idle ([[2026-11-30 Orca Repo]]). Orca leaves `CLAUDE.md` and `AGENTS.md` alone ("they belong to the agent") ([[2026-11-30 Orca Repo]]).
- Usage tracking shows rate-limit windows for Claude Code, Codex, OpenCode Go, Kimi, MiniMax, Grok, Cursor and GLM, and warns at 80% ([[2026-11-30 Orca Repo]]).

### Ways to run

- Four run modes: local; SSH target; Remote Orca Server (the server owns sessions, and laptop, web, mobile and automations are clients); Cloud VM or per-workspace environment from an `orca.yaml` recipe ([[2026-11-30 Orca Repo]]).

### Orchestration (experimental)

- Building blocks: Run, Task, Dispatch, Message and Decision gate. The coordinator starts workers and ends its turn; Orca wakes it when a worker reports, asks or stops ([[2026-11-30 Orca Repo]]). See [[Orchestration Engineering]].
- Workers send `worker_done` exactly once with an outcome; "failed" means only that the worker could not finish. Workers ask the coordinator instead of local prompts. The orchestration skill tells agents to start up to about 4 independent workers at once, then end the turn ([[2026-11-30 Orca Repo]]).

### Bots and automations

- Bots answer from Slack, Linear or GitHub, run on the owner's Claude Code or Codex, have triggers (schedules, PR opened, check failed, webhook), and keep soul and memory in plain `SOUL.md` and `MEMORY.md` files ([[2026-11-30 Orca Repo]]).
- Bots can be imported from OpenClaw, Hermes or OpenBot: read-only, secrets never read, automations created paused ([[2026-11-30 Orca Repo]]).
- Scheduled automations run prompts on cron or RRULE schedules, with an optional `--precheck` command that skips a run unless it exits 0 ([[2026-11-30 Orca Repo]]). See [[Inner Loop and Outer Loop]].

### Skills, review and plugins

- Skills ship as thin "hybrid discovery stubs": a short `SKILL.md` that tells the agent to load the version-matched guide from the running CLI (`orca skills get <topic>`) and "do not invent flags from memory"; `--reference <name>` loads one conditional reference ([[2026-11-30 Orca Repo]]). See [[Agent Skills]] and [[Progressive Disclosure]].
- Review features: Annotate AI Diff (line comments sent back to the agent as one batch), Attribution (markers on AI-written lines), Design Mode (click a UI element to send its HTML, CSS and screenshot to the agent), and commit and PR drafting ([[2026-11-30 Orca Repo]]).
- Plugin system: themes, syntaxes, custom editors, TSX panels, palette commands and Node worker commands, from official and community catalogs ([[2026-11-30 Orca Repo]]).

### How the repo instructs its own agents

- One gate, `pnpm check:changed`; "Tests are the exception. Prove a change by running it (app via CDP screenshot, CLI, script), not by committing a test"; four first-class concerns for every change: cross-platform, remote hosts, mobile, folder workspaces ([[2026-11-30 Orca Repo]]). See [[Agent Verification]] and [[Agent Instruction Files]].

## Relationships

- Runs [[Claude Code]], [[Codex]], [[Cursor]] CLI, [[OpenCode]] and [[Hermes Agent]] as interchangeable agents.
- Illustrates [[Worktree Isolation]], [[Orchestration Engineering]] and [[Multi-Agent Systems]] at the desktop level.
- Its "tests are the exception" default runs against [[Test-Driven Development]] (Inference: it relies on run-time proof instead).
- Inference: [[Conductor]] is a comparable desktop app for parallel coding agents, also built on git worktrees until it moved tasks to cloud sandboxes in June 2026 ([[2026-09-27 Orchestras Not Factories]]).

## Open Questions

- How the permission-bypass default fits with the warning that a worktree is "not a security sandbox" is not stated ([[2026-11-30 Orca Repo]]).
- Bot product and security docs are not in the snapshot; bot behaviour is known only from CLI skill references ([[2026-11-30 Orca Repo]]).
- Orchestration, Cloud VM and other features are experimental or beta ([[2026-11-30 Orca Repo]]).
- Review files name a reviewer "Astra" without saying whether it is a person or an agent ([[2026-11-30 Orca Repo]]).
