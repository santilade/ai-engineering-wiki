---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-04-tools-are-structured-outputs]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/appendix-13-pre-fetch]]"]
related: ["[[2026-11-28 Confirmed Past Session Conclusions]]", "[[Encode Lessons in Structure]]", "[[Constraint-Driven Development]]", "[[Agent Verification]]", "[[Project Readiness]]", "[[Retrospective Loop]]", "[[Sampled Review]]", "[[Software Factory]]", "[[Agent Skills]]", "[[poteto]]", "[[Addy Osmani]]", "[[Matt Pocock]]", "[[Dune Framework]]", "[[pstack]]", "[[ai-code-review]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-28 Poteto Slop Into Gold Talk]]", "[[Addy Osmani Agent Skills]]", "[[Agent Loop]]", "[[Anti-Rationalization Tables]]", "[[Assistance vs Automation]]", "[[Context Engineering]]", "[[Deep Modules]]", "[[Factory Project]]", "[[Gardening Loops]]", "[[Hermes]]", "[[Kitchen Project]]", "[[Progressive Autonomy]]", "[[Semantic Dependent Typing]]", "[[TypeSafe AI]]", "[[Skill Libraries Compared]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]", "[[Dex Horthy]]", "[[Harness Engineering]]", "[[Pydantic AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, guardrails, agents, linting]
aliases: [Determinism Gradient, Ratchet, deterministic checks, determinism vs judgement, build the lever]
---
Turn each agent correction into a deterministic check (lint rule, type, test, import boundary, better API) instead of a prose rule, and move every mechanical step out of the model into code so the model is left only with judgement. poteto is the main advocate; Osmani, Pocock, pstack and the vault owner's POC designs make the same move.

## Explanation

### Corrections become checks

- poteto's inverse pyramid: code first, then static checks, then verification, with prose last ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]). Agents are corrected with deterministic checks, not AGENTS.md lines, because code is reproducible ([[2026-11-28 Poteto Slop Into Gold Talk#The inverse pyramid of agent environment]]). The vault owner's deck summarises the method: each correction becomes a lint rule, type, test or better API; ban what needs nuance; prose comes last ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- The codebase is the biggest input: agents copy anti-patterns as "established pattern" ([[2026-11-28 Poteto Slop Into Gold Talk#Codebase as a garden]]).
- Osmani's ratchet: no new hits of a banned pattern, and old hits only go down ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]). His constraint-driven development moves judgement into checks and forbids weakening a gate to pass ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (Define and Plan)]]).
- Pocock's extension: what the agent reliably gets wrong should be made impossible in the environment ([[2026-10-13 Michelin Kitchen Not Software Factory#Determinism vs judgement]]). His retro sends mechanical lessons to a lint rule, pre-commit hook or CI ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).

### The determinism gradient

- Every piece of agent work sits between mechanical and judgement. Extract the deterministic parts into scripts and CLIs: a verification CLI, AST codemods for migrations, lint and type constraints ([[2026-10-13 Michelin Kitchen Not Software Factory#Determinism vs judgement]]).
- noodle's "LLM judgment / Go mechanics split" and pstack's build-the-lever principle (do the first unit by hand, build the tool, diff it) are the same idea ([[2026-10-13 Modern AI Engineering Workbook#Six cross-cutting techniques]]).
- poteto agrees with pstack and Stripe that a deterministic step costs no tokens and gives the same result each time; the deck uses this to argue that a custom factory suits hosted models, because code does the deterministic steps and the LLM only reasons ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]).
- The vault owner's kitchen POC (as of 2026-10-16) tried it as four runtimes, most to least deterministic: Script, Typed agent, Headless worker, Persistent session. Pick the first that can do the job; "Crons watch, models act" ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]). In a typed agent the calling code does every write, a schema rejects incomplete answers, and limits are code ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]).
- [[12-Factor Agents]]: good production agents are "mostly just software" with LLM steps at chosen points; a tool call is only JSON that deterministic code acts on, and if the model will surely need a tool result, code fetches it first ([[2025-09-21 12-Factor Agents Repo#Summary]], [[2025-09-21 12-Factor Agents Repo#The 12 factors]], [[2025-09-21 12-Factor Agents Repo#Factor 13: pre-fetch context]]).

### In the vault owner's kitchen POC

- Grants (as of 2026-11-01): person-written grant files in `.kitchen/grants/` (scope plus expiry of at most 7 days) turn guard asks into allow for unattended runs; they never waive a block, a plan approval or a grant write, and agent roles cannot use them ([[2026-11-28 Confirmed Past Session Conclusions#Scoped Expiring Grants]]).
- Guardrail ladder (as of 2026-10-25): levels are architecture (import contract or refactor), check (ruff rule, type, or a small ast rule that prints Violation, Fix and Why), test, then text. A permanent test replays the real past mistake, and the text rule is removed in the same MR as its check. Existing violations sit in `.kitchen/grandfathered.yaml`, whose counts can only go down ([[2026-11-28 Confirmed Past Session Conclusions#Guardrail Ladder]]). See [[Encode Lessons in Structure]].
- Owner rules (as of 2026-11-28): owners add guard rules as YAML globs on tool name, command or path, project rules in `KITCHEN.md` first, then personal rules; the built-in rules ship with the package and come last ([[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- POC lesson (kitchen, Hermes runs 2026-10-26 to 2026-10-30): skill text alone did not stop agents from reaching for secrets and raw APIs. The guard now also judges code passed to Hermes `execute_code` and to interpreters, skill tests pin the sentence "a guard block is final", and the pathfinder skill says that another credential needs asking first ([[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]). The list of workarounds the agents tried comes from the sessions only.
- POC lesson (kitchen, 2026-10-28): a skill rule did not stop invented Jira keys, so kitchen added a `commit-msg` hook, a key check in `plan publish` and MR-title keys taken only from the branch's plan or branch name; the rule applies forward from a recorded start date and never forces rewrites of pushed history ([[2026-11-28 Kitchen Repo Docs Snapshot#Project Onboarding]]). See [[Encode Lessons in Structure]].
- Slides (as of 2026-11-28): the kitchen slides CLI enforces hard limits (words and devices per slide, build steps) and renders each slide to a PNG to catch overflow ([[2026-11-28 Kitchen Repo Docs Snapshot#Loops and Skills]]). The KITCHEN-13 plan gives the reason: the person reported overflow at least 6 times because the agent never rendered the slides ([[2026-11-28 Kitchen Repo Docs Snapshot#Other Plans]]).

## Examples

- Grok Bot bans nuance-heavy APIs such as React `useEffect`, gives context through directory structure, and writes lint errors that point to the root cause ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]). [[Dune Framework]] allows `useEffect` only inside its own APIs and bans imports between the Electron renderer and main directories ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).
- OpenAI writes linters whose error text names the fix; Microsoft's agent success rose from 38% to 69% after it improved the environment ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- poteto's end state: eventually "nothing left to review", and agents merge their own PRs ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]).

## Related Ideas

- [[Encode Lessons in Structure]]: the loop that keeps adding guardrails from observed mistakes.
- [[Constraint-Driven Development]]: Osmani's written, tool-enforced quality bar.
- [[Agent Verification]], [[Project Readiness]], [[Sampled Review]] (the risk-score axes follow the gradient).

## Where They Differ

- Comments: poteto says agents use markdown and comments to justify shortcuts and that comments are not enforceable; Grok Bot bans 99% of code comments ([[2026-11-28 Poteto Slop Into Gold Talk#Examples of deterministic guardrails]]). Osmani's code-simplification skill deletes "what" comments but keeps "why" comments ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]]), and the pack forbids removing comments the agent does not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The vault owner's Stage 3 design (2026-11-14) readiness rules ask for "few comments" ([[2026-11-14 Stage 3 Factory Design#Verification]]), closer to poteto. The vault owner confirmed (2026-11-28) that poteto and Osmani differ in philosophy here; the sources do not contradict each other.
