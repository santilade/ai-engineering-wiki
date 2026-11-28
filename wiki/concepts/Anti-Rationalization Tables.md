---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/poteto/transcript.txt]]"]
related: ["[[Agent Skills]]", "[[Skill Evals]]", "[[Test-Driven Development]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Addy Osmani Agent Skills]]", "[[Superpowers]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]", "[[OpenCode]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, prompting]
aliases: [Anti-Rationalization, Common Rationalizations, rationalization tables]
---
A table inside a skill that lists the excuses an agent uses to skip a step, each paired with a factual rebuttal, plus a list of red flags. It is the signature feature of Addy Osmani's skill pack.

## Explanation

- Every skill in Osmani's pack carries a Common Rationalizations table and a Red Flags list; the pack calls this the most distinctive feature of well-crafted skills ([[2026-11-23 Addy Osmani Agent Skills Repo#Philosophy and design choices]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). Both sections are in the recommended skill anatomy ([[2026-11-23 Addy Osmani Agent Skills Repo#Skill anatomy]]).
- "Later" is the most common excuse, and each skill answers it ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Writing skills]]).
- The comparison video names anti-rationalization tables as the pack's signature skill feature ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Comparison]]).

## Examples

- From the TDD and spec skills: "I'll write tests after the code works" answered by "You won't"; "This is simple, I don't need a spec" answered by "a two-line spec is fine" ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- As the video quotes them: "This is too simple to test", "I tested it manually" ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).
- The pack's OpenCode AGENTS.md lists thoughts to ignore, such as "This is too small for a skill" and "I can just quickly implement this" ([[2026-11-23 Addy Osmani Agent Skills Repo#Multi-host support]]).

## Testing that it works

- Behavioural evals use pressure cases (time, sunk cost, authority) to check that the discipline holds when the agent has a reason to cut corners ([[2026-11-23 Addy Osmani Agent Skills Repo#Evals]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Measuring skills]]). [[Superpowers]] also pressure-tests its skills ([[2026-11-23 Addy Osmani Agent Skills Repo#Comparison with other skill packs]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: Inference: poteto's observation that agents use comments and markdown to justify shortcuts ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]) describes the same failure; poteto answers it with checks, Osmani with prose rebuttals inside the skill.
- [[Agent Skills]], [[Skill Evals]].
