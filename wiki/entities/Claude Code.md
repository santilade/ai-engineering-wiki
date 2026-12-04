---
type: entity
created: 2026-11-30
updated: 2026-12-04
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/warp]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]"]
related: ["[[Anthropic]]", "[[Claude Agent SDK]]", "[[Codex]]", "[[Cursor]]", "[[OpenCode]]", "[[Orca]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[OpenSpec]]", "[[Warp Factories]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Memory Engineering]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Orchestration Engineering]]", "[[Graph Engineering]]", "[[Code Review Agents]]", "[[Validation Engineering]]", "[[Assistance vs Automation]]", "[[Inner Loop and Outer Loop]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 Warp Factories Talk]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[Mitchell Hashimoto]]", "[[Warp]]", "[[Spotify Honk]]", "[[Durable Execution]]", "[[Worktree Isolation]]", "[[Agent Verification]]", "[[Multi-Agent Systems]]", "[[Progressive Disclosure]]", "[[Tool Engineering]]", "[[Long-Running Agents]]", "[[Retrieval-Augmented Generation]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]"]
supersedes: []
superseded_by: ["[[2026-11-30 Orchestration Engineering Research#What changed in 2025-2026]]"]
tags: [software-factories, coding-agents, agent-harness, anthropic]
aliases: [Claude Code CLI]
---

Claude Code is [[Anthropic]]'s agentic coding tool (CLI, desktop, IDE and web). Most sources in this wiki use it as the reference harness: for instruction files, memory, hooks, sandboxing, subagents, skills and plugins. Talks on software factories name it as the typical interactive, human-in-the-loop coding agent ([[2026-11-30 Warp Factories Talk]], [[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

## Details

### Instruction files and context

- Claude Code reads `CLAUDE.md` every session, and `AGENTS.md` when no `CLAUDE.md` exists; the docs target under 200 lines per `CLAUDE.md` and path-scoped rule files for narrow rules ([[2026-11-30 Prompt Engineering Research]]). See [[Agent Instruction Files]].
- It loads `CLAUDE.md` up front and uses glob and grep "just in time", a hybrid retrieval strategy ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Boris Cherny reportedly said early Claude Code used RAG with a vector index, but agentic search (glob, grep) worked better; the evidence is "mostly vibes" and comes through a secondary source ([[2026-11-30 Context Engineering Research]]). Coding agents such as Claude Code and Codex favour grep and file reads over vector RAG ([[2026-11-30 Context Engineering Research]]).
- [[Context Compaction|Compaction]] keeps architectural decisions, unresolved bugs, implementation details and the five most recently accessed files ([[2025-09-29 Effective Context Engineering for AI Agents]]). As of mid-2025 it ran auto-compact after 95% of the context window ([[2025-07-02 LangChain Context Engineering for Agents]]).
- Tool responses are limited to 25,000 tokens by default ([[2025-09-11 Writing Effective Tools for Agents]]). Anthropic used Claude Code to prototype tools and to refactor tools from pasted eval transcripts ([[2025-09-11 Writing Effective Tools for Agents]]).

### Memory

- Auto memory holds notes Claude writes from corrections. It loads up to the first 200 lines or 25 KB of `MEMORY.md`, per repository, shared across worktrees ([[2026-11-30 Memory Engineering Research]]). The workbook gives the same limit ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Memory Engineering]].

### Hooks and guardrails

- Hooks include `PreToolUse`, `PostToolUse`, `Stop` and `SubagentStop`. A `PreToolUse` hook can deny a call. A Stop hook can block stopping: exit code 2 sends Claude back with stderr ([[2026-11-30 Validation Engineering Research]], [[2026-11-30 Harness Engineering Research]]).
- Stop-hook loops are capped: `stop_hook_active` marks a continuation, and after 8 consecutive blocked stops Claude Code overrides the hook (`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`). Hooks can also be of `prompt` or `agent` type ([[2026-11-30 Loop Engineering Research]], [[2026-11-30 Validation Engineering Research]]).
- The Ralph Loop plugin, Anthropic-verified, has about 196,500 installs ([[2026-11-30 Loop Engineering Research]]). Ralph's purest form pipes `PROMPT.md` into Claude Code in a while loop ([[2025-07-14 Ralph Wiggum as a Software Engineer]]). See [[Ralph Loop]].
- Matt Pocock's `git-guardrails-claude-code` skill installs a `PreToolUse` hook that blocks `git push`, `reset --hard`, `clean -f`, `branch -D`, `checkout .` and `restore .` ([[2026-11-27 Matt Pocock Skills Repository]]). See [[Deterministic Agent Guardrails]].
- The best-practices docs say "Claude stops when the work looks done ... that makes you the test suite" and advise "Give Claude a check to run" ([[2026-11-30 Validation Engineering Research]]). `/code-review` runs in a fresh subagent "that never saw your conversation" ([[2026-11-30 Validation Engineering Research]]). See [[Validation Engineering]] and [[Code Review Agents]].

### Permissions, sandbox and auto mode

- The OS-level sandbox (2025-10-20; bubblewrap on Linux, Seatbelt on macOS; proxy-controlled egress; open-source `sandbox-runtime`) cut permission prompts by 84%; before it, users approved about 93% of prompts ([[2026-11-30 Harness Engineering Research]]). See [[Agent Sandboxing]].
- Auto mode (2026-03-24/25) adds tiered permissions and a two-stage, reasoning-blind classifier (Sonnet 4.6). On real overeager actions it had 0.4% false positives and 17% false negatives. It returns control to the user after 3 consecutive or 20 total denials ([[2026-11-30 Harness Engineering Research]]). The classifier never auto-approves merging an unapproved PR or approving its own ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Permissions]].

### Subagents, agent teams and dynamic workflows

- Built-in subagents: Explore (read-only search, runs on Haiku), Plan and general-purpose. "Subagents cannot spawn other subagents". Plugin agents silently ignore `hooks`, `mcpServers` and `permissionMode` frontmatter, and user-level agents in `.claude/agents/` override plugin agents of the same name ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Parallel fan-out needs several Agent tool calls in one assistant turn; calls in separate turns run in series ([[2026-11-18 Agent Skills Philosophies and Tips]]).
> [!warning] Superseded (2026-11-30): see [[2026-11-30 Orchestration Engineering Research#What changed in 2025-2026]]. 2026 sources describe parallel fan-out, agent teams and dynamic workflows.

- As of June 2025, Cognition wrote that Claude Code spawns subtasks but never runs them in parallel with itself, and that the subagent usually only answers a question rather than writing code ([[2025-06-12 Don't Build Multi-Agents]]).
- Agent teams are experimental (`CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`, v2.1.32+): a lead, teammates, a shared task list (pending, in progress, completed, with dependencies and file-lock claims) and mailboxes ([[2026-11-30 Orchestration Engineering Research]], [[2026-11-23 Addy Osmani Agent Skills Repo]]). The docs advise 3 to 5 teammates with 5 to 6 tasks each: "Three focused teammates often outperform five scattered ones". Limits: status lag, the lead may do work itself, no nested teams, no session resume for in-process teammates ([[2026-11-30 Orchestration Engineering Research]]). A persona's text is appended to the teammate's system prompt, and `skills` and `mcpServers` frontmatter are ignored for teammates ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Dynamic workflows (GA 2026-05-28): Claude writes the orchestration script for "tens to hundreds of parallel subagents", agents "try to refute their findings", and progress is saved; available in the CLI, Desktop, VS Code, the Claude API, Bedrock, Vertex AI and Foundry ([[2026-11-30 Graph Engineering Research]], [[2026-11-30 Orchestration Engineering Research]]). Example: a Bun port from Zig to Rust (about 750,000 lines) reached 99.8% test pass in eleven days with hundreds of agents and two reviewers per file ([[2026-11-30 Graph Engineering Research]]).
- Third-party claims of "up to 1,000 subagents" are unverified ([[2026-11-30 Orchestration Engineering Research]]). See [[Orchestration Engineering]] and [[Graph Engineering]].

### Skills, plugins and evals

- Skill locations: `.claude/skills/`, `~/.claude/skills/`, a plugin's `skills/`, and nested directories. Description plus `when_to_use` is cut at 1,536 characters; the skill listing gets 1% of the context window, and the least-invoked skills drop first ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Skills]].
- Skill and command frontmatter: `context: fork` runs in an isolated subagent; `allowed-tools` pre-approves tools but does not restrict them; `disallowed-tools` restricts ([[2026-11-23 Addy Osmani Agent Skills Repo]]). `disable-model-invocation: true` makes a skill user-invoked ([[2026-11-27 Matt Pocock Skills Repository]]).
- `claude plugin eval` (v2.1.269+) scores cases with and without a plugin (`--ablation with-without`) using graders; `/skill-doctor` finds never-invoked skills ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-11-23 Addy Osmani Agent Skills Repo]]). The skill router changed between CLI versions: one TDD trigger case passed 6/6 on 2.1.283 and 1/12 on 2.1.312 ([[2026-11-23 Addy Osmani Agent Skills Repo]]). See [[Skill Evals]].
- `/verify` writes its own recipe to `.claude/skills/verify/SKILL.md`; `/run-skill-generator` commits a run recipe to `.claude/skills/run-<name>/` ([[2026-10-13 Modern AI Engineering Workbook]]).
- Plugins from other projects: [[Matt Pocock Skills]] is in the official marketplace (`claude plugin install mattpocock-skills@claude-plugins-official`, update dated 2026-08-05); the listing pins a commit, so a release reaches users when the pin moves ([[2026-11-27 Matt Pocock Skills Repository]]). [[Addy Osmani Agent Skills]] installs as a marketplace plugin, and its `/review` collides with a built-in, so it is called as `/agent-skills:review` ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Pocock's `/code-review` and `/prototype` also clashed with built-ins ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[pstack]] installs through the `cursor/plugins` marketplace (`/plugin install pstack@cursor-plugins`, commands prefixed `pstack:`); auto-update is off by default for third-party marketplaces. Its adapter maps `Task` to `Agent`, `AskQuestion` to `AskUserQuestion`, `readonly: true` to the Explore agent, `environment: "cloud"` to `isolation: "worktree"`, Cursor model slugs to `model` plus `effort`, and `.cursor/rules/*.mdc` to `CLAUDE.md` or `AGENTS.md`. Steps that need Cursor Automations, Bugbot, cloud agents or a PR tool are skipped with a one-line note ([[2026-11-26 pstack Repository Snapshot]]).
- [[OpenSpec]] installs its skills for Claude Code as links in `.claude/skills/` to one copy in `.agents/skills/`, invoked as `/openspec-apply-change` ([[2026-11-29 OpenSpec Repo]]).

### Background, scheduled and cloud runs

- Routines (research preview) start from a schedule, an API POST or GitHub events; minimum interval 1 hour, 100 scheduled runs per account per hour, pushes only to `claude/`-prefixed branches ([[2026-10-13 Modern AI Engineering Workbook]]). Loop limits include `/goal` "or stop after 20 turns", `max_turns` and `max_budget_usd` ([[2026-10-13 Modern AI Engineering Workbook]]).
- `claude --bg --name "<name>"` starts a background agent, managed with `claude agents` ([[2026-11-27 Matt Pocock Skills Repository]]).
- Claude Code and the [[Claude Agent SDK]] export OpenTelemetry with `CLAUDE_CODE_ENABLE_TELEMETRY=1` plus `OTEL_*` variables. Pocock's runner survey (2026-10) lists Claude Code cloud (with scheduled tasks) and Claude Managed Agents as bundled agent platforms, and Claude Code self-hosted environments as bring-your-own workers; Managed Agents and self-hosted environments were in beta ([[2026-11-27 Matt Pocock Skills Repository]]).

### Practice and positioning

- The Claude Code team ships features to employees first and keeps the ones with retention ("ant fooding", per Simon Willison's notes of 2026-07-21) ([[2026-11-30 Evaluation Engineering Research]]).
- Mitchell Hashimoto was not impressed at first and redid manual commits with Claude Code to learn it ([[2026-02-05 My AI Adoption Journey]]).
- The TypeSafe AI talk puts "coding agents / Claude Code" under "Too good to be true", the assistance and human-in-the-loop column ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]). See [[Assistance vs Automation]].
- Zach Lloyd says most companies give engineers tools like Claude Code or Codex for interactive prompting on laptops; [[Warp Factories]] supports Claude Code as a harness, and for an individual a Claude Code subscription beats a factory ([[2026-11-30 Warp Factories Talk]]). A Warp self-improvement proposal names `CLAUDE.md`, `AGENTS.md` and `WARP.md` as the guidance files the implementation step read ([[2026-11-30 Warp Factories Talk]]).
- [[Orca]] has deep Claude Code integration (usage, account hot-swap, hooks), launches it with `--dangerously-skip-permissions` by default, can launch agent teams with native panes per teammate, and runs its bots on the user's own Claude Code or Codex ([[2026-11-30 Orca Repo]]).
- The LLM Wiki gist is an "idea file" meant to be pasted into an agent such as Claude Code or Codex ([[2026-11-28 LLM Wiki Pattern]]).

## Relationships

- Made by [[Anthropic]]; shares its agent loop with the [[Claude Agent SDK]] (Inference from the shared telemetry and compaction notes).
- Peers and alternatives: [[Codex]], [[Cursor]], [[OpenCode]]. [[Orca]] and [[Warp Factories]] run it as one harness among several.
- Hosts skill packs: [[pstack]], [[Matt Pocock Skills]], [[Addy Osmani Agent Skills]], [[OpenSpec]].
- Concepts it illustrates: [[Agent Instruction Files]], [[Context Compaction]], [[Ralph Loop]], [[Agent Sandboxing]], [[Agent Permissions]], [[Deterministic Agent Guardrails]], [[Orchestration Engineering]], [[Skill Evals]], [[Inner Loop and Outer Loop]].
- [[Stanislav Zmiev]] says a naive, concise prompt into Claude Code with Opus 5.5 beats every AI factory, and cites a DeepSWE result where near-bare mini-swe-agent did as well as or better than Claude Code and Codex CLI ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- Parallel subagents: Cognition (June 2025) says Claude Code never runs subtasks in parallel ([[2025-06-12 Don't Build Multi-Agents]]), while 2026 sources describe parallel fan-out, agent teams and dynamic workflows with hundreds of subagents ([[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-30 Orchestration Engineering Research]]). Inference: the 2025 claim describes an older version.
- The subagent limit ("Subagents cannot spawn other subagents") and dynamic workflows with "tens to hundreds of parallel subagents" can both hold if the workflow script, not a subagent, spawns the agents (Inference) ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Orchestration Engineering Research]]).
- Skill routing changed between CLI versions in ways that broke a trigger eval; whether this was a deliberate change is not stated ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
