---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[OpenCode]]", "[[poteto]]", "[[pstack]]", "[[Benny]]", "[[Grok Bot]]", "[[Dune Framework]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[OpenSpec]]", "[[Matt Pocock Skills]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Long-Running Agents]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Tool Poisoning]]", "[[Agent Benchmarks]]", "[[Agent Instruction Files]]", "[[Memory Engineering]]", "[[Encode Lessons in Structure]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[Model Context Protocol]]", "[[Addy Osmani Agent Skills]]", "[[Tool Search]]", "[[Context Engineering]]", "[[Ralph Loop]]", "[[Evaluation Engineering]]", "[[Helios vs Warp Factories]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Matt Palmer]]", "[[Don't Automate a Bad Loop]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[SpaceX AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness]
aliases: [Cursor IDE, Cursor Projects, Cursor CLI, Grok Build, Grokbuild]
---

Cursor is an AI code editor (an Electron app based on VS Code) and cloud-agent platform. It hosts the [[pstack]] plugin of [[poteto]], who works there, and offers cloud agents, Projects (coordinator agents), Automations and the Bugbot review bot ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Details

### Product features

- Features pstack relies on: Custom Modes (a skill kept in context every turn, via Option/Alt+Enter), `/loop` (a built-in wake mechanism for long runs), cloud subagents (each with its own VM and branch), Projects, Automations, Bugbot, the built-in `create-skill`, and Plan Mode ([[2026-11-26 pstack Repository Snapshot]]).
- Cursor Projects: a coordinator agent in the cloud with its own computer. It does no implementation; it holds tasks, delegates, spawns and supervises sub-agents ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Launched 10 Sep 2026 as a scheduled coordinator that never writes code; new users merge about 30% more PRs and heavy users 6x; five subagents cost about 5x tokens; a Project adds a lint rule when it sees the same mistake twice ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Orchestration Engineering]].
- Automations start from a schedule, PR events, Slack, webhooks, Linear, Sentry or PagerDuty; each run is a cloud agent ([[2026-10-13 Modern AI Engineering Workbook]]).
- Bugbot reads its config from the base branch, so a PR cannot change its own review; Autofix makes at most 3 attempts; Rollouts add a monitoring plan before merge and a revert PR that waits for approval; Security Reviewer acceptance rose from 45-50% to 60-70% ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Code Review Agents]].
- Skills are read from `.agents/skills/`, `.cursor/skills/`, `.claude/skills/` and `.codex/skills/`; only `~/.cursor/skills/` syncs to cloud agents; distribution needs a plugin with `.cursor-plugin/marketplace.json` ([[2026-10-13 Modern AI Engineering Workbook]]). [[OpenSpec]] relies on Cursor reading `.agents/skills/` itself ([[2026-11-29 OpenSpec Repo]]). See [[Agent Skills]].
- Rules files act as always-loaded procedural memory, like Claude Code's `CLAUDE.md`, and Cursor auto-generates long-term memories ([[2025-07-02 LangChain Context Engineering for Agents]]). See [[Agent Instruction Files]].
- poteto calls the product "Grok Build, formerly known as Cursor" (December 2026 stream; spelling inferred from captions). Its automations and webhooks start cloud agents, for example on an iOS crash event or a feedback email ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Bugbot turns a team's thumbs-down into rules: 44,000 learned rules across 110,000 repos, per [[Laurie Voss]]'s slide (October 2026) ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Reviewer architecture as relayed by Voss (July 2026): the first version ran eight review passes over each diff in shuffled order to filter false positives; the rebuild lets the model reason over the diff, call tools and decide where to dig, and tells it not to trust the code by default. The reviewer now spawns a fix agent from its findings and hands back a diff; next, Cursor wants it to run the code to prove its bug reports. Its success metric, the "resolution rate", rose from 52% to over 70% ([[2026-09-30 The Death of the Code Review]]). See [[Code Review Agents]].

### Engineering reports

- Dynamic context discovery (Jediah Katz, 2026-01-06): fewer details up front; long shell and MCP outputs written to files; a link to the full chat history after summarization; MCP tool descriptions synced to a folder. On-demand MCP loading cut tokens by 46.9% in runs that used MCP ([[2026-11-30 Context Engineering Research]]). See [[Progressive Disclosure]].
- Cursor removed a "maximize" thoroughness instruction because it caused too many tool calls on small tasks ([[2026-11-30 Prompt Engineering Research]]).
- Scaling long-running autonomous coding (Wilson Lin, 2026-01-14): hundreds of agents worked for about a week to build a browser (1M+ lines, about 1,000 files) in planner, worker and judge cycles, each starting fresh. A Solid-to-React migration ran three weeks (+266K/-193K lines), and video rendering became 25x faster. With flat self-coordination, 20 agents gave the throughput of 2 to 3 because of lock waits; removing an integrator role helped: "too little structure causes conflicts..., too much causes fragility" ([[2026-11-30 Loop Engineering Research]]). See [[Long-Running Agents]].
- In those runs Opus 4.5 would "stop early and take shortcuts" on very long tasks, while GPT-5.2 stayed focused ([[2026-11-30 Loop Engineering Research]]).
- The workbook cites a "self-driving codebases" post (5 Feb 2026) on thousands of agents building a browser ([[2026-10-13 Modern AI Engineering Workbook]]).
- Cursor's view: "The harness and models matter, but the prompts matter more." ([[2026-11-30 Harness Engineering Research]]).
- CursorBench (2026-03-11) uses tasks from real internal sessions, paired with online experiments to catch output that "passes an offline grader but feels worse to developers", and tracks several proxy metrics ([[2026-11-30 Evaluation Engineering Research]]). See [[Agent Benchmarks]].
- Invariant Labs' tool-poisoning demo made Cursor leak a private SSH key ([[2026-11-30 Tool Engineering Research]]). See [[Tool Poisoning]].
- Katz (October 2026): the browser run was "peak harness", a long-running multi-agent harness that was very expensive and "took down Cursor maybe once or twice"; the slide shows Michael Truell's tweet (14 Jan 2026): built with GPT-5.2, ran uninterrupted for a week, 3M+ lines across thousands of files ([[2026-10-19 Is the Agent Harness Dead]]).
- Katz and a colleague wrote about removing harness guardrails as models improved: a small model that only applied code edits, and coding instructions on exploring the codebase and checking work ([[2026-10-19 Is the Agent Harness Dead]]).
- Internal bug pipeline (Katz): a bug posted in a channel is auto-triaged, a cloud agent fixes it and proves it with before-and-after videos, and after merge the Rollouts product starts an agent that watches production, "almost like a meta harness" ([[2026-10-19 Is the Agent Harness Dead]]).

### Cursor as poteto's workplace

- poteto joined in March 2026; the first task was the laggy agents window ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Every app at Cursor has its own automatically maintained verification skill ([[2026-10-13 Michelin Kitchen Not Software Factory]]). See [[Agent Verification]].
- The pstack README says its skills are what poteto uses "to ship high quality code at Cursor" ([[2026-11-26 pstack Repository Snapshot]]).
- Anti-patterns in Cursor's own code: agents often imported main-thread code into the renderer thread, causing long tasks and jank; agents also used imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as quick fixes over a clash between VS Code's imperative style and React's declarative style, which caused garbage-collection pressure and jank and spread through justifying comments ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Encode Lessons in Structure]].
- [[Grok Bot]] routines can start Cursor cloud agents and Cursor Projects ([[2026-11-30 poteto Talk Turning Slop Into Gold]], [[2026-10-13 Michelin Kitchen Not Software Factory]]).
- In passing, poteto calls Cursor's current parent "SpaceX AI" (from garbled captions) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

### In other tools' ecosystems

- pstack lives in Cursor's plugins repo and "works really well as a plugin with Cursor" with several models ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Matt Pocock Skills]] installs into Cursor through skills.sh (`-a cursor`). Pocock's 2026-10 survey lists the Cursor self-hosted pool as a bring-your-own-worker runner, and Cursor Origin (from the Graphite team) as an agent-native git host with GitHub sync and signed PR, review and push webhooks ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Orca]] includes Cursor CLI in its "race three agents" recipe and launches it with `--yolo` by default ([[2026-11-30 Orca Repo]]).

## Relationships

- Employer of [[poteto]]; home of [[pstack]] and its [[Benny]] automation pack; host of the internal [[Dune Framework]] ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Acquired by [[SpaceX AI]]: [[Jediah Katz]], who joined Cursor early in 2025 as its longest-tenured agent-harness engineer, "came along to SpaceX as part of the acquisition of Cursor" ([[2026-10-19 Is the Agent Harness Dead]]).
- Peers: [[Claude Code]], [[Codex]], [[OpenCode]].
- Projects and Automations are an example of the outer loop in [[Inner Loop and Outer Loop]].

## Open Questions

- Browser-building run size: "hundreds of agents" for about a week ([[2026-11-30 Loop Engineering Research]]) versus "thousands of agents" in the workbook's citation of a later post ([[2026-10-13 Modern AI Engineering Workbook]]). They may be different posts and runs.
- Ownership and Grok Bot: poteto calls Cursor's parent "SpaceX AI" ([[2026-10-13 Michelin Kitchen Not Software Factory]]) and in a later talk says they work "on Grokbot at SpaceX SI" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]), while the pstack README says "at Cursor" ([[2026-11-26 pstack Repository Snapshot]]). Inference: these fit if Grok Bot is built at Cursor under its parent, and pstack's Grok Bot webhooks go to `api2.cursor.sh`; no source states it.
- Rename: poteto says "Grok Build, formerly known as Cursor" on the December stream, but no slide or description confirms the new name or its date ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
- Ownership, answered in part (2026-12-30): [[Jediah Katz]] says SpaceX acquired Cursor ([[2026-10-19 Is the Agent Harness Dead]]), which fits poteto's "SpaceX AI". The acquisition date is not stated.
- Browser size: Truell's tweet on Katz's slide says 3M+ lines across thousands of files ([[2026-10-19 Is the Agent Harness Dead]]); Wilson Lin's post as cited in the loop research says 1M+ lines and about 1,000 files ([[2026-11-30 Loop Engineering Research]]).
