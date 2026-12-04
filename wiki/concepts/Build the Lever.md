---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]"]
related: ["[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Agent Skills]]", "[[Agent Verification]]", "[[pstack]]", "[[poteto]]", "[[Matt Pocock Skills]]", "[[Stripe Minions]]", "[[Tool Engineering]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-26 pstack Repository Snapshot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills, harness-engineering]
aliases: [Determinism vs Judgement, Deterministic Lever, Determinism Gradient]
---

Build the lever means splitting each workflow into mechanical parts, which become a scripted, rerunnable tool, and judgement parts, which stay with the model. It is a core principle of [[pstack]] and of [[poteto]]'s way of working ([[2026-11-26 pstack Repository Snapshot]], [[2026-10-13 Modern AI Engineering Workbook]]).

## Explanation

- poteto's core principle: every piece of agent work sits between mechanical and judgement; extract the deterministic parts into scripts and CLIs and leave the agent what needs judgement, which is what models are trained for ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto's challenge: look at your skills and rules and ask how much of them could be deterministic ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- pstack lists "Build the Lever" among its core principles ([[2026-11-26 pstack Repository Snapshot]]). Its wording: "A deterministic lever beats fan-out"; do the first unit by hand, build the tool, then diff the tool's output against the hand-done unit; the bar is triviality, not repetition ([[2026-10-13 Modern AI Engineering Workbook]]).
- Anthropic: code is better where token generation is costly or deterministic reliability matters ([[2026-10-13 Modern AI Engineering Workbook]]).
- Stripe Blueprints split tasks into deterministic routines or agent loops: "deterministic steps reduce tokens and errors" ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- Verification CLI: launch, navigate, click and snapshot are code; judging the snapshot stays with the agent. Migrations run as codemods that crawl the AST ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- poteto's earlier noodle project calls it the "LLM judgment / Go mechanics split": a Go loop advances stages with no LLM between them ([[2026-10-13 Modern AI Engineering Workbook]]).
- pstack levers: the control CLI in `verify-<app>`, `watch-pr`, `orch.ts`, `check-plan.mjs`, `log.sh`, `worktree-audit.sh` and the frozen harness of `hillclimb` ([[2026-10-13 Modern AI Engineering Workbook]]).
- Matt Pocock's skills: `wizard` generates a bash wizard for human-only steps, checked with `bash -n` and `shellcheck`; `hitl-loop.template.sh`; `scripts/link-skills.sh`. Harness-owned limits (recursion, question caps) stay out of skills ([[2026-10-13 Modern AI Engineering Workbook]]).
- Anthropic's PDF skill runs form extraction without loading the script into context; skill-creator bundles a script when "all 3 test cases resulted in the subagent writing a create_docx.py" ([[2026-10-13 Modern AI Engineering Workbook]]).

## Related Ideas

- [[Deterministic Agent Guardrails]]: the same determinism-vs-judgement split applied to enforcement (checks that block). Build the lever applies it to production (tools that do the work) ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Encode Lessons in Structure]]: when the same instruction is written a second time, pstack encodes it as a lint, flag, check or script; a script is a lever ([[2026-11-26 pstack Repository Snapshot]]).
- [[Agent Skills]] can bundle scripts, which is where many levers live ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Agent Verification]]: a verification CLI is the most cited lever ([[2026-10-13 Michelin Kitchen Not Software Factory]]).

## Open Questions

- Security cost: skills that bundle scripts were 2.12 times more likely to be vulnerable in a survey of 31,132 skills (arXiv 2602.12430) ([[2026-10-13 Modern AI Engineering Workbook]]).
