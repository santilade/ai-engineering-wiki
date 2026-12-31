---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]", "[[raw/software-factories/ai-engineer/2026-09-27-orchestras-not-factories-how-the-fastest-builders-work-charl]]"]
related: ["[[2026-10-06 Cooking with Codex]]", "[[Gabriel Chua]]", "[[OpenAI]]", "[[Codex]]", "[[Orchestration Engineering]]", "[[Definition of Done]]", "[[Deterministic Agent Guardrails]]", "[[Loop Engineering]]", "[[Software Factory]]", "[[Computer Use]]", "[[Jason Liu]]", "[[Obsidian]]", "[[2026-09-27 Orchestras Not Factories]]", "[[Charlie Holtz]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Agent Instruction Files]]", "[[Agent Permissions]]", "[[Agent Skills]]", "[[Human-in-the-Loop]]", "[[Long-Running Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, openai]
aliases: [Charlie R Guo, charlierguo]
---

Charlie Guo is on the developer experience team at [[OpenAI]] and co-presented the "Cooking with Codex" workshop at AI Engineer World's Fair (June 2026) with [[Gabriel Chua]]. In this wiki he is the source for when to use subagents versus visible threads in [[Codex]], for treating `/goal` as a genie that needs verifiable criteria, and for the closing questions that run from "have I tried asking Codex?" to "how do I build the machine that builds the machine?" ([[2026-10-06 Cooking with Codex]]).

## Details

- Links from the talk description: x.com/charlierguo, linkedin.com/in/charlierguo, ignorance.ai ([[2026-10-06 Cooking with Codex]]).
- Positions he argues (June 2026) ([[2026-10-06 Cooking with Codex]]):
  - Use subagents when the delegated work only needs to be visible to the model, and thread-to-thread handoff when it needs to be visible to you; his game project ran a creative director thread that other threads had to get sign-off from, set in `AGENTS.md`. See [[Orchestration Engineering]].
  - Goal criteria should be as verifiable as possible; otherwise `/goal` turns into a "monkey's paw". See [[Definition of Done]].
  - Hooks add deterministic checks at set points, beyond what `AGENTS.md` instructions can do; "give the model as many boundaries as ... you can and let it fill in the lines". See [[Deterministic Agent Guardrails]].
  - In-thread heartbeat automations are "the more powerful one these days"; his own keeps an [[Obsidian]] vault of daily and workstream notes current from Slack, email and Linear. See [[Loop Engineering]].
  - Dictation and Appshots are underused; he no longer copies from Slack.
  - The goal is moving from individual requests to loops, from one agent to many, and to a [[Software Factory]], keeping humans in the loop only "where they need to be".
- He is listed as speaking on voice agents later at the same conference ([[2026-10-06 Cooking with Codex]]).

## Relationships

- Co-presenter: [[Gabriel Chua]]; colleague of [[Jason Liu]], whose next-day workshop covers the same app ([[2026-07-24 Setting Yourself Up for Success]]).
- Works on [[Codex]] developer experience at [[OpenAI]] ([[2026-10-06 Cooking with Codex]]).
- Not the same person as [[Charlie Holtz]] ([[Conductor]]), who spoke at the same conference and rejects the factory framing that Guo's closing slide ("the machine that builds the machine") embraces ([[2026-09-27 Orchestras Not Factories]]; [[2026-10-06 Cooking with Codex]]).
- See also: [[Agent Instruction Files]], [[Agent Permissions]], [[Agent Skills]], [[Human-in-the-Loop]], [[Long-Running Agents]].
