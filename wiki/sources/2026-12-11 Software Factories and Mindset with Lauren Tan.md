---
type: source
created: 2026-12-29
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-05-52.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-19-52.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-21-20.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-24-18.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-31-50.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-32-36.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-34-26.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-37-22.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-39-24.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-48-02.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-50-16.jpg]]", "[[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-54-06.jpg]]"]
related: ["[[poteto]]", "[[Matt Palmer]]", "[[Grok Bot]]", "[[Cursor]]", "[[Dune Framework]]", "[[Bombadil]]", "[[pstack]]", "[[Software Factory]]", "[[Don't Automate a Bad Loop]]", "[[Trust Ladder]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Feedback Loops]]", "[[Agent Verification]]", "[[Formal Verification]]", "[[Harness Engineering]]", "[[Gardening Loops]]", "[[LLM-as-Judge]]", "[[Michelin Kitchen]]", "[[2026-11-14 All Code Is Slop Except Mine]]", "[[Product Engineer]]", "[[Taste]]", "[[Property-Based Testing]]", "[[SpaceX AI]]", "[[AI Slop]]", "[[Factory Metrics]]", "[[Inner Loop and Outer Loop]]", "[[Progressive Autonomy]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-trust, verification, feedback-loops]
aliases: [Software factories, the future of engineering, and mindset with Lauren Tan]
---

A 93-minute live stream on X (9 Dec 2026, posted to YouTube 11 Dec 2026) in which host [[Matt Palmer]] and [[poteto]] (Lauren Tan) argue that a "software factory" is just an automated trigger on top of a high-trust agent loop, so engineers should fix the loop before automating it, and should build the product before the factory. poteto shows the second version of "the poteto pyramid" and explains why rules, skills and human review are the most expensive way to steer agents ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

## Key Points

### The term and the definition

- poteto's tweet calls "software factory" "a term that has been so semantically diffused to become a meaningless weasel word" and lists concrete techniques from their AIE talk instead (19:52, slide) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto is against the term, not the concept: the word makes it sound like something you buy, and hides that you can build one yourself (00:22, 23:35, 31:34) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Their definition: a factory is an automation, "an automated trigger" that kicks off a loop; Palmer: "a factory is a trigger in a loop" (27:07, 48:02). Triggers are events such as an email, a Slack post, a cron schedule, an iOS crash webhook or an observability alert (27:07, 27:57, 50:16). See [[Don't Automate a Bad Loop]].

### Don't automate a bad loop

- The slide shows three loops: low trust ("agent writes slop code, human verifies it, issues found", "most people get stuck here"), high trust ("agent writes good code, agent verifies it", "after the poteto pyramid"), and "factory" (an automated trigger feeding the high-trust loop, "trust enables scale"); caption "improve your loop before automating!" (21:20, slide) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Automating the low-trust loop only produces "a thousand pull requests that are all crap" for humans to review, plus wasted tokens (22:31) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- The signal that the loop is ready: projects are "very low touch", you prompt a little, walk away, and the agent merges its own pull request (29:26) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Quality before throughput, with a t-shirt factory analogy: you would not automate a factory making t-shirts that fall apart (26:12, 29:56) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

![[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-21-20.jpg]]

### The poteto pyramid v2 and the cost of prose

- The updated pyramid, titled "how do i trust my agents more? the poteto pyramid", has five layers from top (cheapest) to bottom (most expensive), with a "cost" arrow pointing down: codebase (good API design, architecture, refactoring), static analysis (lints, types, compilers, tests, CI), verification (formal, runtime), prose (rules, skills, AGENTS.md), human review (39:24, slide). The first version lacked the verification slice (25:44) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]). See [[Trust Ladder]].
- Prose is expensive because the harness injects it into every conversation: AGENTS.md, and the descriptions of all skills concatenated into the system prompt, so "every conversation is now paying this token cost"; many unused skills can put a conversation at about 10% context use before it starts, for everyone working in the repo (40:00–41:20) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Knowing whether a rule or skill helps requires evals, for example [[LLM-as-Judge]] scoring transcripts against a rubric, rerun for every model you use and again when a new model comes out; a skill that does nothing still costs tokens (43:32–45:01) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Human review is also "hella expensive": an engineer's salary divided by working hours, times an hour per thorough review, is likely more than the tokens (45:01) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Moving checks up into the codebase and CI costs no tokens, cannot be forgotten by the agent, and also catches coworkers who do not use the right skill (41:20, 46:28) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Scripts and generators for repeated artifacts (templates, slide decks) are the same move for general knowledge work: consistent, repeatable, cheaper than tool calls (42:25) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto answers critics who call them a "token princess" because they have unlimited tokens: the pyramid is meant to save money by moving work into determinism (45:31) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

![[raw/assets/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit/00-39-24.jpg]]

### The techniques list

The tweet's list, shown on screen (31:50–37:22, slides) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]):

1. Codebase shape ("the right thing is the easy thing"): type systems, making illegal states unrepresentable, refinement types; refactoring, deep modules, clear module boundaries; codemods that edit the syntax tree instead of find-and-replace; deleting dead code and legacy APIs "so agents can't copy the wrong pattern".
2. Static analysis ("catches problems before anything runs"): type checking, custom lint rules, formatters; architecture and import-boundary checks, dependency rules; dead code and unused-export detection.
3. Testing ("checks behavior on examples"): integration and end-to-end tests ("less unit tests"); snapshot/expect and golden tests; property-based testing, fuzzing; model-based and differential testing, contract tests; mutation testing.
4. Formal methods ("proves behavior on all inputs"): model checking with TLA+; proof assistants like Lean or Coq; SMT solvers like Z3; design by contract.
5. Runtime ("checks what actually happens in production"): runtime verification, assertions, invariants; deterministic simulation testing (FoundationDB and Antithesis), record and replay; observability and tracing, feature flags, canary releases.
6. The feedback loop ("what makes all of the above usable by agents"): CI gates, hermetic and reproducible builds, sandboxed environments; fast test loops, evals.
7. Agent judgment: rules, skills, prompts and code review, only for what judgment alone can decide (the end of the line is cut off on screen).

- The tweet says most of these techniques "push agent judgment into det[erminism]", giving more predictable results and much better token efficiency, and do not lock you into a vendor (19:52, slide; partly hidden) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- None of it is magic, "it's really just software engineering"; ask your agent to explain any unfamiliar term (34:01) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

### Verification at scale

- Before a client release, the Grok Bot team's bot spawns a project (an orchestrator of agents) that boots the production build on its own virtual machine and fuzzes it by clicking around and testing new features; the build rolls out only after it passes (33:06) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Agent fuzzing cannot test every edge case, so poteto adds property-based tests, including UI property-based tests with [[Bombadil]] from Antithesis, which clicks randomly, types random characters fast and tries every keyboard shortcut (35:52–37:22) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Measurable goals make ambitious prompts checkable: "reduce the latency by a factor of 10" lets the agent measure start and end, and the human validates the numbers as with a human engineer (34:53, Palmer) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Palmer adapts Eric S. Raymond's "given enough eyeballs, all bugs are shallow" to "given enough tokens, all bugs are shallow" (37:55, 38:38) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

### Feedback loops, observability and developer experience

- Observability is "just really like a monitor... or an alert"; an alert (for example 10% of users crashing) is a trigger that can start agents to reproduce and fix the issue, with the on-call engineer reviewing the PR (50:16–51:09). poteto's post "Automate Anything with Grok Bot" covers this (50:16, slide) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Palmer's example: Cloudflare rules watch sensitive paths, and suspicious traffic triggers a cloud agent to check the observability logs and coverage (48:53) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- "Everything is developer experience" (Palmer): the DevEx triangle (flow state, feedback loops, cognitive load) was written for humans but applies to agents: give the agent the same tools you have (logs, database insights), shorten its feedback loops, and follow the [[pstack]] principle "never block the human" (54:00–55:02, slide) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Cycle time is what makes anyone good at anything; learning to ride a bike is fast because the loop is real-time, a university course is slow because the exam comes months later (55:56–57:25) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]). See [[Feedback Loops]].

### Product before factory

- The "buy-hard" trap: like a tennis beginner who buys a $5,000 racket, people who are not yet good engineers want factories; Palmer: "You haven't shipped anything and yet you want a software factory" (1:06:22–1:07:19) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- "The software factory is a byproduct for improving the thing that you're creating", not the product, unless you build an agentic coding tool (1:09:31, Palmer) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto: if you are still building your product, "the factory is a distraction"; do things that don't scale, launch early, and think about a factory only when you are inundated with real user feedback or bottlenecked by velocity; until then the human is the factory (1:15:01–1:19:25). "Mute the word factory" (1:19:25) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Palmer: the factory should evolve organically with the product, for example automating feedback-email-to-PR once that loop is being done by hand (1:16:26) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

### The engineer's job moves down the stack

- poteto's diagram: language designer, library maintainer and framework author are where "software engineers need to move up... to have more leverage/impact", while product engineer and "consumer with taste" are merging because "anyone can build" (05:52, slide) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- The [[Dune Framework]] example: it encodes the Grok Bot team's engineering taste so that a designer or PM can ship a production-quality feature end to end without causing an outage (07:19–07:49) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto is creating a programming language: "the language you choose is a form of agent harness" (05:52, slide); a language shapes what an agent can do, as Rust forces memory-safe code, and a custom language controls the nouns and verbs available (1:28:18–1:28:43) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]). See [[Harness Engineering]].
- The engineer's job "has become kind of like gardening": creating the environment in which agents write good code, for your own agents and for other people's (07:19) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

### Cloud agents

- Both run all agents in the cloud: agents keep working when the laptop closes, run swarms, and are not limited by battery, disk space or worktrees; Palmer starts every project by configuring the cloud environment and secrets so agents have his tools (1:24:56–1:25:53, 1:27:23) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto used mostly local agents in their first months at Cursor and became a "real cloud agent convert" only in the past couple of months; they now have "zero local agents" (1:26:32–1:26:57) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

### Taste and learning

- Taste and vocabulary are differentiators: you can only prompt what you can name, and agents can teach you the terms (14:08) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- poteto: taste is built by making many mistakes ("if you want to learn anything, you should build it a thousand times"); the same applies to factories: observe the mistakes your agents make and learn from them (16:48, 17:14, 1:04:25) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).
- Palmer's publishing rule: share work at 85% done (1:13:03) ([[raw/software-factories/matt-palmer/2026-12-11-software-factories-the-future-of-engineering-and-mindset-wit]]).

## Entities

- [[poteto]] (guest), [[Matt Palmer]] (host), [[Grok Bot]], [[Cursor]] (called "Grok Build, formerly known as Cursor"), [[Dune Framework]], [[Bombadil]], [[pstack]].
- Passing mentions: xQc (streamer who built a Roblox game on stream, the trigger for poteto's diagram), Theo (also calls the job gardening), World Labs, tldraw (the drawing tool used on stream), Antithesis, Eric S. Raymond, Ira Glass ("The Gap" quote on taste), Paul Graham ("do things that don't scale"), Julia Cameron's *The Artist's Way*, Sentry, Datadog, Cloudflare, PlanetScale, FoundationDB.

## Concepts

- [[Software Factory]], [[Don't Automate a Bad Loop]], [[Trust Ladder]], [[Agent Skills]], [[Skill Evals]], [[LLM-as-Judge]], [[Agent Verification]], [[Formal Verification]], [[Feedback Loops]], [[Harness Engineering]], [[Gardening Loops]].

## Notable Quotes

- "a term that has been so semantically diffused to become a meaningless weasel word" (poteto's tweet, 19:52, slide).
- "it's not that I'm against the concept, I'm against the term" (poteto, 23:35).
- "[prose], which is like rules and skills and human review, are the most expensive parts of an agent loop" (poteto, 25:15).
- "the thing that nobody tells you is that this is hella expensive" (poteto on rules, skills and evals, 40:00).
- "A factory is a trigger in a loop." (Palmer, 48:27).
- "Given enough tokens, all bugs are shallow." (Palmer, 37:55).
- "You haven't shipped anything and yet you want a software factory." (Palmer, 1:07:19).
- "the language you choose is a form of agent harness" (poteto's tweet, 05:52, slide).

## Transcript Corrections

- 00:00 "Rock Bot", 07:19 "Graphbot", 33:06 "Graphdat" → "Grok Bot" (description link x.ai/bot, [[Grok Bot]]; for 33:06 Inference: context, the bot that runs the release check).
- 07:49 "Dune" kept as is ([[Dune Framework]]).
- 21:38, 1:00:16 "Laura", 27:29 "Lawrence" → "Lauren" (name card on screen).
- 19:52 "prompt my agency" → "prompt my agents" (context).
- 20:48 "an Asian" → "an agent" (context).
- 23:35, 39:25 "potato pyramid" → "poteto pyramid" (slide).
- 25:15, 41:48 "pros" → "prose" (slide).
- 26:39 "the good boot" → "the good loop" (Inference: context and slide "don't automate a bad loop").
- 27:07 "Grokbuild", 28:52 "drop build", 32:21 "Grock build", 1:16:53 "Groq build" → "Grok Build" (Inference: context; speaker says it was formerly Cursor; no slide or description spells it).
- 45:31 "SpaceX SI" → "SpaceX AI" (Inference: 55:27 also says "SpaceX"). Note: poteto's own title slide writes "SpaceXSI" ([[2026-11-14 All Code Is Slop Except Mine]]), so the spoken "SpaceX SI" may be the name itself.
- 49:54 "Automate Anything with Grafana" → "Automate Anything with Grok Bot" (slide 50:16).
- 54:35 "potato in in P-stack" → "[[pstack]]" (wiki page).
- 21:20 "TLDraw" → "tldraw" (product name).

## Open Questions

- "Grok Build, formerly known as Cursor" (27:07) suggests Cursor was renamed. No slide or description confirms the name or date, and poteto still says "working at Cursor" for their first months (1:26:32). See [[Cursor]].
- Item 7 of the techniques list is cut off on screen ("only for t... can decide"); the full tweet would settle the wording.
- Palmer's role: he speaks for Grok Build ("we have in Grokbuild webhooks", 27:57) but the stream does not state his title. See [[Matt Palmer]].
- Possible source for a new line: the stream's long tangent on taste, deliberate practice and creative work (Ira Glass's "The Gap", *The Artist's Way*, "embrace the cringe", 58:38–1:05:50) has substance on learning, outside this wiki's current lines.
