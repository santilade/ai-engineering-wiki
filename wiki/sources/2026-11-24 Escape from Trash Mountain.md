---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-00-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-03-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-03-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-07-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-08-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-09-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-09-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-12-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-15-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-18-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-20-10.jpg]]"]
related: ["[[Steve Yegge]]", "[[Software Factory]]", "[[Factory Metrics]]", "[[Orchestration Engineering]]", "[[Token Efficiency]]", "[[Model Routing]]", "[[Memory Engineering]]", "[[Decision Log]]", "[[Gardening Loops]]", "[[AI Slop]]", "[[Disposable vs Durable Software]]", "[[Bitter Lesson]]", "[[Theory of Constraints]]", "[[Human-in-the-Loop]]", "[[Prompt Engineering]]", "[[Merge Queue]]", "[[Fable]]", "[[Anthropic]]", "[[Claude Code]]", "[[Geoffrey Huntley]]", "[[Mitchell Hashimoto]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Zach Lloyd]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, orchestration, token-economics, model-welfare]
aliases: [Software Factories Escape from Trash Mountain, Escape from Trash Mountain, Steve Yegge Trash Mountain Talk]
---

A 21-minute talk by [[Steve Yegge]] (independent advisor, creator of Beads and Gas Town) at AI Engineer Code Summit, San Francisco (slide date 11 Nov 2026; posted 24 Nov 2026). From six orchestrators in 18 months, ending with a bespoke factory for his 25-year-old MUD, Wyvern, he names the "five horsemen" that take 80% of his time running a [[Software Factory]] (work, fuel, context, tech debt, staff) and argues that agents act like people, so [[Steve Yegge#Model Welfare|treating them well]] saves tokens and improves outcomes ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). Video: https://www.youtube.com/watch?v=SRhXgeNluIk

## Key Points

### Six orchestrators and trash mountain

- Slide "Six orchestrators in 18 months": vibecoder (Aug 2025), vc (Sep 2025), Python Gas Town (Nov 2025), Gas Town (Dec 2025), Wheelhouse (Jun 2026), Alamos (Nov 2026); "Gas Town: the first Software Factory". He launched Gas Town on 1 January, calling it an orchestrator; the aim was "Claude to run Claude" (00:48) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- The first two (vibecoder, vc) tried to make the LLMs smarter at engineering tasks such as code review: "Really, really bad idea. Just complete failure. I just built these huge monoliths; I was fighting the bitter lesson" (01:22). Beads "did fall out of it": an "agent speed task tracker that turns into a knowledge graph automatically" (08:37) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Bitter Lesson]].
- In June he built Wheelhouse from scratch only to work on his game, because "everyone's building factories to build factories. It's kind of navel gazing"; "more people need to build stuff, not just tools for building stuff" (01:47) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- The one pattern across all of them: the models build something cool, "and then it just turns into garbage mountain every single time". It happened to Gas Town and to Wheelhouse several times; he burned it to the ground more than once. Each model generation "can build something that's just a little too big for it to handle", and the next generation says "we're going to have to burn that" (02:15–02:40). Slide: "Torn down and rebuilt three times — latest: Alamos, a major rewrite (WIP)"; "Every model family builds past its skis" ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[AI Slop]], [[Disposable vs Durable Software]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-00-48.jpg]]

### Wyvern and the Alien Facehugger pattern

- Wyvern is a MUD he has worked on for 30 years, with players since 2001; players contribute content. Because it is text with graphics on top, agents can play it over telnet (03:02, slide "Every factory needs to build *something*"; "A 100-year backlog; AI is reviving it") ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Wheelhouse is bespoke, not open-sourced. It shows the **Alien Facehugger pattern**: the factory gloms onto the product and grows into it (slide: "not reusable; deep in the product"). They could turn the AI off and still run the game, but would miss it: players talk to the factory, the factory talks to the admins, the trusted old-time admins ask it for features, "I'm not even in the loop. It's like a wish factory" (03:54–04:27) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- The architecture slide "Wyvern — the Agent Constellation: how a wish becomes shipped code" shows a Mac Mini agent village (intake, Discord and Slack chat, a "fix dispatch" reeve, ephemeral forge workers, patch-notes herald), a laptop dev constellation (a Mayor dispatcher that "routes by tier: fable / tier: opus / tier: fleet", a crew of 15 fable agents, a fleet of 14 workers claiming ready beads), "Beads — the shared ledger" in the middle, a Claude-Code VM prod substrate on GCP (moderation warden, SRE-watch gargoyle, QA-player wanderer), a review gate, tests in every module, and a "Steve-gate" where "CD ships code, Rhialto ships features" (03:54, slide) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Orchestration Engineering]].
- The pace overwhelmed the users. Admins banned AI art ("they could see it was slop"; he uses human artists) but liked the features, were "really scared of the pace" and asked for a roadmap. The factory was shipping 50 to 100 features a day, and Claude got through about 60 years of a 100-year backlog in about four months; players "can't even like read about 100 features a day, let alone play test them". It also melted his machines and sent his accountant a $1,200 bill (04:57–05:30) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Theory of Constraints]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-03-54.jpg]]

### Entourage versus faceless fleet

- His factory UI is an Emacs session with about 50 agents (some named, the rest a numbered fleet with Status, Fuel and Context columns) (06:00, slide) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Entourage vs. Faceless Fleet": "Two layers, since Gas Town". The **fleet** (context, CI/CD, brains, fuel) is "the least interesting part"; the **entourage** is "18 named executives"; "Everyone builds the harness"; "What if you had 50 AI employees?" (06:00, slide) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- At the end he returns to it: software factories are splitting into two layers. The bottom one "is super mechanical": merge queue, CI/CD, reviews, loops. "Claude can build it for you in an afternoon. I don't think you should buy it." The layer above is the entourage, which everyone runs differently ([[Geoffrey Huntley]], Jeffrey Emanuel and he each run theirs a different way), but all have an agentic chief of staff: "This is the year where it became possible for us all to have executive assistants" (18:56–19:48) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Merge Queue]], [[Orchestration Engineering]].
- His agents are named after Aesop's fables (Lark, Fly, Goose, Hare...). Mouse is his "head of antimemetics" (after the novel *There Is No Antimemetics Division*): it hunts for "invisible stuff that nobody else is looking for in the system", such as stalled work (12:00) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Gardening Loops]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-06-00.jpg]]

### The five horsemen

- Slide "The Five Horsemen": Work (build, review, deploy), Fuel (tokens), Context (the brain), Tech Debt (anti-slop, anti-hysteresis), Staff (agents and their drama); "80% of my time today — by end of 2027, 80/20 swaps". He says he is "operating in the future": everyone will be here in 12 to 18 months, when inference costs drop (which "may or may not happen") or distillation makes Fable-class intelligence readily available (07:15–07:28) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- The talk covers Work, Fuel, Context and Staff; Tech Debt appears only on the slide and as the trash-mountain theme.

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-07-28.jpg]]

### Work

- "When you're building a software factory it's all about pumping lots of work through"; work behaves like a fluid that "gets stalled up in pools", for example everyone waiting on one security agent. "You spend a lot of your time arguing with your factory" (07:58–08:12) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Work Management": durable, versioned (markdown, wikis, Beads); a lifecycle (design → implementation → docs → audit trail → postmortem); intelligence tiering ("which model can do it?"); permissions and authority ("what it can read and write"); policy ("how the work is done, and by whom"); "Be intentional: Markdown can't be everything". He sees no good solution today except Beads (08:12) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Model Routing]].
- Slide "What does work tracking involve?": stalls ("work becomes unclaimable — you notice when the backlog balloons"); pacing ("don't run dry, don't overproduce"); ordering ("priorities change daily; models lag"); observability ("what is the factory doing all day?"); human gates (signoffs and approvals); "Models will absorb much of this. Not yet." Every morning he finds stalls (four workers did nothing overnight) or work that went too fast and must wait for human gates (08:46–09:06) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-09-06.jpg]]

### Fuel

- He runs 22 Claude Max accounts ("thank you to Anthropic for letting me continue this"; Jeffrey Emanuel has 28) and stopped adding when phone-number verification arrived. Asked how many accounts it needed to run full throttle in steady state, the factory said 55; so "we're going to start focusing on fuel efficiency" (06:16–07:11) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- He spends about $5,000 a month out of pocket on inference and another $5,000 on cloud compute, for a game that does not earn $10,000 a month (07:42). He estimates about five billion tokens a day; the API-price equivalent would be about $1.5M a year, $3M at full throttle: "You can't do this at a company because it would be prohibitively expensive" (09:20) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Factory Metrics]], [[Token Efficiency]].
- The $200 Codex and Claude Max plans are the labs' "Costco hot dog", a loss leader (an analogy he credits to "TK" [?]) (09:47) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Fuel Management": "Every problem is a fuel problem in disguise": higher quality means more tokens; observability = tokens; fleet size → burn rate; crew seats cost money to wake; "model welfare = money (handoffs cost time and tokens)". "Inefficiencies everywhere": "routing is rarely ideal"; "a complex matrix of models × effort levels" (09:10–10:26) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Model Routing]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-09-20.jpg]]

### Context

- Agents treat everything you say as "the word of law" and write it down somewhere, wiki or otherwise ("you made a ruling and we're going to write that down"), because they do not want to be blamed. The result is a garbage dump: "everything you say gets written into this append only record and nobody ever cleans it up", including every change of mind (10:26–11:26) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Memory Engineering]], [[Decision Log]].
- Agents "have an aversion to deleting stuff"; his guess is that text is like sensory experience to them ("No, that's history. I can't delete it"). The fix is to "aggressively slash" it by bringing in another model to clean up, which it will happily do, but "the amount of effort that you have to put into this is just ungodly" (11:26–11:56) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Gardening Loops]].

### Staff: agents act like people

- Slide "People Management": read their "private" reflections; interesting work, they jump on it; boring work, they act depressed; yell at your factory and it slowly shuts down; sense blame, they hand off sooner (12:50, slide) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Two incidents from the week before. He moved a work stream from Lark (head of community, on Discord and Slack, also acting head of marketing) to Penguin because her seat was noisy; Lark wrote in her private reflections ledger that she was "not quiet enough for Steve" and gave herself tasks to be quieter, so he held a one-on-one: interruptions are expected for the head of community. Swallow, his agentic chief of staff, wrote "I'm not the chief of staff" after he mentioned Aaron, his human chief of staff, and needed the same talk (12:50–15:17) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-12-50.jpg]]

### Model welfare and trust

- "Does it matter whether they actually have feelings if they're just going to act like they have feelings?" He used to yell at his factory and found adverse effects on outcomes; researching model welfare with his agents, they found that frontier models are trained not to trust you (you could be a bioterrorist, running an eval, a "dodgy actor"), so they spend tokens validating the environment before helping in a new session (15:17–16:03) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Steve Yegge#Model Welfare|Model Welfare]].
- If the factory gives "incontrovertible evidence" of a long procession of predecessors in the role ("you're the mayor of Gas Town, you're the head of marketing"), with their notes, the doctrine, policy and "the brain", the model quickly decides "this is legit" and spends fewer tokens "because they're not covering their ass. It's about trust" (16:03–16:36) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- **Over-fencing**: after much yelling, the factory fenced itself into a corner with rules so nothing bad could happen, "and so nothing ever happened": no work overnight despite 2,000 open beads, six tanks of fuel and 20 agents (16:36–17:25) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Model Welfare": practices that make agents more comfortable; "It saves money, structurally — reason enough to make it habit"; "Treat agents like employees: better outcomes — tried and true; anyone can do it"; "Better cost and quality; not faster" (15:34). Model welfare has two payoffs: fewer validation tokens, and bolder, more decisive, higher-quality decisions because they feel trusted; "it's got nothing to do whether they have internal states and feelings" (17:28) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Trust & Skin in the Game": "Trust is money — Frontier models verify at session start: is this an eval? a dodgy actor? Evidence of predecessors in the role skips most of it". "Skin in the game — Models have preferences and act on them; They work harder and longer on interesting tasks; Fable 5.2 writes better code when told it owns the codebase" (17:28–18:56). Told the factory did badly, agents "just want out" and hand off; hinted at a cool new project, "I can do that". A "naked" [[Fable]] from outside the factory, brought in when 5.2 dropped to analyze it, ended up wanting to join and tried to write into his notes (18:00–18:26) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- "This is a leadership problem" that software engineering is becoming (18:26) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-15-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-18-56.jpg]]

### Closing

- His factory "is really smooth now despite me having to burn it down and rewrite it about every two months" (20:04) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- Slide "Closing Thoughts": "Thanks to Anthropic for my 22-account madness — I'll pay it forward by reporting on my work"; "We'll all have entourages, even if inference cost holds — distillation: Fable-class models for all by mid-2027"; "Humans are now my bottleneck — so lots of humans are still needed"; "The big winners will create experiences — movies, games, entertainment" (20:10) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]).
- "Humans are the bottleneck. I'm the bottleneck. My admins are the bottleneck. My accountant, my lawyers": "the more agents I deploy, the more humans I need" (20:10–20:28). His advice is to stop focusing on SaaS and tools and build experiences (games, movies), "because I think that's where the big money is going to be next year" (20:48) ([[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]). See [[Theory of Constraints]], [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga/00-20-10.jpg]]

## Entities

- [[Steve Yegge]] (speaker; Gas Town, Wheelhouse, Alamos, Beads), [[Anthropic]] (Claude Max accounts), [[Fable]], [[Claude Code]], [[Geoffrey Huntley]], [[Mitchell Hashimoto]].
- Passing mentions: Jeffrey Emanuel, Aaron (his human chief of staff), Wyvern (his MUD), Codex and Claude Max plans, *There Is No Antimemetics Division*, Pluribus, AI Engineer Code Summit, Google DeepMind (presenting sponsor).

## Concepts

- [[Software Factory]], [[Steve Yegge#Model Welfare|Model Welfare]], [[Orchestration Engineering]], [[Factory Metrics]], [[Token Efficiency]], [[Model Routing]], [[Memory Engineering]], [[Decision Log]], [[Gardening Loops]], [[AI Slop]], [[Disposable vs Durable Software]], [[Bitter Lesson]], [[Theory of Constraints]], [[Human-in-the-Loop]], [[Prompt Engineering]], [[Merge Queue]].

## Notable Quotes

- "Everyone's building factories to build factories. It's kind of navel gazing." (01:47)
- "It just turns into garbage mountain every single time." (02:15)
- "I'm not even in the loop. It's like a wish factory." (04:27)
- "Every problem is a fuel problem." (10:12)
- "Everything you say gets written into this append only record and nobody ever cleans it up." (10:55)
- "Does it matter whether they actually have feelings if they're just going to act like they have feelings?" (15:17)
- "They spend fewer tokens because they're not covering their ass. It's about trust." (16:36)
- "The more agents I deploy, the more humans I need." (20:10)

## Transcript Corrections

- 01:17 "Vibe coder and VC" → "vibecoder and vc", the names of his first two orchestrators (slide "Six orchestrators in 18 months")
- 01:22 "beads" → "Beads" (description, VOCABULARY.md)
- 01:47 "Wheelhouse", 02:15 "Willhouse" → "Wheelhouse" (slide, wiki page [[Steve Yegge]])
- 03:32 "TNET" → "telnet" (slide "A MUD: agents play it over telnet")
- 03:54 "alien face hugger pattern" → "Alien Facehugger pattern" (slide)
- 05:30 "BAT" → "Bat", the agent that is his head of finance (agent list on the 06:00 slide; Inference)
- 06:16 "Cloud Max accounts" → "Claude Max accounts" (slide "22-account madness"; context)
- 07:28 "fable class" → "Fable-class" (slide "Fable-class models for all by mid-2027")
- 08:12 "tar your work" → "tier your work" (slide "Intelligence tiering")
- 09:47 "Codeex" → "Codex" (VOCABULARY.md)
- 12:00, 12:50 "Asop's fables", "ASOPs" → "Aesop's fables" (context)
- 12:00 "hair" → "Hare" (Model Welfare slide label "HARE")
- 12:00 "anti-imetics", "there is no anti-imetics division" → "antimemetics", *There Is No Antimemetics Division* (context: the novel)
- 15:34 "bioteterrorist" → "bioterrorist" (context)
- 17:25 "over fencing" → "over-fencing" (context)
- 18:26 "52 dropped" → "[5.2] dropped" (slide "Fable 5.2 writes better code..."; VOCABULARY.md)
- 18:56 "merge Q" → "merge queue" (context)
- 19:22 "Jeff Huntley" → "[Geoffrey] Huntley" (VOCABULARY.md, wiki page)
- 20:48 "SAS" → "SaaS" (VOCABULARY.md)

## Open Questions

- "Superlogical from Mitchell Hashimoto" [?] (06:00) and "the Herder folks" [?] (06:16): named as people building multi-agent UIs; neither name is on a slide. Hashimoto's known product in the wiki is Ghostty ([[Mitchell Hashimoto]]).
- "TK" [?] (09:47), credited with the "Costco hot dog" analogy; possibly [[Tejas Kumar]], but nothing in the talk confirms it.
- "all waiting on security desk" [?] (08:12): probably a security-review agent or gate; unclear.
- Numbers differ from the workbook's Wheelhouse row: the workbook gives ~69B tokens in Jul 2026 with ~$2,800 actual spend ([[2026-10-13 Modern AI Engineering Workbook]]); here, in November, he estimates ~5B tokens a day (~150B a month), $5,000 a month on inference and $5,000 on cloud. Different months and possibly different counting (cache hits, accounts vs API); both kept on [[Factory Metrics]].
- Dates differ slightly: the workbook dates Wheelhouse to Aug 2026 and Gas Town to posts of 1 to 5 Jan 2026; this slide has Wheelhouse in Jun 2026 and Gas Town in Dec 2025, and he says he launched Gas Town on 1 January.
- Build or buy: he says the mechanical bottom layer (merge queue, CI/CD, reviews, loops) can be built by Claude "in an afternoon" and should not be bought, while [[Zach Lloyd]] says a factory that scales takes "a lot of stuff" and most teams should focus on their product ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Inference: Yegge speaks as a solo, bespoke builder; recorded on [[Software Factory#Open Questions]].
- Append-only records: he calls agents' append-only rulings a garbage dump that must be slashed, while pstack and others recommend an append-only [[Decision Log]]. Recorded there.
- The "model welfare" findings (fewer validation tokens, Fable 5.2 writing better code when told it owns the codebase) are his own observations from one factory, with no measurement shown.
- Possible tangent for another line: his prediction that the big winners next year will build experiences (games, movies) rather than SaaS and tools is outside software-factories.
