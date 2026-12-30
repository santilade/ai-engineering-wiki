---
type: source
created: 2026-12-06
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]"]
related: ["[[Dex Horthy]]", "[[HumanLayer]]", "[[StrongDM]]", "[[Dark Factory]]", "[[Software Factory]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[LLM-as-Judge]]", "[[Code Review Agents]]", "[[Tool Engineering]]", "[[Tracer Bullets]]", "[[Spec-Driven Development]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Bitter Lesson]]", "[[Context Compaction]]", "[[Forward Pressure and Back Pressure]]", "[[12-Factor Factories]]", "[[SlopCodeBench]]", "[[Claude Code]]", "[[Anthropic]]", "[[OpenAI]]", "[[Codex]]", "[[Cognition]]", "[[Simon Willison]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[Stripe Minions]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-08-12 show-me Skill Post]]", "[[Factory Metrics]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Theory of Constraints]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]"]
supersedes: []
superseded_by: []
tags: [software-factories, essay, talk, dark-factory, code-review, benchmarks, reinforcement-learning, ai-slop]
aliases: [Harness Engineering Is Not Enough, WSFF, Why Software Factories Fail Essay]
---

Essay by [[Dex Horthy]] of [[HumanLayer]], "Why Software Factories Fail, or: harness engineering is not enough", based on a keynote at AI Engineer World's Fair 2026. Its claim: the lights-off factory does not work, because models are trained on rewards that give no penalty for bad design, and no amount of harness or loop work repairs that; the answer for now is to keep human code review and to make it cheap with planning before the build ([[raw/software-factories/web/horthy-why-software-factories-fail]]).

## Summary

- Two raw files, one page. The essay is the primary source: raw markdown from the HumanLayer repository, without its images ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The second file is the conference site's written version of the talk (19:18 long); the conference site wrote it, not the speaker ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Publication date: neither file states one. The essay's header says "unknown (2026, after AI Engineer World's Fair 2026)" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). Inference: the essay is from about July 2026, because an edit note in it cites a Hacker News thread of "July 23" and its resource list cites a podcast of July 2026. This page keeps the ingest date in its name.
- The author declares a bias: they run a company that builds tools for human and agent collaboration ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The essay is aimed at people who solve hard problems in complex codebases, not at vibe coding. The author still vibe codes many things ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- A later talk by the same author corrects how this one was read ([[2026-12-06 12-Factor Factories and the War on Slop]]). See Open Questions.

## Key Points

### The narrative the essay argues against

- The prevailing story, as the author gives it: you are the bottleneck; the models are good enough; code is free; just ship more stuff ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Loop Engineering]].
- Examples named: [[StrongDM]]'s lights-off factory, where no human reads or writes code; Ryan Lopopolo of [[OpenAI]], who wrote about harness engineering in February and gave a talk in April about OpenAI's factory, Symphony ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[2026-02-11 OpenAI Harness Engineering]] and [[Harness Engineering]].
- The promise the author rejects: with enough harness engineering a team gets work 10 to 100 times faster, high quality, and no code review ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The conference write-up notes that this promise is not a measured result ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Warning signs cited: "Mario" asked people at AI Engineer Europe to slow down, because companies have outages from coding-agent mistakes (the link is to a Financial Times article on Amazon); [[Matt Pocock]] says codebases fall apart faster than before ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- On StrongDM: the author found no definitive data on how the dark factory went. Its "weather report" has a few updates between February and June; an edit note adds a Hacker News conversation with the team on July 23 and says a formal update may come ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Faros AI report as the essay shows it: +25% review comments, +22.7% longer comments, +31.3% for PRs that skip review, incidents per PR +242.7%, monthly incidents +57.9%, bugs per developer +54%. The author calls it "more of a correlation signal than a verifiable smoking gun" that feels "directionally valid" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[2026-12-06 Faros AI Engineering Report 2026]] for what the report measures.
- The thesis: "no amount of harness engineering or loopsmaxxing can solve what is fundamentally a model-training issue" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- "Brownfield" used to mean a ten-year-old Java system. The author's feel is that an agent-built codebase starts to struggle after about three to six months ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up marks this as an observation from experience, not a general threshold ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### History of the software factory

- The term goes back to a NATO conference in 1968, the same one that gave the name "software engineering". The author also cites a 31-page DevSecOps reference design of the US Department of Defense ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The 2022 factory (before AI): people decide what to build; the work goes in a tracker; someone takes a ticket and builds it; a pull request gets automated checks and a human review; problems loop back to the build; the change ships to prod; monitoring pages an engineer; users complain and ask for things. There are several loops before any AI ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Software Factory]].
- Front-loaded alignment: build and review each take hours or days, so teams plan first (architecture proposals, sprint planning). The slide text: about 1 hour of planning lowers rework and cuts review from 6 hours to 20 minutes ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The agentic factory: Ramp, Stripe, WorkOS and Brex each explained during the year how an agent factory ships "on the order of 75%" of their code. The change is from "someone builds the thing" to "an agent builds the thing" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Stripe Minions]].
  - Building falls to minutes or hours. Review still takes hours or days, so review is the bottleneck.
  - Teams add agentic code review and agentic regression testing; review is faster but probably still the bottleneck.
  - Teams route incidents and user feedback into the factory. Then the job is two questions: how much goes in the queue, and how fast the output can be reviewed and tested.
- The lights-off factory: the author credits Dan Shapiro for the term and [[Simon Willison]] for the account of StrongDM's version. The team drops human code review and invests in agent self-testing, sandboxes and orchestration, automated review, monitoring, rollout and user feedback signals. The job becomes one question: how much to ask the agent to build ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Dark Factory]].
- The write-up adds that at StrongDM humans still specify intent and constraints ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### HumanLayer's own lights-off experiment

- "The lights off factory does not work" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- In July 2025 HumanLayer went fully lights-off: people read only the specs and tickets, and background agents did all small and medium work ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- How it ends, in the author's account: one issue is too hard for the agent, even with deep research and ten attempts to reproduce it. A person must then go into a codebase that nobody has read for three months, while the site is down and users are angry ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The first time, the author spent most of two weeks in "claude spaghetti" and judged the risk worth the speed. At about the third time, in November, the team decided that a rewrite from scratch was easier; the co-founder spent two weeks in VS Code writing the patterns by hand ([[raw/software-factories/web/horthy-why-software-factories-fail]]).

### Models degrade codebase quality over time

- Claim: models cannot maintain and improve codebase quality over time without a decent amount of human steering. A model can do excellent refactors, but only when a person who understands the codebase tells it to ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Maintainability here means one thing: it becomes very hard to change one part of the codebase without breaking another (Martin Fowler's "shotgun surgery") ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Since July 2025 models got much better at one-off problems and new sites, and "not much better" at improving codebase quality. The author says they cannot prove this: "There are no good benchmarks for a model's ability to maintain codebase quality" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Agent Benchmarks]].

### Why: the training signal

- [[Claude Code]] went from nothing to about $4B, then about $9B, in revenue in under a year, although aider, cline and codebuff came first with the same tool set (read, write, edit, grep, bash) ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up notes that the figures have no stated accounting basis and work as a growth anecdote ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- The accepted explanation, as the author gives it: [[Anthropic]] trained the model with reinforcement learning inside the harness, the first time a lab trained a model against the exact tools it would ship with ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The SWE-Agent paper of 2024 showed that small changes in tool shape change agent behaviour, for example line numbers in file reads, or line-range edits in place of find and replace ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Tool Engineering]].
- An OpenAI talk of November: a team that builds a harness but does not own the weights is always at a disadvantage to a team that owns both ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Codex]].
- Coding agent reinforcement learning in three steps (after a talk by Calvin French-Owen): generate agent traces for a problem; score the traces with a verifier; update the weights so that good traces are more likely. Repeat millions of times over weeks or months ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The scoring is one-dimensional. Example: SWE-bench Multilingual has tasks of about fifteen minutes from repositories such as Redis, jq and Django. The reward is 1 or 0: `FAIL_TO_PASS` (the asked fix works) and `PASS_TO_PASS` (nothing else breaks) ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Worked task `fastlane__fastlane-19304`: the human fix is two lines. The agent starts from the base commit with the bug report and does not see the golden patch or the test patch. The grader keeps the agent's patch, discards the agent's edits to test files, applies the benchmark's test patch and runs the full suite ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
  - The grader discards test edits because models have been caught commenting out the failing test or adding a mock that makes the test useless. See [[Reward Hacking]].
- The author separates benchmarks from training verifiers: they must be held out from each other. The example shows only the shape of how a coding trace is judged ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- "There is no penalty for eroding codebase maintainability". The result is try/catch around everything and lazy type casts ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up credits the type cast example to "Vaibhav" ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Tests give feedback in seconds. The cost of bad architecture shows after weeks, months or years, and no method exists to send the later incident back to the decision that caused it. Most benchmarks also give the whole problem at the start, so there is no reason to optimize for ease of change ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The author does not trust gains on current benchmarks as a sign that models stopped adding slop to a codebase ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[AI Slop]].

### The frontier is getting better, slowly

- "The hype is outrunning the discipline" (a phrase the author takes from a debate at the same conference) ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Three efforts that point the right way ([[raw/software-factories/web/horthy-why-software-factories-fail]]):
  - SWE-Marathon (Abundant AI): tasks of about 400 hours, such as a clone of all of Excel, with a compound reward channel in place of one pass or fail bit.
  - DeepSWE (Datacurve): large tasks on open-source repositories that were never built in the real world, so they cannot be in the training set. This solves contamination, not quality.
  - Frontier Code ([[Cognition]]): multi-PR tasks. It penalizes the model for tests that do not fail on the pre-patch code, and it runs a judge model over the diff against code quality rules.
- The write-up describes SWE-Marathon as a paper dated 2026-06-05 with 20 long-horizon tasks, and notes that the "about 400 hours" and the Excel example are the speaker's description ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Limit of a judge model: "if a model could reliably tell good code from bad, it might have written the good version to begin with". Reinforcement learning needs a fast and reliable oracle, and maintainability has none ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[LLM-as-Judge]].
- More review agents and more tokens "raise the floor" and catch the dumb mistakes. They do not move the ceiling, which is what the model learned in training ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Code Review Agents]].
- A future model may solve this. The author will not wait for it: "bitter lesson be damned, we've got problems to solve now" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Bitter Lesson]].

### Turning the lights back on

- "For now, the judge is you": put code review back, and do a little planning first to lower the chance of a long, hard review ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Human-in-the-Loop]].
- Four phases, each with AI help ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Spec-Driven Development]].
  1. Product review: a short document on what to build and why. It states the problem in the user's terms and what success looks like. The author makes rough HTML mockups of the screens instead of descriptions. Technical ideas are noted for later phases.
  2. System architecture: how services, endpoints, schemas, queues and stores talk to each other. Shown with sequence diagrams, endpoint contracts and data models. Mermaid can be too much, and can give a false feeling of alignment. Architecture alone is not enough for high-quality code.
  3. Program design, "criminally underemphasized": the shape of the code before anyone writes it. Types, method signatures, program layout and call stacks, shown as call-stack trees in diff syntax, file-tree diffs and key signatures. Each is a decision that would otherwise be made during code review, the most expensive time to change it.
  4. Vertical slices: models prefer "horizontal plans" in stack order (database migrations, service layer, API, frontend), which leave nothing to touch until the end. The author's order: API contract with mock data, then frontend on the mock data, then services, then database, then business logic, then error handling, with a test at each step. See [[Tracer Bullets]].
- Not all work gets the full process. The author's estimate: about 40% of tasks are done in one shot, or one shot with 1 to 2 rounds of light feedback; medium tasks get product and system design in one plan document; large tasks get all steps ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Reviews of these documents are opt-in for the author: pick the person who would review the PR and go through the product and technical specs with them first ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The author sends a model to do 1 to 3 slices at a time and reviews the code between them. A check of 100 to 200 lines with a new direction is cheaper than 2,000 or more lines with no idea of what is broken ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Most frontier models do not make a vertical plan without human steering ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Section title: "30 minutes of planning saves hours of review" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up marks this as a practical estimate, not a controlled measurement ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### Too many bad pull requests

- "You don't have too many PRs. You have too many bad PRs" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- A PR that needs even 20% rework is an intellectual and an emotional load on the submitter and the reviewer. The author's guess is that most one-shot AI PRs are closer to 50% ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up marks the 20% as an illustration, not a measured average ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### A theory of constraints

- "For now we're stuck reading the code". Teams that try to go 10 to 100 times faster could accept the constraints and go 2 to 3 times faster, safely ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Closing advice: learn the constraints by working with models a lot; optimize systems inside those constraints; seek leverage; "read the dang code" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Pitch: HumanLayer is "an agentic IDE and collaboration platform" that aims at 2 to 3 times the speed with human or near-human code quality. It builds toward "building blocks for your software factory" and "better verifiers for software maintainability". It is free for teams of up to 3 people ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The write-up adds: the shared workspace is compared to Figma for Claude Code and Codex; the quality verifiers are presented as future work, not as a working solution; the speaker invites design partners and founding engineers in San Francisco ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

## Entities

- [[Dex Horthy]]: author and speaker.
- [[HumanLayer]]: the author's company; ran the lights-off experiment from July 2025.
- [[StrongDM]]: the lights-off factory the essay starts from.
- [[OpenAI]] and [[Codex]]: harness engineering post, Symphony, and the talk on owning both harness and weights.
- [[Anthropic]] and [[Claude Code]]: the example of a model trained inside its harness.
- [[Cognition]]: Frontier Code benchmark.
- [[Simon Willison]]: wrote about StrongDM's factory.
- [[Matt Pocock]]: quoted on codebases that fall apart; talked with the author about vertical slices in January 2026.
- [[Addy Osmani]]: quoted on the split between a vibe-coded side project and a ten-year-old enterprise system; gave feedback on the essay.
- [[Geoffrey Huntley]]: a footnote credits the loop technique to "an alleged goat farmer" and links to the Ralph post ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Ralph Loop]].
- [[Stripe Minions]]: one of four agent factories named.
- [[SlopCodeBench]]: not named in either file. The later talk uses it as the benchmark of codebase quality over time ([[2026-12-06 12-Factor Factories and the War on Slop]]).
- Passing mentions: Ryan Lopopolo, Dan Shapiro, Mario (@badlogicgames), Calvin French-Owen, Dillon Mulroy, Hamel Husain, @CyrusNewDay, @zeeg, @nayshins, @jeffreyhuber, Jake Nations, Faros AI, Ramp, WorkOS, Brex, Abundant AI, Datacurve, aider, cline, codebuff, Linear, Jira, Martin Fowler, John Ousterhout, Robert C. Martin, The Pragmatic Engineer.

## Concepts

- [[Dark Factory]]: the essay's target; "the lights off factory does not work".
- [[Software Factory]]: 1968 origin, the 2022 factory, the agentic factory.
- [[Harness Engineering]] and [[Loop Engineering]]: not enough to repair a missing training objective.
- [[Reward Hacking]]: models that weaken tests; the wider point that a pass or fail reward has no penalty for bad design.
- [[Agent Benchmarks]] and [[LLM-as-Judge]]: what current benchmarks can and cannot measure.
- [[Code Review Agents]]: raise the floor, do not move the ceiling.
- [[Human-in-the-Loop]] and [[Sampled Review]]: the essay asks for human code review before merge, the opposite of sampling after merge.
- [[Spec-Driven Development]] and [[Tracer Bullets]]: the four planning phases and vertical slices.
- [[AI Slop]]: "slop cannon", "slop code".
- [[Context Compaction]]: the author's earlier talk "Advanced Context Engineering for Coding Agents" (August 2025) is linked as the stage where the author also believed in more tokens and no code reading ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- [[Forward Pressure and Back Pressure]]: Inference: the steps "route incidents into the factory" and "route user feedback into the factory" are what the later talk names forward pressure; the essay does not use the term. Its resource list has an episode named "Learning Tests for better backpressure" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- [[12-Factor Factories]]: the later list of practices from the same author.
- [[Bitter Lesson]]: named once, and set aside.

## Notable Quotes

- "No amount of harness engineering or loopsmaxxing can solve what is fundamentally a model-training issue." ([[raw/software-factories/web/horthy-why-software-factories-fail]])
- "There is no penalty for eroding codebase maintainability." ([[raw/software-factories/web/horthy-why-software-factories-fail]])
- "Tests give you feedback in seconds, but the cost function of bad architecture is measured in weeks, months, maybe even years." ([[raw/software-factories/web/horthy-why-software-factories-fail]])
- "You don't have too many PRs. You have too many bad PRs." ([[raw/software-factories/web/horthy-why-software-factories-fail]])
- "A harness cannot by itself repair a missing training objective." (the conference write-up's wording) ([[raw/software-factories/web/aie-why-software-factories-fail-talk]])

## Open Questions

- Position change, not marked as superseded: the essay says "the lights off factory does not work" and "for now we're stuck reading the code" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). In the later talk the same author says "I actually love software factories", that the earlier talk was misread, and that people may stop reading most code but still review a subset that depends on the stakes ([[2026-12-06 12-Factor Factories and the War on Slop]]). Inference: the two agree on the thesis (unattended models do not keep codebase quality), and differ on how much code a person must read.
- "There are no good benchmarks" for codebase quality over time ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The later talk presents [[SlopCodeBench]] as such a benchmark ([[2026-12-06 12-Factor Factories and the War on Slop]]). The essay does not name it.
- The main claim is not proven, and the author says so. The evidence is one company's experience (HumanLayer, July to November 2025), the shape of public benchmarks, and the Faros correlations ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The essay's image text reads "+31.3% of PRs skip review entirely" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The report gives +31.3% as the change in PRs merged without review, not as a share of all PRs ([[2026-12-06 Faros AI Engineering Report 2026]]).
- Claims about how labs train models (Claude Code trained inside its harness, reward design) are the author's reading of public talks and papers; the essay calls the Claude Code account the "canonically-accepted explanation" and gives no lab source for it ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Name spelling: the essay writes "Dillon Mulroy" ([[raw/software-factories/web/horthy-why-software-factories-fail]]); the conference write-up writes "Dylan Mulroy" ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]). The essay links the person's own account, so "Dillon" is the likely correct form.
- The two files link different Faros pages (the research report and a blog post of takeaways) and different StrongDM pages (the factory site and a blog post) ([[raw/software-factories/web/horthy-why-software-factories-fail]]; [[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- The author sells a product in this space; the essay gives no measured data for the "2-3x faster" figure ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- WorkOS's own account: Ryan Cooke (July 2026) says WorkOS's first sandbox factory was "pretty indistinguishable" from local Claude Code and argues against output measures such as share of code ([[2026-09-27 No That's Not a Software Factory]]); the essay's ~75% figure for WorkOS is not in that talk.
