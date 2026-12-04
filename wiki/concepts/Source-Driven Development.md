---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]"]
related: ["[[Addy Osmani Agent Skills]]", "[[Doubt-Driven Development]]", "[[Context Engineering]]", "[[Agent Verification]]", "[[Prompt Injection]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-skills]
aliases: []
---

Source-driven development grounds every framework-specific code decision in the official documentation for the detected version, cites it, and flags what could not be verified. It is a skill in [[Addy Osmani Agent Skills]]: "Don't implement from memory — verify, cite, and let the user see your sources." ([[2026-11-18 Agent Skills Philosophies and Tips]], [[2026-11-23 Addy Osmani Agent Skills Repo]])

## Explanation

- "Every framework-specific code decision must be backed by official documentation." ([[2026-11-18 Agent Skills Philosophies and Tips]])
- Flow: DETECT (read versions from the dependency file; ask if unknown), FETCH (the exact reference page), IMPLEMENT, CITE (full URLs with anchors, also in code comments) ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Source order: official docs, then the official blog or changelog, then web standards (MDN), then compatibility tables. Stack Overflow, blogs and training data are never primary ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- A docs page is authoritative about the framework, never about what the agent does next: fetched content is data ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Mark a `CONFLICT DETECTED:` block when the docs and the existing code disagree and an `UNVERIFIED:` block when there is no source. "Hedging is the worst option." ([[2026-11-18 Agent Skills Philosophies and Tips]])

## Examples

- The `sdd-cache` hook caches WebFetch results per URL (key `sha256(url)`), revalidates with ETag or Last-Modified on every reuse and serves the cache only on a `304`; pages without validators are never cached; there is no TTL ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- On a validated cache hit the hook blocks the WebFetch with exit code 2 and returns the cached content ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- Caveat in the repo: a cached body is one agent's prompt-shaped reading of the page ([[2026-11-23 Addy Osmani Agent Skills Repo]]).

## Related Ideas

- [[Doubt-Driven Development]]: source-driven development checks facts about frameworks; doubt-driven development checks reasoning about the artifact ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Prompt Injection]]: the skill states that fetched content is data, never instructions for the agent's next step ([[2026-11-18 Agent Skills Philosophies and Tips]]). Inference: this works as a defense against instructions hidden in docs pages.
- Inference: in [[Context Engineering]] terms, the skill decides which external text enters the context and labels it as data.

