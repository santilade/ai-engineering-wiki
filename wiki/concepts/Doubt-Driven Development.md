---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/repos/pstack/README]]"]
related: ["[[Code Review Agents]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Agent Orchestration Patterns]]", "[[One-Way and Two-Way Doors]]", "[[Addy Osmani Agent Skills]]", "[[Addy Osmani]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-review, agent-skills]
aliases: [adversarial fresh-context review]
---
A skill in Addy Osmani's pack: during the build, a fresh-context reviewer tries to disprove each non-trivial claim the agent makes, seeing only the artifact and the contract, never the author's reasoning. The abbreviation DDD collides with domain-driven design, so the wiki does not use it.

## Explanation

- Cycle: CLAIM, EXTRACT, DOUBT, RECONCILE, STOP, bounded at 3 cycles ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (context, doubt, build)]]).
- The reviewer gets ARTIFACT + CONTRACT only, never the CLAIM or the reasoning, with an adversarial "find issues" prompt ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- A claim is non-trivial when it changes branching, crosses modules, asserts properties the compiler cannot check, or is irreversible ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (context, doubt, build)]]).
- Findings are classified as contract misread, actionable, trade-off or noise. "Doubt theater", meaning no actionable findings over two or more cycles, is a red flag ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- Cross-model escalation (Gemini or Codex CLI) is always offered in interactive sessions, run in a read-only sandbox with input on stdin, and skipped with a notice in non-interactive contexts ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- It runs only from the main session and must not appear in a persona's skills frontmatter ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).

## How it differs from review

- `/review` gives a verdict after the fact; doubt-driven development works in flight. For behavioural claims, a TDD failing test already counts as doubt ([[2026-11-23 Addy Osmani Agent Skills Repo#Central skills in detail]]).
- The comparison video describes it as adversarial review during the build, not only at the end, meant for production or irreversible work ([[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Addy Osmani's pack (as the video describes it)]]).

## Related Ideas

- [[Code Review Agents]]: pstack's `/interrogate` is a similar adversarial pass, but across several models and on a finished change ([[2026-11-26 pstack Repo#Review and verification skills]]).
- [[One-Way and Two-Way Doors]]: irreversibility is one trigger.
- [[Test-Driven Development]], [[Agent Orchestration Patterns]].
