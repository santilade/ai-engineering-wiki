---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/jev/transcript.txt]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.55.49.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.57.03.png]]", "[[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]"]
related: ["[[Diego Almeida]]", "[[TypeSafe AI]]", "[[Assistance vs Automation]]", "[[Semantic Dependent Typing]]", "[[Context Engineering]]", "[[Claude Code]]", "[[Factory Benchmarks]]", "[[Inner Loop and Outer Loop]]", "[[Software Factory]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-reliability, automation, rlhf, ai-engineering]
---
Conference talk "I Love You So Jev Much" by [[Diego Almeida]] of [[TypeSafe AI]]. He argues that today's LLMs are tuned for human-in-the-loop assistance (through RLHF) and are unreliable at automation, and that reliable "machine native" models such as his company's [[TypeSafe AI|Jev]] make AI a fourth logic gate for building [[Assistance vs Automation|Smart Software]] ([[raw/software-factories/jev/transcript.txt]]).

## Summary

AI is "jagged": superhuman at some tasks, useless at others. The speaker's explanation: everything it is good at is a human-in-the-loop assistance task, and everything it fails at is automation that needs reliability. RLHF put the human in the loop on purpose. The fix is to optimize for the right task, reliable machine-native intelligence, and then put that intelligence inside software as a new primitive. He ends with a "software research" agenda: real engineering (decomposition, verifiable stages, state management) and many speculative directions ([[raw/software-factories/jev/transcript.txt]]).

## Key Points

### Speaker and Organization

- The speaker introduces himself as Diego Almeida, "the Jev guy", and says he co-created ChatGPT, RLHF and InstructGPT ([[raw/software-factories/jev/transcript.txt]]).
- The slides carry the "TypeSafe AI" logo ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]]). He mentions a "stop Gen AI baseball bat for type-safe" as a prop ([[raw/software-factories/jev/transcript.txt]]).
- "Jev" is the name the transcript gives to his company's model and interface. He says it had an unplanned "ChatGPT moment for developers", and the company has raised money ([[raw/software-factories/jev/transcript.txt]]).
- Inference: the event is likely an AI Engineer conference (he mentions "my AI E secret" and a call to action that "Swix" asked for).

### The Jagged AI Problem

- Two "cults": one reads benchmarks and has announced AGI "three months away for two years"; the other sees that most of the world outside San Francisco is unchanged. Both see the same facts ([[raw/software-factories/jev/transcript.txt]]).
- The field needs an "Occam's razor" answer to why AI solves hard math but cannot touch accounting ([[raw/software-factories/jev/transcript.txt]]).
- His answer, slide "The Sane View of AI": "Too good to be true" tasks are human-in-the-loop assistance (instruction following, ChatGPT, copilots, coding agents / [[Claude Code]], NotebookLM, Deep Research, voice agents, customer service without decisions, slop/spam). "Too bad to be useful" tasks are machine-only automation (customer service, drive-thrus, accounting/taxes, QA, insurance, data entry, "anything requiring reliability") ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]).

![[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.53.28.png]]

- Deep Research writes better than he can, but if the answer had to be correct you would pick him. Pleasing a human is not the same as doing the task ([[raw/software-factories/jev/transcript.txt]]).
- For automation, AI should be an abstraction: make the decision, then hand back to automation. "Code is the language of automation", so AI must integrate with code ([[raw/software-factories/jev/transcript.txt]]).

### RLHF as the Cause

- RLHF is "part of the problem": it is why all AI today needs a human in the loop, unless the task is trivially verifiable, and even then a human verifies afterwards. "That is what the HF is in RLHF" ([[raw/software-factories/jev/transcript.txt]]).
- "100% of LMs today are optimized for assistance." RLVR models exist but are bad to interact with unless also RLHF-tuned ([[raw/software-factories/jev/transcript.txt]]).
- Result: LLMs are "too good to be true" at assistance and should not be trusted for background cognitive work. He guesses automation is worth more than assistance ([[raw/software-factories/jev/transcript.txt]]).

### The Bitterest Lesson

- Sutton's bitter lesson (loosely): compute beats algorithms. An "even bitterer" lesson: data beats compute. The "bitterest": doing the right task. Big breakthroughs "100% of the time" come from picking the right task ([[raw/software-factories/jev/transcript.txt]]).
- Slides show a pyramid (algorithms, compute, data, doing the right task). In classical RL games, data is "derived by compute" and the task is "defined by rules". In pre-training, data is the internet and the task is next-token prediction ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.54.45.png]], [[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.55.49.png]]).
- Next-token prediction beat masked language modeling (BERT) not on its own merits but because of what it enables: generating strings ([[raw/software-factories/jev/transcript.txt]]).
- RLHF paper claim: a GPT-2-sized model with RLHF data matched what would take roughly GPT-7 to GPT-9 scale (each step about 100x effective pre-training compute) on instruction following ([[raw/software-factories/jev/transcript.txt]]).
- He says Jev made a similar leap by optimizing for a different task ([[raw/software-factories/jev/transcript.txt]]).

### Reliable Intelligence

- LLMs lack reliability: "Einstein 95% of the time, but Mr. Bean 5% of the time", and you cannot tell which. That blocks automation ([[raw/software-factories/jev/transcript.txt]]).
- Alternative: extreme, narrow reliability so you get the smarts every time. It does not show up on benchmarks and is "the reason why people love Jev", not speed, cost or interface ([[raw/software-factories/jev/transcript.txt]]).
- He dislikes benchmarks; they hurt most the people with no time for anything else ([[raw/software-factories/jev/transcript.txt]]).

### Smart Software vs Just-in-Time Software

- Software has barely changed in a decade except being cheaper to write; the best we have is a chatbot on the side that cannot make expensive decisions ([[raw/software-factories/jev/transcript.txt]]).
- The field focuses "too much on coding agents and not enough about putting the intelligence into the inner loop" ([[raw/software-factories/jev/transcript.txt]]).
- Slide contrasts three types: traditional software (fixed flowchart, some branches end in a stuck bot), just-in-time software (a long chain of steps one overloaded LLM brain handles, ending in "?"), and smart software (a normal flowchart with small LLM decision points inside it, every branch reaching value) ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]).

![[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.56.23.png]]

- The "SaaS apocalypse" narrative will not happen; software is "going to be so back". The world has "LLM Stockholm syndrome" and is not rethinking software ([[raw/software-factories/jev/transcript.txt]]).

### A Fourth Logic Gate

- Blue LED analogy: red and green LEDs were limited to indicators; adding blue enabled white light and displays, far more than 50% more uses ([[raw/software-factories/jev/transcript.txt]]).
- Software is built from three basic logic gates. Machine-native intelligence adds "a fourth semantic logic gate": programming with common sense and intent, for example "a real-looking Gmail address" instead of a complex regex ([[raw/software-factories/jev/transcript.txt]]).
- Slide "Infinitely replicable lego blocks": AND, OR, NOT plus brain-shaped gates NOUL (outputs P(true)/P(false)), SCORE (a gradient) and CHOICE (probabilities over options) ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.57.03.png]]).
- This needs pushing the frontier of "cheap, smart, fast" models ([[raw/software-factories/jev/transcript.txt]]).

### Software Research Agenda

- "Software research": explore what software can now do because we can, as on the early internet, rather than be "LLM wrappers" waiting on OpenAI and Anthropic ([[raw/software-factories/jev/transcript.txt]]).
- Theme is "real software engineering, not just vibe coding": decomposition, verifiable stages for real encapsulation, and real state management "instead of assuming everything is global state within a KV cache" ([[raw/software-factories/jev/transcript.txt]]).
- Agents are inflexible because of "the tyranny of the KV cache". Open questions: why is memory O(N); why can't all past coding-agent history be in every call (map-reduce over memory); why can't parallel agents share state instead of rediscovering codebase patterns; why does even naive sub-agent routing fail ([[raw/software-factories/jev/transcript.txt]]).
- Principal-agent problems: society over-weights the letter over the spirit because we cannot encode the spirit; AI could encode it ([[raw/software-factories/jev/transcript.txt]]).
- Real-time intelligent security: catching a bad action is easier than doing it; it failed so far because models were not fast, cheap and reliable enough to run in real time ([[raw/software-factories/jev/transcript.txt]]).
- [[Semantic Dependent Typing]]: types that declare semantic properties, checked by a model, perhaps in a lint step ([[raw/software-factories/jev/transcript.txt]]). The slide example: `redact -> NoPII`, `summarize(NoPII) -> NoPII`, so `report` returns NoPII; existing types check structure, an AI type checker checks meaning, so "functions can rely on semantic contracts of their dependencies" ([[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]).
- Other directions: generative UIs, new interfaces and "do what I mean", cursed software (r/badUIbattles), automating everything ([[raw/software-factories/jev/transcript.txt]]).
- Root of slop: AI is unreliable, so it cannot be trusted with decisions that cost you, but its costs can be pushed onto others; reliable AI could stop "inbound hell" ([[raw/software-factories/jev/transcript.txt]]).
- Closing: soon the question will not be whether something can be automated but how much work it is ([[raw/software-factories/jev/transcript.txt]]).

![[raw/assets/software-factories/jev/Screenshot 2026-11-15 at 23.58.12.png]]

## Entities

- [[Diego Almeida]]: speaker (name as transcribed).
- [[TypeSafe AI]]: speaker's company (slide logo).
- [[TypeSafe AI|Jev]]: the company's reliable, machine-native model.
- [[Claude Code]]: listed as an assistance-style coding agent.

## Concepts

- [[Assistance vs Automation]]
- RLHF
- [[Assistance vs Automation|Doing the Right Task]]
- [[Assistance vs Automation|Smart Software]]
- [[Semantic Dependent Typing|Semantic Logic Gate]]
- [[Semantic Dependent Typing]]
- [[Context Engineering]]: KV-cache limits on agent memory and shared state.

## Notable Quotes

- "100% of LMs today are optimized for assistance." ([[raw/software-factories/jev/transcript.txt]])
- "code is the language of automation." ([[raw/software-factories/jev/transcript.txt]])
- "the bitterest lesson is doing the right task." ([[raw/software-factories/jev/transcript.txt]])
- "you get Einstein 95% of the time, but Mr. Bean 5% of the time." ([[raw/software-factories/jev/transcript.txt]])
- "I think the world still has LLM Stockholm syndrome." ([[raw/software-factories/jev/transcript.txt]])
- "the root of slop is that AI is unreliable." ([[raw/software-factories/jev/transcript.txt]])

## Open Questions

- The transcript is auto-generated. The speaker name "Diego Almeida" and the product name "Jev" (once "JEP") come only from it; the slides show only "TypeSafe AI". Both spellings and the co-creator claims are unverified.
- The talk does not say what Jev is technically (model size, training task, API) beyond "reliable" and "machine native".
- No publication date or event name; the page uses the ingest date. Screenshots were captured 2026-11-15.
- Link to software factories is indirect: the talk is about reliable intelligence inside software, not about agent pipelines that write code.
