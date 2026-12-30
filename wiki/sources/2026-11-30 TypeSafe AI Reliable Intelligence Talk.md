---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/jev]]"]
related: ["[[Diego Almeida]]", "[[TypeSafe AI]]", "[[Assistance vs Automation]]", "[[Semantic Dependent Typing]]", "[[Smart Software]]", "[[Doing the Right Task]]", "[[Claude Code]]", "[[Ontology Engineering]]", "[[AI Slop]]", "[[Factory Benchmarks]]", "[[Agent Benchmarks]]", "[[Orchestration Engineering]]", "[[Human-in-the-Loop]]", "[[Helios vs Warp Factories]]", "[[Bitter Lesson]]", "[[2026-10-18 Stop Telling Agents How]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, llm-reliability, automation, rlhf]
aliases: [I Love You So Jev Much]
---

Conference talk by [[Diego Almeida]] of [[TypeSafe AI]], titled in the transcript "I Love You So Jev Much". The talk argues that today's LLMs are optimized for human-in-the-loop assistance (through RLHF) and so fail at machine-only automation, that "doing the right task" matters more than algorithms, compute or data, and that reliable machine-native intelligence would act as a fourth, semantic logic gate for "smart software" ([[raw/software-factories/jev/transcript.txt]]).

## Summary

- Source: an auto-generated transcript plus six screenshots of slides. The transcript garbles names. "Diego Almeida" and "Jev" (the product the speaker's team ships, also in "Jevolution" and "jeving") may be mis-transcribed; the slides carry the logo "TypeSafe AI" ([[raw/software-factories/jev/transcript.txt]]; [[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]).
- Publication date unknown; the screenshots are dated 2026-11-15, so the talk was public on or before that date ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]).
- The speaker says they co-created ChatGPT, RLHF and InstructGPT ([[raw/software-factories/jev/transcript.txt]]).

## Key Points

### Why AI is "jagged": assistance vs automation

- The talk contrasts "two cults": one looks at benchmarks and sees LLMs past human level for two years with AGI "three months away"; the other sees a world that is largely unchanged. Both see the same facts, so the field needs an "Occam's razor" explanation ([[raw/software-factories/jev/transcript.txt]]).
- Slide "The Sane View of AI" ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]):
  - "Too good to be true", stamped "Assistance / Human in the loop": instruction following, ChatGPT, copilots, coding agents / [[Claude Code]], NotebookLM, DeepResearch, voice agents, customer service without decisions, slop / spam.
  - "Too bad to be useful", stamped "Automation / Machine only ideally": customer service, drive-thrus, accounting / taxes, QA, insurance, data entry, "anything requiring reliability".
- The speaker's answer: everything on the left is intrinsically a human-in-the-loop task. Pleasing a human is not the same as doing the task; for automation the decision should be made and then control should return to code, because "code is the language of automation" ([[raw/software-factories/jev/transcript.txt]]). See [[Assistance vs Automation]].
- Claim: 100% of LLMs today are optimized for assistance. RLHF puts the human in the loop by design ("that is what the HF is in RLHF"), and RLVR models are bad to interact with unless also RLHF-trained. Result: LLMs are "too good to be true" at assistance and should not be trusted for background cognitive work ([[raw/software-factories/jev/transcript.txt]]).
- The speaker guesses automation is more valuable than assistance ([[raw/software-factories/jev/transcript.txt]]).

### The "bitterest lesson": doing the right task

- Paraphrasing Sutton's [[Bitter Lesson|bitter lesson]] as "compute matters more than algorithms", the speaker adds that data matters more than compute, and that "the bitterest lesson is doing the right task" ([[raw/software-factories/jev/transcript.txt]]). See [[Doing the Right Task]].
- Slides show a pyramid with layers algorithms, compute, data, doing the right task (bottom). For classical RL games, data is "derived by compute" (rollouts) and the task is "defined by rules"; for pre-training, data is "internet" and the task is "next-token prediction" ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]; [[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.55.49.png]]).
- Next-token prediction won over masked language modeling not because it scored better on its own objective but because of what it enabled (generating strings) ([[raw/software-factories/jev/transcript.txt]]).
- In the RLHF paper work, the speaker says, a GPT-2-sized model with simple algorithms matched what would have needed something like "GPT-7 to 9" of pre-training scale at instruction following, because it did the right task ([[raw/software-factories/jev/transcript.txt]]).
- The speaker says their product "Jev" made a similar leap by optimizing for "reliable intelligence": instead of "Einstein 95% of the time, but Mr. Bean 5% of the time", aim for extreme narrow reliability so the smarts are there every time. This does not show up on benchmarks ([[raw/software-factories/jev/transcript.txt]]).

### Smart software and the fourth logic gate

- Slide compares three kinds of software ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]):
  - Traditional software: a fixed decision tree of boxes and diamonds; most leaves pay off, one leaf hands off to a confused robot ("SOS").
  - Just-in-time software: a long chain of steps run by an overwhelmed brain juggling cards, ending in "?".
  - Smart software: a decision tree where small "brains" sit at chosen decision points and every leaf pays off.
- The speaker says software has barely changed in a decade except being cheaper to write; the best the field does is a chatbot to the side that cannot take expensive decisions. The field focuses too much on coding agents and not enough on "putting the intelligence into the inner loop" ([[raw/software-factories/jev/transcript.txt]]). See [[Smart Software]].
- The world still has "LLM Stockholm syndrome": tools shape thinking, and LLM tools have shaped it too much ([[raw/software-factories/jev/transcript.txt]]).
- Blue LED analogy: adding blue to red and green LEDs did not add 50% more uses but enabled white light and displays. Software built from three logic gates has done a lot; machine-native AI adds "a fourth semantic logic gate" that programs with common sense and intention (for example "a real-looking Gmail address" instead of a regex) ([[raw/software-factories/jev/transcript.txt]]).
- Slide "Infinitely replicable lego blocks → software" shows AND, OR, NOT gates beside three AI gates: NOUL (inputs D, Q; outputs Prob TRUE / Prob FALSE), SCORE (a graded output) and CHOICE (Prob 0, Prob 1, Prob 2, ...) ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.57.03.png]]).

### "Software research": directions the speaker wants explored

- The theme is "real software engineering, not just vibe coding": decomposition, stages that can be verified for real encapsulation, and explicit state management instead of "global state within a KV cache" ([[raw/software-factories/jev/transcript.txt]]).
- Agents are inflexible because of "the tyranny of the KV cache". Open questions the speaker poses: why is memory O(n); why can't all coding-agent history be in every call (map-reduce over memory); why can't parallel agents share state instead of rediscovering codebase patterns; why doesn't sub-agent routing work ([[raw/software-factories/jev/transcript.txt]]).
- Principal-agent problems: society over-emphasizes the letter over the spirit because the spirit cannot be encoded; reliable semantic AI could "encode the spirit" ([[raw/software-factories/jev/transcript.txt]]).
- Real-time intelligent security: detecting a "naughty thing" is easier than doing it; it fails today because it is not fast, cheap and reliable enough to run in real time ([[raw/software-factories/jev/transcript.txt]]).
- [[Semantic Dependent Typing]]: a type system that checks semantic properties, so a function can rely on local semantic contracts without reading a chain of dependencies; a "Jev-like" model could run in a lint checker ([[raw/software-factories/jev/transcript.txt]]). The slide example: existing types check `redact(text: string) -> string -> summarize -> report` only for shape ("Structure"); semantic dependent typing types `redact(text) -> NoPII`, `summarize(NoPII) -> NoPII`, `report(text) -> NoPII`, and an "AI type checker" checks whether the contract composes ("Meaning"). Footer: "Functions can rely on semantic contracts of their dependencies." ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]).
- Other directions: new interfaces ("do what I mean"), generative UIs (left to later speakers), and "cursed software" built for fun, because cultivating bad ideas is part of being a playful hacker ([[raw/software-factories/jev/transcript.txt]]).
- Root of slop: AI is unreliable, so it cannot be used for decisions that cost the user; instead the cost is pushed onto others (externalized), which becomes slop ([[raw/software-factories/jev/transcript.txt]]).
- Closing claim: there may soon be a future where the question is not whether something can be automated but how much work it is ([[raw/software-factories/jev/transcript.txt]]).

## Entities

- [[Diego Almeida]]: speaker (name may be garbled).
- [[TypeSafe AI]]: company on the slides; ships "Jev" (name may be garbled).
- [[Claude Code]]: listed on the slide as an assistance (human-in-the-loop) product.
- Passing mentions: ChatGPT, InstructGPT, NotebookLM, DeepResearch, OpenAI, Anthropic, Richard Sutton (bitter lesson), Glass Animals (title reference), the subreddit "bad UI battles".

## Concepts

- [[Assistance vs Automation]]: the central split of the talk.
- [[Doing the Right Task]]: the "bitterest lesson".
- [[Smart Software]]: traditional vs just-in-time vs smart software; AI as a fourth logic gate.
- [[Semantic Dependent Typing]]: types that carry meaning, checked by AI.

## Notable Quotes

- "Code is the language of automation." ([[raw/software-factories/jev/transcript.txt]])
- "You get Einstein 95% of the time, but Mr. Bean 5% of the time. And if you can't tell which is which, how ... are you going to automate anything?" ([[raw/software-factories/jev/transcript.txt]])
- "The bitterest lesson is doing the right task." ([[raw/software-factories/jev/transcript.txt]])

## Open Questions

- The real names of the speaker and of the product "Jev" are not confirmed; the transcript is auto-generated ([[raw/software-factories/jev/transcript.txt]]).
- The talk gives no numbers or method for "Jev"'s reliability claim; it says the property does not show up on benchmarks ([[raw/software-factories/jev/transcript.txt]]).
