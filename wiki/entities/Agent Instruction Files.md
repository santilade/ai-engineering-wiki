---
type: entity
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/llm-wiki-pattern-notes]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]"]
related: ["[[Prompt Engineering]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Progressive Disclosure]]", "[[Agent Skills]]", "[[Agentic AI Foundation]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Harness Engineering]]", "[[Ralph Loop]]", "[[Ubiquitous Language]]", "[[LLM Wiki]]", "[[Claude Code]]", "[[Codex]]", "[[OpenAI]]", "[[Mitchell Hashimoto]]", "[[Geoffrey Huntley]]", "[[poteto]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[Orca]]", "[[Context Rot]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[Model Context Protocol]]", "[[Shopify River]]", "[[Cursor]]", "[[Trust Ladder]]", "[[Factory as Code]]", "[[Retrospective Loop]]", "[[2025-09-05 Using Linters to Direct Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [AGENTS.md, CLAUDE.md, AGENT.md, Rules Files, AGENTS.md Standard]
---

Repository files that a coding agent loads at the start of every session to learn how to build, test and behave in a project: AGENTS.md, CLAUDE.md, AGENT.md, and Cursor or Windsurf rules files ([[2025-07-02 LangChain Context Engineering for Agents]]; [[2025-09-29 Effective Context Engineering for AI Agents]]). AGENTS.md, created by OpenAI in August 2025, is now a founding project of the [[Agentic AI Foundation]] ([[2026-11-30 Tool Engineering Research]]). Most sources say these files should stay short and work as maps, not manuals ([[2026-02-11 OpenAI Harness Engineering]]; [[2026-11-30 Prompt Engineering Research]]).

## Details

- AGENTS.md was created by [[OpenAI]] in August 2025 and is reported in over 60,000 open-source projects (vendor-reported) ([[2026-11-30 Tool Engineering Research]]; [[2026-11-30 Prompt Engineering Research]]).
- On 2025-12-09 the Linux Foundation formed the Agentic AI Foundation with three founding projects: Anthropic's MCP, OpenAI's AGENTS.md and Block's goose ([[2026-11-30 Tool Engineering Research]]).
- [[Claude Code]] puts CLAUDE.md into context up front ([[2025-09-29 Effective Context Engineering for AI Agents]]) and reads AGENTS.md when no CLAUDE.md exists ([[2026-11-30 Prompt Engineering Research]]).
- LangChain counts CLAUDE.md and Cursor or Windsurf rules as procedural memory that code agents always load ([[2025-07-02 LangChain Context Engineering for Agents]]).
- The research notes count these files as persistent prompts ([[2026-11-30 Prompt Engineering Research]]) and as the carrier for agent memory, since no memory-specific standard exists ([[2026-11-30 Memory Engineering Research]]).
- Size: Claude Code docs target under 200 lines per CLAUDE.md, because "longer files consume more context and reduce adherence"; narrow rules go into path-scoped rule files ([[2026-11-30 Prompt Engineering Research]]).

## Examples

- [[OpenAI]]'s harness team: "one big AGENTS.md" failed because it crowds out context, makes everything important so nothing is, rots, and is hard to verify. A ~100-line AGENTS.md now works as a table of contents into a structured `docs/` directory ([[2026-02-11 OpenAI Harness Engineering]]).
- [[Mitchell Hashimoto]] adds a line to AGENTS.md for each simple repeated error (wrong commands, wrong APIs), which in Ghostty almost completely resolved them, and pairs each new script with an AGENTS.md mention so the agent knows it exists ([[2026-02-05 My AI Adoption Journey]]).
- [[Geoffrey Huntley]]: AGENT.md is the heart of the [[Ralph Loop]]. It says how to build and run the project, and Ralph updates it with what it learns ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- [[Orca]]'s AGENTS.md sets one gate (`pnpm check:changed`, run once when done, never `--no-verify`) and routes agents to topic files only when relevant. Orca leaves a repo's own CLAUDE.md and AGENTS.md alone ("they belong to the agent") ([[2026-11-30 Orca Repo]]).
- [[Addy Osmani]]'s skills repo has root AGENTS.md and CLAUDE.md files for agents working on that repo only, with an instruction to invoke a matching skill "even 1% chance" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Matt Pocock]]'s `setup-matt-pocock-skills` writes an `## Agent skills` block into CLAUDE.md or AGENTS.md, and the `writing-for-agents` reference covers AGENTS.md and CLAUDE.md as agent-facing documents ([[2026-11-27 Matt Pocock Skills Repository]]).
- Ontology: a [[Ubiquitous Language]] glossary can live in CLAUDE.md, AGENTS.md or a CONTEXT.md file ([[2026-11-30 Ontology Engineering Research]]).
- In the [[LLM Wiki]] pattern, the schema layer is a CLAUDE.md or AGENTS.md that defines the wiki's structure and workflows ([[2026-11-28 LLM Wiki Pattern]]).
- Factory: AGENTS.md holds the "why" and examples and maps each guideline to a lint rule ID; prose alone fails by ambiguity and gives no guarantee ([[2025-09-05 Using Linters to Direct Agents]]).

## Relationships

- Prose last: [[poteto]]'s inverse pyramid puts code, lint rules, types and tests first, verification next, and rules, skills and AGENTS.md last. "Whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- The workbook agrees: facts in CLAUDE.md (under 200 lines), procedures in skills, must-never-happen guardrails in hooks or permissions. Pocock's `retro` uses CLAUDE.md or AGENTS.md sparingly, mostly for navigation pointers ([[2026-10-13 Modern AI Engineering Workbook]]).
- Claude Code docs: "If something has to happen every time, make it a hook, a deny rule, or a managed setting. CLAUDE.md is for guidelines" ([[2026-11-30 Validation Engineering Research]]).
- Pocock in a talk: models are strong enough that pruning AGENTS.md and skills is often better than adding more ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Progressive Disclosure]] is how a short instruction file reaches deeper docs ([[2026-02-11 OpenAI Harness Engineering]]). [[Agent Skills]] are the on-demand counterpart to the always-loaded file ([[2026-11-30 Prompt Engineering Research]]).

## Open Questions

- Hashimoto and Huntley grow the file with each lesson; OpenAI, poteto and Pocock push lessons out of the file into structure or keep it short. Inference: the sources agree on short files but disagree on whether repeated-error lines belong there or in a deterministic check ([[2026-02-05 My AI Adoption Journey]]; [[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Vendors say each model family needs its own prompt tuning, while AGENTS.md pushes one file for all agents ([[2026-11-30 Prompt Engineering Research]]).
