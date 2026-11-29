---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]"]
related: ["[[Cursor]]", "[[OpenCode]]", "[[Warp]]", "[[Warp Factories]]", "[[TypeSafe AI]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[Addy Osmani Agent Skills]]", "[[Kitchen Project]]", "[[Agent Skills]]", "[[Agent Orchestration Patterns]]", "[[Skill Evals]]", "[[Assistance vs Automation]]", "[[Software Factory]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[Harness Engineering]]", "[[Hermes]]", "[[Matt Pocock]]", "[[2026-11-28 Past Session Evidence]]", "[[Retrospective Loop]]", "[[Agent Gateway]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool, coding-agent]
aliases: []
---
Anthropic's agentic coding CLI. In these sources it is the main host for two of the three big skill packs, a second harness for [[pstack]], and the standard example of the "interactive prompting" that cloud software factories aim to replace ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]], [[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]], [[2026-11-26 pstack Repo#Claude Code adapter]], [[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]).

## Details

### As a skill-pack host

- [[Matt Pocock Skills]]: primary harness; shipped as a Claude Code plugin in `claude-plugins-official` (accepted 2026-08-05) ([[2026-11-27 Matt Pocock Skills Repo#Structure and invocation]]).
- [[Addy Osmani Agent Skills]]: main host, as a marketplace plugin with `.claude/commands/`, `.claude-plugin/` and hooks; uses subagents, Agent Teams and `claude plugin eval` ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]], [[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- [[pstack]]: a second harness. It installs from the cursor/plugins marketplace as `pstack@cursor-plugins`; auto-update is off by default for third-party marketplaces ([[2026-11-26 pstack Repo#Install and model roles]]).

### Behaviour the packs document

- Subagents cannot spawn subagents and teams cannot nest; plugin agents silently ignore the `hooks`, `mcpServers` and `permissionMode` frontmatter fields ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Orchestration patterns]]).
- For research isolation, use the built-in `Explore` subagent; parallel fan-out needs several Agent calls in one turn ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Orchestration patterns]]). See [[Agent Orchestration Patterns]].
- pstack's adapter maps Task to Agent, AskQuestion to AskUserQuestion, readonly to Explore and cloud to an isolation worktree. The Skill tool refuses most pstack skills, so the agent reads SKILL.md directly; plugin commands get a `pstack:` prefix ([[2026-11-26 pstack Repo#Claude Code adapter]]).
- pstack's model rule lives at `~/.claude/rules/pstack-models.md`, which Claude Code loads into every session; non-Claude model slugs are omitted ([[2026-11-26 pstack Repo#Claude Code adapter]]).
- Gaps compared with [[Cursor]]: no Cursor Automations, Bugbot, cloud agents or built-in PR tool, so pstack skips steps that need them ([[2026-11-26 pstack Repo#Claude Code adapter]]).
- Skill paths and frontmatter fields, and Routines (minimum interval 1 hour), are compared with other harnesses in the workbook ([[2026-10-13 Modern AI Engineering Workbook#Building your own]], [[2026-10-13 Modern AI Engineering Workbook#Loops and review]]). The workbook lists Claude Code Routines among outer-loop triggers ([[2026-10-13 Modern AI Engineering Workbook#Loops and review]]).
- Osmani's eval numbers depend on the Claude Code CLI version (2.1.269 to 2.1.319) ([[2026-11-23 Addy Osmani Agent Skills Repo#Open Questions]]). See [[Skill Evals]].

### As an example of interactive prompting

- [[Warp]] names it as the typical interactive tool companies put on engineers' laptops, the stage before automated development ([[2026-11-28 Warp Cloud Software Factories Talk#From Interactive Prompting to Automated Development]]). For an individual, Warp says a subscription like this fits better than a factory platform ([[2026-11-28 Warp Cloud Software Factories Talk#Speaker and Company]]).
- It is also a supported harness inside [[Warp Factories]] multi-agent orchestration, next to Warp and Codex ([[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- [[TypeSafe AI]]'s talk lists coding agents / Claude Code among "too good to be true" human-in-the-loop assistance tasks ([[2026-11-28 TypeSafe AI Jev Talk#The Jagged AI Problem]]). See [[Assistance vs Automation]].

### In the vault owner's work

- The [[Kitchen Project]] POC did not target Claude Code (as of 2026-10-16) and wrote nothing for it; it supported [[Hermes]] and [[OpenCode]] instead ([[2026-10-16 AI Kitchen Operating Model#Decisions]]).
- Since 2026-11-03 the vault owner uses a Claude Code skill to review [[Hermes]] kitchen sessions and route each lesson to a layer (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Skill Reviews Hermes Sessions]]).
- In the vault owner's POC work (2026-10-26 to 2026-11-20), Claude Code acts as a supervisor: it reviews Hermes kitchen sessions on request and sends subagents to make the fixes, instead of running kitchen's loops (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code as Supervisor]]).
- Claude Code does not call Jira or Confluence itself; it asks Hermes (kitchen profile, headless one-shot run) to read them, and writes only when the vault owner authorizes each write (2026-10-24 to 2026-11-27) (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Claude Code Reads Jira Through Hermes]]).

## Relationships

- Made by Anthropic; the comparison video names it as Anthropic's product ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Entities]]).
- Peer harnesses in these sources: [[Cursor]], [[OpenCode]], Codex.
