---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[OpenCode]]", "[[OpenAI]]", "[[Claude Code]]", "[[Cursor]]", "[[Orca]]", "[[OpenSpec]]", "[[Matt Pocock Skills]]", "[[Warp Factories]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Agent Sandboxing]]", "[[Orchestration Engineering]]", "[[Code Review Agents]]", "[[Ralph Loop]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Sampled Review]]", "[[Factory Metrics]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[Addy Osmani Agent Skills]]", "[[Warp]]", "[[Automatic Prompt Optimization]]", "[[Gardening Loops]]", "[[Long-Running Agents]]", "[[Agent Permissions]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[Pi Coding Agent]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness, openai]
aliases: [OpenAI Codex, Codex CLI]
---

Codex is [[OpenAI]]'s coding agent, as a CLI and as a cloud service, with a documented turn-based agent loop, automatic compaction, three sandbox modes, subagents and a code reviewer. In OpenAI's harness-engineering experiment Codex wrote a whole product of about a million lines in five months ([[2026-02-11 OpenAI Harness Engineering]], [[2026-11-30 Loop Engineering Research]]).

## Details

### The agent loop

- Michael Bolin's description (2026-01-23): build the prompt, call the model, run any requested tool, append the output, call again. A turn ends when the model returns an assistant message with no tool call; one turn can hold hundreds of tool calls ([[2026-11-30 Loop Engineering Research]]). See [[Loop Engineering]].
- Codex auto-compacts when tokens pass `auto_compact_limit`, through `/responses/compact` ([[2026-11-30 Loop Engineering Research]]). See [[Context Compaction]].
- It keeps the prompt append-only, so each prompt is an exact prefix of the last one and hits the prompt cache. Changing tools, model, sandbox or working directory mid-loop would break the cache, so Codex appends a new message instead of editing old ones. Without caching, the JSON sent grows quadratically ([[2026-11-30 Loop Engineering Research]]). See [[Prompt Caching]].
- Coding agents such as Claude Code and Codex favour grep and file reads over vector RAG ([[2026-11-30 Context Engineering Research]]).

### Sandbox and approvals

- Three sandbox modes: `read-only`, `workspace-write` (default for version-controlled folders, with on-request approvals) and `danger-full-access`. Network is off by default, and `.git` stays read-only even inside writable roots. Config keys: `sandbox_mode`, `approval_policy`, `writable_roots`, `network_access` ([[2026-11-30 Harness Engineering Research]]). See [[Agent Sandboxing]].
- [[Orca]] launches Codex with `--dangerously-bypass-approvals-and-sandbox` by default ([[2026-11-30 Orca Repo]]).

### Subagents

- Subagents launched 2026-03-04 and are on by default. Codex spawns them only when the user asks or when `AGENTS.md` or a skill says so. Custom agents are TOML files in `~/.codex/agents/` or `.codex/agents/`; subagents inherit the parent sandbox. The docs warn that agents editing code at the same time can conflict ([[2026-11-30 Orchestration Engineering Research]]). See [[Orchestration Engineering]].
- Matt Pocock's skills tell every dispatched subagent to start with a fresh context window, because some harnesses (Codex) fork the parent conversation by default ([[2026-11-27 Matt Pocock Skills Repository]]).

### Code review

- Codex's reviewer handled more than 100,000 external PRs per day as of October 2025; authors changed code after 52.7% of its comments ([[2026-11-30 Validation Engineering Research]]).
- On Codex-generated PRs it comments on 36%; authors change code in 46% of those cases, against 53% on human PRs; over 80% of reactions are positive; it caught a large share of known high-severity issues at "a small fraction of the generator's token spend" ([[2026-11-30 Validation Engineering Research]]). See [[Code Review Agents]].

### OpenAI's harness-engineering experiment

- First commit late August 2025: Codex CLI with GPT-5 generated the scaffold and even the first `AGENTS.md` ([[2026-02-11 OpenAI Harness Engineering]]).
- Codex wrote application logic, tests, CI, docs, observability and internal tooling, in an estimated 1/10th of hand-coding time ([[2026-02-11 OpenAI Harness Engineering]]).
- After five months: about a million lines, about 1,500 merged PRs, 3.5 PRs per engineer per day with three engineers; throughput rose as the team grew to seven ([[2026-02-11 OpenAI Harness Engineering]]). The workbook's factory table repeats this with 0% hand-written code ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Factory Metrics]].
- Codex reviews its own changes, requests other agent reviews and iterates until agent reviewers are satisfied, "effectively a Ralph Wiggum Loop"; human review is optional ([[2026-02-11 OpenAI Harness Engineering]]). OpenAI relaxed merge gates and lets Codex squash-merge its own PRs, noting this would be irresponsible at low throughput ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Ralph Loop]] and [[Sampled Review]].
- Single Codex runs regularly work for over six hours ([[2026-02-11 OpenAI Harness Engineering]]).
- Codex replicates existing repo patterns, including bad ones ([[2026-02-11 OpenAI Harness Engineering]]). See [[Harness Engineering]].
- [[Laurie Voss]] (July 2026) summarizes the experiment as review "rebuilt as a system, and that system is built by humans": Codex's review loop, a bootable app per change, the exposed logging stack, and agents trained to clean up AI slop after humans spent Fridays doing it by hand ([[2026-09-30 The Death of the Code Review]]).

### Skills and prompts

- Codex reads skills from `.agents/skills` at the working directory, repo root, home and `/etc/codex/skills`, plus `agents/openai.yaml`; the skill listing budget is 2% of the window or 8,000 characters ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Skills]].
- [[OpenSpec]] skills are invoked in Codex as `$openspec-propose` (other tools use `/`), and Codex reads `.agents/skills/` directly ([[2026-11-29 OpenSpec Repo]]).
- Pocock's ADR 0002 records that Codex's manifest once accepted only one skills path and that Codex drops symlinks on install; an update dated 2026-10-07 says Codex `main` accepts a skills array. User-invoked skills set `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for Codex ([[2026-11-27 Matt Pocock Skills Repository]]).
- Codex can rewrite a project's prompts for a new model: `$openai-docs migrate this project to gpt-5.5` ([[2026-11-30 Prompt Engineering Research]]).

### Models named Codex

- "Codex" also names model variants. Mitchell Hashimoto says Amp's deep mode is basically GPT-5.2-Codex and likes it for slow, thoughtful changes ([[2026-02-05 My AI Adoption Journey]]). The OpenSpec README recommends Codex 5.5 (with Opus 4.7) for planning and implementation ([[2026-11-29 OpenSpec Repo]]).

### Use by others

- Zach Lloyd says most companies deploy tools like Claude Code or Codex for interactive prompting on laptops; the Warp factories stack lists Codex as a supported multi-agent harness ([[2026-11-30 Warp Factories Talk]]).
- [[Orca]] integrates Codex deeply (usage, account hot-swap) and uses it as a default bot runtime ([[2026-11-30 Orca Repo]]).
- The LLM Wiki idea file is meant to be pasted into an agent such as Claude Code or Codex ([[2026-11-28 LLM Wiki Pattern]]).
- [[Armin Ronacher]] (November 2026) says code mode (tool calls orchestrated through JavaScript) "is definitely the case already in Codex" ([[2026-11-22 Build the Workshop Before the Software Factory]]). See [[Code Mode]]. His Pi session data also has GPT-5.3 Codex as the model with the most corrections (8.5 per 100 prompts) of the four he used ([[2026-11-22 Build the Workshop Before the Software Factory]]).

## Relationships

- Made by [[OpenAI]]. Peers: [[Claude Code]], [[Cursor]], [[OpenCode]].
- Run as a harness by [[Orca]] and [[Warp Factories]]; installs skill packs such as [[Matt Pocock Skills]] and [[OpenSpec]].
- Concepts it illustrates: [[Loop Engineering]], [[Context Compaction]], [[Prompt Caching]], [[Agent Sandboxing]], [[Code Review Agents]], [[Harness Engineering]].
- On DeepSWE, near-bare mini-swe-agent did as well as or better than Codex CLI and Claude Code, as cited by [[Stanislav Zmiev]] ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Listed with Claude Code as a harness in Warp's factory primitives (Sep 2026) ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]).

## Open Questions

- The two sets of reviewer numbers (52.7% of comments led to code changes; 46% on Codex PRs against 53% on human PRs) come from different measurements and dates; the source does not reconcile them ([[2026-11-30 Validation Engineering Research]]).
- Subagent context: Codex "forks the parent conversation by default" per Pocock's repo ([[2026-11-27 Matt Pocock Skills Repository]]); the orchestration notes describe custom subagents without saying what context they inherit beyond the sandbox ([[2026-11-30 Orchestration Engineering Research]]).
