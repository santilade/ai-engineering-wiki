---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/kitchen-repo/docs/harnesses]]", "[[raw/software-factories/kitchen-repo/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Kitchen Project]]", "[[OpenCode]]", "[[Honcho]]", "[[Claude Code]]", "[[Michelin Kitchen]]", "[[Deterministic Agent Guardrails]]", "[[Retrospective Loop]]", "[[Factory Project]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[Harness Engineering]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[Pathfinder]]", "[[Agent Gateway]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Pydantic AI]]"]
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
- Kitchen POC levels (as of 2026-11-28): kitchen, project and local agent. Each level extends the one above, and a lesson that is good for all climbs a level; the retro routes a lesson about a kitchen skill, CLI or guard to the kitchen repository by MR, kept in an agent-owned wrapper skill until then, and the person decides ([[2026-11-28 Kitchen Repo Docs Snapshot#Purpose and Stages]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Memory Stores]]). As planned in the operating model, Hermes's own learning and Honcho stay in the personal tier ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Kitchen POC profile (as of 2026-11-28): kitchen runs in its own Hermes profile (`hermes -p kitchen`, with its own config, `.env`, memory and a keep list of bundled skills) and an `opencode-kitchen` launcher with its own config folder, both set up by `kitchen setup` ([[2026-11-28 Kitchen Repo Docs Snapshot#Harnesses]]). See [[Harness Engineering]].
- POC lesson (kitchen, 2026-10-25): headless `hermes -z` likely auto-approves guard asks, so the kitchen guard turns every ask into a block in one-shot runs and for guarded roles, and workers make no outward writes; in-session sub-agents reach the guard with the coordinator's role, profile and cwd ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-8 Implementation Loop]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- The kitchen pathfinder map renders as a graph in a Hermes TUI pane and in an OpenCode sidebar plugin, and shows only in a session that works on a map (as of 2026-11-28) ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). See [[Pathfinder]].
- Kitchen POC wrapper skills (as of 2026-11-28): the guard blocks agent writes to kitchen core, and the agent keeps what it learns in its own wrapper skill ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).
- Factory POC (as of 2026-11-22): chat memory across threads "as Hermes with Honcho does it" (a rules memory of at most 600 lines, Honcho for session memory, chat skills that keep and query both) is out of scope for the first version, and the memory text must go into the history, not the system prompt ([[2026-11-22 Factory Project Docs Snapshot#Dashboard and chat]]).
- In the vault owner's POC work (2026-10-24 to 2026-11-27), [[Claude Code]] does not call Jira or Confluence itself; it asks Hermes (kitchen profile, headless one-shot run) to read them, and writes only when the vault owner authorizes each write (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Reads Jira Through Hermes]]). See [[Agent Gateway]].

## Relationships

- Runs the [[Kitchen Project]]; peer harness [[OpenCode]]; [[Claude Code]] is not a kitchen target (a kitchen POC choice as of 2026-10-16) ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).
- Uses [[Honcho]] for personal memory.

## Open Questions

- The operating model asks whether the Coordinator workspace on the Hermes host is backed up ([[2026-10-16 AI Kitchen Operating Model#Open Questions]]).
- The vault owner's later Stage 3 factory design (2026-11-14) names OpenCode and [[Pydantic AI]] as the factory POC's first harnesses and does not mention Hermes ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]). Inference: Hermes belongs to the local Stage 2 kitchen, not to the cloud factory.
