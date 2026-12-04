---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/jev]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[pstack]]", "[[poteto]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Organic Architecture]]", "[[Gardening Loops]]", "[[Inner Loop and Outer Loop]]", "[[Dune Framework]]", "[[Software Factory]]", "[[Matt Pocock Skills]]", "[[Assistance vs Automation]]", "[[Code Review Agents]]", "[[Agent Verification]]", "[[TypeSafe AI]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-quality]
aliases: [Slop, Deslop, Unslop, Slop Cannon]
---

AI slop is low-quality agent output, in code or prose, that looks plausible but adds noise, workarounds or AI tells ([[2026-11-26 pstack Repository Snapshot]]). As agent volume rises, the sources treat preventing and cleaning slop as a core job: through constraints, verification and brakes rather than manual cleanup ([[2026-11-30 poteto Talk Turning Slop Into Gold]]) ([[2026-11-27 Matt Pocock Skills Repository]]).

## Explanation

### Why slop appears

- poteto: "if your inner coding loop produces slop, then automating that loop just produces more slop", and costs more tokens ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- "Anything that requires nuance to use well often leads to slop" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Agents use markdown and code comments to justify not doing the right thing, and over-rotate on a single correction ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Codex replicates existing patterns, bad ones included ([[2026-02-11 OpenAI Harness Engineering]]).
- Diego Almeida (TypeSafe AI): AI is unreliable, so it cannot be trusted with decisions that cost the user; the cost is pushed onto others, and that becomes slop ([[2026-11-30 TypeSafe AI Reliable Intelligence Talk]]).

### Responses

- pstack exists because AI "writes too much slop code"; its goal is "less, but higher quality code", and "throughput without quality is not a goal" ([[2026-11-26 pstack Repository Snapshot]]).
- Prevent by construction: Grok Bot bans React `useEffect` in product code, so the problem is "categorically eliminated" from code review ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). See [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]].
- Brakes: Matt Pocock's software-factory skill says "Every trigger is an accelerator. Accelerators without brakes make a slop cannon"; the brakes are automated checks, automated review and human review ([[2026-11-27 Matt Pocock Skills Repository]]).
- Background cleanup: OpenAI's weekly manual "AI slop" cleanup (every Friday, 20% of the week) did not scale; golden principles became mechanical rules, and background Codex tasks open small refactoring PRs, like garbage collection ([[2026-02-11 OpenAI Harness Engineering]]). See [[Gardening Loops]].
- Cleaners in pstack: `/deslop` (code, from `cursor-team-kit`) removes narrating comments, unsupported guards, dead compatibility paths and unrelated edits; `/unslop` (prose) cuts AI tells; `/no-comments` hands comments to a reviewer that did not write them ([[2026-11-26 pstack Repository Snapshot]]).
- `/unslop` rules include no AI vocabulary (delve, crucial, pivotal, showcase, testament), no em or en dashes, no "not just X but Y", no forced threes, no colon as a mid-sentence connector, at most one hedge, and no abstract metaphor nouns (substrate, harness, surface, flywheel) ([[2026-11-26 pstack Repository Snapshot]]).

## Examples

- "When you have solid foundations and good organic architecture, you can turn slop into gold" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).

## Related Ideas

- [[Inner Loop and Outer Loop]]: fix the inner loop before automating the outer one.
- [[Organic Architecture]] and [[Gardening Loops]]: keep the codebase clean so agents copy good patterns; poteto frames it as gardening, OpenAI as garbage collection.
- [[Assistance vs Automation]]: TypeSafe AI places slop on the assistance side.
- [[Code Review Agents]] and [[Agent Verification]]: the review and proof layers that catch slop before merge.
