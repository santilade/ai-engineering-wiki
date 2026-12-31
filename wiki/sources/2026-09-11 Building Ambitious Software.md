---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-00-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-01-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-02-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-03-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-04-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-05-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-06-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-07-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-08-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-09-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-14-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-16-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-17-02.jpg]]"]
related: ["[[Dioxus]]", "[[Cognition]]", "[[AI Slop]]", "[[Harness Engineering]]", "[[Agent Verification]]", "[[Test-Driven Development]]", "[[Gardening Loops]]", "[[Organic Architecture]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[Prompt Engineering]]", "[[Disposable vs Durable Software]]", "[[Claude Code]]", "[[Fable]]", "[[Matt Pocock]]", "[[poteto]]", "[[Laurie Voss]]", "[[2026-09-26 Fixing the PR Bottleneck]]", "[[Grok Bot]]", "[[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, code-quality, open-source, rust, testing]
aliases: [Building Ambitious Software, Dioxus in the Age of AI, Jonathan Kelley Dioxus Talk]
---

A 19-minute talk by Jonathan Kelley, founder of [[Dioxus]] (a cross-platform Rust app framework; Dioxus Labs was recently acquired by [[Cognition]]), at the AI Engineer World's Fair (1 July 2026, Sandbox & Platform Engineering track; posted 11 Sep 2026). His three-engineer team first used coding agents as a "slop cannon" (tens of thousands of lines that never cleared review), then found where agents pay off: as patient specialists with broad knowledge, for the mundane release and docs work, and for fuzzing harnesses, but not for choosing the right tests or the architecture. Verdict: "code is now cheap, but quality is not" ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). Video: https://www.youtube.com/watch?v=H7vFrcNWXzs

## Key Points

### Dioxus, built by hand

- Kelley made Dioxus's first commit five years ago, in his last undergraduate summer: a cross-platform app framework in Rust, with HTML and CSS as the markup and React-style reactivity, so web components and tooling could be reused without a VM, IPC or JavaScript. In 2021 React Native was "janky", Flutter too slow, and neither worked well with native APIs (00:26–01:53) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). Slide: "The problem: too many apps, too few engineers. What if we had an *actually good* cross-platform app framework?"
- Almost nothing was off the shelf in 2021: reactivity, font rendering, hot reloading and bundling were built from scratch; "tasks like building a web browser were just necessary steps along the way" (01:53–02:20) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Status in 2026 (02:30–03:14, slide): 37k GitHub stars, a top-50 Rust project, 2m+ downloads, an estimated 200m+ cumulative end users, "recently acquired by Cognition!". Users built AI assistants, voting software, data science tools and a collision avoidance system for satellites ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Rust apps are "structurally very simple": a Dioxus project needs only a `main.rs`, where a traditional stack needs per-platform folders and toolchains (03:26–03:51, slide comparing the two file trees) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- **Blitz**, a modular HTML/CSS renderer: the browser-grade CSS engine from Firefox (slide: Stylo), its own HTML DOM and a hybrid GPU pipeline (slide: WGPU); bundles under 5 MB and under 50 MB of RAM at runtime, against Electron (03:51–04:17) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- **Subsecond**, a hot reload engine for Rust, C and C++: it watches edits, recompiles what changed and patches the running app in place in about 100 ms, including WebAssembly on the web (04:35–05:05) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Slide (05:36): "300k+ lines of Rust, 3 engineers". "Every line of code in Dioxus until very recently has been painstakingly written by hand" (05:09) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-05-36.jpg]]

### The slop cannon

- In the six months before the talk, coding agents "got really good at Rust". The team had been skeptical ("we had not felt the AGI") and thought shipping high-quality code and AI tools were incompatible (05:37–06:05) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Excited, they "maxed out our [Claude Code] subscriptions, turned out tens of thousands of lines of Rust", and built features they had wanted for years. "Very little of the code cleared our quality bar"; the PRs "sat there [in] draft and continue to sit there [in] draft" (06:18) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[AI Slop]].
- "It was way too easy to become what we call a slop cannon" (06:45). The slide draws the hype cycle with three stages: "1. we can build the worlddd! 2. ... okay this is slop 3. actual real engineering" ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-06-18.jpg]]

### A strict language is now an advantage

- Slide (07:00): "Rust is strict, and that's a good thing. Rust + AI = agentic engineering?" Developers want languages easy to read and write with good tools and error messages; agents "generally don't care about this". The agents "handle the edge cases and they fight the borrow checker", taking the cognitive burden off the developer. "The learning curve which we fought to reduce is now a feature" (07:07–07:34) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Harness Engineering]].

### What ambitious software needs

- Kinds of software differ: research code where quality matters little, prototypes where speed matters, applications whose users never see the code. For Dioxus, "the code is the product": people build on its APIs, docs and architecture (08:05–08:30, 13:04) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Disposable vs Durable Software]].
- Priorities (slide: "ship faster", "ship fewer bugs", "ship across platforms", "ship higher quality code", "ship easy to maintain code"): first, code that works and is easy to fix, because "the velocity that you ship lays down on this substrate that you've built and if the substrate isn't good, nothing you build on top is going to be good"; second, new features from a long roadmap, without breaking APIs "that millions of people rely on" in a patch release; and a high bar for docs, examples, tests and benchmarks (08:30–09:56) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

### Agents as patient specialists

- Slide (09:56): "Infinite patience and massive knowledge: experimentation, debugging, wide breadth of knowledge, do things 'right'". Many Dioxus problems are knowledge problems: no small team knows every build system, OS, runtime and API quirk. Agents sift thousands of pages of docs, dig into binaries and reverse engineer APIs (slide caption: "happily reverse engineer native apis") (09:56–10:32) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Kotlin and Swift plugins deeply integrated into the build system (comparable to React Native Turbo Modules, which took years by hand) shipped in two to three weeks: implementation took about the first day, the rest was test cases and real-device testing (10:32–11:03) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- In Blitz, agents speed up debugging of CSS layout and painting because they "know the CSS spec exceptionally well" and recall how Chrome and Safari handle a case, without opening WebKit source (slide caption: "blitz - knows *everything* about the css spec") (11:03–11:33) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- A reversal: humans used to take shortcuts on complex work to ship faster; with agents "we're able to invest time in doing things the right way, not the hacky way" (11:33–11:59) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-09-56.jpg]]

### The mundane work worth automating

- With three core engineers, time spent "verifying the tarball extracts into the right directory structure" is time taken from architecture; a release might add a Zed extension nobody can retest on every patch release (12:15–12:46) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Slide (14:20), "Coding agents excel at the mundane. Much easier to maintain a high quality bar": verifying archive formats for releases and distribution; verifying and filtering release-note comments; backporting and cherry-picking fixes to stable releases; verifying docs and comments actually match the code; building bespoke tools and scripts for rare but tedious work ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Gardening Loops]].
- Doc drift: "as humans, you'll go edit the code, but you won't edit the comment"; the agent checks that everything is documented, has an example, and documents what it says (13:41) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- Result: more patch releases in the latest version than ever, a weekly or several-times-a-week cadence that the team "would be scared to do" before (13:41–14:10) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-14-20.jpg]]

### Tests fall short, fuzzing wins

- Kelley is "not 100% convinced" by AI-written tests. End-to-end testing of foundational software is hard (does the extension install into Zed and work?), and agents struggle too. They write "kind of sloppy tests": given a constructor, they test the constructor. "They can easily write tests for any given API but much like humans they fail to write the right tests." The team still enumerates test conditions, crafts test APIs and handles test runners by hand, using the agent as a sounding board for test ideas and edge conditions (14:21–15:37) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Test-Driven Development]].
- Where agents excel is building test harnesses, above all fuzzing: putting the app under millions of inputs, often adversarial or malformed (15:37–16:03) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Agent Verification]].
- Slide (16:02), "AI-generated tests? Models can easily write useless tests - but also build comprehensive harnesses": on the left, "bad: easy to accept useless tests", a review comment by nicoburns ("the tests seem a bit useless seeing as they are just testing a mock implementation (so can we ditch the tests please?)"); on the right, "good: add comprehensive fuzzing coverage", Dioxus PR #5571 "Coverage guided mutation fuzzing and mutation agnostic tests" ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

![[raw/assets/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn/00-16-02.jpg]]

### Architecture is still an art

- "If the substrate on which your coding agents code lands is bad, their contributions will be bad as well." Unlike a human, an agent is not afraid to start a huge refactor or redesign when a feature does not fit; "they'll typically just ship". "Just like human engineers can write spaghetti code, so can the agents, but now just faster" (16:03–16:28) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Organic Architecture]].
- Most of the team's time now goes to software architecture and how the system will evolve. With "[Fable]-level tools, the actual code quality itself is so high, provided you properly communicate your intent, that proper software architecture will probably take the vast majority of time in the future" (16:28–16:59) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Fable]].

### Reading code over writing code

- Slide (17:02): "we still review our code, line by line. good communication skills are more important than ever". Dioxus reviews every PR line by line; AI review spots bugs ahead of time, "but we still do like to read the code that we ship" (17:02) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Sampled Review]], [[Code Review Agents]].
- Outside contributors are often "quite bad at communicating their intent to the models", do not think about how the codebase should evolve, and glue solutions in place; "we're still limited by the medium of text" (17:19–17:47) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).
- "As ridiculous as it sounds, prompt engineering is quite real": implementation quality depends on the prompt. Yet "reading code has always been more important than writing code" (17:47) ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]). See [[Prompt Engineering]].
- Closing (18:06): the job "has never really been about putting lines of code on the screen"; it is architecting elegant solutions, thinking ten steps ahead, keeping flexibility as requirements change; "the bar for software engineering is higher than ever" ([[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]).

## Entities

- [[Dioxus]] (the project, with Blitz and Subsecond), [[Cognition]] (acquirer of Dioxus Labs; the Dioxus team joined it), [[Claude Code]], [[Fable]].
- Jonathan Kelley (speaker, founder of Dioxus Labs) is described on [[Dioxus]]; no separate page (one source).
- Passing mentions: Firefox and Stylo, WGPU, Electron, React Native (Turbo Modules), Flutter, Zed, WebKit, Chrome, Safari, nicoburns (Dioxus member, on the slide).

## Concepts

- [[AI Slop]], [[Harness Engineering]], [[Disposable vs Durable Software]], [[Gardening Loops]], [[Test-Driven Development]], [[Agent Verification]], [[Organic Architecture]], [[Sampled Review]], [[Code Review Agents]], [[Prompt Engineering]].

## Notable Quotes

- "It was way too easy to become what we call a slop cannon." (06:45)
- "The learning curve which we fought to reduce is now a feature." (07:34)
- "If the substrate isn't good, nothing you build on top is going to be good." (08:30)
- "We're able to invest time in doing things the right way, not the hacky way." (11:33)
- "They can easily write tests for any given API but much like humans they fail to write the right tests." (14:50)
- "Just like human engineers can write spaghetti code, so can the agents, but now just faster." (16:28)
- "As ridiculous as it sounds, prompt engineering is quite real." (17:47)
- "Code is now cheap, but quality is not." (18:06)

## Transcript Corrections

- 00:12 "Jonathan Kelly" → "Jonathan Kelley" (title, description)
- 00:26 onward "Diosis", "Dioxis", "Daxis", "Deiosis", "dioxysis", "DAXis" → "Dioxus" (title, slides)
- 01:00 "idees" → "IDEs" (context)
- 03:26 "all rest projects are alike" → "all Rust projects are alike" (context)
- 04:35 "100 100 milliseconds" → "about 100 milliseconds" (description)
- 05:37 "cracked rest engineers" → "cracked Rust engineers" (context)
- 05:09 "the result of a tiny but over every line of code by with our own two eyes" → a tiny team that went over every line with their own eyes (Inference: context; passage too garbled to quote)
- 06:05 "shipping high quality code tools" → "shipping high-quality code [and AI] tools" (Inference: context, "the two things were incompatible")
- 06:18 "cloud code subscriptions" → "Claude Code subscriptions" (VOCABULARY.md)
- 06:18 "sat there and draft" → "sat there in draft" (context, description)
- 07:07 "make Rust easel with Dioxis" → "make Rust easier with Dioxus" (Inference: context)
- 10:32 "cotlin and swift plugins" → "Kotlin and Swift plugins" (description)
- 10:32 "react native turbo modules" → "React Native Turbo Modules" (context)
- 12:46 "zed" → "Zed" (the editor; context)
- 13:41 "docu comments" → "doc comments" (context)
- 16:28 "fable level tools" → "Fable-level tools" (wiki page [[Fable]])

## Open Questions

- Line-by-line review versus sampling: Dioxus reads every PR (17:02), while [[poteto]] does no pre-merge review and samples after merge ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: not a direct conflict, since Kelley's case is a foundational open-source framework where "the code is the product" and outside contributors send PRs; it fits [[Laurie Voss]]'s point that the human checkpoint survives where the blast radius is large ([[2026-09-30 The Death of the Code Review]]). Recorded on [[Sampled Review]].
- AI-written tests: Kelley still enumerates test conditions by hand and finds agent tests "sloppy", matching [[Matt Pocock]]'s catalogue of tautological tests ([[2026-09-26 Fixing the PR Bottleneck]]), but against skill packs that run every task test-driven ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]). Recorded on [[Test-Driven Development]].
- Strict language as an aid: Kelley (Rust's strictness helps agents) agrees with [[poteto]]'s "the language you choose is a form of agent harness" ([[Harness Engineering]]). A limit: Laurie Voss's example of Bun's agent port to Rust with 13,044 `unsafe` blocks ([[2026-09-30 The Death of the Code Review]]) shows the compiler's guarantees can be bypassed. Recorded on [[Harness Engineering]].
- Comments: Kelley has agents keep doc comments in sync with code; the [[Grok Bot]] team banned "99% of comments" because agents used them to justify workarounds ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). Different kinds of comment (public API docs vs inline justifications), so probably not a conflict. Recorded on [[Organic Architecture]].
- "Slop cannon": Kelley used the phrase on 1 July 2026 ("what we call a slop cannon"); [[Matt Pocock]] uses it in his skill and his September 2026 talk. Who coined it is not stated.
- Numbers are the speaker's own: 200m+ end users is "a cumulative estimate"; the two-to-three-week plugin timeline and the patch-release count are not shown with data.
- "Build native abstractly" (01:27) is left as heard [?]; the meaning (native code without a VM or JavaScript) is clear from context.
