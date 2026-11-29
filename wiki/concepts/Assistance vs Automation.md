---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]", "[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.55.49.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/brief-history-of-software]]"]
related: ["[[Semantic Dependent Typing]]", "[[Software Factory]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Context Engineering]]", "[[TypeSafe AI]]", "[[Claude Code]]", "[[2026-11-28 TypeSafe AI Jev Talk]]", "[[Diego Almeida]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-reliability, automation]
aliases: [Doing the Right Task, Smart Software, jagged AI, reliable intelligence, bitterest lesson, just-in-time software]
---
The thesis of Diego Almeida of [[TypeSafe AI]]: today's LLMs are excellent at assistance, where a human stays in the loop, and unreliable at automation, where no one checks each answer. His fix is to train for the right task (reliable, machine-native intelligence) and put small AI decisions inside ordinary code, which he calls smart software.

## Explanation

### The jagged AI problem

- His slide "The Sane View of AI" splits tasks in two. "Too good to be true": human-in-the-loop assistance (instruction following, ChatGPT, copilots, coding agents such as [[Claude Code]], NotebookLM, Deep Research). "Too bad to be useful": machine-only automation (customer service, drive-thrus, accounting, QA, insurance, data entry, "anything requiring reliability") ([[2026-11-28 TypeSafe AI Jev Talk#The Jagged AI Problem]]).
- His cause: RLHF puts the human in the loop on purpose; "100% of LMs today are optimized for assistance" ([[2026-11-28 TypeSafe AI Jev Talk#RLHF as the Cause]]).
- LLMs are "Einstein 95% of the time, but Mr. Bean 5% of the time", and you cannot tell which; that blocks automation ([[2026-11-28 TypeSafe AI Jev Talk#Reliable Intelligence]]).
- For automation, AI should make the decision and then hand back to code, because "code is the language of automation" ([[2026-11-28 TypeSafe AI Jev Talk#The Jagged AI Problem]]).
- Slop comes from unreliable AI whose costs are pushed onto others ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).

### Doing the right task

- His hierarchy of what matters in training: algorithms, then compute (Sutton's bitter lesson), then data, then "doing the right task", the "bitterest lesson" ([[2026-11-28 TypeSafe AI Jev Talk#The Bitterest Lesson]]).
- In RL games the task is defined by rules and data is derived by compute; in pre-training the task is next-token prediction and the data is the internet. Next-token prediction beat masked language modeling because of what it enables: generation ([[2026-11-28 TypeSafe AI Jev Talk#The Bitterest Lesson]]).

### Smart software

- Three kinds of software: traditional (a fixed flowchart), just-in-time (one overloaded LLM runs a long chain of steps), and smart (a normal flowchart with small LLM decision points inside it) ([[2026-11-28 TypeSafe AI Jev Talk#Smart Software vs Just-in-Time Software]]).
- The field focuses "too much on coding agents and not enough about putting the intelligence into the inner loop" ([[2026-11-28 TypeSafe AI Jev Talk#Smart Software vs Just-in-Time Software]]).
- Smart software needs real engineering: decomposition, verifiable stages, and state management outside the KV cache ([[2026-11-28 TypeSafe AI Jev Talk#Software Research Agenda]]).
- The "SaaS apocalypse" will not happen; "LLM Stockholm syndrome" stops people rethinking software ([[2026-11-28 TypeSafe AI Jev Talk#Smart Software vs Just-in-Time Software]]).

## Related Ideas

- [[Semantic Dependent Typing]]: reliable AI as a new logic gate inside code.
- [[Deterministic Agent Guardrails]]: Inference: the factory sources reach a similar split from the other side. The vault owner's kitchen POC (as of 2026-10-16) picks the most deterministic runtime that can do a job ("Crons watch, models act") ([[2026-10-16 AI Kitchen Operating Model#Four runtimes (the determinism gradient applied)]]), and the CTO deck says code does the deterministic steps while the LLM only reasons ([[2026-11-25 Software Factory Deck#Build vs buy: Insight vs custom (slide 6)]]).
- [[Context Engineering]]: his KV-cache critique of agent memory.
- [[12-Factor Agents]]: a similar diagnosis from practice: 90% right is far from good enough for customer-facing features, so production agents are mostly deterministic code with small LLM steps and humans approving high-stakes calls ([[2025-09-21 12-Factor Agents Repo#Agents as loops, and why the loop fails]], [[2025-09-21 12-Factor Agents Repo#The 12 factors]]).

## Open Questions

- Tension with the [[Software Factory]] sources: by his view coding agents are assistance tools, yet factories run them unattended. Inference: the factory sources handle this by keeping humans on specs and merges and by adding [[Agent Verification]], which re-inserts a check into each loop.
- The speaker says he co-created ChatGPT, RLHF and InstructGPT; this is unverified ([[2026-11-28 TypeSafe AI Jev Talk#Speaker and Organization]]).
- Only one source, a talk transcript; the claims are the speaker's opinions and a pitch for his company's model.
