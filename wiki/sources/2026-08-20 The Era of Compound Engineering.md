---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-05-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-07-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-12-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-13-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-16-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-19-52.jpg]]"]
related: ["[[Compound Engineering]]", "[[Retrospective Loop]]", "[[Encode Lessons in Structure]]", "[[Self-Improvement Loop]]", "[[Taste]]", "[[Human-in-the-Loop]]", "[[Grilling]]", "[[Token Efficiency]]", "[[Memory Engineering]]", "[[Agent Skills]]", "[[Long-Running Agents]]", "[[Theory of Constraints]]", "[[Dark Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Matt Pocock]]", "[[Issue Triage]]"]
supersedes: []
superseded_by: []
tags: [software-factories, compound-engineering, workflow, knowledge-capture]
---

A 20-minute talk by Kieran Klaassen of Every, who builds the AI email client Cora alone, in the AI Engineer World's Fair Leadership track "AI Architects: Show my Workflow" (30 June 2026; posted 20 August 2026). He says he has not written a line of code this year and has not read most of it. His account of how the bottleneck moved (code, then plans, then deciding what to build, then repeating himself) explains [[Compound Engineering]]: a loop of brainstorm → plan → work → review → polish → compound, with the human's brain "on" at both ends and half of all time spent teaching the system what it got wrong. The rule: "the next feature should be easier to build because you ship this one" ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). Video: https://www.youtube.com/watch?v=_ehJyfHg1Vk

## Key Points

### How the bottleneck moved

- Klaassen, a former VP of engineering and founder, chose to build Cora (version 2, started January 2026, Rails and React) as one engineer with some design and database support, to see "how far can AI go before I actually need to grow the team"; it is "agent native": anything you can do, the agent can do, on desktop, phone, CLI, inside Codex and through MCP (02:40–03:48) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]).
- Over two years the constraint moved: bad code and hallucinations (fixed with agents, skills and review), then plans (bigger work once plans got good), then deciding what to build (talking to users, using your own product), then repeating himself, which needed a memory system. He started storing knowledge in CLAUDE.md until it grew too large, then built "a system that remembers" (04:02–05:30) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Theory of Constraints]].
- Slide (05:34): "Implementation is mostly solved. Judgment isn't." Dark factories and orchestration "kind of work", "but the thing that doesn't work is our judgment and our taste" ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Taste]].

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-05-34.jpg]]

### The loop and the 50/50 rule

- The loop (06:38): brainstorm, plan, work, review, polish, compound, repeat; "the human AI sandwich where the human is the bread": brain on at the start (decide the problem) and at the end (taste: raise the bar), with hours of autonomous, parallel work in the middle that "should be boring" ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Human-in-the-Loop]].
- Slide (07:36): "50% Was the work actually good? … 50% What did I just decide? Codify it once, so you never make that call by hand again. Your brain is a fixed size. The system isn't, so keep extracting until the middle runs itself" ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Retrospective Loop]].
- Knowledge is stored in the repository as solution documents. Claim: this is more token-efficient long term, because with the right answers already present "you don't need to do review, you don't need to correct, you don't need to do deep research across the internet" (08:10–09:03); no measurement is shown ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Token Efficiency]].

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-07-36.jpg]]

### The compound engineering plugin

- Open-source, installable in Codex, Claude Code, Cursor "plus 10 others"; built while building Cora and, he says, used daily by hundreds of thousands of people; it now also covers product work (09:24–10:32) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Agent Skills]].
- `/ce-ideate`: reads open issues (Linear, GitHub, Slack, Intercom), structures them and argues what to work on, scored against strategy documents (`/ce-strategy`) and past learnings; output is a shareable HTML page (10:45–12:23) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Issue Triage]].
- `/ce-doc-review`: sharp questions on a PRD or document; answers get compounded so the question is not asked again (slide, 12:24) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]).
- `/ce-brainstorm` → `/lfg` (slide, 13:20): a "brain on" brainstorm that pulls in compounded knowledge and personas and asks "just the right amount of questions"; "it's very easy to get 30 questions and feel 'wow, I did so much' … I think other libraries might over-question". `/lfg` then runs for hours: plan, work, review, test, open a PR, dogfood, and attach before/after video and screenshots (13:20–15:01) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Grilling]] and [[Long-Running Agents]].
- `/ce-polish`: brain on again; it shows what the PR changed next to the running product. "This is not QA. This is raising the bar": a logo mark shown twice was not wrong, but he wanted one, so he ran `/ce-compound` to record the rule for future design work (15:01–16:34) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]).

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-12-24.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-13-20.jpg]]

### The pillars, without the plugin

- Slide (16:34): **extract, don't repeat** ("made the same call twice? You failed the first"); **the middle runs without you** (plan → work → review should be boring; you know you're there when "you just run something and runs for three hours and it's always good"); **document the thinking** ("the reasoning compounds, not the code"; traces and decisions feed postmortems); **always ≥ 50% extraction** ("was this good? what did we learn?") (16:34–18:24) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]). See [[Encode Lessons in Structure]].
- "Implementation is getting cheap. Judgment isn't" (slide, 19:52). "Don't offload the thinking to the AI"; "if the next feature is harder because you added complexity, which is normally how engineering works, we're flipping that" (19:14–19:53) ([[raw/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora]]).

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-16-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-08-20-the-era-of-compound-engineering-kieran-klaassen-everycora/00-19-52.jpg]]

## Entities

- Every (Klaassen's company: "We write it, teach it, and build it") and Cora (its AI email client): no pages (single source).
- Kieran Klaassen: speaker; no page (single source); see [[Compound Engineering]].
- Plain mentions: Codex, Claude Code, Cursor, Claude Cowork, Linear, Intercom, Sonnet 3.5.

## Concepts

- [[Compound Engineering]] (the method), [[Retrospective Loop]] and [[Encode Lessons in Structure]] (extraction), [[Self-Improvement Loop]], [[Memory Engineering]] (solution documents), [[Taste]], [[Human-in-the-Loop]] (brain at both ends), [[Grilling]] (how many questions), [[Token Efficiency]], [[Agent Skills]] (the plugin), [[Long-Running Agents]] (`/lfg`), [[Issue Triage]] (`/ce-ideate`), [[Theory of Constraints]].

## Notable Quotes

- "I haven't written a single line of code this year" (00:24).
- "Implementation is mostly solved. Judgment isn't" (slide, 05:34).
- "Your brain is a fixed size. The system isn't" (slide, 07:36).
- "This is not QA. This is raising the bar" (15:37).
- "The next feature should be easier to build because you ship this one" (19:41).

## Transcript Corrections

- 01:55 "Kiran" → "Kieran" (title, slide)
- 01:55 "every is an AI lab" → "Every is an AI lab" (slide)
- 01:55, 04:02 "core", "Kora" → "Cora" (title, slide)
- 02:40 "insight codeex like uh MCPS" → "inside Codex, like MCPs" (context)
- 03:23 "reals" → "Rails" (context, "Ruby")
- 03:23 "ex VPB of engineer" → "ex-VP of engineering" (context)
- 05:06 "cloth MD" → "CLAUDE.md" (VOCABULARY.md, context)
- 09:24 "codeexcloud code cursor" → "Codex, Claude Code, Cursor" (slide)
- 10:45 "CE ID8" → "`/ce-ideate`" (Inference: context, "generation of ideas")
- 12:26 "C do review", "dock review" → "`/ce-doc-review`" (slide)
- 13:20 "c brainstorm", 14:17 "SL LFG" → "`/ce-brainstorm`", "`/lfg`" (slide)
- 11:48 "CE strategy"; 12:26 "C compound"; 15:01 "C polish" → "`/ce-strategy`", "`/ce-compound`", "`/ce-polish`" (Inference: naming pattern of the slide's commands)
- 11:48 "cloth design" → "Claude Design" (Inference: context)
- 13:02 "co-work" → "Claude Cowork" (VOCABULARY.md)
- 10:04 "Trevan Chowo" [?]: name of the plugin's co-contributor is unclear

## Open Questions

- Usage ("hundreds of thousands of people use it daily") and the token-efficiency claim are self-reported with no figures.
- How many questions: Klaassen tunes `/ce-brainstorm` to ask few and says "other libraries might over-question"; [[Matt Pocock]]'s grilling asks one question at a time until the plan is shared ([[Grilling]]). No source compares outcomes.
- Origin of the term: the workbook says Dan Shipper's Every column uses "compound engineering" ([[2026-10-13 Modern AI Engineering Workbook]]); Klaassen, also at Every, says Cora "is where I invented compound engineering". Inference: compatible (Klaassen coined it, Every published it).
- Co-contributor name unclear ("Trevan Chowo" [?]).
