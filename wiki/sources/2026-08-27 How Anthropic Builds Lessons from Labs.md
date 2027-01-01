---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]"]
related: ["[[AI Product Engineering]]", "[[Anthropic]]", "[[Claude Tag]]", "[[Claude Code]]", "[[Fable]]", "[[Capability Overhang]]", "[[Agent-Driven Code Migrations]]", "[[Sampled Review]]", "[[Taste]]", "[[Product Engineer]]", "[[Bun]]", "[[2026-07-06 Field Guide to Fable]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[Chris Lovejoy]]", "[[2026-05-16 How to Leverage Domain Expertise]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Thariq Shihipar]]"]
supersedes: []
superseded_by: []
tags: [product, anthropic, startups, software-factories]
aliases: [How Anthropic Builds, Lessons from Labs, Mike Krieger Interview]
---

A 26-minute fireside interview at AI Engineer World's Fair (posted 27 August 2026) with Mike Krieger, Instagram co-founder, [[Anthropic]]'s chief product officer for two years and now a member of technical staff leading Anthropic Labs. His themes: ask models for unreasonable things, because first-generation AI products boxed models in; delegate by describing end states; most Anthropic work is delegated through [[Claude Tag]] in Slack, multiplayer and proactive; the review bottleneck is comprehension, answered with an artifact explaining intent and trade-offs; Labs runs two-week "persevere or pivot" reviews with bet leads who manage nobody; unship features and collapse product distinctions users cannot explain; startups still win by obsession with one vertical; and no job is so important you cannot be offline for two days ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

Video: https://www.youtube.com/watch?v=qqrk7CtkuIw

All frames were stage shots; one is kept to show the speaker.

![[raw/assets/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi/00-02-30.jpg]]

## Key Points

### From CPO to IC, from tasks to end states

- After two years as CPO he moved to an individual-contributor role at Labs because "the FOMO just kept increasing"; he sees former CTOs joining labs as ICs too. The switch coincided with internal snapshots of what became Mythos and [[Fable]] (01:05–01:30) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).
- The working change: from breaking an idea into steps in his head and iterating through them, to "describe the goal, go off and work on it", with the model surfacing trade-offs and questions; sometimes he asks it to explain its trade-offs "like I'm a little dumber than you are" (01:30–02:55) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Be unreasonable

- Echoing [[Thariq Shihipar]]'s "be unreasonable" ([[2026-07-06 Field Guide to Fable]]): product teams must teach users, even non-technical ones, to ask for more. First-generation AI products "put them too much in a box", constraining tools and degrees of freedom so the model answered "well, I can't". Giving every knowledge worker in Cowork a virtual machine that can run bash looks unnecessary until the model writes its own script after the built-in PDF parser fails (02:55–04:13) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]). See [[Capability Overhang]].
- His most unreasonable request: porting a Labs project of a couple hundred thousand lines from Python to TypeScript (Claude Code found a better deployment story with [[Bun]]) with a dynamic workflow over a weekend: port, verify, double-check, compare both code bases, "churn and churn", and a deployable port by Monday (04:13–05:10) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]). See [[Agent-Driven Code Migrations]].
- For product-code ports, lean on production data: Instagram's MonkeyType captured runtime types in production and mapped them back into the code base; LLM cross-compilation can similarly use production data and segmented tests. The hard part is finding a boundary to migrate incrementally "without trying to boil the whole ocean" (05:36–06:45) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Scaling lessons that carry over

- From Instagram's first melted week (2010): pre-measure everything you might need, because the worst outage question is "is this number normal?" with no baseline; and build knobs: feature flags, ramp-outs and dynamic config changeable in seconds. Runtime configuration is "super key" in AI products as well (06:48–07:52) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Delegating through Claude Tag

- Claude Code is used for interactive, high-bandwidth work, but "most usage is actually much more delegating ... via tagging" Claude in Slack (the host puts it at 60-something percent of Anthropic's code; not confirmed by Krieger). It is multiplayer, like Midjourney on Discord: seeing a colleague make Claude responsible for part of the code base (watch a feedback channel, take tasks proactively, follow API changes) raised his own ambition. The advanced use treats it as a teammate with context, memory and initiative (08:06–10:01) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Review is bottlenecked on comprehension

- Still bottlenecked on review for architectural changes, but "more subtle": "bottlenecked on human ability to even like fully conceptualize what we're doing". A 2,000-line PR "looks like code to me", so PRs now travel with a Claude Code artifact stating intent and trade-offs; discuss intent, verify code with tools, measure in production (10:01–11:08) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).
- He does not read every line: he asks Claude to investigate the questions he would have ("Claude-powered code review, but still human-driven") for important changes, and fixes forward on cosmetic ones (11:08–11:34) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]). See [[Sampled Review]], [[2026-07-10 Understanding Is the New Bottleneck]].

### How Labs is organized

- Every project goes up for a two-week "persevere or pivot" review; projects are shut down "basically every single one of those cycles", by design: prototype fast, ship internally, maybe early access, wind down if it does not work (11:53–12:54) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).
- Because of that cadence the org chart does not follow projects ("you're going to end up like re-orging every two weeks"): pods for each bet draw people from product and engineering; a bet lead or directly responsible individual usually manages none of them; engineering managers match people to what excites them. "The death of the engineering manager discipline has been greatly exaggerated." Structure solidifies once a product has legs, as Claude Design did after launch and a second release in June (12:54–13:43) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).
- Next for Claude Design: better interaction with other Claude surfaces (design to Claude Code and back), and blurring designs and apps, since people build working games in it and it is "just HTML and JavaScript" (13:43–15:26) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### What to delete

- A Slack channel, "project unship", lists what could leave the product. The Microsoft Word problem: 20 features each used by 4 to 5% of people. Anthropic unshipped styles, prescriptive and "not really AGI-pilled", in favor of skills: "take the primitives of one generation of AI and unship them, or supplant them with the next" (15:37–16:33) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).
- The product complexity he would remove: code versus Cowork versus chat, which do not interoperate or delegate to each other and which "the average person off the street could not explain". Asking Cowork for a paragraph to paste into Claude Code "is some 2020 kind of workflow" (16:33–17:29) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Why start a company when the labs ship this fast

- He joined Anthropic because coding models would unlock a generation of startups by making experimentation cheaper, not by solving ideation or taste. As with investors asking what happens when Google launches photos, a lab builds a product that plays to its own integrations; there is room to be "laser obsessed with your particular vertical" in a way no lab will match. Some things can now be "skillified" and need no product, but "the hard stuff is still hard": understanding people, reaching them, iterating fast; "a group of four or five people obsessed with a problem" outruns the same people in a complex organization. "Writing code was never the limiting part" (17:34–19:34) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]). See [[AI Product Engineering]].
- Finance: models visibly improve generation to generation, tracked partly through finance startups' own evals. The art is a cut line between free-form just-in-time analyses and dashboards and a verified data set with audit logs and provenance; existing audit systems are "almost by design not super flexible" for agentic workloads, an opportunity on both sides of the stack (20:06–21:38) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

### Burnout

- The pace: at Instagram the threats were WWDC once a year and a competitor every few months; now each weekly all-hands has a "week in AI" slide. Carve out time off: "there's no job that is so important that you can't be offline for a couple of days", and if there is, talk to a mentor. "You're never as good as your best game and never as bad as your worst"; it is "a long game". Verbalizing emotions as a leader ("I'm really sad that we are shutting down this labs initiative") lets the team say it too (22:00–25:37) ([[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]).

## Entities

- [[Anthropic]], [[Claude Tag]], [[Claude Code]], [[Fable]], [[Bun]], [[Thariq Shihipar]] (quoted). Claude Design, Claude Cowork, Mythos, Instagram, Midjourney (plain mentions). No Mike Krieger page yet (first source that features him). [[Chris Lovejoy]] is mentioned as having joined Anthropic's healthcare effort; see [[2026-05-16 How to Leverage Domain Expertise]].

## Concepts

- [[AI Product Engineering]] (hub of the `product` line), [[Capability Overhang]] (unconstrained products), [[Agent-Driven Code Migrations]], [[Sampled Review]], [[Taste]], [[Product Engineer]].

## Notable Quotes

- "We have to teach people to be more unreasonable in their usage." (03:20)
- "Bottlenecked on human ability to even like fully conceptualize what we're doing." (10:01)
- "Writing code was never the like the limiting part." (19:10)
- "There's no job that is so important that you can't be offline for a couple of days." (23:01)

## Transcript Corrections

- 02:16 "People's only been re-enabled ... People's definitely way way smarter than me" → "Fable's" (inference: context, the model just released)
- 02:30 "Tariq" → "Thariq" (VOCABULARY.md, wiki page)
- 08:06 "tags", "tag" → "Claude Tag" (wiki page)
- 08:06 "Swix" → "swyx" (VOCABULARY.md)
- 03:47 "co-work" → "Cowork" (context)
- 04:13, 13:43 "Cloud Code", "Cloud Design", "cloud code" → "Claude Code", "Claude Design" (context)
- 05:36 "Monkey Type" → "MonkeyType" (inference: Instagram's open-source type-collection tool)
- 15:26 "Bourbon" → "Burbn" (inference: Instagram's predecessor app)
- 15:37 "Project unhip" (description) / "project unship" → "project unship" (transcript)
- 16:06 "AGI filled" → "AGI-pilled" (context)
- 19:34 "interior" → "Anterior" (inference: Chris Lovejoy's earlier healthcare company)
- 22:27 "topic co-founders" → "Anthropic co-founders" (inference); 23:59 "Entropic" → "Anthropic" (context)
- 25:37 "Carol Robbins who runs touchy feely" → Carole Robin, Stanford's "Touchy Feely" course (inference)

## Open Questions

- "60 something percent" of Anthropic's code written through Claude Tag is the host's figure, not confirmed by Krieger.
- 22:27 "the week in AI at Pinterest is" [?]: the all-hands slide title is garbled.
- Off-topic for the wiki's lines but with substance: leadership and burnout advice (22:00–25:37); a possible source for the planned `enterprise` line on org design.
