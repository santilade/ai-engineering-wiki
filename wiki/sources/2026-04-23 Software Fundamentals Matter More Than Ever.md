---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-02-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-05-19.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-07-53.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-10-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-13-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-15-37.jpg]]"]
related: ["[[Matt Pocock]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[Spec-Driven Development]]", "[[AI Slop]]", "[[Grilling]]", "[[Ubiquitous Language]]", "[[Domain-Driven Design]]", "[[Feedback Loops]]", "[[Test-Driven Development]]", "[[Deep Modules]]", "[[Human-in-the-Loop]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-10-13 Modern AI Engineering Workbook]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-skills, software-design, talk]
aliases: [Software Fundamentals Matter More Than Ever, It Ain't Broke, Pocock AI Engineer Europe Talk]
---

An 18-minute talk by [[Matt Pocock]] (AI Hero) at AI Engineer Europe, titled on the stage banner "It Ain't Broke: Why Software Fundamentals Matter More Than Ever" (posted 23 Apr 2026 by the AI Engineer channel). His thesis: "code is not cheap ... bad code is the most expensive it's ever been", because AI does well only in a codebase that is easy to change. He walks through failure modes of AI coding and fixes each with an old idea from a book and one of his skills: grill-me, a ubiquitous language, TDD, deep modules, and "design the interface, delegate the implementation" ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). Video: https://www.youtube.com/watch?v=v4F1gFy-hqg

It is the short version of the [[2026-04-24 Full Walkthrough Workflow for AI Coding|workshop he gave the next day]]: most points (specs to code, the design concept, gray boxes, `improve-codebase-architecture`) are covered there in more depth, and this page points to that page instead of repeating it. What is new here: the failure-mode structure that the later README uses, the ubiquitous-language skill, "outrunning your headlights", why testing is hard, and the tactical-versus-strategic split between AI and human.

## Key Points

### Thesis: code is not cheap

- The "specs-to-code movement": write a specification, let AI turn it into code, and when something is wrong change the spec and "run the compiler again" without looking at the code. He tried it and got worse code on each run, "and I would just end up with garbage". "The idea that we can just ignore the code ... is just sort of vibe coding by another name" (00:47–02:17) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). The workshop makes the same argument at more length ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]); see [[Spec-Driven Development]].
- What bad code is, from John Ousterhout's *A Philosophy of Software Design* (slide): "Complexity is anything related to the structure of a software system that makes it hard to understand and modify the system". So "a bad code base is a code base that's hard to change ... Good code bases are easy to change" (02:44; frame 00:02:44) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- *The Pragmatic Programmer*'s software entropy is "exactly what I was seeing": each change made without thinking about the design of the whole system makes the codebase worse, which is what rerunning the spec compiler does (03:10–03:36) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Against "code is cheap": "I think code is not cheap. In fact, bad code is the most expensive it's ever been", because in a hard-to-change codebase you cannot take "the bounty that AI can offer", while "AI in a good code base actually does really, really well". So "good code bases matter more than ever, which means software fundamentals matter more than ever" (03:36–04:23) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). [Check at the source](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=216s). See [[AI Slop]].

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-02-44.jpg]]

### Failure mode: the AI didn't do what I wanted (grill-me)

- *The Pragmatic Programmer*: "no one knows exactly what they want". Talking to the AI is the AI doing its requirements gathering (04:23–05:17) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Frederick P. Brooks's design concept (*The Design of Design*, slide): the idea "floating between you" when more than one person designs something; "It's not an asset, it's not something you can put in a markdown file, it is the invisible sort of theory of what you're building". "Me and the AI don't share a design concept" (05:19–05:46; frame 00:05:19) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). Same argument in the workshop ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- The grill-me skill as he reads it out: "Interview me relentlessly about every aspect of this plan until we reach a shared understanding. Walk down each branch of the design tree ... resolving dependencies between decisions one by one". He says the design tree is "another thing from Frederick P. Brooks". The repository containing it has "like 13,000 stars or something" (05:46–06:15) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). See [[Grilling]].
- Those few lines make the AI ask 40, 60, even 100 questions; it "turns the AI into a kind of adversary" pinging you until you share an understanding. The conversation becomes a PRD, or for a small change goes straight into issues "and then your AFK agent will then pick it up" (06:15–06:45) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Better than [[Claude Code]]'s plan mode, which "is extremely eager to create an asset. It really wants to ... just create a plan and start working"; he prefers to reach a shared design concept first (06:45–07:21) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-05-19.jpg]]

### Failure mode: the AI is too verbose (ubiquitous language)

- Talking "at cross-purposes" with an AI that uses too many words feels like a developer working with a domain expert (slide: "Developer vs Domain Expert"): without a shared language they use terms you do not understand, and you translate them into code that neither of you understands (07:21–08:24; frame 00:07:53) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- So he went back to [[Domain-Driven Design]]: "This is something I'm still kind of on the edge of exploring, but everything I'm reading about DDD is just music to my ears" (08:01–08:24) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- [[Ubiquitous Language]]: conversations among developers, the code and conversations with domain experts "are all derived from the same domain model". In practice "a markdown file full of a list of terms that you and the AI have in common", used in the code, about the code, with domain experts and with the AI (08:24–08:57) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- His ubiquitous-language skill "scans your code base, looks for terminology" and writes the ubiquitous-language markdown file as markdown tables of terms. He passes it to the AI, reads it himself, and keeps it open while grilling and planning (08:57–09:23) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Effect, from reading the AI's thinking traces: it improves planning, lets the AI "think in a less verbose way", and makes the implementation "more aligned with what you actually planned". "This has absolutely been a powerhouse" (09:23–09:48) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). [Check at the source](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=563s).

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-07-53.jpg]]

### Failure mode: it doesn't work, and it does way too much (feedback loops, TDD)

- When the AI built the right thing but it does not work, use [[Feedback Loops]]: static types ("if you're not using TypeScript, uh that's crazy"), browser access for a front-end app so the LLM "can look around", and automated tests (09:53–10:19) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Slide "Failure Mode #4: Doing way too much": even with feedback loops the LLM "doesn't use them very well". It produces a huge amount of code and only then thinks to type check or test. *The Pragmatic Programmer* calls this outrunning your headlights: "the rate of feedback is your speed limit", so test as you go in "small deliberate steps" (10:28–11:23; frame 00:10:28) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Hence [[Test-Driven Development|TDD]], "because TDD forces the LLM to really take small steps": test first, make it pass, "then you refactor the code to make it nicer and consider the design" (11:09–11:23) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- "Testing has always been hard" because a test needs many decisions: how big a unit, what to mock, which behaviours to test, and they depend on each other (testing a big unit may be flaky; testing only this unit means mocking that one) (11:23–12:06) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- His answer: "good codebases are easy codebases to test", so "the better your codebase is, the better your feedback loops are", and the better the code the LLM produces (12:06–12:35) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-10-28.jpg]]

### Improving architecture: deep modules

- A testable codebase, per Ousterhout, has [[Deep Modules|deep modules]]: "relatively few large deep modules with simple interfaces". Slide: deep modules have lots of functionality, a simple interface and hide complexity; shallow modules have not much functionality, a complex interface and surface complexity (12:35–13:03; frame 00:13:02) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- A codebase of shallow modules is "a ton of different tiny little blobs that the AI has to walk through"; it is "really hard for the AI to explore", and "AI is really good at creating codebases like this". The AI may not reach the right module in time or miss dependencies, so "it doesn't understand your code" (13:03–13:57) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- A deep-module codebase is "the same code, but ... structured inside boundaries" with interfaces on top. You keep control of the interfaces and design them well ("otherwise ... AI might mess up the design"); the implementation "you can kind of leave ... to the AI" (13:57–14:29) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- The `improve-codebase-architecture` skill does the conversion as a repeatable set of steps: explore, find related code, wrap it in a deep module. Simple boundaries make it testable: "You test at the interface ... this is a codebase that rewards TDD" (14:29–15:04) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). The workshop shows the skill's output on a real repo ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-13-02.jpg]]

### Failure mode: your brain can't keep up (strategic programming)

- When feedback loops work and you ship more than ever, "your brain can't keep up": "raise your hand if you've felt more tired than you have ever before in your development career. Yeah, me too. It's knackering." A shallow codebase is harder on your brain too, since you, like the AI, must hold it all in your head (15:04–15:34) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- With deep modules you can treat modules as gray boxes: design the interface, do not review the implementation much. Not for critical code ("finance or whatever"), but for many modules, as long as there is "a testable boundary outside the module" and you understand its purpose. "That's tip number five. Design the interface, delegate the implementation" (15:34–16:15; frame 00:15:37) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). Same advice in the workshop ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]).
- So the module map must be known well, be "part of our ubiquitous language", and be built into planning: his PRD names the module changes and how their interfaces change (16:15–16:58) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Kent Beck: "Invest in the design of the system every day". Specs to code is "divesting from it" (16:58–17:08) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]).
- Close: treat AI as "a really great on-the-ground programmer, a kind of tactical programmer, a sergeant on the ground making the code changes"; above it "you need someone thinking on the strategic level. And that's you", which takes the fundamentals used "for 20 years, for longer". The skills are in the mattpocock/skills repository (17:08–18:01) ([[raw/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock]]). [Check at the source](https://www.youtube.com/watch?v=v4F1gFy-hqg&t=1028s). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-04-23-software-fundamentals-matter-more-than-ever-matt-pocock/00-15-37.jpg]]

## Entities

- [[Matt Pocock]]: speaker; AI Hero, teaching a course he calls "[Claude] Code for Real Engineers".
- [[Matt Pocock Skills]]: grill-me, the ubiquitous-language skill, TDD, `improve-codebase-architecture`, a PRD skill.
- [[Claude Code]]: his tool; plan mode is "extremely eager to create an asset".
- Mentioned in passing: John Ousterhout (*A Philosophy of Software Design*), *The Pragmatic Programmer*, Frederick P. Brooks (*The Design of Design*), Eric Evans's *Domain-Driven Design* (named only as DDD), Kent Beck, TypeScript.

## Concepts

- [[Spec-Driven Development]] and [[AI Slop]]: specs to code as "vibe coding by another name"; code is not cheap.
- [[Grilling]]: grill-me and the design concept.
- [[Ubiquitous Language]] and [[Domain-Driven Design]]: a shared markdown glossary against verbosity.
- [[Feedback Loops]] and [[Test-Driven Development]]: the rate of feedback is the speed limit; TDD forces small steps; good codebases are easy to test.
- [[Deep Modules]]: deep vs shallow, gray boxes, `improve-codebase-architecture`.
- [[Human-in-the-Loop]]: the human as the strategic programmer above a tactical AI.

## Notable Quotes

- "The idea that we can just ignore the code and just have the code let it manage itself is just sort of vibe coding by another name." (02:06)
- "I think code is not cheap. In fact, bad code is the most expensive it's ever been." (03:36)
- "It's not an asset, it's not something you can put in a markdown file, it is the invisible sort of theory of what you're building." (05:19)
- "The rate of feedback is your speed limit." (10:55)
- "Good codebases are easy codebases to test." (12:06)
- "Design the interface, delegate the implementation." (16:15)
- "If we think about AI as a really great on-the-ground programmer, a kind of tactical programmer ... you need someone thinking on the strategic level. And that's you." (17:08)

## Transcript Corrections

- 00:39 "Clojure Code for Real Engineers" → "Claude Code for Real Engineers" (Inference: context and VOCABULARY.md "Claude Code"; the exact course title is not on screen)
- 06:45 "Clojure Code" → Claude Code (context: "plan mode in ... the tool that I use"; VOCABULARY.md)
- 02:17 "John Osterhout" → John Ousterhout (slide 00:02:44; wiki page Deep Modules)
- 05:17 Frederick P. Brooks: the slide spells "Brookes" (frame 00:05:19); the wiki keeps Brooks, as on [[Grilling]] and [[Matt Pocock]]
- 05:46 "Grill Me" → grill-me (wiki page Grilling)
- 17:35 "macpocockskills" → mattpocock/skills (wiki page Matt Pocock Skills)

## Open Questions

- Failure-mode numbering: he names six failure modes but says only "tip number five" at the end. The talk counts: 1 the AI didn't do what I wanted, 2 too verbose, the slide's "#4 Doing way too much", and "failure mode number six", the brain that can't keep up. Inference: 3 is "it doesn't work" and 5 is the AI not understanding a shallow codebase; tips run grill-me, shared language, TDD, `improve-codebase-architecture` (Inference), design the interface. The [[2026-11-27 Matt Pocock Skills Repository|November 2026 README]] keeps four failure modes (misalignment, verbosity, code that doesn't work, ball of mud); this talk looks like their origin.
- "Design tree" or "decision tree"? Spoken here (23 Apr 2026): "walk down each branch of the design tree"; the grill-me text on screen in the next day's workshop says "decision tree" ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]); the November 2026 skill maps the subject "as a design tree" ([[2026-11-27 Matt Pocock Skills Repository]]). Inference: he paraphrased from memory here, or the wording changed back and forth.
- File name of the glossary: here "the ubiquitous language markdown file" written by a ubiquitous-language skill; later `CONTEXT.md` and then `GLOSSARY.md` from `domain-modeling` ([[2026-11-27 Matt Pocock Skills Repository]]). The talk does not give the file or skill name on screen.
- Refactoring: here TDD's third step is refactor, as in the workshop; by September 2026 refactoring moved to a separate review context ([[2026-09-26 Fixing the PR Bottleneck]]).
- The "13,000 stars" figure is spoken and approximate; no star count from another source is in the wiki.
- No numbers on the effect of the ubiquitous-language file beyond his reading of thinking traces.
