---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]", "[[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]", "[[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]", "[[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]", "[[raw/product/ai-engineer/2026-07-05-the-missing-layer-after-launch-raphael-kalandadze-wandero-ai]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]", "[[raw/product/ai-engineer/2026-11-19-what-it-takes-to-set-intelligence-free-fabian-hedin-cto-lova]]", "[[raw/product/ai-engineer/2026-01-19-how-metr-measures-long-tasks-and-experienced-open-source-dev]]", "[[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]", "[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]", "[[raw/enterprise/ai-engineer/2026-05-28-most-enterprise-agentic-projects-are-doomed-heres-why-jess-g]]", "[[raw/enterprise/ai-engineer/2026-08-29-which-ai-startups-actually-land-enterprise-contracts-brian-l]]"]
related: ["[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[Product Engineer]]", "[[Taste]]", "[[Capability Overhang]]", "[[Anthropic]]", "[[Claude Tag]]", "[[Agentic Web]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Generative UI]]", "[[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]", "[[2026-05-16 How to Leverage Domain Expertise]]", "[[Domain-Native AI Organization]]", "[[2026-08-28 Productionizing LLM Gateways]]", "[[Model Gateway]]", "[[2026-07-05 The Missing Layer After Launch]]", "[[2026-07-23 Notion's Token Town]]", "[[2026-11-19 What It Takes to Set Intelligence Free]]", "[[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]", "[[2026-04-21 Taste and Craft with Tuomas Artman]]", "[[Linear]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Enterprise AI Adoption]]", "[[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]", "[[2026-08-29 Which AI Startups Actually Land Enterprise Contracts]]", "[[Chris Lovejoy]]"]
supersedes: []
superseded_by: []
tags: [product, hub, startups, inference-economics, enterprise]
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
- From the buyer's side (Brian Lewis, Millennium): about 5% of demo calls end in a contract; startups lose on vaporware the buyer's platform team can rebuild in six weeks, pricing that does not reflect value, integrations not shown on day one and security basics; the winners have working security architecture, responsive support engineers, an admin API from the start and a 90-day plan that deploys into the buyer's cloud ([[2026-08-29 Which AI Startups Actually Land Enterprise Contracts]]).

### Measure adoption, not intent

- Stated demand does not predict use: 78% of Bumble users shown AI photo feedback said they wanted it, 10 to 15% used it in the A/B test; adoption rose only when the feature was offered inside flows users already took (Supriya Subudhi, Bumble, October 2026) ([[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]).
- A positive A/B test "is actually just where the journey begins": read real outputs and segments (the average hid tips telling smiling people to smile more), count the per-use cost that grows with success (the best model cost about 10x), re-test on the model you can afford (a cheaper model shrank the effect, so the win belonged to the model), and clear each market legally (the feature stayed US-only) ([[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]).
- Self-reports mislead for productivity too: developers in [[METR]]'s RCT believed AI sped them up by about 20% while measured task time rose about 19% (Joel Becker, November 2025) ([[2026-01-19 How METR Measures Long Tasks and Developer Productivity]]).

### Infrastructure trade-offs users feel

- An LLM gateway cannot maximize availability, latency, guardrails and cost at once under degradation; which one to give up is a product decision per use case, and "Something went wrong, please try again" is the visible cost of streaming, which trades away fallback for perceived speed (Kanish Manuja, Twilio, June 2026) ([[2026-08-28 Productionizing LLM Gateways]]). See [[Model Gateway]].
### Operate after launch

- Shipping is the easy part (Raphael Kalandadze, Wandero AI, July 2026): Wandero shipped its first product in 3 weeks (~300K lines, ~$35K; self-reported), but agent failures hide in conversations, so the team runs agents to operate its agent: a log monitor, a root-cause PR reviewer, a session analyzer that scores every session, and a computer-use QA agent. "The loop is the product": everyone can have the same model and harness; the internal loop is the edge ([[2026-07-05 The Missing Layer After Launch]]). See [[Agent Observability]].

### Win on product, not tokens

- Cost is "a structural barrier to entry" and the application layer buys tokens from labs that also sell first-party products, at a surcharge on a surcharge: "your supplier is your competitor" (Sarah Sachs, [[Notion]], July 2026). The defensible value is product: data flywheels (reinforcement fine-tuning on open weights, less dependence on frontier pricing) and product moats (UI, orchestration, architecture, integrations). "Build the best product that uses many models"; "bet on the frontier, not on the lab" ([[2026-07-23 Notion's Token Town]]).
- Match the model to the task: moderate tasks (inbox triage, meeting summaries, changing a database field) do not belong on the frontier model, and deterministic jobs do not need an LLM at all; keep the ability to walk away from any provider, because "optionality is your leverage" ([[2026-07-23 Notion's Token Town]]). See [[Model Routing]], [[Inference Economics]], [[Open-Weight Models]].

### Sell outcomes, not code

- For [[Lovable]] (Fabian Hedin, November 2026) the user's output "is a product or or a business", not code, so the platform wraps the coding agent with cloud primitives and business capabilities (payments, email, SEO, ads, analytics) that the agent can inspect, and closes an outer loop on conversions; the company "almost failed" by building a multi-agent framework before the models could carry it ([[2026-11-19 What It Takes to Set Intelligence Free]]).


### Say no when building is cheap

- Tuomas Artman ([[Linear]], April 2026): with agents "it's just too easy to say yes"; engineering cost used to force thinking before building, and shipping every request makes products convoluted. Linear groups requests to root causes and still says no to most. With competitors able to copy any feature set, quality is the advantage, yet it cannot be A/B tested: users drift to the better product over time (the Uber Pool and Lyft example) ([[2026-04-21 Taste and Craft with Tuomas Artman]]). Compare [[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]], where a positive A/B test started the decision; Artman's point is that quality never shows in one.
- Where the speed goes: hand agents the work that needs no design judgment (single-shot bug fixes, automatic assignment under a zero-bug policy) and keep people on deciding what to build and how it feels ([[2026-04-21 Taste and Craft with Tuomas Artman]]). See [[Taste]], [[Issue Triage]].

### No moat in features

- When agents can build any feature, a feature list is no moat: "if we can do that and if we prove it then any of our competitors could as well" (Quinn Slack, [[Amp]], November 2026). Amp differentiates on users loving it after use, daily change ("opposite release cycles" to enterprise software) and a bug loop that fixes a report, finds everyone else affected and emails them with credits after a human approves each email ([[2026-11-25 How 21 People Built a 100M Agent Company]]). The enterprise side of the story is in [[Enterprise AI Adoption]].
- The enterprise version (Accenture, AI Engineer Europe 2026): "in a recursive world where AI codes AI", anything shipped can be cloned once it goes viral, and CRM or ERP data is "a floor, not a fortress"; the moat is the feedback your customers generate, so every feature should produce a signal or act on one ([[2026-05-28 Most Enterprise Agentic Projects Are Doomed]]). See [[Data Flywheel]].

## Related Ideas

- [[Product Engineer]], [[Taste]], [[Capability Overhang]], [[Claude Tag]] (delegation as a product surface), [[Agentic Web]] (assistants as the entry point to services), [[Domain-Native AI Organization]], [[Generative UI]].

## Open Questions

- The first sources are lab insiders (Anthropic, Google DeepMind); the startup claims ("room to be laser obsessed") come from the company whose models the startups build on.
