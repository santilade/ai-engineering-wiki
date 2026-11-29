---
type: entity
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[Addy Osmani]]", "[[Matt Pocock Skills]]", "[[pstack]]", "[[Superpowers]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Spec-Driven Development]]", "[[Constraint-Driven Development]]", "[[Doubt-Driven Development]]", "[[Test-Driven Development]]", "[[Anti-Rationalization Tables]]", "[[Agent Orchestration Patterns]]", "[[Code Review Agents]]", "[[Context Engineering]]", "[[Agent Verification]]", "[[Agent Loop]]", "[[Deterministic Agent Guardrails]]", "[[Claude Code]]", "[[Cursor]]", "[[OpenCode]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[Grilling]]", "[[One-Way and Two-Way Doors]]", "[[Progressive Autonomy]]", "[[Tracer Bullets]]", "[[Skill Libraries Compared]]", "[[2026-11-25 Software Factory Deck]]"]
supersedes: []
superseded_by: []
aliases: [agent-skills, addyosmani/agent-skills, Addy's Agent Skills]
tags: [software-factories, agent-skills, spec-driven-development, skill-evals]
---
[[Addy Osmani]]'s MIT-licensed pack of lifecycle engineering skills for AI coding agents: 26 skills, 10 slash commands, 5 reviewer personas, 7 checklists, hooks and a three-tier eval framework in CI ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Its starting claim is that agents take the shortest path and skip spec, tests and security review ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Summary]]).

## Details

### Snapshots

- The digest reads commit `8c99fa3` (2026-11-18); the repo snapshot reads `e997ac5` (2026-11-23). Both count 26 skills and 5 personas ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Summary]]; [[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The 26 skills are 25 lifecycle skills plus the `using-agent-skills` meta-skill ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The comparison video's 25 skills and 4 personas are older and superseded by the snapshot's 26 and 5 ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]], [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]). Inside the repo, `CLAUDE.md` lists 25 names and the adoption guide links `#all-25-skills`; these are stale lines ([[2026-11-23 Addy Osmani Agent Skills Repo#The 26 skills]]).
- Maintained by Osmani with collaborators Federico Bartoli and Joan León; community PRs accepted, every skill ships an eval ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

### Lifecycle and commands

- DEFINE, PLAN, BUILD, VERIFY, REVIEW, SHIP map to `/spec`, `/plan`, `/build`, `/test`, `/review`, `/ship`, plus `/constraints`, `/code-simplify`, `/webperf`, `/a11y` ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]).
- `/build auto` runs a whole approved plan after one approval gate: test-first tasks, one commit each, stopping on failures or irreversible steps ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]). See [[Agent Loop]].
- `/ship` fans out code-reviewer, security-auditor and test-engineer in parallel; the main agent merges their results into GO/NO-GO with a mandatory rollback plan ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
- Minimal set: spec-driven-development, test-driven-development, code-review-and-quality ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Orchestration patterns]]).

### Philosophy

- Process, not prose; [[Anti-Rationalization Tables]] in every skill; non-negotiable verification; progressive disclosure ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).
- Every skill ends with evidence-based exit criteria; "seems right" is never enough ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). See [[Agent Verification]].
- "Write the procedure, not the workaround": model-specific workarounds hurt stronger models ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).
- Google engineering practice: Hyrum's Law, the Beyonce Rule, the test pyramid, ~100-line changes, Chesterton's Fence, trunk-based development, Shift Left ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]]).
- The person is the orchestrator; a full-lifecycle agent loses detail and uses about twice the tokens; `/build auto` is the middle position ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).

### Central skills

- [[Spec-Driven Development]]: gated SPECIFY, PLAN, TASKS, IMPLEMENT; six spec areas with Always / Ask first / Never boundaries; the agent stops its turn after saving the spec ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- [[Constraint-Driven Development]]: a CONSTRAINTS.md quality bar checked by tools, with guards against five weakening moves; "Tightening the bar should be silent; loosening it should be loud" ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]; [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).
- [[Doubt-Driven Development]]: a fresh-context reviewer sees artifact and contract, never the claim; at most three cycles ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- [[Context Engineering]]: under 2,000 lines of focused context per task; hierarchy rules, spec, source, errors, history ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- [[Test-Driven Development]]: discover the repo's own test commands; Prove-It pattern for bugs ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Code review: five axes (correctness, readability, architecture, security, performance), a mutation probe, and multi-model review where model A writes, model B reviews and a human decides ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]). See [[Code Review Agents]].

### Personas and orchestration

- Layers: skill = how, persona = who, command = when; orchestration depth at most 1 ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Structure: skills, personas, commands]]).
- Five personas: code-reviewer, test-engineer, security-auditor, web-performance-auditor, accessibility-auditor ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]).
- Anti-patterns: router persona, persona calling persona, paraphrasing orchestrator, deep trees ([[2026-11-23 Addy Osmani Agent Skills Repo#Agents (personas) and orchestration]]). See [[Agent Orchestration Patterns]].

### Hooks and evals

- Hooks: session-start (injects the meta-skill on hosts without routing), sdd-cache, simplify-ignore ([[2026-11-23 Addy Osmani Agent Skills Repo#Hooks]]).
- Three-tier [[Skill Evals]]: structural, TF-IDF trigger/routing in CI (rank-1 floor 95%), behavioural via headless claude and an LLM grader; plus `claude plugin eval` with/without-plugin deltas ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).
- One description clause lifted review firing from 7/27 to 21/27 ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).

### Hosts and adoption

- Runs on Claude Code (marketplace plugin), Cursor, Gemini CLI, Antigravity, Codex, Copilot, OpenCode, Windsurf, Kiro, Command Code; `npx skills add` reaches 70+ agents ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]]).
- Greenfield: full lifecycle on day one. Brownfield: incremental and verification-first, about one quarter to full lifecycle ([[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]]; [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Adoption and sessions]]).

## Comparison with other skill packs

The repo's own comparison:

| | agent-skills | [[Superpowers]] | [[Matt Pocock Skills]] |
| --- | --- | --- | --- |
| Shape | Full lifecycle in phases, meta-skill router | One strict loop: brainstorm, plan, execute, review | Toolbox of focused commands |
| Strong point | Breadth, personas, evals | Long autonomous runs, subagents, worktrees | "grill me" interview, TDD |
| Person in the loop | Checkpoint at each phase | Few stops | Light |

([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Comparison with other packs (the repository's own view)]])

- It claims the widest lifecycle coverage and the only in-repo catalog evals ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- Never run two packs as active routers; take single skills from others. None of the three solves durable cross-session memory ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).
- The video adds [[pstack]] as the third pack and puts the difference as core questions: "did we follow the whole process?" (this pack), "do we agree on what we're building?" (Pocock), "can you prove it works?" (pstack). It calls this pack the most team-friendly and portable, with no metaphor to learn, fit for enterprises ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]).
- Against pstack: this pack makes skills the main mechanism, while poteto puts prose such as rules and skills at the bottom of the trust pyramid ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]). Both move judgement into checks: Osmani's constraint-driven development and poteto's lint-rule guardrails ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]).
- Comments: this pack keeps "why" comments and forbids removing comments the agent does not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]); poteto bans about 99% of comments ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]). The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other.
- Autonomy: "the person is the orchestrator", with a person approving each phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]), while poteto's team lets agents auto-merge most of their own PRs after verification ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).

## Relationships

- Author: [[Addy Osmani]]. The vault owner's deck cites Osmani for the lint ratchet ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). See [[Deterministic Agent Guardrails]].
- Primary host [[Claude Code]]; also [[Cursor]] and [[OpenCode]].
- Borrows Superpowers' headless `claude -p` pattern for Tier 3 evals ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]]).

## Open Questions

- `/ship` fans out three personas per the command file, four per the comparison doc; `/review` is described both as a persona wrapper and as a main-session skill ([[2026-11-23 Addy Osmani Agent Skills Repo#Open Questions]]).
- The ~100,000 stars and Osmani's move to Anthropic appear only in the video ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Open Questions]]).
