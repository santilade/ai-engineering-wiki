---
type: source
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/poteto/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]"]
related: ["[[poteto]]", "[[pstack]]", "[[Cursor]]", "[[Dune Framework]]", "[[Software Factory]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Agent Skills]]", "[[Agent Loop]]", "[[Code Review Agents]]", "[[Dark Factory]]", "[[Gardening Loops]]", "[[Inner Loop and Outer Loop]]", "[[Michelin Kitchen]]", "[[Progressive Autonomy]]", "[[Project Readiness]]", "[[Skill Libraries Compared]]"]
supersedes: ["[[2026-11-26 pstack Repo#Philosophy]]", "[[2026-11-28 Pocock vs pstack vs Osmani Skill Packs#Open Questions]]"]
superseded_by: []
tags: [software-factories, agent-trust, verification, lint-rules, formal-verification]
---
Conference talk by [[poteto]] (Lauren, who works on Grok Bot) on how to make agent output trustworthy at high volume: encode every correction as a deterministic check in the codebase, then add runtime and formal verification, and use prose (rules, skills) last ([[raw/software-factories/poteto/transcript.txt]]). The talk calls this "trust" rather than a [[Software Factory]] and argues a factory built on a sloppy inner loop only makes more slop ([[raw/software-factories/poteto/transcript.txt]]).

## Summary

The speaker shipped about 3,000 pull requests to production in one month, many while asleep, after six months of investment in the agents' environment ([[raw/software-factories/poteto/transcript.txt]]). The method is an inverse pyramid: code and static checks first, verification second, prose last ([[raw/software-factories/poteto/transcript.txt]]). The payoff on the Grok Bot team: 11,000 PRs a month, a revert rate of about 0.5%, daily stable releases and better app performance ([[raw/software-factories/poteto/transcript.txt]]).

## Key Points

### Speaker and thesis

- The speaker introduces herself as "Potato" (poteto), working on Grokbot at "SpaceX SI" (as transcribed), and closes with "also known as Lauren" ([[raw/software-factories/poteto/transcript.txt]]).
- Several examples come from [[Cursor]], described as the speaker's previous company, an Electron app ([[raw/software-factories/poteto/transcript.txt]]).
- Before agents, only outliers ("coding machines") produced high volume; the talk cites Brett Taylor (as transcribed) rewriting Google Maps in a weekend. With agents anyone can be a coding machine ([[raw/software-factories/poteto/transcript.txt]]).
- Thesis: the job of a software engineer is now to keep or improve code quality while massively increasing productivity ([[raw/software-factories/poteto/transcript.txt]]).
- The speaker frames this as trust, "not blind trust", but investment in the agents' environment so agents do the right thing; others call it a software factory ([[raw/software-factories/poteto/transcript.txt]]).
- It took the speaker six months to reach thousands of PRs; the speaker says others can do it faster ([[raw/software-factories/poteto/transcript.txt]]).
- The 3,000 count is the latest in a growing series: about 2,000 PRs a month in the talk posted 21 Sep 2026, rounded to 2,500 in the vault owner's 13 Oct 2026 report ([[2026-10-13 Modern AI Engineering Workbook#Published numbers and critiques]], [[2026-10-13 Michelin Kitchen Not Software Factory#The claim behind 2,500 PRs]]). The vault owner confirmed (2026-11-28) that the counts show growth, not a contradiction.

### The inverse pyramid of agent environment

- Layers, from most to least investment: (1) the code itself (API design, architecture, refactoring), (2) static checks (lint rules, type systems, compilers, tests), (3) verification (runtime and formal), (4) prose (rules, skills, AGENTS.md: things that need judgment) ([[raw/software-factories/poteto/transcript.txt]]).
- The first two layers are deterministic and "force them to do the right thing by default" ([[raw/software-factories/poteto/transcript.txt]]).
- Rule: when you correct an agent, make the correction a deterministic check, not another line in the rules file, because code is reproducible and trustworthy ([[raw/software-factories/poteto/transcript.txt]]).
- The codebase is one of the largest inputs to the agent, so input quality decides output quality ([[raw/software-factories/poteto/transcript.txt]]).

### Codebase as a garden

- In 2024 the speaker reviewed about 3 colleague PRs a day; now the number is about 300. Each engineer is "a team of hundreds or even thousands of agents" ([[raw/software-factories/poteto/transcript.txt]]).
- Code now arrives as a near-continuous organic stream; constraints and guardrails are the concrete foundations new code grows around, so engineering becomes like gardening ([[raw/software-factories/poteto/transcript.txt]]).
- Workarounds, anti-patterns, deprecated code and tech debt get copied by the next agent because they look like the established pattern ("weeds"). Keep the codebase pristine so agents copy the good stuff ([[raw/software-factories/poteto/transcript.txt]]).

### Examples of deterministic guardrails

- [[Dune Framework|Dune]] is a client framework built for Grok Bot, "like Next.js for Electron apps"; its value is the constraints and lint rules that encode lessons from building desktop apps ([[raw/software-factories/poteto/transcript.txt]]).
- Lesson: anything that needs nuance to use well leads to slop. React `useEffect` is banned in product code and allowed only inside Dune APIs, which "categorically eliminated" the problem from code review ([[raw/software-factories/poteto/transcript.txt]]).
- Context through directory structure: at Cursor, agents imported main-thread code into the renderer thread, causing long tasks and jank. Grok Bot and Dune apps use two top-level directories named for Electron renderer and Electron main, and a dependency-graph analyzer plus lint rules ban imports between them ([[raw/software-factories/poteto/transcript.txt]]).
- Agents use markdown (docs, code comments, rules, skills) to justify not doing the right thing, and over-rotate on small corrections, treating them as unbreakable rules ([[raw/software-factories/poteto/transcript.txt]]).
- Cursor example: agents used imperative timers (`setTimeout`, `requestAnimationFrame`, `requestIdleCallback`) as quick fixes for a clash between VS Code's imperative style and React's declarative style, with comments justifying each fix. Timers spread, garbage collection rose, and the app became laggy ([[raw/software-factories/poteto/transcript.txt]]).
- Grok Bot bans 99% of code comments: they go stale, humans do not read them, they give agents an escape hatch, and they are not enforceable ([[raw/software-factories/poteto/transcript.txt]]).
- Grok Bot and Dune lint rules have helpful error messages that tell the agent to fix the root cause rather than patch around it ([[raw/software-factories/poteto/transcript.txt]]).
- Principle: each correction becomes a deterministic check or is eliminated by better API design or architecture. Repeat until "there's nothing left to review" and agents can merge most of their own PRs ([[raw/software-factories/poteto/transcript.txt]]).

### Verification

- Code review has shrunk to looking at verification artifacts: videos, screenshots, diagrams, formal verification ([[raw/software-factories/poteto/transcript.txt]]).
- Runtime verification: the agent runs the code itself and uses human debugging tools such as the Chrome DevTools Protocol ([[raw/software-factories/poteto/transcript.txt]]).
- The runtime verification skills include a "feature map": a site map of all features from the user's point of view, giving shared vocabulary ("the thingy in the left sidebar") ([[raw/software-factories/poteto/transcript.txt]]).
- Skills use custom CLIs and drivers that agents reuse, which cuts tokens and is testable ([[raw/software-factories/poteto/transcript.txt]]).
- Formal verification: TLA+ model-checks major user flows such as notifications across devices and platforms; Lean proves algorithms, for example that a custom virtualization library does not flicker or jitter. It has found "quite a few bugs" but is "not a silver bullet" ([[raw/software-factories/poteto/transcript.txt]]).
- Property-based UI testing with the library Bombadil has also caught UI bugs ([[raw/software-factories/poteto/transcript.txt]]).
- Cindy Sridharan (@copyconstruct) once could not trust agents because subtle bugs got merged; six months later about 70% of her daily tokens go to verification. The speaker says most of her own tokens also go to verification ([[raw/software-factories/poteto/transcript.txt]]).
- Her technique chart (redrawn on a slide, tweet dated Nov 5, 2026) spans pre-production tests (unit, fuzz, property-based, formal verification, mutation, contract, threat modeling and more) and testing in production across deploy (shadowing, tap compare, soak), release (canarying, traffic shaping, feature flags) and post-release (teeing, chaos testing, tracing, real-user monitoring) ([[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]).
- None of these techniques is new; agents make once-too-expensive tools cheap, so "we are entering a golden age of software testing and verification" ([[raw/software-factories/poteto/transcript.txt]]).
- Formal verification also checks whether agents understood intent and goals ([[raw/software-factories/poteto/transcript.txt]]).
- The `/statechart` skill in [[pstack]] ("potato stack", at github.com/cursor/plugins/tree/main/pstack) visualizes state machines from the user's point of view; the speaker reviews it alongside videos and screenshots ([[raw/software-factories/poteto/transcript.txt]], [[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]).
- The statechart slide shows a large state chart with 11 numbered bugs, each tied to an issue number (for example "A slow load froze the landing with no line on screen (#943)") ([[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]).

![[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]

![[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]

### Results on the Grok Bot team

- Last month the team shipped 11,000 PRs to production; a new stable client version ships about once a day ([[raw/software-factories/poteto/transcript.txt]]).
- In October about 227 people contributed at least one PR, including many drive-by contributors with little context ([[raw/software-factories/poteto/transcript.txt]]).
- The relative revert rate went down and stays at about 0.5% ([[raw/software-factories/poteto/transcript.txt]]).
- App performance improved on startup, typing, opening and switching chats, although Grok Bot is still an Electron app ([[raw/software-factories/poteto/transcript.txt]]).

### From foundations to a factory

- Order of work: fix the codebase first (a lint rule to stop new occurrences of an anti-pattern, then clean up old ones), then make verification strong, then automate ([[raw/software-factories/poteto/transcript.txt]]).
- "If your inner coding loop produces slop, then automating that loop just produces more slop", and costs ever more tokens ([[raw/software-factories/poteto/transcript.txt]]).
- Grok Bot can be the outer loop: connectors, routines that start Cursor cloud agents, and projects that orchestrate hundreds or thousands of agents ([[raw/software-factories/poteto/transcript.txt]]).
- On each release, Grok Bot starts a Cursor project that fuzzes the whole build by using the app like a real user, opens a fix PR for each bug, and auto-merges it. Most product code no longer needs deep human review ([[raw/software-factories/poteto/transcript.txt]]).

## Entities

- [[poteto]]: speaker, author of pstack.
- [[pstack]]: plugin with the `/statechart` skill.
- Grok Bot: the speaker's current product and outer-loop orchestrator.
- [[Dune Framework]]: Electron client framework with encoded lint rules.
- [[Cursor]]: speaker's previous company, source of the anti-pattern examples.

## Concepts

- [[Software Factory]]
- [[Deterministic Agent Guardrails]]
- [[Agent Verification]]
- [[Agent Skills]]
- [[Agent Loop]]
- [[Code Review Agents]]

## Notable Quotes

- "Not blind trust but investing in your agents environment" ([[raw/software-factories/poteto/transcript.txt]]).
- "Anything that requires nuance to use well often leads to slop." ([[raw/software-factories/poteto/transcript.txt]]).
- "At some point you'll realize there's nothing left to review." ([[raw/software-factories/poteto/transcript.txt]]).
- "We are entering a golden age of software testing and verification" ([[raw/software-factories/poteto/transcript.txt]]).
- "If your inner coding loop produces slop, then automating that loop just produces more slop" ([[raw/software-factories/poteto/transcript.txt]]).

## Where They Differ

- Comments: the ban on 99% of comments differs from [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips]], which keeps "why" comments and tells agents not to remove comments they do not understand ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Techniques worth keeping (verify, review, ship)]], [[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]). The vault owner confirmed (2026-11-28) that this is a difference in philosophy, not a contradiction.
- Autonomy: here agents merge most of their own PRs once guardrails and verification are strong ([[raw/software-factories/poteto/transcript.txt]]); Osmani's pack keeps the person as the orchestrator, with a checkpoint at each phase ([[2026-11-18 Addy Osmani Agent Skills Philosophies and Tips#Core philosophies]]).

## Open Questions

- The transcript spells the product many ways (Grokbot, Graph Bot, Grabot, Growth Bot, Gulp bot); a slide says "Grok Bot". The employer is transcribed "SpaceX SI". Exact names are unverified.
- The talk gives no date or venue. Slide screenshots are dated 2026-11-15 and cite a tweet of Nov 5, 2026, so the talk is from November 2026 or shortly before. The page name uses the ingest date.
- [[2026-11-28 Pocock vs pstack vs Osmani Skill Packs]] places Lauren Tan "at Cursor"; this talk says Cursor was the previous company. The comparison video may predate the move.
