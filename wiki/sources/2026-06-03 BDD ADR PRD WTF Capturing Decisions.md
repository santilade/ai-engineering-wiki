---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]"]
related: ["[[Architecture Decision Records]]", "[[Spec-Driven Development]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Context Compaction]]", "[[Agent Skills]]", "[[Feedback Loops]]", "[[Harness Engineering]]", "[[Test-Driven Development]]"]
supersedes: []
superseded_by: []
tags: [software-factories, documentation, architecture, specs, guardrails]
---

A 13-minute talk by Michal Cichra (Safe Intelligence; formerly Microsoft and Red Hat) at AI Engineer Europe (posted 3 June 2026). Humans and LLMs share one trait, limited context, so a product needs written reasons: ADRs record decisions and how they are enforced, PRDs capture why a feature exists, BDD scenarios in Cucumber make the spec executable and readable, and a design system keeps UI consistent. A loop of git hooks, CI, linters and focus skills enforces it all, so agents stay on track through 20 to 50 context compactions per session ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). Video: https://www.youtube.com/watch?v=504PvfXou5Y

## Key Points

### WTF: the context problem

- "Humans and LLMs share one trait. Limited context": people forget and leave, LLMs compact and have no memory between sessions. Questions pile up (why this flow, what problem this solves, why the code is shaped like this, where something belongs) and "you may not have the founding engineer to answer"; AI makes this show up sooner (01:26–02:03) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]).

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-01-26.jpg]]

### ADRs: why, and how it is enforced

- An ADR records why you do something and how you enforce it, with examples by reference docs and code snippets; Safe Intelligence has about 50 ADRs defining the product's architecture. There is no required format, and text cannot enforce itself: "you still need a tool", but the tool's error names the rule so the agent looks up the ADR for the reason and the fix. ADRs can declare which files they concern (02:03–03:26) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Architecture Decision Records]].
- Slide example, ADR 038 "No ORM queries in templates": frontmatter `status: Accepted`, `enforced_by: import-linter`, `file_patterns` for templates and template tags; context "templates called .filter() and .count() directly, making N+1 queries invisible until production"; decision "templates receive only pre-fetched typed data. ORM models are banned from the template layer"; enforced by import-linter blocking ORM imports in templates (02:46) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]).

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-02-46.jpg]]

### PRDs: capture product goals

- A light product requirements document per feature: why it exists, what problem it solves, what outcome is expected, and the user's journey through the app; slide questions also ask "Does this still matter? Should we keep it? Can we delete it?". It is "not just for the agents, but also for you 6 weeks from now" (03:26–04:07) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]).

### BDD: close the loop spec-driven development leaves open

- With spec-driven development, "how do you validate that the product actually adheres to the spec? It's a markdown document". "One thing harder than reading AI code is reading AI tests." BDD scenarios in Cucumber are an intermediate layer: readable and executable, "definitely easier to review than your average tests", linked to PRDs and critical user journeys; step definitions run them as code (04:07–06:00) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Spec-Driven Development]].

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-05-58.jpg]]

### Design system

- Consistent UIs with agents are "another level of hard": document the visual language (what a primary button looks like) and rules ("only one primary button visible on a page"), define components and patterns with previews the agents can see, review them, and compose larger pieces from reused small ones; enforce rules such as no inline styles (06:00–07:21, 12:08) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]).

### The loop needs a harness

- "If you can't measure it, you can't enforce it" (slide): rules run on commit, on push and on PR. Git hooks and CI run the same commands, so an agent that skips the hooks is caught in CI: linters, formatting, type checks, code duplication, architecture checks, document linting (tests run in CI, not in hooks). Style is no longer a review topic: "they are rules and they are enforced and they are automated" (07:21–08:48) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-07-44.jpg]]

- Enforced architecture through import boundaries: the end-to-end BDD suite may not import any module that could reach the database, so tests use only the browser; rendering templates cannot touch the database, "so we know that there are no N+1 queries ever". "You cannot keep finding them. You need to prevent them entirely." A violating commit is rejected with a link to the ADR; the agent reads it, fixes and iterates (08:48–09:49) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Encode Lessons in Structure]].

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-08-48.jpg]]

### One loop, different focus

- The loop (work, push, feedback, iterate) stays the same; skills change its focus: an ADR skill finds ADRs and the code they affect, a PRD skill likewise, a UI loop skips many checks and iterates fast in a browser, a test skill picks tests by coverage and changed files, and a goal-execution skill keeps the model's decisions for later review (09:50–11:04) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Agent Skills]].
- Drawbacks: it is context-heavy (half the context can go on research) and the feedback loop is slow, "but that's the goal": long-running autonomous sessions under your rules. He has "no fear of context compacts": his sessions run 20 to 50 compactions "because the important things survive and the agent will always look them up again" (11:04–11:48) ([[raw/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-06-03-bdd-adr-prd-wtf-capturing-decisions-for-humans-and-ai-alike/00-11-48.jpg]]

## Entities

- Safe Intelligence and its agent-testing product Spec27, Michal Cichra, Cucumber, import-linter: plain mentions (single source).

## Concepts

- [[Architecture Decision Records]] (with enforcement metadata), [[Spec-Driven Development]] (BDD as the executable layer), [[Deterministic Agent Guardrails]] (hooks and CI running the same tasks), [[Encode Lessons in Structure]] (import boundaries make N+1 impossible), [[Context Compaction]], [[Agent Skills]] (focus skills), [[Feedback Loops]], [[Harness Engineering]], [[Test-Driven Development]] (BDD as its readable sibling).

## Notable Quotes

- "One thing harder than reading AI code is reading AI tests" (04:30).
- "You cannot keep finding them. You need to prevent them entirely" (09:16).
- "If you can't measure it, you can't enforce it" (slide, 07:44).

## Transcript Corrections

- 00:22 "Spec 27" → "Spec27" (slide logo)
- 09:16 "force the module to the models to iterate without database" → paraphrased (garbled)

## Open Questions

- Cichra reports 20–50 compactions per session as fine because rules live in hooks and CI and agents re-read the docs; others on [[Context Compaction]] treat compaction as lossy and prefer fresh windows. His evidence is experience, not measurement.
- Whether BDD scenarios that agents write are actually reviewed more than ordinary tests is asserted, not measured.
