---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/openai-harness-engineering]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[OpenAI]]", "[[Codex]]", "[[Harness Engineering]]", "[[Agent Instruction Files]]", "[[Progressive Disclosure]]", "[[Encode Lessons in Structure]]", "[[Gardening Loops]]", "[[Deterministic Agent Guardrails]]", "[[Ralph Loop]]", "[[Agent Verification]]", "[[Decision Log]]", "[[Worktree Isolation]]", "[[AI Slop]]", "[[Context Engineering]]", "[[Context Rot]]", "[[Long-Running Agents]]", "[[Feedback Loops]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, codex, agent-legibility]
---

OpenAI engineering post (Ryan Lopopolo, 2026-02-11) on a five-month experiment where Codex wrote an internal beta product with zero manually written lines; the team's work moved to designing the environment, repository knowledge, mechanical architecture rules and feedback loops ([[raw/software-factories/web/openai-harness-engineering]]).

## Key Points

### The experiment
- Build and ship an internal beta with 0 lines of manual code; [[Codex]] wrote application logic, tests, CI, docs, observability and tooling, in an estimated 1/10th of hand-coding time ([[raw/software-factories/web/openai-harness-engineering]]).
- The engineers' job shifts from writing code to designing environments, specifying intent and building feedback loops; the scarce resource is human time and attention ([[raw/software-factories/web/openai-harness-engineering]]).
- First commit late August 2025 (Codex CLI with GPT-5 generated the scaffold and the first AGENTS.md); five months later about a million lines, about 1,500 merged PRs, 3.5 PRs per engineer per day with three engineers, throughput rising as the team grew to seven ([[raw/software-factories/web/openai-harness-engineering]]).
- Early progress was slow because the environment was underspecified, not because Codex was incapable; on failure the question was "what capability is missing, and how do we make it legible and enforceable for the agent?", not "try harder" ([[Harness Engineering]]) ([[raw/software-factories/web/openai-harness-engineering]]).

### Feedback loops and legibility
- Codex reviews its own changes, requests other agent reviews, responds and iterates until agent reviewers are satisfied, described as effectively a [[Ralph Loop|Ralph Wiggum Loop]]; human review is optional and review is mostly agent-to-agent ([[raw/software-factories/web/openai-harness-engineering]]).
- Application legibility ([[Agent Verification]]): the app boots per git worktree; Chrome DevTools Protocol is wired into the agent runtime to reproduce bugs and validate fixes; an ephemeral per-worktree observability stack exposes logs (LogQL), metrics (PromQL) and traces; single runs often work over six hours ([[raw/software-factories/web/openai-harness-engineering]]).
- Anything not accessible in context (Google Docs, chat, people's heads) does not exist for the agent, so context is pushed into the repo; "boring", composable, stable technologies are easier for agents; sometimes the agent reimplements small utilities instead of using opaque libraries ([[raw/software-factories/web/openai-harness-engineering]]).

### Repository knowledge as system of record
- "One big AGENTS.md" failed: it crowds out context, everything-important means nothing is, it rots and is hard to verify ([[raw/software-factories/web/openai-harness-engineering]]).
- A short AGENTS.md (about 100 lines, [[Agent Instruction Files]]) is a table of contents into a structured `docs/` directory, enabling [[Progressive Disclosure]] ([[raw/software-factories/web/openai-harness-engineering]]).
- Linters and CI validate the knowledge base; a recurring "doc-gardening" agent ([[Gardening Loops]]) opens fix-up PRs for stale docs; execution plans with progress and decision logs are checked in ([[raw/software-factories/web/openai-harness-engineering]]).

### Mechanical enforcement
- A rigid layered domain model (Types → Config → Repo → Service → Runtime → UI, cross-cutting concerns via Providers) is checked by custom linters and structural tests ([[Deterministic Agent Guardrails]]); enforce invariants, not implementations; custom lint messages inject remediation instructions into agent context ([[raw/software-factories/web/openai-harness-engineering]]).
- Human taste feeds back continuously: review comments, refactors and bugs become doc updates or tooling; when docs fall short, the rule is promoted into code ([[Encode Lessons in Structure]]) ([[raw/software-factories/web/openai-harness-engineering]]).
- Humans prioritize, write acceptance criteria and validate outcomes; agent struggle signals missing tools, guardrails or docs, always written by Codex ([[raw/software-factories/web/openai-harness-engineering]]).
- With the loop encoded (testing, validation, review, feedback, recovery), Codex can drive a feature end to end from one prompt, escalating only when judgment is needed; this depends on this repo's tooling and should not be assumed to generalize ([[raw/software-factories/web/openai-harness-engineering]]).

### Throughput and entropy
- High throughput changes merge philosophy: minimal blocking gates, short-lived PRs, flakes handled by follow-up runs; corrections are cheap and waiting is expensive; the author says this would be irresponsible in a low-throughput environment ([[raw/software-factories/web/openai-harness-engineering]]).
- Codex replicates existing patterns, including bad ones; weekly manual "AI slop" cleanup (every Friday, 20% of the week) did not scale; "golden principles" became mechanical rules and background Codex tasks open small refactoring PRs, like garbage collection ([[Gardening Loops]]) ([[raw/software-factories/web/openai-harness-engineering]]).

## Entities

- [[OpenAI]], [[Codex]] ([[raw/software-factories/web/openai-harness-engineering]]).

## Concepts

- [[Harness Engineering]], [[Agent Instruction Files]], [[Progressive Disclosure]], [[Encode Lessons in Structure]], [[Gardening Loops]], [[Deterministic Agent Guardrails]], [[Ralph Loop|Ralph Wiggum Loop]], [[Agent Verification]] ([[raw/software-factories/web/openai-harness-engineering]]).

## Notable Quotes

- "Humans steer. Agents execute." ([[raw/software-factories/web/openai-harness-engineering]])
- "give Codex a map, not a 1,000-page instruction manual." ([[raw/software-factories/web/openai-harness-engineering]])
- "From the agent’s point of view, anything it can’t access in-context while running effectively doesn’t exist." ([[raw/software-factories/web/openai-harness-engineering]])
- "building software still demands discipline, but the discipline shows up more in the scaffolding rather than the code." ([[raw/software-factories/web/openai-harness-engineering]])

## Open Questions

- How architectural coherence evolves over years, where human judgment adds most leverage, and how the system changes as models improve ([[raw/software-factories/web/openai-harness-engineering]]).
- Cited by [[Nick Nisi]] (April 2026) as the model for his harness [[Case Harness|Case]]; he recalls Lopopolo saying the team "would never work on the code itself", only the harness ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).
