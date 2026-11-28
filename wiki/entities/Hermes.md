---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Kitchen Project]]", "[[OpenCode]]", "[[Honcho]]", "[[Claude Code]]", "[[Michelin Kitchen]]", "[[Deterministic Agent Guardrails]]", "[[Retrospective Loop]]", "[[Factory Project]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Harness Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, agent-harness]
aliases: [Hermes agent, hermes]
---
Agent harness that the vault owner's [[Kitchen Project]] (AI Kitchen) proof of concept (POC) runs on (as of 2026-10-16); the POC plan treats it as a replaceable piece, with [[OpenCode]] as the second supported harness ([[2026-10-16 AI Kitchen Operating Model#Summary]]).

## Details

- Features the kitchen POC plans to use (as of 2026-10-16): persistent sessions and a messaging gateway, `hermes -z` headless runs, a kanban board (worktree per card, `--max-runtime`, failure limit, idempotency key, `--model`, `hermes pause`), cron with `--no-agent` and `--monitor-script`, `hermes send`, [[Honcho]] memory, and agent-created skills under a curator ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- "Hermes is not a role; it is where roles run" ([[2026-10-16 AI Kitchen Operating Model#Roles]]).
- Runtimes: a headless worker is a Hermes run with no human, a fresh context and its own worktree; the persistent session is the person's chat with memory ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- In the POC plan, personal-flow jobs (Dispatcher, Loop runner, Transcript miner) run on the Hermes host, while team jobs run as GitLab scheduled pipelines ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]). The plan makes the weekly Transcript miner a Hermes cron job ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]). See [[Retrospective Loop]].
- In the plan, workers sit behind one interface with pluggable backends: plain subprocess first, Hermes kanban at scale, `opencode run` ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- The POC plan uses Honcho memory for the personal tier only ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- The harness home (`~/.hermes`, plus `~/.config/kitchen`) is the "chef" tier: config, SOUL.md, model routing, memory, personal skills, personal guard rules ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]). See [[Michelin Kitchen]].
- Kept replaceable in the POC plan: skills are plain SKILL.md, guards are served by one `kitchen-guard` executable to every harness, and skills call CLIs by name ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Kitchen POC memory stores (as of 2026-11-03): Hermes is the only writer of the [[Honcho]] inbox; project files hold codebase facts, MEMORY.md machine facts and USER.md the person's ways of working ([[2026-11-28 Confirmed Past Session Conclusions#Memory Store Roles]]).
- Kitchen POC board (as of 2026-10-25): research found no board in the Hermes TUI, so the kitchen POC got a read-only `/board` Hermes overlay over all plans and worktrees, with `implement status` as the text view ([[2026-11-28 Confirmed Past Session Conclusions#Read-only Board Overlay]]).

## Relationships

- Runs the [[Kitchen Project]]; peer harness [[OpenCode]]; [[Claude Code]] is not a kitchen target (a kitchen POC choice as of 2026-10-16) ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).
- Uses [[Honcho]] for personal memory.

## Open Questions

- The operating model asks whether the Coordinator workspace on the Hermes host is backed up ([[2026-10-16 AI Kitchen Operating Model#Open Questions]]).
- The vault owner's later Stage 3 factory design (2026-11-14) names OpenCode and Pydantic AI as the factory POC's first harnesses and does not mention Hermes ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]). Inference: Hermes belongs to the local Stage 2 kitchen, not to the cloud factory.
