---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]"]
related: ["[[Agent Skills]]", "[[Skill Evals]]", "[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[Matt Pocock]]", "[[pstack]]", "[[OpenSpec]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Worktree Isolation]]", "[[Multi-Agent Systems]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[Spec Kit]]", "[[Anti-Rationalization Tables]]", "[[Retrospective Loop]]", "[[Skill Libraries Compared]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, coding-agents]
aliases: [obra/superpowers]
---

Skill pack and development method by Jesse Vincent (obra), built around one strict loop (brainstorm, plan, execute, review) and subagent-driven development ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The wiki has no primary snapshot of it; every claim below comes from other projects' descriptions.

## Details

- URL `https://github.com/obra/superpowers`; largely solo-authored by Jesse Vincent ([[2026-11-23 Addy Osmani Agent Skills Repo]]); origin post on blog.fsck.com, 9 Oct 2025 ([[2026-10-13 Modern AI Engineering Workbook]]).
- About 14 skills, deep on the inner build loop: TDD, debugging, planning, review, skill authoring ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Pipeline: Socratic brainstorming that writes a dated spec; plans written for "an enthusiastic junior engineer with poor taste and no context"; subagent-driven execution where a fresh subagent implements each task and a task reviewer checks spec compliance and code quality; a fix loop; a whole-branch review on the most capable model; git worktrees isolate parallel work ([[2026-11-23 Addy Osmani Agent Skills Repo]]). See [[Worktree Isolation]].
- Recent direction: consolidation to a single task reviewer for roughly twice the speed and half the tokens; its eval suite moved to a separate repo ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The `using-superpowers` router is injected by a `SessionStart` hook ([[2026-10-13 Modern AI Engineering Workbook]]).

### Skill-writing rules

- The writing-skills skill applies TDD to documentation: no skill ships without a failing test first (pressure-testing) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- RED-first rule: "If the control doesn't exhibit the failure, there is nothing to fix" ([[2026-10-13 Modern AI Engineering Workbook]]).
- Pressure scenarios for discipline skills: three or more pressures (time, sunk cost, authority), forced A/B/C choices, five or more repetitions ([[2026-10-13 Modern AI Engineering Workbook]]).
- Descriptions stay under 500 characters and never summarise the workflow, because an agent followed a description summary instead of the skill body; skills never `@`-link other skills ([[2026-10-13 Modern AI Engineering Workbook]]).
- Vincent mined 2,249 memory files and found "Only one or two needed real improvements"; the repo keeps a `CREATION-LOG.md` ([[2026-10-13 Modern AI Engineering Workbook]]).

## Relationships

- [[Addy Osmani Agent Skills]]' comparison: best for long, autonomous, reasoning-heavy work with few stops, and the most process-heavy of the three packs on small changes ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- Om Mishra's single-task experiment: Superpowers took longer to reach code (~12 vs ~8 minutes) and ran fewer validation passes (5 vs 7) than agent-skills, with more upfront architectural reasoning; Mishra still preferred it as a daily driver for evolving systems and exploratory work ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- agent-skills' behavioural eval runner follows Superpowers' pattern of bash plus `claude -p` plus fixtures plus a grader ([[2026-11-23 Addy Osmani Agent Skills Repo]]); see [[Skill Evals]].
- [[OpenSpec]] maintainers say their explore skill "serves a similar purpose" to Superpowers and [[Matt Pocock Skills]]; the community schema `superpowers-bridge` joins OpenSpec's artifact governance with Superpowers execution skills (brainstorming, writing-plans, TDD via subagents, code review, finishing) and adds an evidence-first `retrospective` artifact ([[2026-11-29 OpenSpec Repo]]).
- The skill-pack talk lists Superpowers with BMAD as spec-driven approaches, and says [[Matt Pocock]] thinks BMAD, Spec-Kit and Superpowers "take away your control" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Matt Pocock]] (June 2026): Superpowers is "primarily model invoked skills. It gives the agent superpowers", while his own skills are mostly user-invoked; the trade-off is context load on the agent versus cognitive load on the user ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Three router designs compared: Pocock's `ask-matt` recommends, [[pstack]]'s `poteto-mode` drives as a sticky mode, Superpowers injects its router at session start ([[2026-10-13 Modern AI Engineering Workbook]]).

## Open Questions

- No primary snapshot of the Superpowers repo is in the wiki; skill counts and the recent-direction claims come from a competitor's comparison doc ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Pocock's "primarily model invoked" description is also second-hand ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
