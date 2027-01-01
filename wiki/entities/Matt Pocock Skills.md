---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/web/humanlayer-show-me-skill]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-26-fixing-the-pr-bottleneck-matt-pocock-aihero]]", "[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-07-14-dont-ship-skills-without-evals-philipp-schmid-google-deepmin]]"]
related: ["[[Matt Pocock]]", "[[Agent Skills]]", "[[Claude Code]]", "[[Codex]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Architecture Decision Records]]", "[[Deep Modules]]", "[[Tracer Bullets]]", "[[Test-Driven Development]]", "[[Feedback Loops]]", "[[Prototyping]]", "[[Wayfinding]]", "[[Issue Triage]]", "[[Phase Boundaries]]", "[[Spec-Driven Development]]", "[[Retrospective Loop]]", "[[Code Review Agents]]", "[[Human-in-the-Loop]]", "[[Software Factory]]", "[[pstack]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[OpenSpec]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Ontology Engineering Research]]", "[[Addy Osmani]]", "[[Cursor]]", "[[poteto]]", "[[Domain-Driven Design]]", "[[Trust Ladder]]", "[[Ontology Engineering]]", "[[One-Way and Two-Way Doors]]", "[[Decision Log]]", "[[Worktree Isolation]]", "[[Agent Verification]]", "[[AI Slop]]", "[[LLM Wiki]]", "[[Progressive Autonomy]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Orchestration Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Build the Lever]]", "[[Encode Lessons in Structure]]", "[[Ratchet]]", "[[Spec Frameworks Compared]]", "[[Skill Libraries Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[Dex Horthy]]", "[[2026-08-12 show-me Skill Post]]", "[[Stanislav Zmiev]]", "[[Multimodal Code Review]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[Sandcastle]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-04-23 Software Fundamentals Matter More Than Ever]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Leading Words]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[Definition of Done]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, coding-agents]
aliases: [mattpocock/skills, mattpocock-skills, Skills For Real Engineers, Pocock skills, write-a-prd, prd-to-issues]
---

[[Matt Pocock]]'s open agent-skill set, shipped as a [[Claude Code]] plugin and through skills.sh: small composable skills aimed at four failure modes (misalignment, verbosity, broken code, ball of mud) ([[2026-11-27 Matt Pocock Skills Repository]]). Its centre is the [[Grilling]] interview loop ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Details

### Snapshots and size

- Snapshot commit bbadaa6 (2026-11-27): 39 skills; 20 engineering (11 user-invoked, 9 model-invoked), 7 productivity (5 user, 2 model), 8 in-progress (beta, not in the plugin) and 4 misc (frozen); the deprecated bucket is empty ([[2026-11-27 Matt Pocock Skills Repository]]).
- Earlier commit 49dd158 (9 Oct 2026, v1.3.1): 38 SKILL.md files, 27 promoted, promoted skills averaging about 69 lines ([[2026-10-13 Modern AI Engineering Workbook]]).
- The workbook says Pocock's very short skills (some 7 lines) are the most installed ([[2026-10-13 Modern AI Engineering Workbook]]).

### Four failure modes and their fixes

- Misalignment ("the agent didn't do what I want"): [[Grilling]] (grill-me, grill-with-docs) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Verbosity: a shared language in `GLOSSARY.md` ([[Ubiquitous Language]]) ([[2026-11-27 Matt Pocock Skills Repository]]).
- Code that doesn't work: [[Feedback Loops]], `tdd` and `diagnosing-bugs` ([[2026-11-27 Matt Pocock Skills Repository]]).
- Ball of mud: [[Deep Modules]] and `improve-codebase-architecture` "once every few days" ([[2026-11-27 Matt Pocock Skills Repository]]).
- Earlier form: the 23 Apr 2026 talk is built on the same failure modes, with six of them: didn't do what I wanted (grill-me), too verbose (a ubiquitous-language skill), doesn't work (feedback loops), "Doing way too much" (TDD), AI does not understand a shallow codebase (Inference: `improve-codebase-architecture`), and the human's brain can't keep up (design the interface, delegate the implementation) ([[2026-04-23 Software Fundamentals Matter More Than Ever]]).

### Skills (snapshot 2026-11-27)

- Engineering, user-invoked: ask-matt, grill-with-docs, triage, improve-codebase-architecture, setup-matt-pocock-skills, to-spec, to-tickets, implement, implement-spec, wayfinder, retro ([[2026-11-27 Matt Pocock Skills Repository]]).
- Engineering, model-invoked: prototype, diagnosing-bugs, research, tdd, domain-modeling, codebase-design, code-review, pr, wizard ([[2026-11-27 Matt Pocock Skills Repository]]).
- Productivity: grill-me, handoff, teach, to-questionnaire, wait-what (user-invoked); grilling, writing-for-agents (model-invoked) ([[2026-11-27 Matt Pocock Skills Repository]]).
- In-progress: loop-me, writing-beats, writing-fragments, writing-shape, claude-handoff, setup-ts-deep-modules, software-factory, chief-of-staff. Misc (frozen): git-guardrails-claude-code, migrate-to-shoehorn, scaffold-exercises, setup-pre-commit ([[2026-11-27 Matt Pocock Skills Repository]]).
- Renames in history: diagnose to diagnosing-bugs, to-prd to to-spec, review to code-review, writing-great-skills to writing-for-agents, `CONTEXT.md` to `GLOSSARY.md`; removed: resolving-merge-conflicts (1.3.0), caveman and zoom-out (1.0.0) ([[2026-11-27 Matt Pocock Skills Repository]]).

### Earlier form (April 2026 workshop)

- The workshop repo had six skills in `.agents/skills/`: grill-me, write-a-prd, prd-to-issues, tdd, improve-codebase-architecture and a repo-specific better-sqlite3-rebuild ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Flow: `/grill-me` on a brief, `write-a-prd` in the same context (problem statement, solution, numbered user stories, implementation decisions with the modules to touch, testing decisions, out of scope), `prd-to-issues` into local markdown or GitHub issues as [[Tracer Bullets|tracer-bullet]] slices marked HITL or AFK with blocking edges, then a Ralph-style `once.sh` / AFK loop whose prompt says "Use /tdd to complete the task", and parallel runs with [[Sandcastle]] ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Inference: write-a-prd and prd-to-issues are the predecessors of `to-prd`/`to-spec` and `to-tickets`; the repository history records the `to-prd` to `to-spec` rename ([[2026-11-27 Matt Pocock Skills Repository]]).
- Differences from the 2026-11-27 snapshot: the April grill-me asks questions "one at a time" (the snapshot asks numbered rounds of the whole frontier); the smart zone is put at about 100k tokens (the snapshot says about 150k); tdd is described as red-green-refactor (the snapshot moves refactoring to review) ([[2026-04-24 Full Walkthrough Workflow for AI Coding]], [[2026-11-27 Matt Pocock Skills Repository]]).
- The talk the day before names a ubiquitous-language skill that scans the codebase and writes a markdown glossary of terms in tables, which the workshop repo listing does not include; the repository had "like 13,000 stars or something" ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). Inference: it is a predecessor of `domain-modeling` and the `CONTEXT.md`/`GLOSSARY.md` file; see [[Ubiquitous Language#Open Questions]].
- Pocock on tuning: if grilling hammers you, "change the skill"; and, on frameworks, "you should be in control of the stack" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

### At the June 2026 talk

- Shown or named: `codebase-design` (model-invoked; description "Shared vocabulary for designing deep modules. Use when ..."), `grill-me` (`disable-model-invocation: true`), `to-prd` (three steps: find relevant context, confirm test seams with the user, write the PRD; reference: what a test seam is, a PRD template), `domain-modeling` (updates the `CONTEXT.md` glossary and writes ADRs, with both templates behind context pointers), `grill-with-docs`, and the new `writing-great-skills` that encodes his four-part checklist ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- He calls the repo "one of the most popular engineering skill sets out there" and contrasts its user-invoked design with [[Superpowers]]' mostly model-invoked one ([[2026-06-29 Building Great Agent Skills The Missing Manual]]).
- Inference: `to-prd`, `CONTEXT.md` and `writing-great-skills` are the June names of what the 2026-11-27 snapshot calls `to-spec`, `GLOSSARY.md` and `writing-for-agents`, matching the renames it records ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Philipp Schmid]] (July 2026) recommends `writing-great-skills` as a meta-skill to strip no-ops, passive advice and filler from skills ([[2026-07-14 Don't Ship Skills Without Evals]]).

### At the September 2026 talk

- Shown on stage: `/improve-codebase-architecture` (HTML report of deepening candidates), `codebase-design` (defines locality, leverage, seam), `code-review` (one subagent that reads the diff and the repo's coding-standards file), and two skills announced as new: `pr` ("currently in progress ... I'll be releasing it soon") and `retro`. Version 1.3 was "shipping this week" ([[2026-09-26 Fixing the PR Bottleneck]]).
- `pr` as described: a merge-danger summary at the bottom (one-way or two-way door, blast radius) and a pseudocode or diagram summary credited to `show-me` ([[2026-09-26 Fixing the PR Bottleneck]]).
- `retro` as described: reads one session, a PR plus its session, or a week of PRs and reviews; suggests automated checks and `CODING_STANDARDS.md` updates, and looks at navigation pointers, tool economy and bloat ([[2026-09-26 Fixing the PR Bottleneck]]).
- Differences from the 2026-11-27 snapshot: the snapshot's `code-review` runs two parallel subagents (Standards and Spec) and reports findings side by side, while the talk says the reviewer "should commit"; the snapshot's `retro` runs in the session it looks back on and lists no "bloat" category ([[2026-11-27 Matt Pocock Skills Repository]]). See the open questions on [[2026-09-26 Fixing the PR Bottleneck#Open Questions|the talk page]].

### Main flow

- The `ask-matt` router recommends: grill-with-docs, an optional prototype detour bridged by handoff, to-spec, to-tickets, then implement per ticket (clearing context) or implement-spec, with tdd inside and code-review at close, then pr, then retro ([[2026-11-27 Matt Pocock Skills Repository]]). See [[Spec-Driven Development]], [[Tracer Bullets]], [[Prototyping]], [[Phase Boundaries]], [[Retrospective Loop]].
- On-ramps: triage (only for issues you didn't create, see [[Issue Triage]]), diagnosing-bugs, and wayfinder for a huge foggy effort (see [[Wayfinding]]) ([[2026-11-27 Matt Pocock Skills Repository]]).
- `ask-matt` hints but never fires another skill; it must read a skill's SKILL.md before stating its steps ([[2026-10-13 Modern AI Engineering Workbook]]).
- `pr` requires Door (one-way or two-way), Blast Radius and Evidence lines ([[2026-10-13 Modern AI Engineering Workbook]]).
- `domain-modeling` writes a glossary plus decision records that other skills read ([[2026-11-30 Ontology Engineering Research]]).

### Design conventions

- Invocation split: user-invoked skills set `disable-model-invocation: true` (and Codex `policy.allow_implicit_invocation: false`); model-invoked skills carry trigger-rich descriptions; a user-invoked skill may call model-invoked ones but never another user-invoked one ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Cross-skill calls are phrased "Call the Skill tool with "grilling"" rather than a bare slash mention, to raise the hit rate and stay harness-neutral ([[2026-11-27 Matt Pocock Skills Repository]]).
- Every skill that dispatches subagents says to start them with a fresh context window, because [[Codex]] forks the parent conversation by default ([[2026-11-27 Matt Pocock Skills Repository]]).
- `wait-what` is three lines (re-pitch in ASD-STE100 with GLOSSARY.md vocabulary); the docs argue long anti-verbosity skills fail because "the model copies the length of the skill" ([[2026-11-27 Matt Pocock Skills Repository]]).
- `teach` is a stateful multi-session teaching workspace whose learning records are "the teaching equivalent of ADRs"; `loop-me` (beta) uses "push right": defer the human checkpoint as late as possible and present a decision-ready brief ([[2026-11-27 Matt Pocock Skills Repository]]).
- Repo prose bans em-dashes; the workbook adds bans on connector colons and semicolons in skill prose ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).

### Distribution and governance

- Claude Code via claude-plugins-official (accepted 2026-08-05); Codex and Copilot via the repo's own marketplace; Gemini CLI copies two buckets; other agents via `npx skills@latest add mattpocock/skills`; plugin and skills.sh are exclusive ("Pick one per agent") ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- Per-repo config lives in `docs/agents/*.md`, written by setup-matt-pocock-skills: issue tracker (GitHub, GitLab, local `.scratch/` markdown, or "Other" prose), five triage labels, domain-doc layout ([[2026-11-27 Matt Pocock Skills Repository]]).
- An issue stays open only with an observed failure in a real session that fits the philosophy (`SCOPE.md`); out of scope: new skills, extra tracker backends (Jira, Linear), native question tools for grilling, caps on grilling questions, renames to dodge harness built-ins, subagent recursion guards ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).

### How others describe it

- The talk: it asks "Do we agree on what we're building?"; puts effort up front (grill me, glossary, ADRs, specs, tickets); has its own vocabulary (grilling, wayfinder, fog of war); is deliberately small, composable and hackable; fits a fuzzy problem or a codebase you live with for years; grill me is "still the single best skill I'd install first" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- [[Addy Osmani Agent Skills]]' comparison: about 30 skills, a toolbox of commands, solo-authored and self-merged, Claude Code first, no in-repo evals, thin lifecycle coverage after Build; its TDD skill keeps refactoring out of the loop; the in-progress wayfinder moves toward multi-session orchestration through issue trackers ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[OpenSpec]] maintainers group it with [[Superpowers]] as a newer entrant with the same purpose as OpenSpec's explore skill: "Some people prefer conversing with a thoughtful design partner, others might prefer being asked questions" ([[2026-11-29 OpenSpec Repo]]).
- poteto and Pocock describe the library as combinable with [[pstack]]: grill-me with docs, wayfinder with pstack execution skills, wayfinder plus poteto-mode ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Relationships

- Authored by [[Matt Pocock]] ([[2026-11-27 Matt Pocock Skills Repository]]).
- Paired with [[Sandcastle]], his library for parallel AFK loops ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- Compared with [[Addy Osmani Agent Skills]], [[pstack]] and [[Superpowers]] ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]], [[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Its `software-factory` beta skill and Pocock's factory talk tie it to [[Software Factory]] ([[2026-11-27 Matt Pocock Skills Repository]], [[2026-10-13 Modern AI Engineering Workbook]]).
- [[Stanislav Zmiev]] recommends `/grill-with-docs` as the better way to get requirements than spec-driven development ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- [[Dex Horthy]]: the `show-me` skill credits Horthy and HumanLayer ([[2026-11-27 Matt Pocock Skills Repository]]). Horthy says their own "Show Me" skill has about 40,000 installs (slide: 37.3K) ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Horthy's `show-me` post gives a hat tip to Matt Pocock's `/teach` skill for its HTML explainers ([[2026-08-12 show-me Skill Post]]).
- See also: [[Definition of Done]].

## Open Questions

- Skill counts differ by source: 39 at commit bbadaa6 ([[2026-11-27 Matt Pocock Skills Repository]]), 38 at commit 49dd158 ([[2026-10-13 Modern AI Engineering Workbook]]), "about 30" in the agent-skills comparison ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Inference: the first two are different commits; the third is an approximation, and it also uses the older command name `/to-prd`.
- The ontology research cites a `CONTEXT.md` glossary ([[2026-11-30 Ontology Engineering Research]]); the 2026-11-27 snapshot records the rename to `GLOSSARY.md` ([[2026-11-27 Matt Pocock Skills Repository]]).
- Release dates: the workbook records v1.3.1 at commit 49dd158 on 9 Oct 2026 ([[2026-10-13 Modern AI Engineering Workbook]]); the Paris talk announced v1.3 "this week" with `pr` still in progress ([[2026-09-26 Fixing the PR Bottleneck]]). Inference: v1.3 shipped in late September 2026.
- The talk says the pack "still falls in with the traditional SDLC", while the README positions it against process-owning frameworks ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]], [[2026-11-27 Matt Pocock Skills Repository]]). Inference: both hold; the flow is SDLC-shaped but the skills are composable.
