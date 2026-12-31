---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]"]
related: ["[[Harness Engineering]]", "[[Tool Engineering]]", "[[Manus]]", "[[Andrej Karpathy]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Skill Evals]]", "[[Agent Skills]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Matt Pocock]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Gemini]]", "[[Token Efficiency]]", "[[Bash Is All You Need]]", "[[Pi Coding Agent]]", "[[Code Mode]]", "[[Bitter Lesson]]", "[[Model Context Protocol]]", "[[Jason Liu]]", "[[2026-09-14 Agents Without Code]]", "[[Antigravity]]", "[[Google ADK]]", "[[Agent Instruction Files]]", "[[Agent Sandboxing]]", "[[Memory Engineering]]", "[[Factory as Code]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Mike Chambers]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Agent Benchmarks]]", "[[Agent Permissions]]", "[[Progressive Disclosure]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, person]
aliases: [Phil Schmid, philschmid]
---

Staff Engineer at Google DeepMind, working on Gemini, Gemma, the Gemini API and agents; blog at philschmid.de ([[2026-07-14 Don't Ship Skills Without Evals]]). Author of "The importance of Agent Harness in 2026" (2026-01-05), a piece on [[Harness Engineering]] that argues for light harnesses that can be deleted as models improve ([[2026-11-30 Harness Engineering Research]]), speaker of "Don't Ship Skills Without Evals" (AI Engineer World's Fair, July 2026) on [[Skill Evals]] ([[2026-07-14 Don't Ship Skills Without Evals]]), and of "I deleted 90% of my harness (And It Got Better)" (AI Engineer Code Summit, November 2026), where he is billed as Member of the Technical Staff at Google DeepMind ([[2026-12-07 I Deleted 90 Percent of My Harness]]). At the July 2026 World's Fair he also gave "Agents Without Code", building one PR-review agent three times with less code each time ([[2026-09-14 Agents Without Code]]).

## Details

### On agent harnesses (January 2026)

- Analogy: the model is the CPU, the context window is RAM, the harness is the operating system and the agent is the application. A harness is "more than a framework, it comes with batteries included": prompt presets, tool-call handling, lifecycle hooks, planning, filesystem access and sub-agents ([[2026-11-30 Harness Engineering Research]]).
- "Build to delete": keep the harness light so logic can be removed when a new model makes it unnecessary. Schmid reports that Vercel removed 80% of its agent's tools and that [[Manus]] rebuilt its harness five times in six months ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Tool Engineering Research]]).
- Over-engineered control flow breaks with each model update ([[2026-11-30 Harness Engineering Research]]).
- "The harness is the dataset": captured trajectories are the competitive edge ([[2026-11-30 Harness Engineering Research]]).

### On skill evals (July 2026)

- "Everyone uses skills, no one has evals"; ship a skill only with an eval suite, as you would not merge code without tests ([[2026-07-14 Don't Ship Skills Without Evals]]).
- Agents we use vs. agents we build: a developer recovers when a skill does not fire, a customer leaves; production agents have only model-invoked skills, so their reliability bar is higher ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Agent Skills]].
- Capability skills (temporary) vs. preference skills (durable); retire a skill when an ablation shows the model no longer needs it, and keep its eval ([[2026-07-14 Don't Ship Skills Without Evals]]).
- Method: 10–20 real prompts (happy path, negative, production traces), regex checks first and [[LLM-as-Judge]] selectively, isolated runs, several trials, several harnesses; at Google DeepMind a skill PR merges only with positive Skill Lift ([[2026-07-14 Don't Ship Skills Without Evals]]). See [[Skill Evals]].
- Case study: a skill for the Gemini Interactions API lifted Gemini models from 6.8–28.2% to 89.7–96.6% on 117 cases ([[2026-07-14 Don't Ship Skills Without Evals]]).

### On agents as files (July 2026)

- Builds a GitHub PR-review agent three ways: a hand-written Python loop on the Gemini Interactions API, a [[Google ADK]] agent, and a remote [[Antigravity]] agent defined by an `AGENTS.md`, a bash script that installs the GitHub CLI, and an environment config; "each new version, less code, more files" ([[2026-09-14 Agents Without Code]]).
- Only the third answers an off-task question (the weather, through Google Search), which he reads as trusting the model with "very atomic general purpose tools" ([[2026-09-14 Agents Without Code]]). See [[Bash Is All You Need]].
- Loops, tool routing, session state, compaction and the sandbox move to the server; the builder owns instructions in `AGENTS.md`, capabilities in `SKILL.md`, and evals. Credentials stay outside the sandbox: a proxy injects them per domain ([[2026-09-14 Agents Without Code]]). See [[Agent Sandboxing]], [[Agent Skills]].
- "If your harness is getting more complex as models improve, you're over-engineering", with Cursor (12,000 lines of TypeScript to a 200-line skill), [[Manus]] (5 refactors in 6 months), [[LangChain]] (Open Deep Research rebuilt 3 times in a year) and Vercel (80% of tools removed) as examples; "Agents are just files" ([[2026-09-14 Agents Without Code]]). See [[Bitter Lesson]].

### On one-tool harnesses (November 2026)

- He rebuilds a coding-agent harness from scratch about every six months and asks how much of it the model still needs. Four rebuilds: a 4-step workflow (Feb 2025), ReAct agents with 10+ tools, 6 MCP servers and 47k tokens of tool definitions (Oct 2025), a coding agent with about 10 tools (Dec 2025), and a 1-tool agent, bash plus an image viewer, under 600 tokens at turn 0 (Aug 2026); "each time the model ate another layer" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- The bash tool is a clean subshell per call that backgrounds commands after 120 s and returns a pid and log path; subagents are the agent's own CLI called through bash, and plans and memory are markdown files ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Bash Is All You Need]].
- On his own 350+ task eval (Gemini 4 Argon), four harnesses scored within 6 points but differed 39% in tokens and $2.33 to $5.33 per task; stronger models chain more commands per bash call (Gemini 4 Carbon 2.2–3.7, Gemini 3.5 Flash 1.3–1.8), so bash pays off more as models improve ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Token Efficiency]], [[Gemini]].
- Takeaways: "Give the model a computer, not a toolbox"; "When a new model ships, rebuild, delete a layer, and run your evals"; "Measure tokens per solved task, not only accuracy". He expects one tool that runs code next, with typed MCP tools and security at a proxy ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Code Mode]].
- He demos with the [[Pi Coding Agent]] because it makes choosing tools simple ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-54.jpg]]

## Relationships

- The CPU and RAM half of the analogy matches the one credited to [[Andrej Karpathy]] (LLM = CPU, context window = RAM) ([[2025-07-02 LangChain Context Engineering for Agents]]). Inference: Schmid extends it with the harness as operating system.
- [[Jediah Katz]] makes the same "build to delete" point: "Harnesses will be designed to be deleted", and his [[Data Flywheel]] (harness tasks become training data, so the model absorbs the harness) is close to Schmid's "the harness is the dataset" ([[2026-10-19 Is the Agent Harness Dead]]).
- Credits [[Matt Pocock]] for the no-ops tip and recommends his `writing-great-skills` skill ([[2026-07-14 Don't Ship Skills Without Evals]]); Inference: his view that production agents need trigger evals runs against Pocock's avoidance of them, though Schmid does not address Pocock's position (see [[Skill Evals#Open Questions]]).
- Inference: his rule to retire capability skills as models improve is the skill-level version of his "build to delete" for harnesses.
- The November 2026 talk is his January "build to delete" put to a measurement: same phrase on the closing slide ("Build to delete your code before the model does"), now with token and dollar numbers ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Inference: it also mirrors his skill rule, retire what an ablation shows the model no longer needs.

- The July 2026 talk is the earliest version of his one-tool, proxy-secured design in this wiki: it already has general tools in a sandbox and credentials injected at a proxy, which the November talk lists as what comes next ("Security at the proxy") ([[2026-09-14 Agents Without Code]]; [[2026-12-07 I Deleted 90 Percent of My Harness]]). Inference: in November he describes as a trend what Google had shipped by July.
- [[Mike Chambers]] (AWS, same conference) uses the same "agents we use" versus "agents we build" split, for harnesses rather than skills, and ends on a config-only hosted agent much like Schmid's file-defined Antigravity agent ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- See also: [[2026-06-29 Building Great Agent Skills The Missing Manual]], [[Agent Benchmarks]], [[Agent Permissions]], [[Progressive Disclosure]].

## Open Questions

- Schmid's "five times in six months" for Manus conflicts with the Manus post's "rebuilt four times"; the periods may differ ([[2026-11-30 Harness Engineering Research]]; [[2026-11-30 Context Engineering Research]]).
- Title: "Staff Engineer" in July 2026 ([[2026-07-14 Don't Ship Skills Without Evals]]) and "Member of the Technical Staff" on the November 2026 lower third ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Possibly a role change or different billing.
- His bash-only result conflicts with [[Jediah Katz]]'s room, which mostly expected a bash-only harness to do worse on coding evals ([[2026-10-19 Is the Agent Harness Dead]]), and his "computer, not a toolbox" runs against [[Jason Liu]]'s many-surfaces Codex practice ([[2026-07-24 Setting Yourself Up for Success]]). See [[2026-12-07 I Deleted 90 Percent of My Harness#Open Questions]].
- His own table shows plain bash only as the most expensive harness ($5.33) and bash plus `view_media` as the cheapest ($2.33), while the speech credits "just bash" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- His sandbox defaults to open network access ("it's a hassle if you first need to define where to go"), against the deny-by-default egress in the wiki's sandboxing sources ([[2026-09-14 Agents Without Code]]; [[Agent Sandboxing#Open Questions]]).
- His Manus figure ("5x in 6 months") is repeated on the July 2026 slide; the conflict with the Manus post's "four times" stands ([[2026-09-14 Agents Without Code]]).
