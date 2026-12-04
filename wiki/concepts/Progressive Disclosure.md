---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/SNAPSHOT]]"]
related: ["[[Context Engineering]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Tool Search]]", "[[Code Mode]]", "[[Memory Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Context Rot]]", "[[Cursor]]", "[[Claude Code]]", "[[Orca]]", "[[Addy Osmani]]", "[[Matt Pocock]]", "[[OpenAI]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Orca Repo]]", "[[Addy Osmani Agent Skills]]", "[[LLM Wiki]]", "[[Tool Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Just-in-Time Context, Just-in-Time Retrieval, Dynamic Context Discovery]
---

Giving an agent a small entry point (names, short descriptions, a table of contents, file paths) and letting it load the full content of a tool, skill or document only when the task needs it ([[2025-09-29 Effective Context Engineering for AI Agents]]; [[2026-11-30 Tool Engineering Research]]). It became the default way coding agents load skills, tools and instruction files in 2025-2026 ([[2026-11-30 Context Engineering Research]]).

## Explanation

- Anthropic: agents that navigate with metadata (folder hierarchy, file names, timestamps) achieve progressive disclosure and keep only what they need in working memory. Just-in-time loading keeps identifiers (paths, queries, links) and loads data with tools at runtime; it is slower and needs good tools, so [[Claude Code]] uses a hybrid: CLAUDE.md up front, glob and grep later ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Agent Skills]] use three levels: metadata (about 100 tokens per skill, always loaded), the `SKILL.md` body (under 5,000 tokens recommended, loaded on activation) and resources (loaded only when needed). The specification also says to keep `SKILL.md` under 500 lines and file references one level deep ([[2026-11-30 Tool Engineering Research]]).
- [[Cursor]] (Jediah Katz, 2026-01-06) calls it "dynamic context discovery": "we've found success by providing fewer details up front" ([[2026-11-30 Context Engineering Research]]).

## Examples

- Skills: only a skill's name and description sit in context; the body and scripts load when needed ([[2026-11-30 Prompt Engineering Research]]). [[Addy Osmani]] lists progressive disclosure as one of seven skill-writing principles: "More context isn't always better" ([[2026-11-18 Agent Skills Philosophies and Tips]]; [[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Tools: tool search with `defer_loading` keeps the 3-5 most used tools loaded and the rest searchable. Cursor syncs MCP tool descriptions to a folder so only names load; on-demand MCP tool loading cut total agent tokens by 46.9% in runs that called an MCP tool (an A/B test with high variance) ([[2026-11-30 Context Engineering Research]]).
- Instruction files: [[OpenAI]] replaced "one big AGENTS.md" with a ~100-line AGENTS.md that works as a table of contents into a structured `docs/` folder: "give Codex a map, not a 1,000-page instruction manual" ([[2026-02-11 OpenAI Harness Engineering]]). [[Orca]]'s AGENTS.md routes agents to topic files only when relevant ([[2026-11-30 Orca Repo]]).
- Memory: Claude Code loads only the first 200 lines or 25 KB of `MEMORY.md`, and the advice is to push detail down into linked files ([[2026-11-30 Memory Engineering Research]]).
- [[Matt Pocock]]'s information hierarchy runs from in-file step to in-file reference to disclosed reference behind a context pointer. Progressive disclosure protects the hierarchy: inline what every branch needs, disclose what only some branches reach. Sprawl is the failure mode ([[2026-11-27 Matt Pocock Skills Repository]]).

## Related Ideas

- [[Tool Search]] is progressive disclosure applied to tool definitions ([[2026-11-30 Context Engineering Research]]). [[Code Mode]] works on the data side: MCP servers are exposed as code files, and the agent writes code that filters data before it reaches the model ([[2026-11-30 Context Engineering Research]]). Inference: tool search defers definitions, code mode defers results.
- [[Retrieval-Augmented Generation]]: embedding retrieval before inference is being joined by just-in-time retrieval through tools ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Context Engineering]] and [[Context Rot]]: loading less up front keeps the window short ([[2026-11-30 Context Engineering Research]]).
- [[Agent Instruction Files]]: the pointer-style instruction file is the progressive-disclosure form of the rules file ([[2026-02-11 OpenAI Harness Engineering]]).
