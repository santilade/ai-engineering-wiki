---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/dex-horthy]]"]
related: ["[[Dex Horthy]]", "[[HumanLayer]]", "[[Factory AI]]", "[[SlopCodeBench]]", "[[Anti-Slop Manifesto]]", "[[12-Factor Factories]]", "[[Forward Pressure and Back Pressure]]", "[[AI Slop]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Deterministic Agent Guardrails]]", "[[Agent Benchmarks]]", "[[Spec-Driven Development]]", "[[One-Way and Two-Way Doors]]", "[[Feedback Loops]]", "[[Ralph Loop]]", "[[Sampled Review]]", "[[Human-in-the-Loop]]", "[[Loop Engineering]]", "[[Context Compaction]]", "[[poteto]]", "[[Matt Pocock Skills]]", "[[OpenCode]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-10-15 SlopCodeBench Update October 2026]]", "[[2026-11-12 Slop Is Moving Up the Stack]]", "[[2026-09-30 LibraryDesignBench Paper and Launch Post]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-12-06 anti-slop Oxlint Rules README]]", "[[2026-08-12 show-me Skill Post]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[PostHog]]", "[[Amp]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, ai-slop, benchmarks, code-quality, code-review]
aliases: [Dex Horthy 12-Factor Factories Talk, 12 Factor Factories Talk]
---

Conference talk by [[Dex Horthy]], "12-factor factories and the war on slop". Three parts: a software factory is long-standing engineering practice with an agent in the build step, steered by forward pressure and back pressure; benchmark data ([[SlopCodeBench]]) shows that unattended models do not keep a codebase healthy over time; and the [[Anti-Slop Manifesto]], which the speaker announces at the end ([[raw/software-factories/dex-horthy/transcript.txt]]).

## Summary

- Source: an auto-generated transcript and 18 screenshots of slides. Several names in the transcript are garbled; the screenshots give the exact names where they show them ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Publication date unknown. A slide shows a blog post dated 12 Nov 2026, and the speaker says its author published "today", so the talk is on or after 2026-11-12. The screenshots were taken on 2026-12-06 ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161215.png]]; [[raw/software-factories/dex-horthy/transcript.txt]]).
- The speaker says that until about a week before the talk they were CEO and co-founder of [[HumanLayer]] ("the multiplayer coding agent workspace"), and that HumanLayer is now part of [[Factory AI|Factory]] ([[raw/software-factories/dex-horthy/transcript.txt]]).
- The speaker corrects the reading of an earlier talk, "Why Software Factories Fail": "I actually love software factories". The intended point was that certain things in a factory cause it to fail ([[raw/software-factories/dex-horthy/transcript.txt]]).

## Key Points

### A software factory is good engineering

- "Software factories is just good engineering". Much of what people say about factories has existed for about 30 years ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Software Factory]].
- The speaker quotes a post from Factory: the factory mindset is about how to standardize the process, not only the output ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Slide "A Software Factory Circa 2022": CEO or vision, product managers and engineers produce "stuff to do"; someone builds the thing (automated testing, manual testing in a browser); a pull request gets CI/CD checks, unit testing, static scanning, security checks, a human test and a human review; rollout and deployment go to prod; users send complaints and feature requests; monitoring sends incidents ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 160929.png]]).
- To make this agentic, replace "someone builds the thing" with "an agent builds the thing". The slide "The Agentic Software Factory" puts orchestration, harness, sandbox and model in the build box, with automated testing and agentic testing (computer use), and adds agentic code review and agentic regression testing before the human test and review ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161021.png]]).

### Forward pressure and back pressure

- Forward pressure is what causes work to start: route feature requests to the factory; route incidents to it, so that the person paged at 3:00 in the morning looks at a pull request that is likely to fix the problem, not only at a stack trace ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Forward Pressure and Back Pressure]].
- Back pressure answers the new bottleneck: building takes minutes or hours, but review and testing done the old way still take hours or days. Add agentic code review and agentic testing, and invest in CI/CD, linters and formal verification ("lean checks") ([[raw/software-factories/dex-horthy/transcript.txt]]).
- The aim of back pressure: let agents hill-climb to a better outcome without humans, and raise the quality of what leaves the build step ([[raw/software-factories/dex-horthy/transcript.txt]]).
- The speaker says "loops" was a concept much in vogue, and that it is more useful to think about the interplay of forward pressure and back pressure: start work automatically, and make sure that the easy problems are fixed before a human touches the result ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Loop Engineering]].

### Know your enemy: slop data

- Claim: unattended models do not do a great job of maintaining and improving codebase quality over time. A model that is steered to fix a codebase can fix it, but then a person must know what is there and what they want ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Faros study as cited by the speaker (the transcript says "Pharos"): 30% of PRs merge without review, with longer comments, more comments, more incidents per PR and more bugs per developer ([[raw/software-factories/dex-horthy/transcript.txt]]).
- [[SlopCodeBench]] makes a model solve problems in checkpoints, so it measures the ability to evolve a codebase as requirements arrive, not to build a fully known problem in one pass. The speaker's contrast: a model can clone Excel or Redis in days or hours, but only when the full problem is known in advance ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Leaderboard slide (strict score / core-only score, of 196): GPT-6 Astra XHigh 16.33% / 69.39%; GPT-6 SOL Medium 15.31% / 67.86%; GPT-6.1 SOL Medium 14.80% / 65.82%; GPT-6 Astra Medium 14.80% / 66.33%; Opus 5.5 Medium 14.29% / 73.98%; GPT-5.6 SOL XHigh 14.29% / 70.92%; GPT-6 SOL XHigh 13.27% / 68.37%; Fable 5.1 XHigh 13.27% / 72.45%; Opus 5.5 XHigh 12.76% / 71.94%; GLM 5.3 XHigh 12.24% / 66.33% ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]).
- The benchmark also reports code quality metrics: maximum, mean and normalized cyclomatic complexity, cloned code percentage, graph dependency entropy, mean function length, lines per symbol, share of functions with high complexity, rule violation percentage and maximum nesting depth ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161137.png]]).
- It has about 200 custom rules; about 50 come from long-standing practice, and the rest come from comparing model-written code with pre-AI repositories ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Slide of Gabriel Orlanski's post "Slop Is Moving Up the Stack" (12 Nov 2026): 2025 "The code" (verbose checks, dead code, swallowed errors; mostly fixed; SlopCodeBench rules); early 2026 "Iterating" (functions grow and structure erodes as specs change; improving; SlopCodeBench checkpoints); now "Using the code" (rewriting libraries instead of using them; "the core issue"; LibraryDesignBench) ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161215.png]]).
- Three results from that post ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161227.png]]):
  - Agents write less verbose code: slop-rule hits per 1,000 lines fall by 3.7 a month; Opus 5.5 XHigh has 61.
  - They rewrite libraries: on LibraryUseBench, 73% to 100% of solutions re-write what the library already provides (GPT-6 Luna 100%; Opus 5, Opus 5.5, DeepSeek V4.1 Flash and GPT-6 SOL 73%).
  - Agent-written libraries are worse: on LibraryDesignBench, implementers work around the library in 27% of solutions for the human library and in 27% to 56% for agent-written ones.
- The same 3 implementers and prompt worked around a broken or ill-fitting library in 27% of cases on the human library and 40% on 8 agent-written libraries. By library author: DeepSeek V4 Pro 56%, GLM 5.3 53%, Grok 4.6 47%, GPT-6 Astra 40%, Opus 5.5 33%, Fable 5.1 33%, GPT-6 SOL 29%, Kimi K3 27% ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161402.png]]).
- One improvement: both the Claude and GPT families replaced the `(value, error)` tuple return in Python with real exceptions (example: Opus 4.7 before, Opus 5.5 XHigh after) ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161248.png]]).
- Patterns that grew from older models (Opus 4.6, Sonnet 4.6, Opus 4.7) to newer ones (Fable 5.1, Opus 5.5 Medium, Opus 5.5 XHigh) ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161304.png]]):
  - `type(x) == T` in place of `isinstance`: 19 times more.
  - `# pragma: no cover`: 16 times more.
  - Problems with `%` formatting as the main style (of 36): 0, 0, 3 before; 14, 23, 20 after.
  - `class X(object)`: 0 before; 67, 1, 126 after.
  - Problems with a hand-written library fallback (of 36): 17 times more.
  - Problems that leave a test suite behind (of 36): 5 times more.
- Slide "Claude and GLM: Python 2 is back": Opus 5.5 XHigh wrote 126 `(object)` bases, and `%` is the main string style in 20 of 36 problems (Medium: 23); Opus 4.6 and 4.7 had 0 and 3 ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161345.png]]). The speaker's reading: "the slop is amplifying over time" ([[raw/software-factories/dex-horthy/transcript.txt]]).
- The speaker has not yet tested the newest Fable model; they cite Anthropic's prompting guidance that the model keeps a codebase clean if it is told that it owns the codebase, and say the benchmark run is in progress ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Conclusion: if the codebase must last, or is already old, people should keep their understanding of the system and the code ([[raw/software-factories/dex-horthy/transcript.txt]]).

### The practices

The speaker announces "12 great practices for software factories" (earlier versions of the talk had about nine) but numbers only the first two aloud. The list below is in the order of the talk ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[12-Factor Factories]].

1. Forward pressure and back pressure (see above).
2. Know your enemy (see above).
3. Plan before you build. The pre-AI factory had architecture review and sprint planning to lower the chance of rework. The slide adds to the 2022 factory: an architecture proposal and sprint planning loop, "1 hour on planning", "decrease % chance of rework", "reduce review from 6hr → 20m" ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161548.png]]).
   - Planning can be overdone: six hours on a spec for something that a two-sentence prompt could do ([[raw/software-factories/dex-horthy/transcript.txt]]).
   - Illustrative points on the slide: a 2-minute prompt has about a 50% chance of rework; a 5-hour spec about 10%; 20 hours of hand-written code about 0% ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161653.png]]).
   - "expected pain = P(you'll have to change it) × how painful the change is" ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161713.png]]). The curve slide notes "~80% of the expected pain, gone up front" ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161757.png]]).
   - The speaker does not argue with the model about the colour of a button during planning, but does make sure that database schemas are right, because those are hard to change later ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[One-Way and Two-Way Doors]] and [[Spec-Driven Development]].
4. Align visually. The speaker published a skill, "Show Me", that gives HTML mockups, tables and charts in place of walls of text; it has about 40,000 installs ([[raw/software-factories/dex-horthy/transcript.txt]]).
5. Help agents test their work: screenshots, browsers, videos, curl. For an iOS app, make sure the agent can build, run and test the app in its environment ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Agent Verification]].
6. Fight slop with lint rules. The speaker names a TypeScript "Anti Slop" repository of about 100 rules by a principal engineer at Cloudflare, an ESLint plugin from Factory, and the Python code quality rules of SlopCodeBench ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Deterministic Agent Guardrails]].
7. Slop is a tool. "Not all slop is bad": vibe coding, prototypes, side projects, and a feature behind a flag that only tests if people want it ([[raw/software-factories/dex-horthy/transcript.txt]]).
8. Give models a feature flagging system (the speaker names PostHog, Statsig and LaunchDarkly; the transcript garbles them), so they can try things, see what performs better and decide ([[raw/software-factories/dex-horthy/transcript.txt]]).
9. Compound over time: eval everything and learn from past sessions ([[raw/software-factories/dex-horthy/transcript.txt]]).
10. Unify your forge. Teams keep code in GitHub, but still paste model answers to each other in Slack and keep designs and decisions in Notion and Google Docs. Bring these as close together as possible, so that the decisions behind the code can be understood with the code ([[raw/software-factories/dex-horthy/transcript.txt]]).
    - Slide "The Forge Lifecycle": before GitHub, git patches on email lists; after GitHub, centralized commit management; before an AI-native forge, centralized patches but plans, specs, session traces, architecture docs, Figma designs and "heres what my claude said" spread across Slack, Google Docs, Notion, Linear, GitHub and workstation traces; a centralized AI-native forge holds product specs, prompts, plans, designs, sessions and patches ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161954.png]]).
11. You cannot buy everything. Slide of four layers ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 162118.png]]):

| Layer | Contents | Buy or build |
| --- | --- | --- |
| Control plane | Dispatch work, collaborate on sessions and plans, automation and scheduling, review and iterate on code (forge), permissions, audit, governance, spend management, compounding engineering | Buy or build |
| Harness | Agent, tools, skills, memory, compaction, testing, MCP, auth | Buy (Claude, Codex, Amp, Devin, Factory, Cursor) or build (OpenCode, pi, custom) |
| Dev environment | Library dependencies, internal service and network dependencies, preview environments, pets or cattle | "No good abstraction, massive friction if not customer-owned" |
| Infrastructure, VMs, sandboxes (cloud or workstation) | VMs, containers, isolates, Kubernetes, lifecycling, snapshotting, warm pools | Buy or build |

   - "I don't think anyone can sell you verification of your code because only you know": a company with hundreds of engineers and repos has its own opinions and knows how to test its code ([[raw/software-factories/dex-horthy/transcript.txt]]).
   - Factory's stack slide, "building blocks for the undifferentiated stuff, flexibility for what's unique to you": 01 Models, 02 Compute, 03 Routing, 04 Integrations, 05 Agent harness (Droids, skills and hooks, subagents, programmatic tool calling, memory and context), 06 Orchestration (workstreams, automations, sessions), 07 Surfaces, 08 Yours (your repos, skills, automations, quality gates), with governance across every layer (SSO and roles, approvals, audit trail, OTEL telemetry, cost by team) ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 162134.png]]).

### The anti-slop manifesto

- Factories are about human leverage: the best return on people's time. The speaker says the question is bigger than software and announces the [[Anti-Slop Manifesto]] at slopmanifesto.com, written with attendees and speakers of the conference ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Values: outcomes over outputs; understanding over speed; our own thinking over the model's first draft; better work over easier work; improving the system over dispatching outputs ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Definition: "slop is when we put less effort into producing something than we ask their consumer on the other end to spend understanding it". Use of AI does not make something slop; slop happens when AI output is passed on with no one responsible for its quality or for the reader's experience ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[AI Slop]].
- Slop is asymmetric: the cost to produce a thousand-line PR or a 10-page document approaches zero, but the cost to review it stays about constant ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Slop spreads when people work around problems repeatedly, and comes from tools that add and do not subtract. It also comes from pressure on people. It compounds: the more slop sits in a knowledge base, chat or code, the more the next agent reads and copies ([[raw/software-factories/dex-horthy/transcript.txt]]).
- "AI cannot replace human judgment. It can only amplify our judgment or maybe perhaps our lack of judgment" ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Human-in-the-Loop]].
- Resolutions: treat human time and attention as valuable; do your own thinking and understand the problem before work starts; own the intent, taste and consequences of what ships; say when an agent wrote something and check it before sending it; push back kindly when someone sends slop ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Review: "there will always be alpha in reviewing something". People may stop reading most code but still review a plan, a design or a result; agent reviewers, linters and verifiers are useful but not sufficient; the subset that people review depends on the stakes ([[raw/software-factories/dex-horthy/transcript.txt]]). See [[Sampled Review]] and [[Code Review Agents]].
- What shipped, who uses it and how it helps matters more than lines of code, PRs merged or the number of parallel agents ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Unreviewed output is not always bad; slop is bad when it undermines the outcome (a good product, a maintainable system, saved time). "None of us has this figured out" ([[raw/software-factories/dex-horthy/transcript.txt]]).

## Entities

- [[Dex Horthy]]: speaker.
- [[HumanLayer]]: the speaker's company until about a week before the talk.
- [[Factory AI]]: the company that HumanLayer joined; source of the stack slide and an ESLint plugin.
- [[SlopCodeBench]]: the benchmark behind the slop data, with LibraryUseBench and LibraryDesignBench.
- [[Anti-Slop Manifesto]]: announced in the talk.
- [[poteto]]: Inference: the "Lauren" who, the speaker says, talked the day before about how much of this is long-standing practice ([[raw/software-factories/dex-horthy/transcript.txt]]).
- [[Matt Pocock Skills]]: not named in the talk; its `show-me` skill credits the speaker's Show Me skill ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[OpenCode]]: named as a minimal harness to customize.
- Passing mentions: Gabriel (Gabe) Orlanski and a University of Wisconsin lab, Faros, swyx, "Philipp", Cloudflare, Google, OpenAI, ZoomInfo, PostHog, Statsig, LaunchDarkly, pi, Amp, Devin, Cursor, Codex, Claude, GitHub, Slack, Notion, Google Docs, Linear, Lean, and the models GPT-6 Astra, GPT-6 SOL, GPT-6.1 SOL, GPT-5.6 SOL, GPT-6 Luna, Opus 4.6 to 5.5, Sonnet 4.6 to 5.5, Fable 5 and 5.1, GLM 5.3, Kimi K3, DeepSeek V4, Grok 4.6, Muse Spark 1.3.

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
- [[Context Compaction]]: the speaker's context engineering work of 2025, which the talk mentions.

## Notable Quotes

- "Software factories is just good engineering." ([[raw/software-factories/dex-horthy/transcript.txt]])
- "I don't think anyone can sell you verification of your code because only you know." ([[raw/software-factories/dex-horthy/transcript.txt]])
- "Slop is when we put less effort into producing something than we ask their consumer on the other end to spend understanding it." ([[raw/software-factories/dex-horthy/transcript.txt]])
- "A swarm of agents can produce more work in a single day than a human can review in their entire career." ([[raw/software-factories/dex-horthy/transcript.txt]])

## Open Questions

- The talk announces 12 practices, but the transcript gives 11 that can be told apart, and numbers only two. The slides that carry the numbers are not in the screenshots ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Transcript and slide differ on scores: the speaker says "GPT-5.5 got a 15%" and "Astra ... 16.3"; the slide shows GPT-6 SOL Medium at 15.31% and GPT-6 Astra XHigh at 16.33%. This page uses the slide ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]).
- Garbled names not resolved by a slide: the author of the "Anti Slop" repository ("Dylan Moroy" in the transcript), "Coda", "Philipp", the newest Fable version ("Fable 4 5.2"), and the conference name ([[raw/software-factories/dex-horthy/transcript.txt]]).
- The slide does not explain what "strict" and "core-only" scores measure, or what the 196 units are ([[raw/assets/software-factories/dex-horthy/Captura de pantalla 2026-12-06 161125.png]]).
- The speaker now works with Factory and shows Factory's product stack; the talk gives no independent data on that product ([[raw/software-factories/dex-horthy/transcript.txt]]).
- Resolved: the conference is AIE Code Summit 2026, named in the manifesto text ([[2026-12-06 No AI Slop Manifesto]]).
- Resolved: strict = all tests pass including regressions, core = tests for functionality the spec states, 196 = checkpoints ([[2026-03-25 SlopCodeBench Paper]]; [[2026-11-12 Slop Is Moving Up the Stack]]). The speaker's "GPT-5.5 got a 15%" matches the paper's 14.8% strict for GPT 5.5 ([[2026-03-25 SlopCodeBench Paper]]).
- Resolved: "Dylan Moroy" is the author of `dmmulroy/anti-slop`, named Dillon Mulroy in Horthy's own texts; the repository has 23 Oxlint rules, not about 100, and its README does not state an employer ([[2026-12-06 anti-slop Oxlint Rules README]]; [[2026-12-06 Why Software Factories Fail]]; [[2026-08-12 show-me Skill Post]]). "Philipp" is Philip Kiely ([[2026-12-06 No AI Slop Manifesto]]).
- Clarification: the Faros report says PRs merged with no review are up 31.3% (relative change), not that 30% of PRs merge unreviewed ([[2026-12-06 Faros AI Engineering Report 2026]]).
- The quote from a Factory post on "standardize the process" is not found in the Factory texts in `raw/` ([[2026-06-15 Factory 2.0]]; [[2026-07-18 Inside the Software Factory]]).
