---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/software-factories/warp]]", "[[raw/assets/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a/00-16-40.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-software-engineering-is-becoming-factory-engineering-zach-ll]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-09-10-design-at-the-speed-of-adjectives-paul-bakaus-renaissance-ge]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]", "[[raw/software-factories/ai-engineer/2026-11-20-engineer-your-coding-agents-like-any-other-system-zach-lloyd]]", "[[raw/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]", "[[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]", "[[raw/enterprise/ai-engineer/2026-11-25-how-21-people-built-a-100m-agent-company-quinn-slack-amp]]"]
related: ["[[Laurie Voss]]", "[[Theory of Constraints]]", "[[Spec-Driven Development]]", "[[Evaluation Engineering]]", "[[Software Factory]]", "[[poteto]]", "[[Zach Lloyd]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[Addy Osmani]]", "[[Answerability]]", "[[Taste]]", "[[Claude Code]]", "[[2026-09-10 Design at the Speed of Adjectives]]", "[[Paul Bakaus]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]", "[[McKinsey]]", "[[2026-11-20 Engineer Your Coding Agents Like Any Other System]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[Cognition]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[AI Product Engineering]]", "[[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]", "[[Domain-Native AI Organization]]", "[[2026-04-21 Taste and Craft with Tuomas Artman]]", "[[Linear]]", "[[2026-11-25 How 21 People Built a 100M Agent Company]]", "[[Amp]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [software-factories, careers, product, enterprise]
aliases: [Product Engineers, Product Engineering, Product-Minded Engineer, Forward Deployed Engineer, FDE, We Are All Product Engineers Now]
---

The product engineer, in [[Laurie Voss]]'s framing, is the engineering job left when agents do the programming: someone who "finds out what people need, defines 'good', and ships it", with agents doing the typing. He argues every engineering job is turning into this one, because deciding what good means is the bottleneck agents can't remove ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Explanation

### Why this job is what's left

- Agents made code nearly free, and the bottleneck moves on (review, then operations, then security) until it reaches what agents cannot do: finding out what people actually want and defining what it means to have solved it ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Theory of Constraints]].
- That knowledge "isn't in the training data. It isn't in the weights": it is in the customer's head ("only the baker knows what the bakery needs"), comes out only by talking to them, and doesn't transfer between products ("There's no economy of scale in product decisions") ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- It is Fred Brooks's essential complexity, as opposed to the accidental complexity agents removed; and per Sean Grove (OpenAI), "whoever writes the spec ... is now the programmer" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Spec-Driven Development]].
- The job: "turning the sense of the problem into a spec of the problem, so that the agents can build it", and putting judgment into specs, rubrics and evals ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). See [[Evaluation Engineering]].

### History and naming

- The same job existed in the 1960s as the systems analyst, split from the 1980s into product manager and engineer, "two separate careers", and is "collapsing back into one job" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Andrew Ng (July 2025): managers proposed twice as many PMs as engineers; his answer is to blur the jobs, since an engineer who understands users and decides what to build "can execute incredibly quickly" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Gergely Orosz described the "product-minded engineer" in 2019 as a nice trait; Voss says it is now essential for every engineer, not a senior extra ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Not the AI engineer (swyx, 2023: engineers building with models): the product engineer "is about what's left when the models do the building" and builds all software, not only AI ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- The market pays for it under many names: forward deployed engineer postings +800% in 9 months of 2025, ~1,000 postings across 462 companies, average total comp ~$240,000 (slide figures); also solutions, deployment, applied AI and implementation engineer ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

![[raw/assets/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a/00-16-40.jpg]]

### The training gap

- Juniors used to learn by implementing well-specified tickets and getting reviewed, which is now what agents do; "Code review was the apprenticeship, and we just automated it". The slide's chart (Brynjolfsson, Chandar & Chen 2025, ADP data) shows US developers aged 22–25 down 19% from peak since late 2022 while ages 35–49 rose ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Nobody trains product engineers on purpose: Google's APM program takes ~50 people a year from ~12,000 applicants, and all such programs together about a thousand, against a need Voss puts at 10,000 a year ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Grow them on purpose: juniors in front of customers on day one; they write the spec and the eval and the agent writes the code; review their spec and transcript, not just the diff. "A $240,000 forward deployed engineer is cheaper to grow than to buy." IBM is redesigning its entry-level role this way ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).

## Examples

- [[poteto]]'s diagram of where engineers go: language designer, library maintainer and framework author give more leverage, while "product engineer" and "consumer with taste" merge because "anyone can build" ([[2026-12-11 Software Factories and Mindset with Lauren Tan]]). Inference: poteto treats product engineering as the part that merges with users, while Voss treats it as the part that stays human; both put it next to taste.
- [[Zach Lloyd]] separates product engineering (putting work into the factory) from factory engineering (improving the factory) ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). See [[Software Factory]].
- In an earlier talk Lloyd says "you're building the thing that builds the product": everyone will "code less, but ... ship more", which suits engineers whose joy is shipping. For new graduates he stresses adaptability, critical thinking, learning speed and understanding systems and architecture, and says Warp looks for "really adaptable product focused thinkers". Human taste and product sense stay essential ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Inference: close to Voss's view that defining what is useful stays human.

- [[Addy Osmani]] (World's Fair, July 2026): "Roles are unbundling from craft and rebundling around ownership ... The title matters less than the part of the system you can own." He shows Boris Cherny's five archetypes on the [[Claude Code]] team (Prototyper, Builder, Sweeper, Grower, Maintainer), which are not tied to job function; the scarce skill is knowing which mode the product needs, what quality bar applies and who owns the result ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).
- Osmani makes "engineer" stricter: "Everyone is a developer now. That doesn't make them an engineer." An engineer reasons about systems, thinks about constraints, defends trade-offs, manages risk and is reached when things break ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). See [[Answerability]], [[Taste]].

- Design engineers ([[Paul Bakaus]], July 2026): "I've seen more people become design engineers than ever"; designers move into code and engineers into design, and the waterfall handoff from PM to design to engineering "is just not real anymore" ([[2026-09-10 Design at the Speed of Adjectives]]).
- [[WorkOS]] (July 2026) has no product managers on teams: engineers own product functions and write the Hilltop PRD. Its factory adds a "PM" agent that drafts the Hilltop and breaks it into tickets, with the lead product engineer filling gaps; Cooke says more teams now write briefs because the agent solves the blank-page problem ([[2026-09-27 No That's Not a Software Factory]]).
- Role collapse in large enterprises ([[McKinsey]], October 2026): slide "Roles collapse: PM/PO/BA → Definer, Dev/QA → Builder, DevOps → Agent Ops", inside "Pods of 2–4 replace squads of 8–10" and "Orchestration and spec-writing in; syntax out". Most visible at banks with many layers of roles; "I don't think the industry has agreed on what they will be called". More, smaller teams, which "doesn't necessarily mean that people are reducing head count" ([[2026-11-08 What AI Coding Leaders Do Differently]]). Inference: the Definer is close to Voss's product engineer split in two, with the Builder holding the rest.

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-08-12.jpg]]

- Lloyd's Code Summit slide (Nov 2026): product engineering is "Building the product", and engineers stay responsible for whether it solves a real user problem. Factory engineering is "Improving the factory that builds the product", a tool set "every engineer really is going to need to learn" ([[2026-11-20 Engineer Your Coding Agents Like Any Other System]]).

- [[Cognition]] (from March 2026): engineers who only pick tickets off a Linear board and hand them to an agent are "not going to really be set up for success", since anything described can go to Devin. Teams became pods of two or three engineers with swarms of agents and vertical ownership (bug reports, QA, product management, on-call); each engineer runs their own Linear board. Slide: before, organised by role; after, organised by vertical (Billing, Mobile app, Integrations) ([[2026-11-18 40x More Merged PRs at Cognition]]). Compare McKinsey's pods of 2 to 4 replacing squads of 8 to 10 ([[2026-11-08 What AI Coding Leaders Do Differently]]).

![[raw/assets/software-factories/ai-engineer/2026-11-18-40x-more-merged-prs-with-27x-the-engineers-walden-yan-cpo-co/00-03-24.jpg]]
- "Writing code was never the like the limiting part" (Mike Krieger, 2026): the moat is user understanding and vertical obsession; see the product-line hub [[AI Product Engineering]] ([[2026-08-27 How Anthropic Builds Lessons from Labs]]).
- Compliance in scope (Supriya Subudhi, 2026): PMs, product engineers and forward-deployed engineers must all think about legal and compliance early, because a feature may be shippable in only one market ([[2026-10-31 78 Percent Wanted This AI Feature Almost Nobody Used It]]).
- Domain experts as the quality owners of vertical AI products: [[Domain-Native AI Organization]].

- [[Linear]] (Tuomas Artman, April 2026): most Linear engineers are product engineers, hired through a paid week-long work trial that has them drive a greenfield feature end to end, and exposed from day one to open customer Slack channels and recorded, searchable customer calls. Artman expects "everybody will become a product engineer": engineers who "pipe data from one place to another" will not be needed; "mini PMs" who know what customers want and what good UX is will. His advice: get close to customers, build and ship something for yourself, read Apple's Human Interface Guidelines ([[2026-04-21 Taste and Craft with Tuomas Artman]]). Interviewer Gergely Orosz calls it one more job folded in after QA and DevOps.
- [[Amp]] (Quinn Slack, November 2026): no PMs, "everyone talks to customers", "you own everything"; a former SDR built an ACH wire-transfer flow for large customers, and roadmaps are replaced by one Monday meeting on what ships that week, with feature flags and usage deciding the rest ([[2026-11-25 How 21 People Built a 100M Agent Company]]).

## Related Ideas

- [[Theory of Constraints]]: the argument that the bottleneck ends here.
- [[Spec-Driven Development]] and [[Evaluation Engineering]]: the artifacts the product engineer produces.
- [[Software Factory]]: the machine the product engineer feeds.

## Open Questions

- Voss bets the bottleneck stays at defining "good" for ten years, but also says anything written down becomes trainable ("Whoever defines 'good' trains next year's models"); he flags the "everything but my job" trap himself ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- poteto sees product engineers merging with consumers who have taste, which could mean the job shrinks rather than grows; Voss predicts a bigger profession ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]; [[2026-12-11 Software Factories and Mindset with Lauren Tan]]).
