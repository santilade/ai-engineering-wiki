---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-01-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-02-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-02-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-05-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-07-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-09-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-09-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-10-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-11-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-12-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-16-04.jpg]]"]
related: ["[[Max Kanat-Alexander]]", "[[Disposable vs Durable Software]]", "[[AI Slop]]", "[[Deep Modules]]", "[[Deterministic Agent Guardrails]]", "[[Feedback Loops]]", "[[Ratchet]]", "[[Constraint-Driven Development]]", "[[Prototyping]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, code-quality, software-design]
aliases: [Does Code Quality Still Matter It Depends on This, Does Code Quality Even Matter, Max Kanat-Alexander Code Quality Talk]
---

A 16-minute talk by [[Max Kanat-Alexander]] (Principal Software Engineer, Capital One) at AI Engineer New York (posted 21 Oct 2026; slide title "Does Code Quality Even Matter?"). He replaces the senior engineer's "it depends" with a framework: code quality exists only to help people understand a system and change it safely; AI is making disposable software (low consequences, few dependents, near-zero cost to replace or maintain) far more common, and for it quality does not matter; for durable software it matters as much as ever. Two moves follow: make systems more disposable, and make rigor cheap ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). Video: https://www.youtube.com/watch?v=bU5gDVyu_28

## Key Points

### What code quality is for

- Everything you want to do with software depends on two factors alone: understanding, and executing on that understanding. Debuggers, observability, evals and tests all exist to improve one of the two; "Everything we have ever done in the field of code quality is exclusively and only for these two things", not for correctness or anything else ([01:14](https://www.youtube.com/watch?v=bU5gDVyu_28&t=74s), slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- For a software engineer the two understandings that matter most are (1) the actual behavior of the system, not what a doc says it is, and (2) how to correctly and safely modify that behavior (02:02, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-01-24.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-02-02.jpg]]

### Structure is why code exists

- A tiny system needs no structure: it prints "Hello World", you want "Hi World", it gets changed (02:32, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- A real system such as Chromium (slide: a map of its code base) has essentially infinite possible behaviors that nobody can describe as a whole, but its components can be described, for example Chromium's URL parser and its functions (03:02–03:44, slides) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- "The whole reason that we have code at all in the first place is for structure." A `print("Hello World")` and the equivalent assembly both print Hello World on Linux, but only the first has a recognizable identity; millions of lines of the second would be much harder to grok (03:44–04:25, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- Readability and testability were talked about as human concepts, but "what actually mattered the most always was that the system had some sort of understandable structure" (04:25) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). See [[Deep Modules]].

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-02-32.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-02.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-03-56.jpg]]

### The two risks of every change

- Every modification carries two risks: (1) introducing a problem, which is anything bad, not only a bug (a late project, wrong behavior for users, budget overruns), caused by the difficulty of understanding the system; and (2) making future problems more likely, by making the system harder to understand (04:47–05:32, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- He reduces every postmortem he has read to these two factors. Point two feeds point one "in a vicious cycle that compounds in a nonlinear fashion", until every modification involves a problem, as in 100 to 500 million line mainframe code bases ([05:32](https://www.youtube.com/watch?v=bU5gDVyu_28&t=332s)–06:35) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- Future models may handle unlimited complexity; he sets that aside, because models are doing "something else really interesting right now" (06:35) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-05-32.jpg]]

### Disposable and durable software

- Models are making a category that always existed "a hundred thousand times more common than any other form of software": disposable software (06:56) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). See [[Disposable vs Durable Software]].
- Four factors decide it: consequences of failure; people and systems that depend on it (change management); cost of replacement; cost of maintenance. If all are minimal (replaceable in hours or days, almost nothing depends on it), "code quality does not matter", because the compounding risks it guards against do not exist (07:20–07:58, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- Durable software lives for years, is depended on by thousands or millions, has potentially business-catastrophic failures and needs continuous maintenance; most engineers spend most of their time maintaining it. It will stay the most important software and there will probably be more of it, but disposable software will be the most numerous (08:00–08:44, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- Disposable examples: if it doesn't work, people with agents make their own version; don't like your OS calculator, make your own; a party planner written for one party and thrown away (08:44) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- "In the future, we will apply engineering rigor to the degree of disposability of the software": none at the disposable end, all of the practices built up over decades at the durable end. Where a system sits is set by the four factors; all low is disposable, all high is durable, and experienced engineers should "[err] on the side of it being durable" ([09:10](https://www.youtube.com/watch?v=bU5gDVyu_28&t=550s)–09:54, slides) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-07-58.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-09-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-09-42.jpg]]

### Making software more disposable

- A new option: make software more disposable (slide "Increasing Disposability") (10:00, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]):
  - Isolation (no blast radius): environments that hold only your data, no customer data or personally identifiable information.
  - Independence (nothing depends on it): for example no inbound API calls from other production systems into that environment, so everything deployed there is disposable.
  - Redundancy: keep an old, clunky, durable backup system and let people vibe code their own more efficient front ends; when one fails, which it will, it does not matter.
  - Limiting scope: a calculator for one person, a planner for one party.
- He calls this "a whole new discipline of software engineering": not raising the rigor of durable systems, but encouraging and allowing disposability ([10:53](https://www.youtube.com/watch?v=bU5gDVyu_28&t=653s)) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- "Durable software engineering is not going away", which he calls the biggest confusion on social media; he expects the absolute amount of durable software to grow, because AI coding tools make durable software easier to build (11:24, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- Disposable and durable are a spectrum, and what changes along it is how much effort goes into engineering rigor, immediate and over time (11:49) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-10-00.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-11-24.jpg]]

### Lowering the cost of rigor

- What to care about most is reducing the cost of rigor: the cheaper rigor is, the less it matters where a system sits on the scale, and the cheaper it is to change your mind when something thought disposable turns out to need to be durable, since that estimate is never 100% right. These practices are not engineering rigor themselves; they lower its cost (12:05–12:50, slide: engineering effort rises steeply toward "More Durable" "Without better foundations", and stays low "With better foundations") ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- **Standardization** removes possibilities: with no PHP in the system you never work out PHP linters, practices and security holes; the same goes for limiting frontend and backend frameworks and standardizing RPC protocols. Rigor is still possible with every framework, and an agent could code up all the tools, "but you have to do it every single time" ([12:50](https://www.youtube.com/watch?v=bU5gDVyu_28&t=770s)–13:46) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).
- **In-workflow tooling** "just occurs": the programmer doesn't choose to run it or understand how it runs. It must feel free and be reliable (few false positives) and fast; then it can apply to disposable software too ([13:46](https://www.youtube.com/watch?v=bU5gDVyu_28&t=826s)–14:11) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). See [[Deterministic Agent Guardrails]].
- **Making testing easier**: make every test fast and deterministic without anyone needing to be a testing expert, which takes a lot of test infrastructure work. His long-held dream as a test owner was that every team would provide in-memory fake versions of its services; "The coding agent can do that", but someone has to choose to do it and make it available to everybody (14:11–14:41) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). See [[Feedback Loops]].
- **Maximum strictness**: set all lint rules to maximum and never compromise. Like standardization, it eliminates a ton of conversations. The linter is sometimes wrong, but if the false positive rate is low and the consequences are not catastrophic, that does not matter. Turning a linter on later in a million-line codebase means a 100,000-line change, so do it up front for everybody ([14:41](https://www.youtube.com/watch?v=bU5gDVyu_28&t=881s)–15:40) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]). See [[Ratchet]] and [[Constraint-Driven Development]].
- These four are a sample of "a whole area of software engineering discipline" on this other axis (15:40) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-12-50.jpg]]

### The answer

- "Does code quality even matter? For disposable software? No. For durable software? Yes." And a third question: does it have to be expensive? "No." (15:56–16:04, slide) ([[raw/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat]]).

![[raw/assets/software-factories/ai-engineer/2026-10-21-does-code-quality-still-matter-it-depends-on-this-max-kanat/00-16-04.jpg]]

## Entities

- [[Max Kanat-Alexander]]: speaker; Principal Software Engineer at Capital One.
- Capital One: the speaker's employer (plain text; no page).
- Chromium: example of a large system (plain text).

## Concepts

- [[Disposable vs Durable Software]]: the talk's central framework.
- [[Deep Modules]]: the talk's claim that understandable structure, not readability, is what code quality was for.
- [[Deterministic Agent Guardrails]]: in-workflow tooling and maximum strictness.
- [[Feedback Loops]]: fast, deterministic tests and in-memory fakes built by agents.
- [[Ratchet]]: his "turn strictness up front" advice versus turning a linter on late.
- [[Constraint-Driven Development]]: standardization and strictness as cheap rigor.
- [[AI Slop]]: where disposable code sits in the slop debate.
- [[Prototyping]]: throwaway code as one kind of disposable software.

## Notable Quotes

- "Everything we have ever done in the field of code quality is exclusively and only for these two things." (01:24)
- "The whole reason that we have code at all in the first place is for structure." (03:44)
- "In the future, we will apply engineering rigor to the degree of disposability of the software." (09:10)
- "Durable software engineering is not going away." (11:24, slide)
- "The cheaper you make it to make it durable, the easier it is to change your mind or to be wrong." (12:33)

## Transcript Corrections

- 09:42 "air on the side" → "err on the side" (context)
- 13:46 "inward flow tooling" → "in-workflow tooling" (description)
- Speaker name: Max Kanat-Alexander (title, slide banner)

## Open Questions

- He sets aside whether future models will handle unlimited complexity (06:35). If they do, does the durable end of the spectrum still need structure for humans, or only for models?
- His "maximum strictness up front" fits new codebases; the wiki's [[Ratchet]] sources handle the existing million-line case with exception lists instead. He does not say how to get there from a codebase that already has the debt.
- Inference: whether a coding agent's own output in a durable codebase counts as disposable is not addressed; [[AI Slop]] sources (Pocock, Horthy) argue bad code compounds because agents copy it, which matches his "vicious cycle" for durable systems.
