---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]"]
related: ["[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Research Plan Implement]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Worktree Isolation]]", "[[Agent Permissions]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Model Context Protocol]]", "[[OpenClaw]]", "[[Cursor]]", "[[Claude Code]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, vendor-talk, self-hosting]
aliases: [Kilo, Kilocode, kilo.ai, KiloClaw]
---

Kilo Code (kilo.ai) is a coding agent that runs in the IDE (VS Code, JetBrains) and also as a CLI, cloud agents and a Slack bot. Most of this page comes from one vendor talk by its Developer Relations Engineer, Brendan O'Leary (April 2026) ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]); its inference-provider details come from a [[FriendliAI]] talk ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

## Details

- Modes are "same model, different instructions": Ask (questions and exploration; it "can't actually do anything. It can only chat", which "prevents overeager changes"), Architect (planning and design) and Code (file editing, "the workhorse"). O'Leary maps them onto the research, plan and implement phases ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Research Plan Implement]].
- Rules at three levels: global (all projects), workspace (project-specific context) and per mode ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Settings: agent behavior (modes, MCP servers, rules and workflows, skills), auto-approve (check-in frequency, read/write permissions, execution controls) and autocomplete, including chat autocomplete and experimental background editing. Advice on the slide: "Start with defaults, then tune as you learn" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Agent Permissions]].
- Context controls: `@file`, `@commit`, `@URL` and `@terminal` mentions; slash commands `/mode`, `/newtask` (fresh clean context) and `/condense` (compress a long context); add highlighted code to context from the editor's right-click menu ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Context Compaction]].
- The CLI's parallel mode runs the agent in a git worktree under `.kilocode/worktrees/` while the user keeps the main directory; the agent's work is reviewed as a separate PR ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). See [[Worktree Isolation]].
- Roadmap as of April 2026 (slide): expanded surfaces (VS Code, a re-architected JetBrains extension, a new CLI release, App Builder and Cloud Agents) and a focus on feature depth, interconnectedness and consistent agent experience. O'Leary also names a focus on [[OpenClaw]] and "KiloClaw", "a very safe way to use OpenClaw agents" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- On joining, O'Leary ruled that the Kilo website would never show "just prompt and a whole lot of code flying by" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Inference provider (vendor-reported by [[FriendliAI]], July 2026): Kilo Code tested several providers of open and closed models over a year. In a split test of GLM-5 against other third-party providers and direct Z.ai usage, FriendliAI was "consistently seven times faster with a significantly lower error rate", and it is now "a core component of the [Kilo] stack". FriendliAI calls Kilo "a hugely popular [agentic] AI coding tool serving millions of users" ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]). See [[Self-Hosted Inference#Agentic workloads]].
- FriendliAI's demo ran GLM-5.2 in Kilo Code to build a mobile game in 1m 47s ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

## Relationships

- The talk's slide puts Kilo Code beside [[Cursor]] and [[Claude Code]] as agents that "run locally in your IDE", over cloud models (Claude, GPT, Gemini) ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Brendan O'Leary: Developer Relations Engineer at Kilo Code, previously at GitLab "for many, many years" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

## Open Questions

- All features come from the vendor's own talk; none is checked against documentation or independent use.
- What KiloClaw is beyond "a very safe way to use OpenClaw agents" is not stated.
- The 7x split-test result is quoted by FriendliAI, not published by Kilo; the metric and workload are not given ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
