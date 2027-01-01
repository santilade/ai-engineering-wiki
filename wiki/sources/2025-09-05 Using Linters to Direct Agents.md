---
type: source
created: 2026-12-06
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/web/factory-using-linters-to-direct-agents]]", "[[raw/software-factories/web/factory-eslint-plugin-readme]]"]
related: ["[[Factory AI]]", "[[Deterministic Agent Guardrails]]", "[[Agent Instruction Files]]", "[[Encode Lessons in Structure]]", "[[Feedback Loops]]", "[[Definition of Done]]", "[[Architecture Decision Records]]", "[[Forward Pressure and Back Pressure]]", "[[Ratchet]]", "[[AI Slop]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[Anti-Slop Manifesto]]", "[[Agent Readiness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, linters, guardrails, agent-instructions, code-quality, typescript]
aliases: [Factory ESLint Plugin README, factory eslint-plugin]
---

Blog post by Alvin Sng of [[Factory AI|Factory]], dated 2025-09-05, and the README of Factory's open-source ESLint plugin. The post says lint rules should carry a team's architecture and conventions into the loop where agents write code, so that agents correct themselves without a human ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). The plugin shows 23 custom rules as examples ([[raw/software-factories/web/factory-eslint-plugin-readme]]).

## Summary

- Two raw files: the post (7 minute read) and the README of `Factory-AI/eslint-plugin` (branch main, publication date unknown, fetched 2026-12-06) ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]; [[raw/software-factories/web/factory-eslint-plugin-readme]]).
- Main claim: with lint rules, work with agents changes from "back-and-forth with a robot intern" to "fast, deterministic collaboration with a compiler-like partner" ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- The post is a vendor text. It gives no measurements; the payoff section is a claim, not data ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).

## Key Points

### Seven categories of lint rules for agents

From the post ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]):

| Category | Examples |
| --- | --- |
| Grep-ability (consistent formatting) | Named exports, not default exports; consistent error types; explicit DTOs |
| Glob-ability (code organization) | Predictable file structure, so agents can place, find and refactor code |
| Architectural boundaries | No cross-layer imports; allowlists or denylists per domain; module boundaries |
| Security and privacy | Block plain text secrets; require validation of input schemas; no `eval` or `new Function` |
| Testability and coverage | Tests near the code; no network calls in unit tests; consistent async patterns |
| Observability | Structured logging; metadata with errors; naming conventions for telemetry |
| Documentation signals | Docstrings or TSDoc on public APIs; link to an ADR when a rule has an exception |

- "If you adopt only one category, adopt this one": code searchability (named exports, absolute import paths, filename and file organization conventions) ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
  - Example rules for TypeScript: ban default exports; ban relative imports across package boundaries and enforce `@app/feature/...` aliases; `enums` live in `enums.ts`, `types` in `types.ts`, `index.ts` re-exports the stable module surface, unit tests are colocated as `.test.ts`.
  - Reason: ripgrep and agents can find definitions and usages exactly, and write to locations they can predict.

### The flow

- Humans define standards in `AGENTS.md` (the "why" and examples). The guidelines are then encoded as lint rules with severity, autofix and waiver policies. The same rules run on save, pre-commit, CI, PR bots and inside agent toolchains ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Agent Instruction Files]].
- "Achieving 'lint green' becomes the definition of 'Done'", and "lint passing" becomes a proxy for "conforms to architecture and best practices" ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Definition of Done]].
- Formatters such as Prettier give the baseline consistency that makes grep easier ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- The post names the new bottleneck as human feedback: the constraint is how fast a team can turn its conventions into machine-checkable rules ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Feedback Loops]] and [[Forward Pressure and Back Pressure]].

### AGENTS.md and linters

- Guidance alone fails in three ways: ambiguity (the agent believes it complied), no guarantees (advice does not fail a build, so drift accumulates), limited reach (prose cannot verify cross-file imports, boundaries or error semantics) ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Linters add validation (AST and type-aware checks), enforcement on the path, and automatic feedback with exact messages and autofixes ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Use both: "`AGENTS.md` = the 'why' and the examples. It maps each guideline to a RuleID and links to rule docs/ADRs. Linting = the 'how' and the guarantee" ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Architecture Decision Records]].

### Linters as a migration engine

- Encode the new way as failing rules and the old way as detectable patterns with autofix. This gives a detector for the whole repository, an execution plan and a guardrail against regression ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Ratchet]].
- Examples: React class components to hooks; Moment.js to date-fns; ban deprecated Node 18 APIs to prepare for Node 22 ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Method: start rules as warnings, then promote to errors; run them to list violations and prioritize by risk and owner; let agents apply autofixes and codemods in batches and open PRs verified by lint and tests; keep rules on the hot path until false positives are gone ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).

### The lint development cycle

Five steps ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]). See [[Encode Lessons in Structure]].

1. Observe drift: a recurring anti-pattern in review, logs or metrics.
2. Codify the rule: prompt an LLM to draft an ESLint rule with severity, autofix, tests and docs.
3. Surface violations: run the rule across the repository; triage by risk.
4. Remediate at scale: parallel agents apply autofixes and codemods, in batched PRs verified by tests and lint.
5. Prevent regressions: put the rule on the hot path; time-box waivers and track compliance.

### How Factory lints

- When a bug or drift shows up in a review, test or incident, Factory codifies it as a rule at once and treats "lint green" as the merge gate ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Factory says it maintains "dozens of rules": a one-to-one mapping between logic files and colocated unit tests; error handling with a consistent error taxonomy; named exports, absolute imports, deterministic file placement, module boundaries, no cyclic dependencies; checks that middleware (authentication, tracing, logging) is bootstrapped where needed ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Claimed payoff, without numbers: smoother pull requests over weeks; faster lead times, safer large changes and fewer outages over quarters; architectural integrity over years ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).

### The ESLint plugin

- `@factory/eslint-plugin` is "an open-source ESLint plugin showcasing how agent-native organizations use custom lint rules". It is a fork of what Factory uses internally, altered to be more generic ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- "All code in this repository is fully AI-generated" ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- "Our recommendation is NOT to simply import this package." Take the ideas and build custom rules for your own codebase. Each rule has a `rules/<rule-name>/README.md` that an agent can parse and adapt ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- The repository "is not planned to be actively maintained or updated"; it is for sharing and inspiration only ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- Four configurations: `base` (core TypeScript and JavaScript rules), `recommended` (base and the Factory rules), `frontend` (recommended and React/JSX rules), `backend` (recommended and backend constraints) ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- 23 custom rules in six groups ([[raw/software-factories/web/factory-eslint-plugin-readme]]):
  - File organization (6): enums in `enums.ts`, types in `types.ts`, constants in `constants.ts`, error classes in `errors.ts`, test utilities under `test-utils/`, test files colocated with source files.
  - Naming and exports (3): filename matches the export; function declarations for exports; enums, not string union types.
  - Testing (5): TypeScript files must have test files; TSX files need test and story files; Jest mocks use absolute paths and include `jest.requireActual()`; no `unstable_mockModule`.
  - Logging (2): structured logging; no logging of an exception before a throw.
  - API routes for Next.js and Express (3): route files must use middleware; v0 routes need specific middleware and strict schema validation.
  - React (4): no dynamic styled-components; no plain text in HTML elements; restricted `useEffect` in custom hooks; enforced component patterns.
- Install: `npm install @factory/eslint-plugin eslint --save-dev`, then extend one configuration in `.eslintrc.js`. License: MIT ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
- The README links to this post and to a post "Agent Readiness" ([[raw/software-factories/web/factory-eslint-plugin-readme]]).

## Entities

- [[Factory AI]]: publisher of the post and the plugin.
- Alvin Sng: author of the post ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- Passing mentions: Prettier, ripgrep, ESLint, React, Moment.js, date-fns, Node, Jest, Next.js, Express, Vite.

## Concepts

- [[Deterministic Agent Guardrails]]: lint rules as the executable form of a team's standards.
- [[Agent Instruction Files]]: `AGENTS.md` gives the "why"; lint gives the guarantee.
- [[Encode Lessons in Structure]]: every observed problem becomes a rule; the same problem does not land twice. Compare resolution 12 of [[2026-12-06 No AI Slop Manifesto]].
- [[Feedback Loops]] and [[Forward Pressure and Back Pressure]]: automatic feedback that the agent uses to correct itself.
- [[Definition of Done]]: "lint green".
- [[Ratchet]]: rules that start as warnings and become errors, and stop regressions.
- [[AI Slop]]: the talk [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]] names this plugin under "fight slop with lint rules". Neither raw file uses the word "slop".
- Compare [[2026-12-06 anti-slop Oxlint Rules README]]: also meant to be adapted, not imported.

## Notable Quotes

- "Linters, once 'style cops,' become the authoritative, executable spec for 'how we build here'." ([[raw/software-factories/web/factory-using-linters-to-direct-agents]])
- "Linting is our first response, not an afterthought." ([[raw/software-factories/web/factory-using-linters-to-direct-agents]])
- "Our recommendation is NOT to simply import this package." ([[raw/software-factories/web/factory-eslint-plugin-readme]])

## Open Questions

- The post gives no data for its claims of fewer human iterations, faster lead times or fewer outages ([[raw/software-factories/web/factory-using-linters-to-direct-agents]]).
- "Lint passing" as a proxy for conformance is the post's position. The manifesto says linters "are useful but not sufficient" ([[2026-12-06 No AI Slop Manifesto]]). Inference: the two are compatible if lint is one gate among several, but the post's phrase "definition of Done" reads stronger than that.
- The post describes type-aware checks and "dozens" of internal rules; the public plugin has 23 and is not maintained. How close the plugin is to Factory's current internal rules is unknown ([[raw/software-factories/web/factory-eslint-plugin-readme]]).
