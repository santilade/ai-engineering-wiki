---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/software-factories/jev]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]", "[[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]", "[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]", "[[raw/evals/ai-engineer/2026-11-28-your-llm-judge-is-hallucinating-too-brian-kennedy-zoominfo]]", "[[raw/software-factories/ai-engineer/2026-11-15-where-is-all-the-automation-diogo-almeida-typesafe-ai]]"]
related: ["[[Diogo Almeida]]", "[[LLM-as-Judge]]", "[[Assistance vs Automation]]", "[[Doing the Right Task]]", "[[Smart Software]]", "[[Semantic Dependent Typing]]", "[[AI Slop]]", "[[2026-11-15 Where Is All the Automation]]", "[[2026-10-18 Stop Telling Agents How]]", "[[OpenProse]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-11-28 Your LLM Judge Is Hallucinating Too]]"]
supersedes: []
superseded_by: []
tags: [software-factories, reliability, automation, self-hosting, evals]
aliases: [Jev]
---

TypeSafe AI is the AI company co-founded by [[Diogo Almeida]], who presented it in the Code Summit talk "Where is all the automation?" (on-screen title "I love you so jevving much", published 15 Nov 2026). It ships Jev, a decision model optimized for reliable, machine-native intelligence for automation rather than for human-in-the-loop assistance ([[2026-11-15 Where Is All the Automation]]).

## Details

- The slides carry the "TypeSafe AI" logo and spell the product "Jev" ("People are jevving", "What is Jev for the world?"); the docs are at docs.typesafe.ai ([[2026-11-15 Where Is All the Automation]]).
- Slide "Forking the Tree of Research": next to RLHF (chat models) and RLVR (reasoning models), TypeSafe's branch is "RLCD: Reinforcement Learning for Calibrated Decisions" (05:54) ([[2026-11-15 Where Is All the Automation]]).
- Slide "People are jevving" (vendor claims, no source): "30+% of fortune 500 using jev", "1T tokens/day by the first weekend", "$Ms already saved" (11:34) ([[2026-11-15 Where Is All the Automation]]).
- "Jev" is optimized for "reliable intelligence": instead of "Einstein 95% of the time, but Mr. Bean 5% of the time", it aims for extreme narrow reliability so the smarts are there every time. The speaker says this does not show up on benchmarks ([[2026-11-15 Where Is All the Automation]]).
- The speaker calls it "a foundation for smart software" and says its adoption was a surprise "ChatGPT moment for developers" ([[2026-11-15 Where Is All the Automation]]). See [[Smart Software]].
- The team says it rethinks AI from first principles for "machine native AI" instead of RLHF-trained assistance ([[2026-11-15 Where Is All the Automation]]). See [[Assistance vs Automation]].
- The company has raised money and wants to fund "software research" ideas, such as [[Semantic Dependent Typing]], where a "Jev-like" model could run inside a lint checker; it lacks operations help ([[2026-11-15 Where Is All the Automation]]).
- A "stop Gen AI" baseball bat prop appears; stopping slop is a theme of the talk ([[2026-11-15 Where Is All the Automation]]). See [[AI Slop]].
- [[OpenProse]] (October 2026) plans to use Jev, which it calls a "general class decision model" or "system one" model, as a fast, cheap verifier that checks a job's real-world state against its contract, as a router for incoming GitHub events, and as a "semantic memoizer" that decides when upstream state changed; not yet built in ([[2026-10-18 Stop Telling Agents How]]).

- [[Will Brown]] ([[Prime Intellect]], November 2026) refers to "the decision model craze ... in the past couple weeks with Jev" (auto-captions; Inference: this Jev) and pairs decision models with routing as the easiest entry point for training on a company's own labels ([[2026-11-02 Your Company Should Train Its Own AI Models]]).
- Arize slides (Fuad Ali, October 2026) spell it "Jev" ("Jev-as-a-Judge"; "Jev is experimental") and credit "TypeSafe's spam test": a decision model returning typed yes/no, choice or score at $0.045 per 1,000 calls against about $14.30 per 1,000 for a frontier LLM judge on the same benchmark, and confidence scores good enough that routing the 4.6% of cases between 0.3 and 0.7 to people left the rest at 99.5% accuracy (vendor-reported; arize.com/blog/decision-model-benchmark, arize.com/blog/typesafe-jev-llm-judge) ([[2026-10-26 Agents That Self-Improve While You Sleep]]). See [[LLM-as-Judge]].
- Kush Agrawal (Duolingo, Nov 2026) names Jev as a fast general-purpose classifier that could replace a hand-written PR lifecycle decision tree, taking PR state in and an action out in milliseconds (a thought experiment) ([[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]).

- As a cost lever (Eugene Cheah, Featherless AI, October 2026): Jev-style one-shot classifiers are "a new class" of models that only make decisions, commonly 10x cheaper and faster than generating text but unable to chat; Featherless's open-source Simple Jev replicates the Jev API on open models, and Qwen 27B proved good at the task ([[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]). Inference: this confirms "Jev" as the spelling (Featherless slide "Simple Jev", "Jev-style").
- In production at ZoomInfo (Brian Kennedy, November 2026): Jev replaced the LLM step judge in ZoomInfo's Agent Teams for confident cases. One call takes the step's instructions, input, tool results and agent report and returns probabilities for accept, redo or stop plus seven yes/no answers; accept ≥ 0.30 accepts, ≤ 0.05 redoes or stops, the rest goes to the LLM judge. Reported: about 0.2 s against 2.5 s per verdict, 40x cheaper, and in 37,000 shadow-mode verdicts 623 of 728 failed tool steps caught against the LLM judge's 294 (ZoomInfo-reported). The slides spell it "Jev" ([[2026-11-28 Your LLM Judge Is Hallucinating Too]]).

## Relationships

- Speaker: [[Diogo Almeida]]. Ideas: [[Assistance vs Automation]], [[Doing the Right Task]], [[Smart Software]], [[Semantic Dependent Typing]].

## Open Questions

- Resolved (2027-01-01): the talk's slides spell the product "Jev" ([[2026-11-15 Where Is All the Automation]]).
- The talk gives no numbers or method for the reliability claim ([[2026-11-15 Where Is All the Automation]]).
- Spelling: the OpenProse workshop's auto-captions also hear "Jev" (alongside "Jeff") for the same model ([[2026-10-18 Stop Telling Agents How]]). Two independent auto-caption hearings make "Jev" more likely, but no slide shows the name. Resolved (2026-12-31): Arize's slides write "Jev" next to "TypeSafe" ([[2026-10-26 Agents That Self-Improve While You Sleep]]).
