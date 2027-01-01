---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]"]
related: ["[[2026-10-18 Stop Telling Agents How]]", "[[TypeSafe AI]]", "[[Spec-Driven Development]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Orchestration Engineering]]", "[[Harness Engineering]]", "[[Assistance vs Automation]]", "[[Prompt Engineering]]", "[[Codex]]", "[[Claude Code]]", "[[Exa]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-orchestration, spec-driven-development]
aliases: [Open Prose, OpenProse VM, prose.md, run.prose.md, OpenProse kernel]
---

OpenProse is an open-source "programming language for agents" in which multi-agent workflows are written as declarative Markdown contracts (`*.prose.md`) that a coding agent such as Claude Code or Codex compiles and runs; the runtime itself is a skill of about 5,300 lines. It was created by Dan Barrett, with Raymond Weitekamp (who built the hosted run.prose.md) and Jose Montes de Oca ([[2026-10-18 Stop Telling Agents How]]).

## Details

### Design

- Two core ideas (slide): "Just Markdown" (the whole framework is one giant prompt) and "Event-driven" (workflows start when something happens, not when someone types) ([[2026-10-18 Stop Telling Agents How]]).
- A program is a contract: a `### Goal` and what it `### Maintains` (state to keep true, with postconditions), no control flow; "what one maintains, another requires" wires larger systems. A program can also declare sub-agents, skills, tools, inputs and outputs, and missing dependencies stop it from compiling ([[2026-10-18 Stop Telling Agents How]]).
- The VM is a Markdown spec: "An agent session that loads the skill is the VM"; there is no parser, bytecode or interpreter loop. Skill 0.18.1 spans 5,315 lines (`prose.md` 1,353, `contract-markdown.md` 915, `prosescript.md` 853, `SKILL.md` 420, among others), and the full prompt has been "close to 70,000 tokens, 80,000 tokens" ([[2026-10-18 Stop Telling Agents How]]).
- A public kernel (`pkg.prose.md`, release 0.4.6-rc.1 on screen) is "an operating agreement for executing programs" that the agent boots before `prose run <program>` ([[2026-10-18 Stop Telling Agents How]]).
- Harness-agnostic: it leaves each harness's sub-agent system alone ("We don't want to be the harness"); the only requirement is sub-agents, and bash is optional ([[2026-10-18 Stop Telling Agents How]]).
- "Pinning the how": a winning trace or "golden session" can be shrink-wrapped into more procedural instructions so cheaper models can run it ([[2026-10-18 Stop Telling Agents How]]).
- Composition, not inheritance: several contracts per run; upstream changes re-trigger downstream contracts like React memoization; a DAG of intermediate contracts acts as checkpoints ([[2026-10-18 Stop Telling Agents How]]).

### Distribution

- Local: `npx skills add openprose/prose`; hosted: run.prose.md, with Run, Contracts, Jobs, Runs and Repos tabs, a voice agent that drafts programs with `prose write`, and confirmation for any action that spends money; jobs are contract plus trigger (webhook or cron so far); permissive open-core license and on-prem use with your own models and harness ([[2026-10-18 Stop Telling Agents How]]).
- Uses shown: GitHub issue fixes and adversarial PR review on its own repo (up to 14 review rounds per PR), a "grumpy senior" reviewer, and regulatory documentation of bank quant models (SOFR curve demo in Codex) ([[2026-10-18 Stop Telling Agents How]]).

## Relationships

- Positioned as the opposite implementation of DSPy: same abstraction goal, but fuzzy agent-as-compiler instead of deterministic code around black-box calls ([[2026-10-18 Stop Telling Agents How]]).
- Plans to use [[TypeSafe AI]]'s Jev as a cheap end-of-job verifier, event router and "semantic memoizer" ([[2026-10-18 Stop Telling Agents How]]).
- Runs on [[Claude Code]] and [[Codex]]; described by its authors as almost by nature [[Spec-Driven Development]]; its PR jobs are [[Code Review Agents]].

## Open Questions

- The vendor gives no method for its cost and quality claims on bank documentation ([[2026-10-18 Stop Telling Agents How]]).
- Results vary by model and the agent self-reports completion; the Jev verifier meant to fix this was not yet built in October 2026 ([[2026-10-18 Stop Telling Agents How]]).
