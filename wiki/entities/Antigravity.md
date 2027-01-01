---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]"]
related: ["[[Gemini]]", "[[Philipp Schmid]]", "[[2026-09-14 Agents Without Code]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Harness Engineering]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Context Compaction]]", "[[Claude Agent SDK]]", "[[Responses API]]", "[[Bash Is All You Need]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, coding-agents, google-deepmind, product]
aliases: [Antigravity IDE, Antigravity Agent, Antigravity Remote Agent, Google Antigravity]
---

Google's agent harness. It powers the Antigravity IDE, a coding agent, and since Google I/O 2026 a general-purpose remote agent on the Gemini API that runs in a hosted Linux sandbox and is configured with files ([[2026-09-14 Agents Without Code]]).

## Details

- [[Philipp Schmid]] tests skills across Antigravity, Claude Code, Cursor and Codex ([[2026-07-14 Don't Ship Skills Without Evals]]); Antigravity Agent is on his list of Gemini launches from May to November 2026 ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Remote agent (slide "Antigravity as a Remote Agent", July 2026): "same harness that powers the Antigravity IDE", a toolset for code execution, filesystem and web search, a managed and isolated Linux sandbox, and "one API call with no orchestration or plumbing to build", called as `client.interactions.create(agent="antigravity-preview-05-2026", input=..., environment="remote")` through the Interactions API. Same harness, not the same agent: the IDE agent codes, the API agent is general-purpose with its own system instruction and tools such as Google Search ([[2026-09-14 Agents Without Code]]).
- Environments: sources (a GitHub repository, a GCS bucket, inline files) are loaded into the sandbox; `AGENTS.md` and skills from the environment are loaded for the model; a network allowlist names reachable domains, and a proxy injects credentials per domain (for example a Bearer token for `api.github.com`) so "the agent never really sees your credential". Unrestricted network access is the default ([[2026-09-14 Agents Without Code]]). See [[Agent Sandboxing]], [[Agent Permissions]].
- Saved agents: `client.agents.create(id=..., base_agent=..., system_instruction=..., base_environment=...)` stores a configuration that is then called by ID, like a model ([[2026-09-14 Agents Without Code]]).
- Server side: the execution loop, tool routing, conversation and session state (multi-turn through the previous interaction ID) and context compaction ([[2026-09-14 Agents Without Code]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-08-26.jpg]]
- Antigravity 2.0 (Kevin Hou, World's Fair, June 2026): launched November 2025; at Google I/O 2026 the agent manager was split from the IDE ("the IDE is to the agent manager what the debugger was to the IDE"). 2026 primitives: dynamic subagents led by Gemini 3.5 Flash via `/teamwork` (public preview), sidecars (a plugin protocol for long-lived listeners: webhooks, cron, SMS, PRs; scheduled tasks run on it) and [[Generative UI]] at almost 900 tokens a second. Hero run: an OS kernel that runs Doom, 93 subagents, 12 hours, 15K+ requests, 2.6B tokens, under $1K (vendor-reported) ([[2026-09-27 Get Out of the Model's Way]]).

## Relationships

- Made by Google DeepMind and served through the [[Gemini]] API ([[2026-09-14 Agents Without Code]]).
- Inference: the hosted loop, server-side state and compaction parallel [[OpenAI]]'s [[Responses API]], and a harness offered as a library ([[Claude Agent SDK]]) is the self-hosted counterpart; no source compares them.
- See also: [[Bash Is All You Need]].

## Open Questions

- Default open egress versus deny-by-default sandboxes; see [[2026-09-14 Agents Without Code#Open Questions]] and [[Agent Sandboxing#Open Questions]].
