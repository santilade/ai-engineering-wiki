---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]"]
related: ["[[Linear]]", "[[Taste]]", "[[Product Engineer]]", "[[AI Product Engineering]]", "[[Issue Triage]]", "[[Claude Code]]", "[[Uber]]"]
supersedes: []
superseded_by: []
tags: [product, software-factories, quality, careers]
aliases: [Taste and Craft, Taste & Craft Tuomas Artman, Tuomas Artman Gergely Orosz Fireside]
---

A 29-minute fireside at AI Engineer Europe (posted 21 April 2026) in which Gergely Orosz (The Pragmatic Engineer) interviews Tuomas Artman, co-founder and CTO of [[Linear]], about quality when agents can ship every request. Artman's thesis: the pendulum "has swung too far", because engineering used to be the gate that forced teams to think before building; with every competitor able to copy a feature set, tasteful, high-quality software is what stays a competitive advantage. He describes Linear's practices (grouping feature requests to root causes, Quality Wednesdays, a zero-bug policy, a paid week-long work trial, open customer Slack channels and recorded customer calls) and argues agents "have no taste" and that every engineer will become a [[Product Engineer]] ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

Video: https://www.youtube.com/watch?v=wjk0ulMAkbc

All figures are Linear's own (self-reported, spoken, no slides); the session is a conversation with no deck.

![[raw/assets/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger/00-02-28.jpg]]

## Key Points

### Shipping too fast

- When agents can do everything immediately, a team can ship every feature request or passing idea, and "shipping things without really too much thinking" produces software that is convoluted and confusing for the end customer. Steve Jobs: great products come from saying no to many things and yes to one; with AI "it's just too easy to say yes". Engineering cost used to be the gate that made teams think first (00:36–02:01) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- Orosz objects that feature factories existed before AI. Artman compares the moment to Uber's hypergrowth in a winner-takes-all market ("hypergrowth that I never want to go through again"): when anyone, even a single person with AI, can build your feature set, tasteful, high-quality software is how you stand out and keep a competitive advantage (02:01–03:52) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### How Linear uses the speed

- Linear still thinks through every feature and does not "go down the route of just trying out prototypes"; it says no to many customer requests and almost never ships a request as asked. It gathers feedback, groups requests, finds the root problem and designs one solution for the group; AI can summarize and group requests, "but it still takes time to figure out what the right thing is" (04:04–05:34) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- Bug fixing is where speed shows: about 10% of incoming bugs (from engineers or customers) are fixed by "a single-shot AI instance" that opens a PR that lands "without an engineer doing anything"; he expects this to approach 100% within a few years. Hand agents the tasks that need no design expertise (05:34–06:43) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]). See [[Issue Triage]].

### Claude Code as a counterexample

- Anthropic says Claude Code's functionality was coded by Claude; Artman says a user of the CLI or desktop app can spot real bugs, not only polish issues, "in effectively a few seconds", and that it is slow. He reads this as a side effect of moving fast in a possibly winner-takes-all race with OpenAI: "the quality just isn't there" (06:43–07:49) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]). See [[Claude Code]].

### Quality cannot be A/B tested

- At Uber five golden metrics (revenue first, plus trips taken, ride quality, time from sign-up to first trip) drove decisions; a cheaper ride like Uber Pool raises revenue whatever its quality, so "you simply don't" measure quality. Early Uber engineers cared anyway (a reviewer rejected his 2012 PR because an element on the map was two pixels off), but at scale, with revenue incentives, quality "doesn't affect your revenue until it does" (07:59–10:58) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- When two products (Uber Pool, Lyft's copy) have the same price and function, users drift to the one that feels better: "there will be no A/B test that you can do in order to figure out whether you should invest in quality"; a low-quality product is "slowly overtaken by the competition". This is why Linear is built as a high-quality tool (10:58–11:56) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### Quality Wednesdays

- Weekly, the whole remote engineering team (Orosz counted about 25 engineers) dials in and each shows one quality fix, from a one-pixel change to a leaner backend, in about half an hour (11:57–12:44) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- Origin, three or four years earlier: Linear's rule that hover highlights appear instantly and fade out over 150 ms kept getting missed, because "if you're not looking for that very small minute detail, you're just not going to find it". At an offsite he had the team spend an hour on one view-options menu and they found 35 problems; since then Linear has fixed "2,500 or 3,000" such details (12:44–15:02) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- Engineers must find the problem themselves. The side effect: while building unrelated features they watch for quality issues, so they introduce fewer small regressions; "if you think about quality all the time ... you're bound to make less mistakes". Artman: big companies should try it even more than startups (15:02–16:24) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### Zero-bug policy

- A reported bug is assigned automatically and immediately, by agents that find who created it or works in the area, and becomes that person's top priority the next morning. Engineers may decide not to fix a gnarly bug that affects one in 100,000 users; a bug assigned to you does not count as a Quality Wednesday fix (16:24–19:36) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- The argument: bugs arrive at a constant rate, so once a backlog grows large a team ends up fixing the incoming rate anyway, only months late. Stop feature work until bugs reach zero, then hold it. Linear spent about three weeks on that; since then every bug is fixed within seven days, usually in two or three hours, and users are delighted to get a fix email. With AI pointing to the problem, "literally every company should have a zero bug policy" (17:28–19:44) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### Agents have no taste

- Agents can write tests and loop, but "they have no taste ... they are not human beings"; tasteful AI that designs purpose-built UI and knows what a user feels is "the last bastion", and "maybe we'll get there, maybe we won't" (19:44–20:38) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]). See [[Taste]].
- AI has no concept of time: it reads screenshots or the DOM, knows one second beats two, but cannot use the app and get frustrated that a click took two seconds. Nor does it know what a good animation is: a Linear design engineer (Emil) posted a comparison of agent-built animations with his hand-tuned versions, in which the agent "did all the right things" but eased in wrongly or moved too slowly or quickly, so it felt unnatural (20:38–22:21) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### Hiring and customer exposure

- Most Linear engineers are product engineers (some work on the sync engine and scale). Every hire does a paid, full-week work trial, usually building a greenfield feature end to end, sometimes shipped; candidates who will not do it self-select out. He reports "very few misses" compared with Uber's usual five or six interviews (22:21–24:56) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).
- Shared Slack channels with every big customer are open to any employee; every customer meeting (support and PM calls) is recorded and tagged, so anyone can search what customers ask for. Linear began as a tool its engineers built for themselves, but now serves enterprises it does not resemble, so it must learn from customers (24:56–26:20) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]).

### Everyone becomes a product engineer

- If the trend continues, engineers who "pipe data from one place to another" will not be needed; engineers who know what a customer wants and what good UX looks like will. Engineers become "mini PMs" who talk to customers. Advice: get close to customers, build something for yourself and ship it, and read Apple's Human Interface Guidelines, "the best book" on UX (26:23–28:59) ([[raw/product/ai-engineer/2026-04-21-taste-craft-a-conversation-with-tuomas-artman-cto-linear-ger]]). See [[Product Engineer]].

## Entities

- [[Linear]] (Artman's company), [[Claude Code]] (his counterexample), [[Uber]] (where Artman and Orosz worked together). Gergely Orosz (interviewer; no page, he appears elsewhere only in passing), Tuomas Artman (no page, first source featuring him). Lyft, OpenAI, Vercel, Apple (plain mentions).

## Concepts

- [[Taste]], [[Product Engineer]], [[AI Product Engineering]] (quality as the moat), [[Issue Triage]] (automatic bug assignment and single-shot fixes).

## Notable Quotes

- "With AI, we might be in a place where it's just too easy to say yes." (01:31)
- "There will be no A/B test that you can do in order to figure out whether you should invest in quality." (11:29)
- "If you're not looking for that very small minute detail, you're just not going to find it." (13:05)
- "They have no taste. They simply don't. They are not human beings." (20:08)
- "I think everybody will become a product engineer in some sense." (26:23)

## Transcript Corrections

- 00:34 "Thomas" → "Tuomas" (title, description)
- 03:58, 06:43 "cloud code", "cloth code" → "Claude Code" (VOCABULARY.md, context)
- 00:16, 04:04, 22:21, 25:48 "linear", "line of linear", "Alineir", "Liner" → "Linear" (title, VOCABULARY.md)
- 02:28, 02:56 "hyperrowth" → "hypergrowth" (context)
- 02:28 "feature factoring" → "feature factory" (Inference: context)
- 07:22 "a better takes all market" → "a winner-takes-all market" (context; he used the phrase at 02:28)
- 08:55, 10:32 "lift" → "Lyft" (context: Lyft Pool)
- 09:41 "Ubra application" → "Uber application" (context)
- 11:29 "leaprocked" → "leapfrogged" (context)
- 17:28, 18:00 "zero back policy", "zero bucks" → "zero-bug policy", "zero bugs" (chapter title)
- 19:44 "AI engines" → "AI agents" (context)
- 20:38 "versol" → "Vercel" (VOCABULARY.md)
- 23:04 "Burke trial" → "work trial" (Inference: context, a paid full week)
- 09:41 "this poll in the middle of the screen" [?]: an ETA element on the Uber map; the word is unclear (see Open Questions)
- 21:15 "Emil, one of our design engineers" kept as heard; Inference: probably Emil Kowalski, not confirmed by the source

## Open Questions

- Conflict on [[Claude Code]] quality: Anthropic says almost all of Claude Code is written by Claude Code ([[2026-05-18 Build Agents That Run for Hours]]); Artman says its bugs are visible "in effectively a few seconds" and that the cause is speed under competition. Opinion, not a measurement; both kept.
- Conflict on [[Taste]]: Artman says agents "have no taste" and may never; Anthropic grades design taste with a written rubric and post-trains on it ([[2026-05-18 Build Agents That Run for Hours]]). See [[Taste#Open Questions]].
- Artman's "10% of bugs fixed with no engineer" is self-reported and unverified; he gives no definition of what counts as a bug or how the landed fixes are reviewed.
- 09:41 "poll" [?] on the early Uber map (pin, pill or ETA bubble) is unclear from the captions.
- 25:20 "our PMs have constantly talked with Bler customers" [?]: probably "bigger" customers; paraphrased without the word.
