---
type: source
created: 2026-12-06
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/web/dmmulroy-anti-slop-readme]]"]
related: ["[[Deterministic Agent Guardrails]]", "[[AI Slop]]", "[[Agent Skills]]", "[[Dex Horthy]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-08-12 show-me Skill Post]]", "[[12-Factor Factories]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-slop, linters, typescript, guardrails, agent-skills]
aliases: [dmmulroy anti-slop, anti-slop README]
---

README of `dmmulroy/anti-slop`, a set of opinionated Oxlint rules that "reject low-evidence and low-signal TypeScript and JavaScript patterns". It has 18 generic rules and 5 optional rules for the Effect library, is meant to be copied into a repository, and tells readers to prefer `cloudflare/oxlint-config` ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

## Summary

- Source: the README only, branch main, of github.com/dmmulroy/anti-slop, fetched on 2026-12-06. Publication date unknown ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The rules are an Oxlint JavaScript plugin (`jsPlugins` in `oxlint.config.ts`), not an ESLint plugin ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The author describes it as a personal ruleset: "the ruleset I use with my work, projects, and team. It reflects my preferences and taste rather than attempting to be a universal coding standard" ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The README does not use the words "AI" or "agent-written code" to describe what the rules reject. It speaks of low-evidence and low-signal patterns ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- [[Dex Horthy]] names this repository in practice 6, "fight slop with lint rules" ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).

## Key Points

### Pointer to cloudflare/oxlint-config

- A notice at the top says: "Prefer `cloudflare/oxlint-config` over anti-slop". That config "has adopted most of anti-slop's rules and is actively maintained by Cloudflare and the Vite team". Use anti-slop only for something that config does not cover ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

### Vendored, not a dependency

- "This project is meant to be vendored". There is no official npm package. A team copies the rules into its repository, reads them and changes them to match its standards ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- Community forks and packages are welcome, but their compatibility and releases belong to their maintainers ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

### Install

- Agent skill: `npx skills add dmmulroy/anti-slop --skill install-anti-slop`, then ask the coding agent to install or configure anti-slop in the repository ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]). See [[Agent Skills]].
  - The skill copies the plugin, installs compatible Oxlint dependencies (it matches an existing Oxlint version), merges the plugin into the existing lint configuration, enables every generic rule and validates the result. In a repository that depends directly on Effect, it also enables the Effect rule group.
  - Update: the same skill stages incoming source separately, uses a three-way merge when the original upstream snapshot is recoverable, keeps local rules and configuration, asks about conflicting policy and new rules, and records provenance. It does not force-replace the vendored directory.
- Manual: copy `src/` into the repository (for example `tools/oxlint/anti-slop/`), install `oxlint` and `@oxlint/plugins` at the same exact version, and register the entry point in `oxlint.config.ts` ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The example configuration ignores agent tooling directories (`.agent`, `.agents`, `.claude`, `.codex`, `.continue`, `.cursor`, `.gemini`, `.opencode`, `.pi`, `.roo`, `.windsurf`) and the vendored plugin itself. It also enables the native rule `oxc/no-accumulating-spread` ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The same settings work under `lint` in a Vite+ config ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

### Generic rules (18)

Grouped by this page; the README gives one flat list ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

- Type evidence, `unknown` and widening:
  - `no-unknown-parameters`, `no-unknown-returns`, `no-unknown-type-aliases`: reject `unknown` on function inputs, in explicit return contracts and in aliases. Exceptions: the `cause` convention and the subject of a type predicate.
  - `no-object-parameters`: rejects `object` on function inputs.
  - `no-unsafe-dictionary-type`: rejects dictionary values typed `unknown`, `any`, `object` or `{}`.
  - `no-known-value-widening`: rejects known expressions that flow into `unknown`, `object` or open-dictionary targets.
  - `no-widen-then-assert`: rejects a local flow that widens a known value and later asserts it back to a narrower type.
- Type assertions:
  - `no-chained-type-assertions`: rejects nested `as` assertions "that fabricate evidence" (example: `input as object as User`).
  - `require-safety-comment-for-type-assertion`: each non-const assertion needs a nearby justification comment. The default marker is `SAFETY`.
- Runtime checks and reflection:
  - `no-runtime-typeof`: requires boundary parsing in place of ad hoc `typeof` narrowing. Existence probes against `"undefined"` are allowed.
  - `no-reflect-apply`, `no-reflect-get`: reject `Reflect.apply` and `Reflect.get` in favor of typed calls and typed property access.
- Collections and objects:
  - `no-array-filter-map`: rejects adjacent eager `filter`/`map` passes on arrays; lazy iterator pipelines are allowed.
  - `no-reduce-accumulator-copy`: rejects copies of the accumulator inside reducers; it complements `oxc/no-accumulating-spread`.
  - `no-conditional-empty-object-spread`: reports object spreads that use a conditional `{}` branch to omit fields. No autofix.
- Tests: `no-module-mocking` rejects Vitest and Jest `mock`, `doMock` and `unstable_mockModule` calls "in favor of real dependency seams".
- Naming and layout:
  - `no-shape-in-symbol-names`: rejects the substring `shape` in locally owned symbol names (example: `UserShape`).
  - `require-readable-spacing`: autofixes missing blank lines between declarations, before control flow and returns, and after blocks.

### Effect rules (5, opt-in)

- The Effect rules live in a separate plugin, `anti-slop-effect`, so that projects without Effect do not get Effect architecture policy ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- Rules: `no-manual-effect-error-tag`, `no-manual-tag-comparison`, `no-manual-tagged-construction`, `no-service-constructor-imports`, `prefer-effect-match` ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

### Limits of the analysis

- The rules use Oxlint's ESTree and lexical-scope APIs, not a TypeScript type checker. They resolve aliases in the same file, but do not infer imported type definitions or cross-file call signatures ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- Several rules have no autofix on purpose, because the rewrite cannot be proved safe from syntax (for example `no-array-filter-map` and `no-reduce-accumulator-copy`) ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

### Development

- `src/` is canonical. `pnpm check` runs Oxlint, every RuleTester suite, TypeScript typechecking and a check that the skill's bundled copy is identical to `src/`. License: MIT ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).

## Entities

- dmmulroy: GitHub account that owns the repository. The README gives no full name and no employer ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]). Inference: the same person as "Dillon Mulroy" (`@dillon_mulroy`) in [[2026-08-12 show-me Skill Post]], because the handles match; no source in the wiki states this.
- [[Dex Horthy]]: cites the repository in a talk ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Passing mentions: Cloudflare, the Vite team, Oxlint, Vite+, Effect, Vitest, Jest, Zod, ESLint Stylistic (vendored comment-aware engine, MIT), skills.sh.

## Concepts

- [[Deterministic Agent Guardrails]]: lint rules as a check that an agent cannot argue with.
- [[AI Slop]]: the repository name; the README defines its target as low-evidence and low-signal patterns.
- [[Agent Skills]]: the install and update path is an agent skill.
- Compare [[2025-09-05 Using Linters to Direct Agents]]: Factory's ESLint plugin also tells readers not to import it as a package, but to adapt the rules.

## Notable Quotes

- "Opinionated Oxlint rules that reject low-evidence and low-signal TypeScript and JavaScript patterns." ([[raw/software-factories/web/dmmulroy-anti-slop-readme]])
- "This project is meant to be vendored, not treated as a fixed npm dependency." ([[raw/software-factories/web/dmmulroy-anti-slop-readme]])

## Open Questions

- Rule count: the talk says the repository has about 100 rules ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). The README lists 23 (18 generic and 5 for Effect) ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]). It is not known which count the speaker meant; `cloudflare/oxlint-config` is not in `raw/`.
- Author and employer: the talk calls the author a principal engineer at Cloudflare ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). The README does not say this. Its only statement about Cloudflare is that Cloudflare and the Vite team maintain `cloudflare/oxlint-config` ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
- The README gives no data on the effect of the rules on agent output ([[raw/software-factories/web/dmmulroy-anti-slop-readme]]).
