---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Addy Osmani]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Superpowers]]", "[[Definition of Done]]", "[[Doubt-Driven Development]]", "[[Test-Driven Development]]", "[[Context Engineering]]", "[[Trust Ladder]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills]
aliases: [Common Rationalizations, Red Flags, Anti-Rationalization]
---

An anti-rationalization table is a section in a skill that lists the excuses an agent uses to skip a step, each paired with a factual rebuttal, plus a Red Flags list of visible signs that the skill is being violated. Every skill in [[Addy Osmani Agent Skills]] has one ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Explanation

- Each skill has a Common Rationalizations table (excuse | reality) and a Red Flags section; the repo calls the table "the most distinctive feature of well-crafted skills" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Anti-rationalization is one of the seven writing principles for skills in the repo and one of the eleven core philosophies listed in the article on it ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).
- "Later" is the most common excuse, and each skill answers it ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- The skill-packs talk presenter calls writing the excuses down in advance "a smart move"; the excuses are the same ones junior engineers make ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Examples

- Excuses: "I'll add tests later", "This is too small for a skill", "I can just quickly implement this", "I'll gather context first" ([[2026-11-18 Agent Skills Philosophies and Tips]]); "this is too simple to test", "I tested it manually" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Rebuttals: "I'll write the spec after I code it" → "That's documentation, not specification"; "I'm confident about this API" → "Confidence is not evidence"; "The test is flaky, just re-run" → "Fix the flakiness"; "Rolling back is admitting failure" → "Rolling back is responsible engineering" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[Definition of Done]] red flags: "It's done, I just haven't run it yet"; a different bar under deadline pressure ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Related Ideas

- [[Skill Evals]]: discipline skills are eval-tested with pressure cases (time pressure, sunk cost, authority pressure) that argue against the workflow, which tests whether the table holds ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Doubt-Driven Development]] attacks the agent's confidence in a specific output; the table attacks its excuses for skipping a process step. Inference: both target the same failure, an agent talking itself out of checking.
- Inference: the tables are prose guidance, so in [[Trust Ladder]] terms they sit in the least durable layer; [[Deterministic Agent Guardrails]] would block the skipped step instead of arguing against it.
