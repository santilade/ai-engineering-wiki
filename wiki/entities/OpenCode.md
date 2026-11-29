---
type: entity
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/factory-repo/docs/build-spec]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Hermes]]", "[[Kitchen Project]]", "[[Factory Project]]", "[[Claude Code]]", "[[Cursor]]", "[[Addy Osmani Agent Skills]]", "[[Anti-Rationalization Tables]]", "[[Agent Skills]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Harness Engineering]]", "[[Michelin Kitchen]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[ai-code-review]]", "[[Pathfinder]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, agent-harness, coding-agent]
aliases: [opencode]
---
Terminal coding agent (TUI) that runs through the whole arc of the vault owner's work: the generic tool teams got before the factory, the second harness of the [[Kitchen Project]] POC, and the planned first coding harness of the [[Factory Project]] POC ([[2026-11-25 Software Factory Deck#Background (slide 2)]], [[2026-10-16 AI Kitchen Operating Model#Summary]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).

## Details

### In the vault owner's work

- Before the factory: tools changed each month, so the team did not fix one method and gave teams generic OpenCode, a flexible TUI ([[2026-11-25 Software Factory Deck#Background (slide 2)]]).
- Kitchen POC (as of 2026-10-16): the second supported harness next to [[Hermes]]; guards run through a small plugin that calls `kitchen-guard`, and workers run via `opencode run` ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]], [[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]). Its harness home is `~/.config/opencode` ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).
- Factory POC: the Stage 3 design (2026-11-14) proposed OpenCode (coding harness) and [[Pydantic AI]] as the first two harnesses behind a common adapter ([[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]). The repo snapshot (2026-11-22) shows it planned but not built: only the Pydantic AI adapter exists, and the OpenCode harness is out of scope for the first version ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]], [[2026-11-22 Factory Project Docs Snapshot#Out of scope for the first version]]).

- Factory POC chat (as of 2026-11-19): the factory POC keeps its own React chat instead of OpenCode web, and copies ideas from OpenCode a few times a year, because OpenCode's updates mostly target coding and the value is in the factory parts ([[2026-11-28 Confirmed Past Session Conclusions#Own React Chat Not Open WebUI]]).
- ai-code-review (as of 2026-11-20) runs its reviewers as typed pydantic-ai agents that record each run's stop status, and its runtime image has no node and no opencode ([[2026-11-20 AI Code Review Repo Docs Snapshot#Reviewer Runs]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#CI Integration]]). See [[Harness Engineering]].
- The kitchen POC (as of 2026-11-28) sets up an `opencode-kitchen` launcher with its own config folder, and the pathfinder map shows in an OpenCode sidebar plugin ([[2026-11-28 Kitchen Repo Docs Snapshot#Harnesses]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]).

### As a skill host

- Reads skills from `.opencode/skills/`, `.claude/skills` and `.agents/skills`; the workbook compares its skill paths with Claude Code, Cursor and Codex ([[2026-10-13 Modern AI Engineering Workbook#Building your own]]).
- [[Addy Osmani Agent Skills]] supports it. OpenCode has no slash commands, so an AGENTS.md maps intent to skills ("If a task matches a skill, you MUST invoke it") and lists thoughts to ignore, such as "This is too small for a skill" ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]]). See [[Anti-Rationalization Tables]].

## Relationships

- Peer of [[Hermes]] in the kitchen and of Pydantic AI in the factory; peer harnesses elsewhere: [[Claude Code]], [[Cursor]], Codex.

## Open Questions

- Status differs by document: the Stage 3 design calls it the first factory harness, while the repo snapshot leaves it unbuilt. Inference: a design-versus-build gap, not a contradiction.
