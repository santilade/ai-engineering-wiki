---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: high
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Gardening Loops]]", "[[Encode Lessons in Structure]]", "[[Deterministic Agent Guardrails]]", "[[Trust Ladder]]", "[[AI Slop]]", "[[Dune Framework]]", "[[poteto]]", "[[pstack]]", "[[Grok Bot]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Context Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, architecture]
aliases: [Codebase as a Garden]
---

[[poteto]]'s view that agent-written code now arrives as a continuous, organic stream, so the codebase and its constraints are the foundations new code grows around, and the engineer's job becomes gardening: keep the codebase pristine so agents copy good patterns.

## Explanation

- In 2024 poteto reviewed about three colleague PRs a day; "today, that number is more like 300"; every engineer is now "a team of hundreds or even thousands of agents" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- The codebase is one of the largest inputs to agents, so input quality matters ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Constraints and guardrails are "the concrete foundations that the new code that your agents write grow around"; the job "is kind of becoming like gardening" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Agents copy workarounds, anti-patterns, deprecated code and tech debt because they look like the established pattern, like weeds spreading; keep the codebase "as pristine as possible so that agents are always copying the good stuff" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- The workbook relays the same idea: a gardener prunes anti-patterns because the codebase is memory; Tan's first reaction to tech debt is a lint rule ("Stop the bleeding first") ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- [[Dune Framework]] was created to implement organic architecture for [[Grok Bot]]: constraints and lint rules that encode lessons from building desktop apps ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- React's `useEffect` is banned in product code and allowed only inside some Dune APIs, so the problem is "categorically eliminated" from review ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- Imperative timers used as quick fixes in Cursor spread because agents wrote comments justifying each one; Grok Bot banned "99% of comments" ([[2026-11-30 poteto Talk Turning Slop Into Gold]]).
- [[pstack]] `/correct`: "Delete old ways and dead code an agent would copy" ([[2026-11-26 pstack Repository Snapshot]]).

## Related Ideas

- [[Gardening Loops]] are the recurring agent jobs that tend the garden (doc-gardening, garbage collection, ban-pattern routines); Organic Architecture is the view of the codebase that motivates them. poteto uses "gardening" in both senses; OpenAI uses "garbage collection" for the jobs.
- [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]]: the foundations are lessons turned into lint, types and architecture.
- [[Trust Ladder]]: architecture and code are its widest layer.
- [[AI Slop]]: what spreads when the codebase holds bad examples.
