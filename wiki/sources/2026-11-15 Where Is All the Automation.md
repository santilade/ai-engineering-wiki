---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]", "[[raw/software-factories/jev]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-00-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-03-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-05-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-05-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-08-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-11-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-14-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-17-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-18-56.jpg]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]"]
related: ["[[Diogo Almeida]]", "[[TypeSafe AI]]", "[[Assistance vs Automation]]", "[[Semantic Dependent Typing]]", "[[Smart Software]]", "[[Doing the Right Task]]", "[[Claude Code]]", "[[Ontology Engineering]]", "[[AI Slop]]", "[[Factory Benchmarks]]", "[[Agent Benchmarks]]", "[[Orchestration Engineering]]", "[[Human-in-the-Loop]]", "[[Helios vs Warp Factories]]", "[[Bitter Lesson]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Prompt Caching]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, llm-reliability, automation, rlhf]
aliases: [2026-11-30 TypeSafe AI Reliable Intelligence Talk, TypeSafe AI Reliable Intelligence Talk, I Love You So Jev Much, I Love You So Jevving Much, "Where is all the automation?"]
---

A 23-minute talk by [[Diogo Almeida]], co-founder of [[TypeSafe AI]], at AI Engineer Code Summit, published 15 Nov 2026 as "Where is all the automation?"; the on-screen title is "I love you so jevving much". It argues that today's LLMs are optimized for human-in-the-loop assistance (through RLHF) and so fail at machine-only automation, that "doing the right task" matters more than algorithms, compute or data, and that reliable machine-native intelligence ("Jev") would act as a fourth, semantic logic gate for "smart software" ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). Video: https://www.youtube.com/watch?v=Cyt3LU8TyNc

## Summary

- Sources: the video capture (auto-captions, 24 frames) and the earlier pasted transcript with six screenshots; one screenshot (traditional, just-in-time and smart software) shows a slide no captured frame shows ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]; [[raw/software-factories/jev]]).
- Names settled by the video: the lower third reads "Diogo Almeida / Co-founder / TypeSafe AI", and the slides write "Jev" ("the Jev! guy", "People are jevving", "What is Jev for the world?"). The transcript's "Diego Almeida" is a mishearing. The description links x.com/CompleteSkeptic, linkedin.com/in/diogomda and docs.typesafe.ai ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Date and venue: AI Engineer Code Summit (frames, description), published 15 Nov 2026 ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- The speaker says they co-created ChatGPT, RLHF and InstructGPT; the title slide footnote: "*also ChatGPT/RLHF/InstructGPT/etc." (00:22) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-00-22.jpg]]

## Key Points

### Why AI is "jagged": assistance vs automation

- Slide "My relationship to ChatGPT": a Venn of "made ChatGPT" (OpenAI) and "hates on ChatGPT" (Yann LeCun, Gary Marcus) with "me" in the overlap; he loves agents and chatbots but they are "quite limited" and have split the field into "overpromise, underdeliver" (01:10) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- The talk contrasts "two cults": one looks at benchmarks and sees LLMs past human level for two years with AGI "three months away"; the other sees a world that is largely unchanged. Both see the same facts, so the field needs an "Occam's razor" explanation (01:34–02:48) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "In other words: today's AI frontier is 'jagged'", quoting Dell'Acqua, McFowland, Mollick et al. (2023) on the "jagged technological frontier", with a CSET diagram adapted from Ethan Mollick (02:48) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "The Sane View of AI" (03:32) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]):
  - "Too good to be true", stamped "Assistance / Human in the loop": instruction following, ChatGPT, copilots, coding agents / [[Claude Code]], NotebookLM, DeepResearch, voice agents, customer service without decisions, slop / spam.
  - "Too bad to be useful", stamped "Automation / Machine only ideally": customer service, drive-thrus, accounting / taxes, QA, insurance, data entry, "anything requiring reliability".

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-03-32.jpg]]

- His answer: everything on the left is intrinsically a human-in-the-loop task ("gun to your head", you would pick him over DeepResearch if the answer had to be correct, not well written). Pleasing a human is not the same as doing the task; for automation the decision should be made and then control should return to code, because "code is the language of automation" (03:32–04:26) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). See [[Assistance vs Automation]].
- Claim: 100% of LLMs today are optimized for assistance. RLHF puts the human in the loop by design ("that is what the HF is in RLHF"), and RLVR models are bad to interact with unless also RLHF-trained. Result: LLMs are "too good to be true" at assistance and should not be trusted for background cognitive work (04:26–05:38) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "WTF is going on in AI?": 1. 100% of LLMs are optimized for assistance (RLHF); 2. LLMs are too good to be true at assistance; 3. 0% of LLMs are optimized for automation ("RL??"); 4. LLMs are too bad to be useful at automation; 5. Guess: $(automation) > $(assistance); 6. ???; 7. Profit (05:38) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-05-38.jpg]]

### The "bitterest lesson": doing the right task

- Slide "Forking the Tree of Research": LM (BERTs, low intelligence; GPT) → LLM (pre-trained models, high intelligence; GPT-3, LLaMa) → RLHF (chat models, easy assistance; ChatGPT, Claude, InstructGPT, Grok, DeepSeek) → RLVR (reasoning models, hard assistance; o1, o3), and a new branch from the LLM: "RLCD: Reinforcement Learning for Calibrated Decisions", marked with the TypeSafe logo (05:54) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-05-54.jpg]]

- Paraphrasing Sutton's [[Bitter Lesson|bitter lesson]] as "compute matters more than algorithms", he adds that data matters more than compute ("A Bitterer Lesson"), and that "the bitterest lesson is doing the right task" (06:02–06:38) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). See [[Doing the Right Task]].
- Slides show a pyramid with layers algorithms, compute, data, doing the right task (bottom). For classical RL games, data is "derived by compute" (rollouts) and the task is "defined by rules"; for pre-training, data is "internet" and the task is "next-token prediction" (06:38–07:38) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]; [[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]; [[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.55.49.png]]).
- Next-token prediction won over masked language modeling not because it scored better on its own objective but because of what it enabled (generating strings) (07:04–07:38) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- In the RLHF paper work, a GPT-2-sized model with simple algorithms matched what would have needed something like "GPT-7 to 9" of pre-training scale at instruction following, because it did the right task. Slide: "Right task + GPT-2" above "Wrong task + GPT-3" across model sizes 1.3B, 6B and 175B (PPO-ptx, PPO, SFT, GPT), "annotated from figure 1 of the InstructGPT paper" (08:22) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-08-22.jpg]]

- Jev made a similar leap by optimizing for "reliable intelligence": instead of "Einstein 95% of the time, but Mr. Bean 5% of the time", aim for extreme narrow reliability so the smarts are there every time. This does not show up on benchmarks; it is "the reason why people love Jev", and it is not speed, cost or the interface (09:27–10:26) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "What is Jev for the world?": "AI that is made for automation, programmable, made to run in the background, for devs!"; "software is so over → we're so back"; "SaaSpocalypse → SaaSpalooza"; "SWE == permanent underclass → golden age of SWEs: back to early internet energy!!!" (10:34–10:54) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "People are jevving": "30+% of fortune 500 using jev", "1T tokens/day by the first weekend", "$Ms already saved", "so much creativity!!!" (11:34; vendor claims, no source given) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-11-34.jpg]]

### Smart software and the fourth logic gate

- Slide comparing three kinds of software ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]):
  - Traditional software: a fixed decision tree of boxes and diamonds; most leaves pay off, one leaf hands off to a confused robot ("SOS").
  - Just-in-time software: a long chain of steps run by an overwhelmed brain juggling cards, ending in "?".
  - Smart software: a decision tree where small "brains" sit at chosen decision points and every leaf pays off.

![[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]

- Software has barely changed in a decade except being cheaper to write; the best the field does is a chatbot to the side that cannot take expensive decisions. The field focuses too much on coding agents and not enough on "putting the intelligence into the inner loop" (10:56–11:34) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). See [[Smart Software]].
- The field "isn't jevving hard enough" (his AIE secret, at swyx's request); the world still has "LLM Stockholm syndrome": tools shape thinking, and LLM tools have shaped it too much (11:42) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Blue LED analogy (slide 13:10: "Before: limited LEDs, indicators, simple uses"; "Blue LED: the missing piece"; full-color displays and efficient white lighting): adding blue to red and green LEDs did not add 50% more uses but enabled white light and displays. Software built from three logic gates has done a lot; machine-native AI adds "a fourth semantic logic gate" that programs with common sense and intention (for example "a real-looking Gmail address" instead of a regex), more than a 33% gain (12:20–14:06) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "Infinitely replicable lego blocks → software" shows AND, OR, NOT gates beside three AI gates: NOUL (inputs D, Q; outputs Prob TRUE / Prob FALSE), SCORE (a graded output) and CHOICE (Prob 0, Prob 1, Prob 2, ...) (14:40) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-14-40.jpg]]

### "Software research": directions he wants explored

- "I call this software research", like the early internet: exploring what software can do "not necessarily because it's valuable, but because they can"; not staying "LLM wrappers" that wait for what OpenAI and Anthropic ship (14:40–15:22) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- The theme is "real software engineering, not just vibe coding": decomposition, stages that can be verified for real encapsulation, and explicit state management instead of "global state within a KV cache". TypeSafe has raised money and would like to fund such ideas but lacks the operations help (15:22–16:15) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Slide "Agents beyond the KV cache": "so much tyranny of agent design comes from the KV cache!"; "why is memory O(N)? instead of log(N)?"; "why is state not shared b/w agents?"; "why can't non-naive routing/subagents work?". Beside it, his post "(KV) Cache Rules Everything Around Me" (9 Sep 2026; "The biggest cost to devs of an agent is re-reading its own context, which costs the provider close to nothing to serve"), with two pies: what devs think agents cost (output 75%, input 18.8%, cache write 4.7%, cache read 1.5%) and what agents actually cost (cache read 67%, output 18%, input 12%, cache write 3%) (16:15–17:26, slide) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). See [[Prompt Caching]].

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-17-26.jpg]]

- Principal-agent problems (slide "Principal-agent solutions + spirit over letter", with the Wikipedia article): society over-emphasizes the letter over the spirit because the spirit cannot be encoded; reliable semantic AI could "encode the spirit" (17:32–18:18) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Real-time intelligent security: detecting a "naughty thing" is easier than doing it; it fails today because it is not fast, cheap and reliable enough to run in real time (18:18–18:46) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- [[Semantic Dependent Typing]]: a type system that checks semantic properties, so a function can rely on local semantic contracts without reading a chain of dependencies; a "Jev-like" model could run in a lint checker (18:56). The slide "Semantic Dependent Typing: AI checks local semantic contracts and how they compose": existing types check `redact(text: string) -> string -> summarize -> report` only for shape ("Structure"); semantic dependent typing types `redact(text) -> NoPII`, `summarize(NoPII) -> NoPII`, `report(text) -> NoPII`, and an "AI type checker" checks whether the contract composes ("Meaning"). Footer: "Functions can rely on semantic contracts of their dependencies." (18:56, slide) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

![[raw/assets/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai/00-18-56.jpg]]

- Other directions: new interfaces (slide "New interfaces: DWIM", "do what I mean"), generative UIs (left to later speakers), and "cursed software" (slide: "shout outs to r/badUIbattles; why: because we can"), because cultivating bad ideas is part of being a playful hacker (19:24–21:00) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- Root of slop (slide "Stop slop": "AI is unreliable → can't be used for decisions with costs for you → can be used for decisions with costs for others → slop"; "plz save the world from inbound hell"): the cost is pushed onto others (externalized), which becomes slop (19:46–20:32) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]). See [[AI Slop]].
- Closing slide "Automate everything": "if you're a software engineer, you think in the world of bits; what if you were no longer constrained by them? what couldn't we automate?" There may soon be a future where the question is not whether something can be automated but how much work it is (21:22–22:04) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).

## Entities

- [[Diogo Almeida]]: speaker, co-founder of TypeSafe AI.
- [[TypeSafe AI]]: company; ships Jev.
- [[Claude Code]]: listed on the slide as an assistance (human-in-the-loop) product.
- Passing mentions: ChatGPT, InstructGPT, NotebookLM, DeepResearch, OpenAI, Anthropic, Richard Sutton (bitter lesson), Yann LeCun and Gary Marcus (Venn slide), Ethan Mollick and CSET (jagged frontier), swyx, Glass Animals (title reference), the subreddit r/badUIbattles, Hugging Face.

## Concepts

- [[Assistance vs Automation]]: the central split of the talk.
- [[Doing the Right Task]]: the "bitterest lesson".
- [[Smart Software]]: traditional vs just-in-time vs smart software; AI as a fourth logic gate.
- [[Semantic Dependent Typing]]: types that carry meaning, checked by AI.
- [[Prompt Caching]]: the "(KV) Cache Rules Everything Around Me" cost split.

## Notable Quotes

- "Code is the language of automation." (03:59)
- "You get Einstein 95% of the time, but Mr. Bean 5% of the time. And if you can't tell which is which, how ... are you going to automate anything?" (09:27)
- "The bitterest lesson is doing the right task." (06:38)

## Transcript Corrections

- 00:01, 00:22 "Diego Almeida" → "Diogo Almeida" (lower third; video title; description link diogomda).
- 00:01 "I Love You So Jev Much" → "I love you so jevving much" (on-screen title; talk page URL "i-love-you-so-jevving-much").
- 01:34 "LMs" → "LLMs" (context; slide 05:38 "LLMs").
- 02:00 "the '03 days" → "the o3 days" (slide 05:54 "o3").
- 05:38 "Jevolution", 11:34 "jeving" kept as the speaker's puns on Jev (slides "People are jevving", "Jev to the future").
- 07:04 "next pro token prediction" → "next-token prediction" (context; old screenshot of the pyramid slide).
- 11:42 "Swix" → "swyx" (VOCABULARY.md).
- 18:18 "the OpenAI hugging face sandbox" kept as "[?]" (no slide; the incident is not named).
- 18:56 "JEP-like model" → "Jev-like model" (slides spell Jev).
- 19:46 "type-safe" → "TypeSafe" (slide logo; the company, not the adjective).
- 20:32 "bad UI battles" → "r/badUIbattles" (slide 21:06).

## Open Questions

- Resolved: the speaker is Diogo Almeida and the product is Jev (lower third and slides) ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- The talk gives no numbers or method for Jev's reliability claim; it says the property does not show up on benchmarks. The adoption figures on the "People are jevving" slide (30+% of the Fortune 500, 1T tokens/day) have no source ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- What RLCD ("Reinforcement Learning for Calibrated Decisions") involves is not explained beyond the slide ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
- "the OpenAI hugging face sandbox" [?] (18:18): which security incident is meant is not stated ([[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]).
