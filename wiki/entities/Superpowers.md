---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Spec-Driven Development]]", "[[Test-Driven Development]]", "[[Agent Loop]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[Anti-Rationalization Tables]]", "[[Matt Pocock]]", "[[Skill Libraries Compared]]"]
supersedes: []
superseded_by: []
aliases: [obra/superpowers]
tags: [software-factories, agent-skills]
---
Jesse Vincent's (obra) skill-based development method for long, autonomous, reasoning-heavy agent runs ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]). The wiki knows it only through a competitor's comparison doc and a comparison video, not from its own repository.

## Details

- Linear pipeline: Socratic brainstorming, then detailed plans, then subagent-driven development with a task reviewer and fix loop, in isolated git worktrees ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- Its writing-skills skill applies TDD to documentation, and its skills are pressure-tested ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]). See [[Test-Driven Development]].
- Osmani's digest describes it as one strict loop (brainstorm, plan, execute, review), strong on long autonomous runs, subagents and worktrees, with few human stops ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]]).
- In Om Mishra's single-task experiment (same model, repo and prompt), Superpowers spent more on upfront reasoning, reached code slower (~12 vs ~8 min) and ran fewer validation passes (5 vs 7) than agent-skills, with about equal tokens ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- Its headless `claude -p` pattern with fixtures was adopted for agent-skills' Tier 3 behavioural evals ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]). See [[Skill Evals]].
- The comparison video likens Osmani's pack to spec-driven development with BMAD or Superpowers ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]). See [[Spec-Driven Development]].

## Comparison with other skill packs

- [[Addy Osmani Agent Skills]] keeps a human checkpoint at each phase; Superpowers has few stops ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]]).
- [[Matt Pocock Skills]]: Pocock is openly anti-framework and names Superpowers among the methods that take away your control ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Matt Pocock's skills (as the video describes them)]]).
- [[pstack]] shares the taste for long autonomous runs but has no up-front planning pipeline: "the best spec is code" ([[2026-11-26 pstack Repo#Philosophy]]).
- None of these packs solves durable cross-session memory, and two packs should never run as active routers ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).

## Relationships

- Compared with and borrowed from by [[Addy Osmani Agent Skills]].
- Contrasted by [[Matt Pocock]]'s pack ([[Matt Pocock Skills]]).

## Open Questions

- No primary source: every fact comes from a competitor's comparison doc or a secondary video, so confidence is medium.
