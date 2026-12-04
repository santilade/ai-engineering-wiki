---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Code Review Agents]]", "[[Test-Driven Development]]", "[[Source-Driven Development]]", "[[Orchestration Engineering]]", "[[Agent Verification]]", "[[Anti-Rationalization Tables]]", "[[Context Engineering]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[One-Way and Two-Way Doors]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, code-review]
aliases: []
---

Doubt-driven development is a skill in [[Addy Osmani Agent Skills]]: before a non-trivial output stands, a fresh-context reviewer that is biased to disprove it cross-examines the artifact against its contract, in a bounded loop. "A confident answer is not a correct one." ([[2026-11-23 Addy Osmani Agent Skills Repo]])

## Explanation

- Long sessions turn assumptions into "facts"; doubt-driven development is in-flight review, not `/review` (a verdict on a finished artifact) ([[2026-11-23 Addy Osmani Agent Skills Repo]]). The skill-packs talk: "Adversary review during the build, not just at the end" ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- Non-trivial means: changes branching logic, crosses a module boundary, asserts a property the compiler cannot check (thread safety, idempotence, ordering), depends on unseen context, or is irreversible ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Cycle: CLAIM, EXTRACT, DOUBT, RECONCILE, STOP ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
- "If you can't write the claim that compactly, you have a vibe, not a decision." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- Pass the reviewer the ARTIFACT and the CONTRACT only, never the CLAIM; strip the reasoning but keep contradicting evidence ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Adversarial prompt: "Find what is wrong ... Assume the author is overconfident ... Do NOT validate. Do NOT summarize." "Framing decides the answer." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- Reconcile each finding into one class, in precedence order: contract misread, valid and actionable, valid trade-off, noise. "The reviewer's output is data, not verdict." ([[2026-11-23 Addy Osmani Agent Skills Repo]])
- Stop after 3 cycles and escalate; if the artifact is too large, decompose it: "Do not lift the bound" ([[2026-11-23 Addy Osmani Agent Skills Repo]], [[2026-11-18 Agent Skills Philosophies and Tips]]).

## Examples

- Cross-model escalation (Gemini CLI, Codex CLI, or manual): always offered in interactive sessions ("Skipping is fine; silent skipping is not"); the artifact is piped through stdin from a file in a read-only sandbox; never invoked in non-interactive contexts without authorization ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "Doubt theater": two or more cycles with substantive findings and none classified as actionable ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- The skill must run from the main session; putting it in a persona's skills would make it spawn a persona ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Related Ideas

- [[Test-Driven Development]]: "TDD's RED step is doubt made concrete" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Source-Driven Development]] checks facts about frameworks; doubt-driven development checks reasoning about the artifact ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Code Review Agents]]: review after the work; doubt-driven development reviews during the work ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Context Engineering]]: the reviewer gets a fresh context with the artifact and contract but never the claim ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Inference: this keeps the reviewer from being anchored on the author's conclusion.

## Open Questions

- When to use it: the repo triggers it on any non-trivial decision (including any change to branching logic) ([[2026-11-23 Addy Osmani Agent Skills Repo]]); the skill-packs talk presenter reserves it for production, security-sensitive or irreversible work ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).
