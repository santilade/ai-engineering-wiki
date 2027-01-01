---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-07-10-understanding-is-the-new-bottleneck-geoffrey-litt-notion]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]"]
related: ["[[2026-10-21 Does Code Quality Still Matter]]", "[[Max Kanat-Alexander]]", "[[AI Slop]]", "[[Prototyping]]", "[[Deep Modules]]", "[[Deterministic Agent Guardrails]]", "[[Feedback Loops]]", "[[Ratchet]]", "[[Constraint-Driven Development]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Software Atelier]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Code Explainers]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [software-factories, code-quality, software-design, enterprise]
aliases: [Disposable Software, Durable Software, Disposability, Increasing Disposability, Cost of Rigor, Lowering the Cost of Rigor]
---

A framework from [[Max Kanat-Alexander]] for when code quality matters: software sits on a spectrum from disposable (low consequences, few dependents, near-zero cost to replace or maintain) to durable (lives for years, many dependents, high stakes, continuous maintenance), and engineering rigor should scale with where it sits. Code quality does not matter for disposable software and matters fully for durable software; AI makes disposable software far more common without making durable software go away ([[2026-10-21 Does Code Quality Still Matter]]).

## Explanation

### Why quality mattered in the first place

- Code quality exists only to help people understand a system (its actual behavior) and execute on that understanding (change it correctly and safely); what matters most is understandable structure ([[2026-10-21 Does Code Quality Still Matter]]).
- Every change risks introducing a problem and making the system harder to understand, and the second feeds the first in a cycle that compounds nonlinearly. Quality guards against that compounding risk; where it cannot arise, quality has nothing to protect ([[2026-10-21 Does Code Quality Still Matter]]).

### The four factors

| Factor | Disposable | Durable |
|---|---|---|
| Lifetime and cost of replacement | Replaceable in hours | Lives for years |
| Dependencies (people and systems, change management) | A few, or many who don't care if it changes | Depended on by millions |
| Consequences of failure | "If it doesn't work, I'll just make my own" | Major, potentially business-catastrophic |
| Cost of maintenance | Unimportant or nearly free | Requires continuous maintenance |

- All low is disposable, all high is durable; experienced engineers should err toward durable when estimating ([[2026-10-21 Does Code Quality Still Matter]]).
- "In the future, we will apply engineering rigor to the degree of disposability of the software" ([[2026-10-21 Does Code Quality Still Matter]]).
- Prediction: disposable software becomes "a hundred thousand times more common", while durable software stays the most important and grows in absolute amount, because AI tools also make durable software easier to build ([[2026-10-21 Does Code Quality Still Matter]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-09-10.jpg]]

### Move 1: make systems more disposable

Kanat-Alexander calls this a new discipline of software engineering ([[2026-10-21 Does Code Quality Still Matter]]):

- Isolation (no blast radius): environments with only your own data, no customer data or PII.
- Independence (nothing depends on it): no inbound API calls from other production systems into that environment.
- Redundancy: keep a clunky durable backup so people can vibe code their own front ends; their failures do not matter.
- Limiting scope: software for one person or one event.

### Move 2: lower the cost of rigor

- The cheaper rigor is, the less the disposable/durable estimate matters, and the cheaper it is to be wrong about it when something disposable has to become durable ([[2026-10-21 Does Code Quality Still Matter]]).
- His four examples: standardization (fewer languages, frameworks and protocols to make rigorous), in-workflow tooling (runs without anyone choosing to run it; fast, reliable, few false positives), easy testing (fast, deterministic tests by default; agents can now write in-memory fakes of services), and maximum strictness (all lint rules at maximum from the start) ([[2026-10-21 Does Code Quality Still Matter]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-12-50.jpg]]

## Examples

- Disposable: your own calculator instead of the OS one; a party planner for one party, then thrown away ([[2026-10-21 Does Code Quality Still Matter]]).
- Durable: large systems such as Chromium or 100 to 500 million line mainframe code bases, where every change risks a problem ([[2026-10-21 Does Code Quality Still Matter]]).
- [[Armin Ronacher]]'s year of agent work (November 2026): 141 git repositories started, only 10 to 15 that he keeps working on; friends report the same. A friend's open source project, fully automated with an agent, was turned off when he stopped caring about it ([[2026-11-22 Build the Workshop Before the Software Factory]]). Inference: most of what agents make easy to start ends up disposable in practice, whatever was intended.
- [[Steve Yegge]]'s factory (November 2026): torn down and rebuilt three times, "about every two months"; each new model generation decides the previous one's build has to be burned. He says it still "is really smooth now" ([[2026-11-24 Escape from Trash Mountain]]).
- Durable: [[Dioxus]], a framework where "the code is the product": Jonathan Kelley contrasts research code and prototypes, where quality matters less, with foundational software where any laziness becomes a worse developer experience for the people who build businesses on it ([[2026-09-11 Building Ambitious Software]]).
- Jarred Sumner ([[Bun]]): "It's easier for large projects like this that haven't shipped yet to rewrite than it is to refactor"; the AOT compiler was rewritten five times in 46 days ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Bought SaaS as disposable ([[Amp]], November 2026): Amp built its own CRM in its agent instead of using Salesforce, arguing a team uses about 2% of Salesforce's features and an agent can build that 2% plus another 2% that integrates with the rest of the stack; Quinn Slack predicts the SaaS model of long, growing contracts breaks down ([[2026-11-25 How 21 People Built a 100M Agent Company]]).

## Related Ideas

- [[AI Slop]]: [[Dex Horthy]]'s "Slop is a tool. Not all slop is bad" (vibe coding, prototypes, side projects) agrees with the disposable end ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]); [[Matt Pocock]]'s "bad code is the most expensive it's ever been" describes the durable end ([[2026-04-23 Software Fundamentals Matter More Than Ever]]). Inference: the framework reconciles the two by asking which kind of software is meant.
- [[Prototyping]]: throwaway prototypes are disposable software by design; their rules (no tests, no polish) match the no-rigor end ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[Code Explainers#Microworlds|Microworlds]]: [[Geoffrey Litt]] has agents build throwaway tools (a timeline debugger, a step-through migration console) whose only purpose is to help him understand code; "the point isn't building software to ship" ([[2026-07-10 Understanding Is the New Bottleneck]]).
- [[Deep Modules]]: understandable structure is what durable software needs ([[2026-10-21 Does Code Quality Still Matter]]).
- [[Deterministic Agent Guardrails]], [[Feedback Loops]], [[Constraint-Driven Development]] and [[Ratchet]]: ways to make rigor cheap ([[2026-10-21 Does Code Quality Still Matter]]).

## Open Questions

- Only one source so far. How does a team decide, and record, which systems are disposable? Kanat-Alexander gives the factors but no procedure.
- Inference: an agent's own code inside a durable codebase is not disposable even if it was cheap to write; the factors are about the system, not the cost of writing the code.
- A second source now touches the split: Ronacher's data shows starting is cheap and maintaining is not, but he does not use the disposable/durable terms or say how to choose ([[2026-11-22 Build the Workshop Before the Software Factory]]).
