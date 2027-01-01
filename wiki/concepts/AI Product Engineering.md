---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]", "[[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]", "[[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]"]
related: ["[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[Product Engineer]]", "[[Taste]]", "[[Capability Overhang]]", "[[Anthropic]]", "[[Claude Tag]]", "[[Agentic Web]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Generative UI]]", "[[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]", "[[2026-05-16 How to Leverage Domain Expertise]]", "[[Domain-Native AI Organization]]"]
supersedes: []
superseded_by: []
tags: [product, hub, startups]
aliases: [AI Product Building, Building AI Products, AI Product Development, AI Product Strategy, AI Startups, AI Product Management]
---

AI product engineering is the hub of the wiki's `product` line: how to decide what AI product to build, how much freedom to give the model inside it, how to organize the team that builds it, and where a startup can still win against the labs. Its first source is Mike Krieger's account of how [[Anthropic]] Labs builds ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

## Explanation

### Give the model room

- First-generation AI products "put them too much in a box": limited tools and degrees of freedom meant users learned to ask small. Products should let the model act (Cowork gives knowledge workers a VM with bash so the model can route around a failed PDF parse), and teams should teach users to be "more unreasonable in their usage" (Mike Krieger, Anthropic, 2026) ([[2026-08-27 How Anthropic Builds Lessons from Labs]]). See [[Capability Overhang]].
- Scale with intelligence (Kevin Hou, Google Antigravity, June 2026): "as the model gets better, so should your product"; choose primitives that scale with the next model (dynamic subagents, sidecars, [[Generative UI]]) and be willing to take away what users love (Windsurf's chat sidebar) when the model outgrows it. "Shipping features is now quite easy"; deciding which to add is the job ([[2026-09-27 Get Out of the Model's Way]]).
- Unship primitives that newer models outgrow: Anthropic removed styles, prescriptive and "not really AGI-pilled", in favor of skills; a "project unship" channel collects candidates, and the Microsoft Word problem (many features each used by 4 to 5%) is the trap ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).
- Product surfaces that users cannot tell apart, and that cannot delegate to each other (code, Cowork, chat), are complexity to delete ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

### Organize for bets

- Two-week "persevere or pivot" reviews; most cycles shut something down, by design. Pods form around each bet, the bet lead usually manages nobody, and structure hardens only once a product has traction (Claude Design) ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).
- Build measurement and knobs early: pre-measure every metric you might need, and keep feature flags, ramp-outs and dynamic config changeable in seconds; runtime configuration is "super key" for AI trade-offs ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

### Where startups win

- Labs build products that play to their own integrations; a startup can be "laser obsessed with your particular vertical". Code is cheaper, but "the hard stuff is still hard": knowing the users, reaching them and iterating; "writing code was never the limiting part" ([[2026-08-27 How Anthropic Builds Lessons from Labs]]). Compare [[Product Engineer]] (what engineers do once agents write code) and [[Taste]].
- Vertical AI is "an organizational problem" ([[Chris Lovejoy]], April 2026): appraising quality needs domain judgment, so place a principal domain expert with ownership as Oracle, Evaluator or Architect by whether quality is measurable and manual iteration fast enough; see [[Domain-Native AI Organization]] ([[2026-05-16 How to Leverage Domain Expertise]]).
- Vertical AI in regulated domains, finance as the example: balance free-form, just-in-time analysis with verified data, audit logs and provenance ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).

### Measure adoption, not intent

- Stated demand does not predict use: 78% of Bumble users shown AI photo feedback said they wanted it, 10 to 15% used it in the A/B test; adoption rose only when the feature was offered inside flows users already took (Supriya Subudhi, Bumble, October 2026) ([[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]).
- A positive A/B test "is actually just where the journey begins": read real outputs and segments (the average hid tips telling smiling people to smile more), count the per-use cost that grows with success (the best model cost about 10x), re-test on the model you can afford (a cheaper model shrank the effect, so the win belonged to the model), and clear each market legally (the feature stayed US-only) ([[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]).

## Related Ideas

- [[Product Engineer]], [[Taste]], [[Capability Overhang]], [[Claude Tag]] (delegation as a product surface), [[Agentic Web]] (assistants as the entry point to services), [[Domain-Native AI Organization]], [[Generative UI]].

## Open Questions

- The first sources are lab insiders (Anthropic, Google DeepMind); the startup claims ("room to be laser obsessed") come from the company whose models the startups build on.
