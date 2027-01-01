---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]"]
related: ["[[Domain-Native AI Organization]]", "[[Chris Lovejoy]]", "[[AI Product Engineering]]", "[[Evaluation Engineering]]", "[[Human Evaluation]]", "[[Error Analysis]]", "[[Self-Improvement Loop]]", "[[Taste]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]"]
supersedes: []
superseded_by: []
tags: [product, evals, vertical-ai, org-design]
aliases: [How to Leverage Domain Expertise, The Domain-Native AI Organization Talk, Chris Lovejoy Talk]
---

A 25-minute AI Engineer Europe talk (slides dated 10 April 2026, posted 16 May) by [[Chris Lovejoy]], a medical doctor turned AI engineer (Tandem, Anterior; founder of Notius Labs at the time), titled on its slide "The Domain-Native AI Organization". His thesis: "winning in vertical AI is an organizational problem", not a model problem. Appraising AI quality requires judgment, and judgment requires domain expertise, so the question is how to place the domain expert: as an Oracle (assesses and improves directly), an Evaluator (defines and measures quality while engineers improve) or an Architect (builds systems that improve from usage). A decision tree picks the role; case studies from Granola, Tandem and Anterior show each; and he recommends hiring one principal domain expert early, with ownership and breadth, who evolves with the product ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

Video: https://www.youtube.com/watch?v=kfSDc2eVLo4

## Key Points

### Vertical AI is an organizational problem

- His earlier talk ("How to Build an LLM-Native Expert System", World's Fair 2025, about 100,000 views across platforms) argued that the system for incorporating domain insights matters more than model or pipeline sophistication, and named the last-mile problem of fitting a customer's specific workflows. The most common follow-up: "how should I build my org to enable this?" (01:30–02:22) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).
- Slide "My bet for vertical AI applications": winning is an ~~model~~ organizational problem. Vertical AI is pitched as moving from a roughly $50B vertical-SaaS market into labor spend (NFX, Bessemer, Harvey's $11B valuation on slides), yet "~50% of generative AI projects were abandoned in 2025" (Gartner, slide). His reason: products built without deep understanding of the workflows automated; "frontier models are good enough", the gap is operationalizing expert judgment around them (02:24–04:12) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).
- Three common mistakes mapped to three questions: not hiring domain experts or too late (do I need one?), hiring the wrong kind (who?), not fitting them into the org (how to leverage them?) (04:12–04:43) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-04-42.jpg]]

### Do you need a domain expert?

- Yes: "Appraising AI quality requires judgment. Judgment requires domain expertise" (slide). Expertise can be formal (doctors, lawyers) or informal, and may already sit in the company, to be empowered rather than hired (04:43–05:59) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

### Oracle, Evaluator, Architect

- Building an AI product is a loop of assess and improve. The Oracle does both: reads outputs and traces, then tweaks prompts or adds documents and tools. The Evaluator assesses in a more complex way, defining storable metrics and a system to collect them (a user north-star metric, hired expert reviewers on a subset, LLM-as-judge), while engineers improve. The Architect designs a system that does both with little human in the loop (05:59–08:46) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).
- Decision tree (slide): can you measure performance in metrics? No: Oracle, or decentralized Oracles if one person is not enough. Yes: is manual iteration fast enough? Yes: Evaluator; no: Architect (08:52–09:46) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).
- Roles evolve: start as Oracle in a small startup; progression is necessary when the role breaks at current scale, possible toward Evaluator only if quality can be measured reliably, and toward Architect if improvement can be automated (10:08–10:46) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-08-52.jpg]]

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-10-46.jpg]]

### Case studies

- Granola (AI meeting notes, valued past $1B): its first employee, Jo Barrow, a writer and journalist, wrote all the prompts after extensive research and talks with users, and remains the primary gatekeeper of AI quality, still largely an Oracle at scale (with evals and tooling for others). It fits because "there's no objectively perfect meeting note" (taste) and the note is the one core output, so direct review scales (10:46–12:26) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]). See [[Taste]].
- Tandem (medical AI scribe): the first domain expert, Roy Pekny (doctor, then McKinsey), reviewed notes and updated prompt templates; as it scaled, one person could not, so Tandem moved to decentralized Oracles, hiring doctors across countries and specialties and updating the platform for a long tail of prompt customizations (thousands of variants). It fits because medical expertise is required, note quality is partly subjective, and variations need many experts (12:26–14:04) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).
- Anterior (prior authorization in the US): Lovejoy, the first technical employee, built the product and reviewed outputs as a clinician (Oracle); then defined metrics and failure modes, built a review dashboard and hired clinicians (Evaluator); then, because customers interpret prior-auth policies differently, designed methods for automated improvement (Architect). It fits because quality is measurable (approve or escalate, correct or incorrect on the medical evidence), needs clinical reasoning, and varies by customer; Oracle experience of failure modes informs how to assess and improve (14:04–16:59) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]). See [[Self-Improvement Loop]].

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-16-24.jpg]]

### Skills by role

- Oracle: relevant domain expertise, meaning direct experience of the use case (a doctor is not enough for medical coding); also prompting and context engineering, attention to detail, customer communication (17:00–18:05). Evaluator: domain expertise plus data-science intuition; also statistics, industry connections for hiring reviewers, leadership, product management (18:05–18:57). Architect: domain expertise plus experience of LLM-powered products and their levers; engineering skills help (18:57–19:25) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

### How to leverage them

- Define a principal domain expert, one person accountable for AI quality, to "move faster by avoiding consensus by committee" (19:26–20:24). Give them ownership, in the room for decisions, not a consultant; a failure case: two senior clinicians with no clear final say and an advisory role made slow progress, and both left after 12 to 18 months, taking context with them (20:24–21:43). Hire for breadth and pair gaps (a statistician) so the person can evolve from Oracle to Evaluator or Architect: "your best Architect or Evaluator might be your former Oracle" (21:43–23:00) ([[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]).

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-23-10.jpg]]

## Entities

- [[Chris Lovejoy]] (speaker). Granola, Tandem, Anterior, Notius Labs, Gartner, Bessemer, NFX (plain mentions).

## Concepts

- [[Domain-Native AI Organization]] (created from this talk), [[AI Product Engineering]], [[Evaluation Engineering]], [[Human Evaluation]] (hired clinician reviewers), [[Error Analysis]] (failure modes), [[Self-Improvement Loop]] (the Architect's systems), [[Taste]].

## Notable Quotes

- "Winning in vertical AI is an organizational problem." (02:32)
- "There's no objectively perfect meeting note." (11:36)
- "Your best Architect or Evaluator might be your former Oracle." (slide, 23:00)

## Transcript Corrections

- 00:36 "trading and building models" → "training and building models" (context)
- 01:00 "a Square Back startup" → "a Sequoia-backed startup" (inference: context)
- 04:02 "front-end models" → "frontier models" (inference: context)
- 10:51 "Granoola" → "Granola" (slide, VOCABULARY.md); "Joe" → "Jo" (slide "Jo Barrow")
- 12:26 "Roy" → Roy Pekny (slide)
- 17:28 "content engineering" → "context engineering" (slide)
- 17:28 "insight into detail" → "attention to detail" (slide)

## Open Questions

- The architect-role slide on skills was not captured among the frames; that part is from the speech.
- The Gartner 50% figure is shown with a source link on the slide; the wiki has no other source for it.
