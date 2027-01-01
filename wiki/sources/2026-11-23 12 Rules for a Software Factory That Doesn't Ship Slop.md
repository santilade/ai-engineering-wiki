---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/dex-horthy/transcript.txt]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-03-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-06-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-07-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-09-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-13-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-13-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-16-20.jpg]]", "[[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]", "[[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161402.png]]", "[[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 162118.png]]"]
related: ["[[Dex Horthy]]", "[[HumanLayer]]", "[[Factory AI]]", "[[SlopCodeBench]]", "[[Anti-Slop Manifesto]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[AI Slop]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Deterministic Agent Guardrails]]", "[[Agent Benchmarks]]", "[[Spec-Driven Development]]", "[[One-Way and Two-Way Doors]]", "[[Feedback Loops]]", "[[Ralph Loop]]", "[[Sampled Review]]", "[[Human-in-the-Loop]]", "[[Loop Engineering]]", "[[Context Compaction]]", "[[poteto]]", "[[Matt Pocock Skills]]", "[[OpenCode]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-08-12 show-me Skill Post]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[PostHog]]", "[[Amp]]", "[[Fable]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, ai-slop, benchmarks, code-quality, code-review]
aliases: [2026-12-06 12-Factor Factories and the War on Slop, Dex Horthy 12-Factor Factories Talk, 12 Factor Factories Talk, 12-Factor Factories and the War on Slop, "12-Factor-Factories: Design Patterns for Agentic Coding"]
---

A 20-minute talk by [[Dex Horthy]] (Member of Technical Staff, [[Factory AI|Factory]]) at AI Engineer Code Summit, published 23 Nov 2026, titled on screen "12-Factor-Factories: Design Patterns for Agentic Coding" and on the slides "12 factor factories and the war on slop". Three parts: a software factory is long-standing engineering practice with an agent in the build step, steered by forward pressure and back pressure; benchmark data ([[SlopCodeBench]]) shows that unattended models do not keep a codebase healthy over time; and the [[Anti-Slop Manifesto]], which he announces at the end ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). Video: https://www.youtube.com/watch?v=-NFMsM2y0Vk

## Summary

- Sources: the video capture (auto-captions, 44 frames) and the earlier pasted transcript with 18 screenshots. Three screenshots show slides that no captured frame shows (the leaderboard, the library-author chart and the complete four-layer slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/software-factories/dex-horthy]]).
- Date: published 23 Nov 2026 ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). The talk itself was given on the day Gabriel Orlanski's post "Slop Is Moving Up the Stack" went up (the slide dates it 12 Nov 2026; "just put up this paper today", 08:08) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). Inference: delivered at Code Summit on or about 12 Nov 2026.
- Horthy says that until about a week before the talk he was CEO and co-founder of [[HumanLayer]] ("the multiplayer coding agent workspace"), and that HumanLayer is now part of [[Factory AI|Factory]] (00:12–00:39). His lower third reads "Dexter Horthy / Member of Technical Staff / Factory" ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- He corrects the reading of his earlier talk, "Why Software Factories Fail" (slide 01:44 shows its "Read the Code!" thumbnail): "I actually love software factories". The intended point was that certain things in a factory cause it to fail, "maybe the dark factory thing" (01:44–02:11) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]].
- He opens with a slide from that June talk ("RL step 3: reinforce": the reward is the actual human patch that resolved the issue) to recall his intuition that models "really like just solving the tests, just getting them to pass"; now he has data (00:57–01:14) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

## Key Points

### A software factory is good engineering

- "Software factories is just good engineering"; much of what people say about factories has existed for about 30 years (02:11, 02:50) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Software Factory]].
- He shows [[poteto]]'s tweet, "hot take: you don't need a software factory, and i don't love the term. it's just marketing", with the poteto pyramid (codebase, static analysis, verification, prose, human review), and says "Lauren was talking about this yesterday": a lot of this is what we have done for a long time (02:18, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- He quotes a post from Factory: the factory mindset is about how to standardize the process, not only the output (02:18) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Slide "A Software Factory Circa 2022": CEO or vision, product managers and engineers produce "stuff to do" (linear, jira, issue tracker, state machine); someone builds the thing (automated testing, manual testing in a browser); a pull request gets CI/CD checks, unit testing, static scanning, security checks, a human test and a human review; rollout and deployment go to prod; users send complaints and feature requests; monitoring sends incidents (03:24, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- To make this agentic, replace "someone builds the thing" with "an agent builds the thing": the slide "The Agentic Software Factory" puts orchestration, harness, sandbox and model in the build box ("agent builds the thing, NOW minutes or hours"), with automated testing and agentic testing (computer use), and adds agentic code review and agentic regression testing before the human test and review (03:53–04:34, slides) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-03-24.jpg]]

### Forward pressure and back pressure

- Forward pressure is what causes work to start: route feature requests to the factory; route incidents to it, so that the person paged at 3:00 in the morning looks at a pull request that is likely to fix the problem, not only at a stack trace (04:06–04:20) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Forward Pressure and Back Pressure]].
- Back pressure answers the new bottleneck: building takes minutes or hours, but review and testing done the old way still take hours or days. Add agentic code review and agentic testing, and invest in CI/CD, linters and formal verification ("[Lean] checks") (04:20–04:50). The slide: "'Back pressure': How do we let agents hillclimb to a better outcome" (05:04) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- The aim of back pressure: let agents hill-climb to a better outcome without humans, and raise the quality of what leaves the build step (05:04) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- As with context engineering in June 2025 (slide: "Everything is Context Engineering!", a Venn of RAG, prompt engineering, state/history, memory and structured outputs), he wants to distill the "timeless things" of factory design out of the hype (05:04–05:31) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Context Compaction]].
- Practice 1 on the slide is "Loops = Forward Pressure + Backpressure": "loops" was a concept much in vogue, and the useful version is the interplay of the two pressures: start work automatically, and make sure the easy problems are fixed before a human touches the result (05:56–06:18, slide 06:04) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Loop Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-06-18.jpg]]

### Know your enemy: slop data

- Slide "2. Know your enemy": "unattended, models don't do a great job of maintaining / improving codebase quality over time" (06:28). A model that is steered to fix a codebase can fix it, but then a person must know what is there and what they want (06:28–06:54). A slide plots "solving one-off problems" rising steeply from 2025 to 2026 and "improving codebase quality" barely moving (06:58) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- The [[2026-12-06 Faros AI Engineering Report 2026|Faros]] study as he cites it: 30% of PRs merge without review, with longer comments, more comments, more incidents per PR and more bugs per developer (01:14–01:42) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- [[SlopCodeBench]], from the lab at the University of Wisconsin, makes a model solve problems in checkpoints, so it measures the ability to evolve a codebase as requirements arrive (slide: initial spec "basic Python code search", spec 2 "add JavaScript & C++ support", spec 3+ "more features"; solution 1 "good quality", solution 2 "degradation begins", solution N "unmaintainable"). A model can clone Excel or Redis in days or hours, but only when the full problem is known in advance (01:14, 07:10) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- "Very unsaturated": he says "GPT-5.5 got a 15%" and "Astra I think scored 16.3" (01:14), and "Astra again is 16%" (07:38) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Leaderboard slide (strict score / core-only score, of 196): GPT-6 Astra XHigh 16.33% / 69.39%; GPT-6 SOL Medium 15.31% / 67.86%; GPT-6.1 SOL Medium 14.80% / 65.82%; GPT-6 Astra Medium 14.80% / 66.33%; Opus 5.5 Medium 14.29% / 73.98%; GPT-5.6 SOL XHigh 14.29% / 70.92%; GPT-6 SOL XHigh 13.27% / 68.37%; Fable 5.1 XHigh 13.27% / 72.45%; Opus 5.5 XHigh 12.76% / 71.94%; GLM 5.3 XHigh 12.24% / 66.33% ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]).

![[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]

- Code quality metrics (slide, "round two" GPT-5.6 Sol, Fable 5, Kimi K3 on Baseten and Modal against a prior run of Opus 5, Opus 4.8 and Sonnet 5): maximum, mean and normalized cyclomatic complexity, cloned code percentage, graph dependency entropy, mean function length, lines per symbol, share of functions with high complexity, rule violation percentage and maximum nesting depth (07:44, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- The benchmark has about 200 custom rules; about 50 come from long-standing practice, and the rest from comparing model-written code with pre-AI repositories (07:44) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-07-44.jpg]]

- Slide of Gabriel Orlanski's post "Slop Is Moving Up the Stack" (12 Nov 2026; https://gabeorlanski.github.io/posts/slop-moves-up/): 2025 "The code" (verbose checks, dead code, swallowed errors; mostly fixed; SlopCodeBench rules); early 2026 "Iterating" (functions grow and structure erodes as specs change; improving; SlopCodeBench checkpoints); now "Using the code" (rewriting libraries instead of using them; "the core issue"; LibraryDesignBench). Orlanski "put up this paper today, based on some of the research we did with them"; it also tests the design of libraries and interfaces (08:08, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[2026-11-12 Slop Is Moving Up the Stack]].

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-08.jpg]]

- Three results from that post ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161227.png]]):
  - Agents write less verbose code: slop-rule hits per 1,000 lines fall by 3.7 a month; Opus 5.5 XHigh has 61.
  - They rewrite libraries: on LibraryUseBench, 73% to 100% of solutions re-write what the library already provides (GPT-6 Luna 100%; Opus 5, Opus 5.5, DeepSeek V4.1 Flash and GPT-6 SOL 73%).
  - Agent-written libraries are worse: on LibraryDesignBench, implementers work around the library in 27% of solutions for the human library and in 27% to 56% for agent-written ones.
- Slide "On agent-written libraries, implementers fight the library more": the same 3 implementers and prompt worked around a broken or ill-fitting library in 27% of cases on the human library and 40% on 8 agent-written libraries. By library author: DeepSeek V4 Pro 56%, GLM 5.3 53%, Grok 4.6 47%, GPT-6 Astra 40%, Opus 5.5 33%, Fable 5.1 33%, GPT-6 SOL 29%, Kimi K3 27% ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161402.png]]).

![[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161402.png]]

- One improvement, "the craziest one": both the Claude and GPT families replaced the `(value, error)` tuple return in Python with real exceptions (example: Opus 4.7 before, Opus 5.5 XHigh after) (08:22, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Patterns that grew from older models (Opus 4.6, Sonnet 4.6, Opus 4.7) to newer ones (Fable 5.1, Opus 5.5 Medium, Opus 5.5 XHigh) (08:28, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161304.png]]):
  - `type(x) == T` in place of `isinstance`: 19 times more.
  - `# pragma: no cover`: 16 times more.
  - Problems with `%` formatting as the main style (of 36): 0, 0, 3 before; 14, 23, 20 after.
  - `class X(object)`: 0 before; 67, 1, 126 after.
  - Problems with a hand-written library fallback (of 36): 17 times more.
  - Problems that leave a test suite behind (of 36): 5 times more.

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-28.jpg]]

- Slide "Claude and GLM: Python 2 is back": Opus 5.5 XHigh wrote 126 `(object)` bases, and `%` is the main string style in 20 of 36 problems (Medium: 23); Opus 4.6 and 4.7 had 0 and 3. His reading: "the slop is amplifying over time"; `%s` format strings are back and the models "will not use f-strings by default anymore" (08:28–08:44, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-08-44.jpg]]

- He has not yet tested the newest model, [[Fable|Fable 5.2]]; the benchmark run is "in the background right now". His slide quotes Anthropic's prompting guidance, "Say who owns the code": "Claude Fable 5.2 responds closely to what the prompt says about who owns the code it works on"; with no ownership statement, or when the codebase is someone else's, the model tended to add to the existing structure, even repeating code, and to report nearby problems instead of fixing them; told the code is its own, it "often merges repeated code and makes related fixes without being asked". Suggested line: "This codebase is yours: what it's for and how it's built are your call, and you'll keep building on it." (08:44–09:02, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-09-02.jpg]]

- "But for those of us not building FPS games…": slide of a tweet by Ben Davis (Fable 5.2 orchestrating Opus 5.5, with reviews from Astra, SOL and Fable 5.5 in "a death loop", built a browser FPS) (09:10, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Conclusion (slide): "so we work with this in mind: we maintain understanding of the system and the code", if the codebase must last or is already old (09:14–09:24) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

### The practices

He announces "12 great practices for software factories"; the first time he talked about this there were about nine (05:31–05:56). The captured title slides give eight of the twelve numbers (1, 2, 3, 6, 7, 8, 9, 12); the list below follows them, and the practices for the four numbers without a captured slide (4, 5, 10, 11) are placed by the order of the talk ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[12-Factor Factories]].

1. **Loops = Forward Pressure + Backpressure** (slide 06:04; see above).
2. **Know your enemy** (slide 06:28; see above).
3. **Plan before you build**: "30 minutes up front saves hours during review" (slide 09:28). The pre-AI factory had architecture review and sprint planning to lower the chance of rework. The slide adds to the 2022 factory an architecture proposal and sprint planning loop: "1 hour on planning", "decrease % chance of rework", "reduce review time", "reduce review from 6hr → 20m"; build and review both take "hours or days" (09:28–10:08, slide 10:08) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
   - Planning can be overdone: six hours on a spec for something a two-sentence prompt could do (10:08) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
   - Illustrative points: a 2-minute prompt has about a 50% chance of rework; a 5-hour spec about 10%; 20 hours of hand-written code about 0% ("because of something the agent did; people still make mistakes, too") (10:08–10:35) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161653.png]]).
   - "expected pain = P(you'll have to change it) × how painful the change is" (10:42, slide). The curve slide notes "~80% of the expected pain, gone up front" ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161757.png]]).
   - He does not argue with the model about the colour of a button during planning, but does make sure database schemas are right, because those are hard to change later; where to land on the range depends on the problem and the codebase (10:42–10:54) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[One-Way and Two-Way Doors]] and [[Spec-Driven Development]].
4. **Align visually** (no numbered slide captured). He published a skill, [[2026-08-12 show-me Skill Post|show-me]], that gives HTML mockups, tables and charts in place of walls of text; he says it has about 40,000 installs. The slide shows `npx skills add humanlayer/skills --skill show-me`, 37.3K installs and 5.7K GitHub stars for `humanlayer/skills` (10:54–11:16, slide 11:16) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
5. No fifth practice is spoken, and its slide is not captured. Inference: the fifth practice is on a slide he skipped or merged with 4 or 6.
6. **Help Agents test their work**: "Screenshots, Browsers, Videos, cURL" (slide 11:26). For an iOS app, make sure the agent can build, run and test the app in its environment (11:26–11:35) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Agent Verification]].
7. **Fight Slop with Deterministic Tools** (slide 11:38; spoken "fight slop with lint rules"). He shows `dmmulroy/anti-slop`, by Dillon Mulroy, "a principal engineer at Cloudflare", which he says has "100-ish rules"; an ESLint plugin from Factory; and the Python code quality rules of SlopCodeBench, which teams can fork: "This exists for your language. You should use it." (11:38–11:56, slide 11:56) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Deterministic Agent Guardrails]] and [[2026-12-06 anti-slop Oxlint Rules README]].
8. **Slop is a Tool**: "vibe coding, prototypes, side projects, feature flags" (slide 12:16). "Not all slop is bad"; not every line of code has to be perfect (11:56–12:20) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
9. **Let Models Experiment**: "PostHog, Statsig, LD, whatever" (slide 12:28). Give models a feature flagging system so they can try things, see what performs better and decide ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[PostHog]].
10. **Compound over time** (no numbered slide captured): eval everything, learn from past sessions (12:28) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
11. **Unify your forge** (no numbered slide captured). Teams keep code in GitHub, but still paste model answers to each other in Slack and keep designs and decisions in Notion and Google Docs. Bring these as close together as possible, so the decisions behind the code can be understood with the code (12:28–13:05) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
    - Slide "The Forge Lifecycle": before GitHub, "wrangle git patches on email lists"; after GitHub, "centralized commit management"; before an AI-native forge, centralized patches but "plans, specs, and sessions spread across slack, gdocs, notion, linear, github, workstation traces" (plans, session traces, architecture docs, product specs, "heres what my claude said", Figma designs); a centralized AI-native forge holds product specs, prompts, plans, designs, sessions and patches (13:00, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161954.png]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-13-00.jpg]]

12. **You can't buy everything** (slide 13:26): some things "just cannot be productized". Slide of four layers (13:32; complete version in the screenshot) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]; [[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 162118.png]]):

| Layer | Contents | Buy or build |
| --- | --- | --- |
| Control plane | Dispatch work, collaborate on sessions and plans, automation and scheduling, review and iterate on code (forge), permissions, audit, governance, spend management, compounding engineering | Buy or build |
| Harness | Agent, tools, skills, memory, compaction, testing, MCP, auth | Buy (Claude, Codex, Amp, Devin, Factory, Cursor) or build (OpenCode, pi, custom) |
| Dev environment | Library dependencies, internal service and network dependencies, preview environments, pets or cattle | "No good abstraction, massive friction if not customer-owned" |
| Infrastructure, VMs, sandboxes (cloud or workstation) | VMs, containers, isolates, Kubernetes, lifecycling, snapshotting, warm pools | Buy or build |

![[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 162118.png]]

   - The dev environment is "very personal to most teams"; for the harness you can get a frontier harness or take a minimal one such as [[OpenCode]] or pi "and customize the heck out of it" (13:32) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
   - "I don't think anyone can sell you verification of your code because only you know": a company with hundreds of engineers and repos has its own opinions and knows how to test its code (13:56) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
   - Factory's stack slide, "building blocks for the undifferentiated stuff, flexibility for what's unique to you": 01 Models, 02 Compute, 03 Routing, 04 Integrations, 05 Agent harness (Droids, skills and hooks, subagents, programmatic tool calling, memory and context), 06 Orchestration (workstreams, automations, sessions), 07 Surfaces, 08 Yours (your repos, skills, automations, quality gates), with governance across every layer (SSO and roles, approvals, audit trail, OTEL telemetry, cost by team). Factory "have a much bigger view of this picture" (13:32–13:56, slide 13:56) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-13-56.jpg]]

### The anti-slop manifesto

- Factories are about human leverage: the best return on people's time; slide "What it means to be a diligent steward of your factory and product" (14:23–14:32). He says the question is bigger than software and announces the [[Anti-Slop Manifesto]] at slopmanifesto.com, "made in collab with everyone here", attendees and speakers, with thanks to swyx and "Philipp"; signers include people from ZoomInfo and OpenAI (14:39–15:04) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Values: outcomes over outputs; understanding over speed; our own thinking over the model's first draft; better work over easier work; improving the system over "dispatching outputs" (15:04) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Belief slide: "AI is the most useful tool most of us have ever worked with, but a swarm of agents can produce more work in a single day than a person can review in our lifetime"; he says "in their entire career" (15:04–15:36, slide 15:36) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Definition: "slop is when we put less effort into producing something than we ask [the] consumer on the other end to spend understanding it". Use of AI does not make something slop; slop happens when AI output is passed on with no one responsible for its quality or for the reader's experience (15:44, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[AI Slop]].
- "AI cannot replace human judgment. It can only amplify our judgment or maybe perhaps our lack of judgment" (16:00, slide "AI cannot replace human judgement") ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Human-in-the-Loop]].
- Slide "Slop is asymmetric": "the cost of producing a thousand-line PR or a ten-page doc is approaching zero; the cost of reviewing it remains constant" (16:20, slide) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

![[raw/assets/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho/00-16-20.jpg]]

- Slop spreads when people work around problems repeatedly, and comes from tools that add and do not subtract. It also comes from pressure: "companies are pushing their people to redefine what is humanly possible". It compounds: the more slop sits in a knowledge base, chat or code, the more the next agent reads and copies, and the more a team loses the will to fight it (16:20–16:52) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Resolutions: treat human time and attention as valuable; optimize systems and tools for "the efficient elicitation of human intent and for efficient human understanding"; do your own thinking and understand the problem before work starts; own the intent, taste and consequences of what ships; say when an agent wrote something and check it before sending it; push back kindly when someone sends slop (17:24–18:21) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Review: "there will always be alpha in reviewing something". People may stop reading most code but still review a plan, a design or a result; "if you bring nothing to the table, no thinking, then you're just going to get the same AI output as everybody else"; agent reviewers, linters and verifiers are useful but not sufficient; the subset that people review depends on the stakes (18:21–18:57) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]). See [[Sampled Review]] and [[Code Review Agents]].
- What shipped, who uses it and how it helps matters more than lines of code, PRs merged or "God forbid, the number of agents we're running in parallel" (18:24) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Slide "Unreviewed output isn't always necessarily bad": slop is bad when it undermines the outcome (a good product, a maintainable system, saved time). "None of us has this figured out"; "you got to calibrate yourself" (18:58–19:27) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Closing slide: "tl;dr give a shit" (19:48) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).

## Entities

- [[Dex Horthy]]: speaker; Member of Technical Staff at Factory (lower third).
- [[HumanLayer]]: his company until about a week before the talk.
- [[Factory AI]]: the company HumanLayer joined; source of the stack slide and an ESLint plugin.
- [[SlopCodeBench]]: the benchmark behind the slop data, with LibraryUseBench and LibraryDesignBench.
- [[Anti-Slop Manifesto]]: announced in the talk.
- [[poteto]]: the "Lauren" he cites; the slide at 02:18 shows their tweet (@poteto) against the term "software factory".
- [[Fable]]: Fable 5.2 and Anthropic's "say who owns the code" guidance.
- [[Matt Pocock Skills]]: not named in the talk; its `show-me` skill credits his show-me skill ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[OpenCode]]: named as a minimal harness to customize.
- [[PostHog]]: named for feature flags.
- Passing mentions: Gabriel (Gabe) Orlanski and his University of Wisconsin lab, Faros, swyx, "Philipp", Ben Davis, Cloudflare, Google, OpenAI, ZoomInfo, Statsig, LaunchDarkly, pi, Amp, Devin, Cursor, Codex, Claude, GitHub, Slack, Notion, Google Docs, Linear, Lean, Linus and the Linux kernel's patch mailing lists, and the models GPT-6 Astra, GPT-6 SOL, GPT-6.1 SOL, GPT-5.6 SOL, GPT-6 Luna, Opus 4.6 to 5.5, Sonnet 4.6 to 5, Fable 5 to 5.2, GLM 5.3, Kimi K3, DeepSeek V4, Grok 4.6.

## Concepts

- [[12-Factor Factories]]: the list of practices.
- [[Forward Pressure and Back Pressure]]: what starts work, and what raises quality before a human sees it.
- [[AI Slop]]: definition by effort asymmetry, and slop as a tool.
- [[Software Factory]]: the pre-AI factory with an agent in the build step.
- [[Dark Factory]]: named as a possible way for a factory to fail.
- [[Agent Verification]], [[Code Review Agents]], [[Deterministic Agent Guardrails]], [[Feedback Loops]]: the back pressure layers.
- [[Agent Benchmarks]]: SlopCodeBench as an unsaturated benchmark of code quality over time.
- [[Spec-Driven Development]] and [[One-Way and Two-Way Doors]]: expected pain as the measure of how much to plan.
- [[Sampled Review]] and [[Human-in-the-Loop]]: review a subset that depends on the stakes.
- [[Loop Engineering]] and [[Ralph Loop]]: "loops" reframed as the interplay of the two pressures.
- [[Context Compaction]]: his context engineering work of 2025, which the talk mentions.

## Notable Quotes

- "Software factories is just good engineering." (02:11)
- "I don't think anyone can sell you verification of your code because only you know." (13:56)
- "Slop is when we put less effort into producing something than we ask [the] consumer on the other end to spend understanding it." (15:44)
- "A swarm of agents can produce more work in a single day than a human can review in their entire career." (15:36; the slide says "than a person can review in our lifetime")
- "If you bring nothing to the table, no thinking, then you're just going to get the same AI output as everybody else." (18:24)

## Transcript Corrections

- 00:12 "Human Layer" → "HumanLayer" (VOCABULARY.md, wiki page).
- 01:14 "Slop Code Bench" → "SlopCodeBench" (wiki page; slide 08:08).
- 01:14 "Pharos" → "Faros" (wiki page [[2026-12-06 Faros AI Engineering Report 2026]]).
- 02:18 "Lauren" kept; identified as [[poteto]] (slide 02:18, tweet by "lauren @poteto").
- 04:50 "lean checks" → "Lean checks" (context: formal verification; VOCABULARY.md).
- 05:31 "talk about flop" → "talk about slop" (context; the manifesto project he then describes).
- 05:31 "Swyx" → "swyx" (VOCABULARY.md).
- 08:44 "Fable 4 5.2" → "Fable 5.2" (slide 09:02 "Claude Fable 5.2").
- 09:02 "FBS games" → "FPS games" (slide 09:10).
- 09:10 "Ben" → "Ben Davis" (slide 09:10).
- 10:54 "aligned visually" → "align visually" (context).
- 10:54 "Show Me" → "show-me" (slide 11:16, `--skill show-me`).
- 11:26 "he'll climb" → "hill climb" (context; slide 05:04 "hillclimb").
- 11:38 "Dylan Moroy" → "Dillon Mulroy" (slide 11:56 `dmmulroy/anti-slop`; [[2026-12-06 anti-slop Oxlint Rules README]]).
- 11:56 "slop fork" → "fork" (Inference: context).
- 12:28 "post hoc or stat sig or launch darkly" → "PostHog or Statsig or LaunchDarkly" (slide 12:28 "PostHog, Statsig, LD").
- 12:44 "the ANA to forge" → "the AI-native forge" (slide 13:00).
- 13:32 "open code or pie" → "OpenCode or pi" (screenshot of the four-layer slide: "OC, pi").
- 19:48 "Tariq's talk" → "Thariq's talk" (Inference: VOCABULARY.md, [[Thariq Shihipar]] spoke at the same summit).

## Open Questions

- The fifth practice: the numbered slides 1, 2, 3, 6, 7, 8, 9 and 12 are captured, and the talk speaks eleven practices that can be told apart. Inference: 4 is "align visually", 10 and 11 are "compound over time" and "unify your forge"; 5 is not spoken ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Transcript and slide differ on scores: he says "GPT-5.5 got a 15%" and "Astra ... 16.3"; the slide shows GPT-6 SOL Medium at 15.31% and GPT-6 Astra XHigh at 16.33%. This page uses the slide ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]).
- show-me installs: he says "about 40,000"; the slide shows 37.3K ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Garbled names still not resolved by a slide: "Coda" (11:16, who said we have read text for only about 5,000 years) [?], and the signer company "I think AI" [?] (14:48) ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- He now works with Factory and shows Factory's product stack; the talk gives no independent data on that product ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Resolved: the conference is AI Engineer Code Summit (frames; also named in the manifesto text, [[2026-12-06 No AI Slop Manifesto]]); the publication date is 23 Nov 2026 ([[raw/software-factories/ai-engineer/2026-11-23-12-rules-for-a-software-factory-that-doesnt-ship-slop-dex-ho]]).
- Resolved: strict = all tests pass including regressions, core = tests for functionality the spec states, 196 = checkpoints ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]). "GPT-5.5 got a 15%" matches the paper's 14.8% strict for GPT 5.5 ([[2026-03-25 SlopCodeBench Paper]]).
- Resolved: "Dylan Moroy" is the author of `dmmulroy/anti-slop` (slide 11:56), named Dillon Mulroy in Horthy's own texts; the repository has 23 Oxlint rules, not about 100, and its README does not state an employer ([[2026-12-06 anti-slop Oxlint Rules README]]; [[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]; [[2026-08-12 show-me Skill Post]]). "Philipp" is Philip Kiely ([[2026-12-06 No AI Slop Manifesto]]).
- Clarification: the Faros report says PRs merged with no review are up 31.3% (relative change), not that 30% of PRs merge unreviewed ([[2026-12-06 Faros AI Engineering Report 2026]]).
- The quote from a Factory post on "standardize the process" is not found in the Factory texts in `raw/` ([[2026-06-15 Factory 2.0]]; [[2026-07-18 Inside the Software Factory]]).
