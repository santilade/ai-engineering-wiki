---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[poteto]]", "[[pstack]]", "[[Grok Bot]]", "[[Dune Framework]]", "[[Cursor]]", "[[Cindy Sridharan]]", "[[TLA+]]", "[[Software Factory]]", "[[Trust Ladder]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Organic Architecture]]", "[[Agent Verification]]", "[[Feature Map]]", "[[Formal Verification]]", "[[AI Slop]]", "[[Inner Loop and Outer Loop]]", "[[Dark Factory]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Sampled Review]]", "[[Progressive Autonomy]]", "[[Context Engineering]]", "[[Factory Metrics]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[Ratchet]]", "[[Helios vs Warp Factories]]", "[[2026-12-11 Software Factories and Mindset with Lauren Tan]]", "[[Bombadil]]", "[[Property-Based Testing]]", "[[Jediah Katz]]", "[[SpaceX AI]]", "[[Michelin Kitchen]]"]
supersedes: []
superseded_by: []
tags: [software-factories, verification, formal-verification, lint-rules, agent-trust, coding-agents]
---

Conference talk by [[poteto]] (auto-generated transcript plus two slide screenshots) on how to "turn slop into gold": keep or raise code quality while shipping thousands of agent-written pull requests, by investing in deterministic checks and verification before automating. The publication date is not stated; the screenshots were captured on 2026-11-15 and one slide shows a tweet dated 2026-11-05, so the talk is from November 2026 (Inference) ([[raw/software-factories/poteto/transcript.txt]]).

## Key Points

### Thesis

- The speaker says they shipped 3,000 pull requests to production in the previous month, and that it took six months to reach the point of shipping thousands of PRs, "a lot of them in my sleep" ([[raw/software-factories/poteto/transcript.txt]]).
- Before agents, only outliers ("coding machines", such as Bret Taylor rewriting Google Maps in a weekend) shipped high volume; with agents "anyone can now be a coding machine" ([[raw/software-factories/poteto/transcript.txt]]).
- "The meta of being a software engineer is figuring out how to maintain or even improve the quality of your code while massively increasing your productivity" ([[raw/software-factories/poteto/transcript.txt]]).
- Some call this a [[Software Factory]]; the speaker frames it as trust: "Not blind trust but investing in your agents environment so you can trust that your agents are going to do the right thing" ([[raw/software-factories/poteto/transcript.txt]]).

### The inverse pyramid of agent environment investment

- An inverse pyramid ranks where to spend effort, from the widest layer down ([[raw/software-factories/poteto/transcript.txt]]):
  - Layer 1 and 2, deterministic: the code itself (API design, architecture, refactoring), then lint rules, type systems, compilers and tests. Together they "constrain what agents can do and force them to do the right thing by default".
  - Verification, runtime and formal: finds bugs, checks properties and invariants, and checks whether the agent understood the goals and intent.
  - Prose last: rules, skills, AGENTS.md, "things that require judgment".
- See [[Trust Ladder|Agent Trust Pyramid]].
- "Whenever you're correcting your agent, think about how you can make that a deterministic check instead of adding another line to your rules or your agents.md because it's far more reproducible" ([[raw/software-factories/poteto/transcript.txt]]).

### The codebase as a garden

- The codebase is one of the largest inputs to agents, so input quality matters ([[raw/software-factories/poteto/transcript.txt]]).
- In 2024 the speaker reviewed about three colleague PRs a day at work; "today, that number is more like 300"; every engineer is now "a team of hundreds or even thousands of agents" and code arrives like a continuous, organic stream ([[raw/software-factories/poteto/transcript.txt]]).
- The constraints and guardrails are "the concrete foundations that the new code that your agents write grow around"; the engineer's job "is kind of becoming like gardening" ([[raw/software-factories/poteto/transcript.txt]]).
- Workarounds, anti-patterns, deprecated code and tech debt get copied by the next agent "since it looks like the established pattern", like weeds that spread, so the codebase must be kept "as pristine as possible so that agents are always copying the good stuff" ([[raw/software-factories/poteto/transcript.txt]]).
- See [[Organic Architecture]].

### Examples from Dune and Grok Bot

- [[Dune Framework]] is a client framework the team built for [[Grok Bot]] to implement organic architecture, described as "kind of like Next.js for Electron apps"; its interest is the constraints and lint rules that encode lessons from building desktop apps ([[raw/software-factories/poteto/transcript.txt]]).
- Lesson: "anything that requires nuance to use well often leads to slop." React's `useEffect` is banned in product code and allowed only inside some Dune APIs, so the problem is "categorically eliminated" from code review ([[raw/software-factories/poteto/transcript.txt]]).
- Context through directory structure: agents in [[Cursor]] (an Electron app) often imported main-thread code into the renderer, causing long tasks and jank. The newer apps have two top-level directories, Electron renderer and Electron main, and a dependency-graph analyzer plus lint rules forbid imports between them ([[raw/software-factories/poteto/transcript.txt]]).
- Agents use markdown (docs, comments, rules, skills) to write justifications for not doing the right thing, and over-rotate on a small correction, treating it as a hard rule forever ([[raw/software-factories/poteto/transcript.txt]]).
- Cursor example: agents used imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as quick fixes over an architecture clash between VS Code's imperative style and React's declarative style; the timers caused major garbage collection and jank, and agents wrote code comments justifying each quick fix, so the pattern spread ([[raw/software-factories/poteto/transcript.txt]]).
- In Grok Bot the team banned "99% of comments" because they go stale, humans do not read them, they give agents an escape hatch, and they are not enforceable ([[raw/software-factories/poteto/transcript.txt]]).
- Grok Bot and Dune lint rules give helpful error messages that tell the agent to fix the root cause rather than patch around it ([[raw/software-factories/poteto/transcript.txt]]).
- General principle: "every time we correct our agents, it turns into one of these deterministic checks or we think about how to categorically eliminate that problem in the code"; done enough, "there's nothing left to review" and agents can merge most of their own pull requests ([[raw/software-factories/poteto/transcript.txt]]). See [[Encode Lessons in Structure]] and [[Deterministic Agent Guardrails]].

### Verification

- Code review "has now really shrunk into looking at verification artifacts instead": videos, screenshots, diagrams, formal verification ([[raw/software-factories/poteto/transcript.txt]]).
- Runtime verification means giving the agent a way to run the code and use the debugging tools humans use, such as the Chrome DevTools Protocol ([[raw/software-factories/poteto/transcript.txt]]).
- Runtime verification skills include a [[Feature Map]]: "kind of like a site map of all of the features that are available in your application from the user's point of view", which gives agents and humans a shared vocabulary ("the thingy in the left sidebar") ([[raw/software-factories/poteto/transcript.txt]]).
- The skills use custom CLIs so agents reuse the same CLI and driver every time, which cuts token use and is testable ([[raw/software-factories/poteto/transcript.txt]]).
- [[Formal Verification]]: the team uses [[TLA+]] to model-check major user flows such as notifications across devices and platforms, and Lean to prove algorithms, for example that a custom virtualization library has no flickering or jitter; it has "found quite a few bugs" but is "certainly not a silver bullet" ([[raw/software-factories/poteto/transcript.txt]]).
- The team started property-based testing of UIs with a library called Bombadil, which has caught a few UI bugs ([[raw/software-factories/poteto/transcript.txt]]).
- [[Cindy Sridharan]] said six months earlier that they could not trust agents because of subtle merged bugs; the missing piece was verification, and now 70% of Cindy Sridharan's daily tokens go to verification. The speaker says most of their own tokens also go to verification ([[raw/software-factories/poteto/transcript.txt]]).
- Slide (redrawn from a tweet by Cindy Sridharan, @copyconstruct, dated Nov 5, 2026) lists testing techniques by stage ([[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]):
  - Pre-production: unit, functional, component, fuzz, property-based, formal verification, static analysis, mutation, coverage, benchmark, contract, lint, acceptance, regression, smoke, usability, UI/UX, penetration tests, threat modeling, performance tests.
  - Deploy: integration tests, tap compare, load tests, shadowing, config tests, soak tests.
  - Release: canarying, monitoring, traffic shaping, feature flagging, exception tracking.
  - Post release: teeing, profiling, logs/events, chaos testing, monitoring, A/B tests, tracing, dynamic exploration, real user monitoring, auditing, oncall experience.
  - Tweet text: "this is what I necessarily require to trust agent generated code. It's not optional anymore, imo."
- None of these techniques are new; they were "prohibitively expensive" before, and agents cut the cost, so "we are entering a golden age of software testing and verification" ([[raw/software-factories/poteto/transcript.txt]]).
- The speaker made a `/statechart` skill in [[pstack]] ("potato stack") that visualizes state machines from the user's point of view, easier to review alongside videos and screenshots ([[raw/software-factories/poteto/transcript.txt]]).
- Slide: a dark statechart titled with `/statechart` and the URL github.com/cursor/plugins/tree/main/pstack, with 11 numbered bugs listed below it (for example "A slow load froze the landing with no line on screen (#943)"), apparently from a "tibo.dog story mode" app ([[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]).

### Results claimed for the Grok Bot team

- Last month the team shipped 11,000 pull requests to production ([[raw/software-factories/poteto/transcript.txt]]).
- A new stable client release ships about once a day ([[raw/software-factories/poteto/transcript.txt]]).
- In October about 227 people contributed at least one pull request, including many drive-by contributors with little context ([[raw/software-factories/poteto/transcript.txt]]).
- The relative revert rate went down and is steady at about 0.5% of PRs ([[raw/software-factories/poteto/transcript.txt]]).
- Performance improved since launch on startup, typing, opening new chats and switching chats, although Grok Bot is still an Electron app ([[raw/software-factories/poteto/transcript.txt]]).

### Advice and the outer loop

- Before building a software factory: when you correct the agent, improve the codebase first; start with a lint rule that blocks new occurrences of an anti-pattern, then clean up the old ones; make the verification story strong ([[raw/software-factories/poteto/transcript.txt]]).
- "If your inner coding loop produces slop, then automating that loop just produces more slop and you need to throw more and more and more tokens at the problem" ([[raw/software-factories/poteto/transcript.txt]]). See [[Inner Loop and Outer Loop]].
- Grok Bot is pitched as a way to build the outer loop: connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents ([[raw/software-factories/poteto/transcript.txt]]).
- Example: on each new release Grok Bot starts a Cursor project that fuzzes the whole build by using the app like a real user, opens a fix PR for each bug, and auto-merges it, because "most product code that we land no longer really requires deep human review" ([[raw/software-factories/poteto/transcript.txt]]). Inference: this is close to the [[Dark Factory]] idea of code that ships without human review.

## Entities

- [[poteto]]: speaker ("My name is Potato, also known as Lauren").
- [[Grok Bot]]: the product the speaker works on.
- [[Dune Framework]]: the team's Electron client framework.
- [[Cursor]]: source of the timer and import anti-pattern examples; host of Cursor projects and cloud agents.
- [[pstack]]: the speaker's plugin, home of `/statechart`.
- [[Cindy Sridharan]]: author of the verification tweet and chart.
- [[TLA+]]: model checker used on user flows.
- Passing mentions: Bret Taylor, Lean, Bombadil, Chrome DevTools Protocol, React `useEffect`, VS Code.

## Concepts

- [[Software Factory]], [[Trust Ladder|Agent Trust Pyramid]], [[Deterministic Agent Guardrails]], [[Encode Lessons in Structure]], [[Organic Architecture]], [[Agent Verification]], [[Feature Map]], [[Formal Verification]], [[AI Slop]], [[Inner Loop and Outer Loop]], [[Dark Factory]].

## Notable Quotes

- "I think of it as all about trust." ([[raw/software-factories/poteto/transcript.txt]])
- "Anything that requires nuance to use well often leads to slop." ([[raw/software-factories/poteto/transcript.txt]])
- "At some point you'll realize there's nothing left to review." ([[raw/software-factories/poteto/transcript.txt]])
- "We are entering a golden age of software testing and verification." ([[raw/software-factories/poteto/transcript.txt]])
- "When you have solid foundations and good organic architecture, you can turn slop into gold." ([[raw/software-factories/poteto/transcript.txt]])

## Open Questions

- The transcript is auto-generated and spells the product several ways ("Grokbot", "Graph Bot", "Growth Bot", "Gulp bot", "Grabot"); the slide and [[pstack]] spell it "Grok Bot". The employer is transcribed as "SpaceX SI" (Inference: likely SpaceX AI). Names in this page follow the slide spelling ([[raw/software-factories/poteto/transcript.txt]], [[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]).
- The talk says the speaker works on Grok Bot, while the pstack README (commit of 2026-11-26) says the skills are used "to ship high quality code at Cursor"; the relation between Grok Bot and Cursor is not stated in the talk. pstack's `/make-bot-ui` sends Grok Bot webhooks to `api2.cursor.sh`, which suggests Grok Bot runs on Cursor infrastructure (Inference) ([[2026-11-26 pstack Repository Snapshot]]).
- The PR and revert numbers are self-reported, with no definition of "relative basis" for the revert rate.
- Talk title, venue and exact date are not in the raw files.
