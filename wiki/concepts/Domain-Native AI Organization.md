---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs]]"]
related: ["[[2026-05-16 How to Leverage Domain Expertise]]", "[[Chris Lovejoy]]", "[[AI Product Engineering]]", "[[Evaluation Engineering]]", "[[Human Evaluation]]", "[[Self-Improvement Loop]]", "[[Taste]]", "[[Product Engineer]]", "[[Enterprise AI Adoption]]", "[[Error Analysis]]"]
supersedes: []
superseded_by: []
tags: [product, evals, vertical-ai, org-design, enterprise]
aliases: [Oracle-Evaluator-Architect, Oracle Evaluator Architect, Domain Expertise in AI Products, Domain Experts, Principal Domain Expert, Vertical AI]
---

A domain-native AI organization builds a vertical AI product around a domain expert placed where their judgment shapes quality. [[Chris Lovejoy]]'s framework names three placements: the Oracle, who assesses outputs and improves the product directly; the Evaluator, who defines and measures quality while engineers improve; and the Architect, who designs systems that improve from usage. His claim is that "winning in vertical AI is an organizational problem", because "appraising AI quality requires judgment" and judgment requires domain expertise ([[2026-05-16 How to Leverage Domain Expertise]]).

## Explanation

- Choosing (decision tree): if quality cannot be measured in metrics, use an Oracle, or decentralized Oracles when one person is not enough; if it can, use an Evaluator while manual iteration is fast enough, and an Architect when it is not ([[2026-05-16 How to Leverage Domain Expertise]]).
- Roles evolve with scale: start as Oracle; move when the current role breaks, and only where measurement (for Evaluator) or automated improvement (for Architect) is possible ([[2026-05-16 How to Leverage Domain Expertise]]).
- Skills: the core is direct experience of the use case, not just the profession; Evaluators add data-science intuition and statistics, Architects experience of LLM products and engineering ([[2026-05-16 How to Leverage Domain Expertise]]).
- Placement rules: one principal domain expert accountable for AI quality; real ownership rather than an advisory role; hire for breadth so the Oracle can become the Evaluator or Architect ([[2026-05-16 How to Leverage Domain Expertise]]).

![[raw/assets/product/ai-engineer/2026-05-16-how-to-leverage-domain-expertise-chris-lovejoy-notius-labs/00-03-02.jpg]]

## Examples

- Oracle: Granola's first employee, a writer, still owns meeting-note quality, since no meeting note is objectively perfect ([[2026-05-16 How to Leverage Domain Expertise]]).
- Decentralized Oracles: Tandem's medical scribe, with doctors per country and specialty maintaining thousands of prompt variants ([[2026-05-16 How to Leverage Domain Expertise]]).
- Oracle to Evaluator to Architect: Anterior's prior authorization, where quality is measurable (approve or escalate) but policy interpretation varies by customer ([[2026-05-16 How to Leverage Domain Expertise]]).
- Failure: two senior clinicians with no final say and only advisory roles; slow progress, and both left within 12 to 18 months ([[2026-05-16 How to Leverage Domain Expertise]]).

## Related Ideas

- [[AI Product Engineering]] (hub): Mike Krieger's view that startups win by being "laser obsessed" with a vertical ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).
- [[Evaluation Engineering]] and [[Human Evaluation]] (the Evaluator's tools), [[Self-Improvement Loop]] (the Architect's), [[Taste]] (why some domains stay with Oracles), [[Product Engineer]].
- See also: [[Error Analysis]].

## Open Questions

- Single source: the framework is one practitioner's synthesis from the companies he worked with or knows.
