---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]"]
related: ["[[Claude Code]]", "[[Codex]]", "[[Cursor]]", "[[Orca]]", "[[Agent Skills]]", "[[Addy Osmani Agent Skills]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Romain Huet]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-05-12 Give Your Agent a Computer]]", "[[Vercel]]", "[[2026-06-26 Turn 10994 Notes Into Memory]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness, self-hosting, tools]
aliases: []
---

OpenCode is an open-source coding agent harness. The wiki's sources cover it only as a host for agent skills and as an agent that [[Orca]] can run ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-11-30 Orca Repo]]).

## Details

- Reads skills from `.opencode/skills/`, `.claude/skills` and `.agents/skills`. Extra fields: `metadata.opencode/slash`, `metadata.opencode/autoinvoke`, and `permission.skill`. Skills are listed in an `<available_skills>` block inside a tool ([[2026-10-13 Modern AI Engineering Workbook]]). See [[Agent Skills]].
- [[Addy Osmani Agent Skills]] has a native install path for OpenCode, and its root `AGENTS.md` carries an OpenCode execution model: "If a task matches a skill, you MUST invoke it", check skills on "even 1% chance", plus an intent-to-skill map ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Orca]] supports OpenCode with auto-setup and status, and tracks OpenCode Go usage; Orca's docs list OpenCode next to Claude and Codex as a subscription users bring ([[2026-11-30 Orca Repo]]).
- [[Romain Huet]] ([[OpenAI]], July 2026): the OpenCode team read the open-source Codex harness as a reference implementation, reused parts and made different choices elsewhere, for example how Codex does sign in with ChatGPT; Codex subscriptions now work in OpenCode ([[2026-07-09 The Golden Age of AI Engineering]]).
- [[Kyle Mistele]] (July 2026): the OpenCode team wrote a terminal renderer in a fraction of the 6 months [[Claude Code]] took to fix its flicker ([[2026-07-25 Loop Engineering from First Principles]]).
- [[Daksh Gupta]] ([[Greptile]], October 2026) recommends OpenCode or Pi as the harness for a home-built review agent, because both are open source and model independent, which model inversion needs ([[2026-10-26 How to Build an AI Code Review Agent]]).
- [[WorkOS]]'s factory infrastructure Horizon uses an OpenCode runtime in Cloudflare Containers (July 2026) ([[2026-09-27 No That's Not a Software Factory]]).
- [[Revolut]] names OpenCode among the harnesses that work with its self-hosted GLM endpoints (OpenAI-compatible, Responses API) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- Built on [[Vercel]]'s AI SDK (Nico Albanese, April 2026) ([[2026-05-12 Give Your Agent a Computer]]).

- Agent configurations as research labs: Hugging Face's AutoLab runs as an OpenCode agent configuration with planner, reviewer and worker subagents selectable in the UI (2026) ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]).
- ACP built in: OpenCode ships an [[Agent Client Protocol]] mode in its CLI, so editors such as [[Zed]] can drive it directly (Zed slide, April 2026) ([[2026-07-08 Building an ACP-Compatible Agent Live]]).

## Relationships

- Peer of [[Claude Code]], [[Codex]] and [[Cursor]]; reads the shared `.claude/skills` and `.agents/skills` folders, so skill packs written for those tools also load in OpenCode (Inference).
- [[Dex Horthy]] names OpenCode and pi as minimal harnesses that a team can customize, as the "build" option against bought frontier harnesses ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Open Questions

- Whether OpenCode supports slash commands: the workbook names a `metadata.opencode/slash` skill field ([[2026-10-13 Modern AI Engineering Workbook]]), while the agent-skills `AGENTS.md` says "OpenCode does not support slash commands like `/spec` or `/plan`" and routes OpenCode to skills through an intent map instead ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Inference: the two may describe different versions, or slash invocation of skills rather than commands.
