---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-00-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-00-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-06-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-15-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-20-04.jpg]]"]
related: ["[[Dru Knox]]", "[[Tessl]]", "[[Patrick Debois]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Software Factory]]", "[[Inner Loop and Outer Loop]]", "[[Factory Metrics]]", "[[Agent Readiness]]", "[[Gardening Loops]]", "[[Self-Improvement Loop]]", "[[Agent Skills]]", "[[Feedback Loops]]", "[[Guides and Sensors]]", "[[Code Review Agents]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-05-03 Context Is the New Code]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-loops, metrics]
aliases: [Dru Knox Harness Engineering Talk, Harness Engineering the New Core Skill for Agentic Developers]
---

A 20-minute talk by [[Dru Knox]], head of product and design at [[Tessl]], at the AI Engineer World's Fair (Expo Stage, 2 Jul 2026 per the slides; posted 6 Oct 2026), slide title "Harness engineering: the new core skill for agentic developers". He defines a [[Software Factory]] by three pillars (autonomy, automation, quality), argues its real payoff is higher quality rather than speed, frames [[Harness Engineering]] as building three loops (inner, outer, meta), names three layers to build (control plane, agent-ready stack, improvement loops) and four metrics to hill-climb, then pitches Tessl's skills registry, Tessl Agent and Tessl Launch ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). Video: https://www.youtube.com/watch?v=X6l4lpA0_NY

## Key Points

### Who it is for

- An advanced talk: it assumes you are "already running agents in anger" (slide): everyone on the team comfortably runs 2–3 interactive coding sessions at once, low-complexity tasks land first try and medium-complexity ones frequently do, and the team is bought in to agentic engineering "and to a new way of working" (00:44–01:14) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- Most of the talk is technique that works on any stack; Tessl "makes them easy, but they're not exclusive to us" (01:56) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-00-44.jpg]]

### What a software factory is

- "There's no strict definition", but roughly: "any agentic system where all of the end product of what you're building and shipping to users is created by agents", while the engineering team builds the factory, making it more autonomous, more automated and higher quality; "everyone on your team effectively becomes internal tool builders" (02:10–02:38) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- Three pillars, in order ([03:00](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=180s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]):
  - **Autonomy**: how much humans have to correct the agent (code corrections, nudges) to reach the right answer.
  - **Automation**: how much you can let it run, that is how much you still review or verify before accepting. You can have high autonomy (agents often one-shot the task) but low automation because you don't trust it yet; autonomy has to come first.
  - **Quality**: how good the product is for users (user analytics, test quality, test coverage).
  - The path: improve autonomy, then automation, "all while keeping quality constant" (04:23).
- Knox first gave the two definitions the other way round and corrected himself on stage (03:25) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).

### The payoff is quality, not speed

- Most people see factories as a way to ship faster and accept "a little bit of [slop]" for more features; Knox calls that "a very short-term phenomenon" ([04:33](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=273s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- Velocity does go up, but with a factory "the idea of a backlog kind of goes away", so the spare capacity goes to bug fixes, test-quality improvements, architectural refactors and explorations. Tessl's view: quality is held constant (or dips slightly) in the transition, and "the ultimate payoff is you should see better quality" (04:59–05:32) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- It also changes collaboration: people in non-technical roles can contribute ideas more easily while engineers build the system everyone uses to ship, "a more dynamic and inclusive development experience" (05:32–06:13) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).

### Harness engineering: three loops

- Harness engineering is "the core discipline" for reaching a factory; "as a sign of how fast terms evolve, it's also been started to be called loop engineering over the last couple weeks". Where the factory builds the product, harness engineering builds "the loops that automate and improve the quality of your factory" ([06:13](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=373s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Loop Engineering]].
- Slide "The three loops of harness engineering: Two loops run on code; a third improves the loops themselves" (06:52) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]):
  - **Inner loop** (edit · run · check): the coding agent working before it opens a PR. Fast, cheap, run all the time. Slide: "The agent and its customisation points — skills, hooks, MCP." In speech, improvements here "drive better autonomy" by catching and correcting the agent without a human.
  - **Outer loop** (test · lint · review), entered at "open PR": more expensive, exhaustive checks run once when the PR goes up, encoding what a human would otherwise verify; examples are agentic QA and mutation testing to check the test suite; the agent then iterates on the results (07:23–07:57). Slide: "The environment agents build in — tests, linting, architecture, code review. The change churns against the outer loop until it merges."
  - **Meta loop** ("Factory harness"), which "drives quality": it sits outside the development process, observes coding agent logs, PRs, the issue tracker and user feedback, finds mistakes that reached users or that a human had to correct, and feeds fixes back into the inner and outer loops so the mistake is not made again. Investing in the meta loop is how you raise how "AI native" you are (07:57–08:29). Slide: "Observability over output. Reads logs and PR feedback, then ships improvements back into the inner and outer loops."
- The slide labels the inner loop "drives automation" and the outer loop "drives autonomy", the reverse of what Knox says for the inner loop (see Open Questions) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Inner Loop and Outer Loop]], [[Feedback Loops]].

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-06-52.jpg]]

### Why harness engineering is hard

- "Raw unassisted harness engineering is hard" for reasons that "come down to human psychology" ([09:08](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=548s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]):
  - **It changes fast.** Teams "basically become an AI researcher just to try and keep up"; best practices go out of date within weeks "and actually at some point they become anti-patterns". Plan up front how you will make time to keep up.
  - **It is unplanned work** (the most durable reason, in his view). You cannot anticipate whether or how agents will fail or how long a fix takes, and that work competes with shipping: skip it and you are stuck in a local maximum where the agent never improves; do it and you miss the feature deadline, "and so no one ever does it" (09:45–10:43).
  - **The signals are hidden** in local coding agent logs, on someone's machine or in someone's head; you have to move workflows onto surfaces where everything is saved and available for later optimization (10:43).

### Three layers to build

- In order, by Tessl's view; Knox says the names are not standard terms ([11:13](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=673s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- **Layer 1, the control plane**: make agent touch points legible. At Tessl all work starts as an issue in the tracker, goes to a headless agent in a sandbox, the agent opens a PR, and engineers engage through PR comments; manual correction remains, but every touch point is recorded so tools can mine it. The usual three pieces: issue tracking that kicks off agent work, a review surface (GitHub PR review is the easiest) and a way to standardize and distribute workflows and playbooks, typically a skills registry or a shared GitHub repo of skills (11:33–12:47) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Agent Skills]].
- **Layer 2, making the stack agent-ready** ("agent IT", "a massive grab bag"): like moving a project with lots of local config onto someone else's machine and discovering dependencies were not isolated. Agents need CLI and API access, a way to click through the product, workflows written down in the "company brain", access to internal services (governance, API access), production logs (with its own compliance questions) and an environment to execute code. "I promise it's worse than you think"; it is the most unplannable layer, best done as a one- or two-week push, and the rest is company specific: you learn it by trying to get agents to put code up without you intervening (12:47–14:12) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Agent Readiness]].
- **Layer 3, improvement loops**, "where you'll end up spending most of your time", mostly components of the meta loop: repo maintenance that sweeps the codebase daily, nightly or weekly; playbooks for common development practices ("how to add a feature to your CLI"); a way to identify repeated tasks and automate them quickly, "because otherwise people won't do it"; and something that reviews output quality regularly and brings learnings back, for example updating the CLI-feature skill after seeing an agent mistake (14:23–15:16) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Gardening Loops]], [[Self-Improvement Loop]].

### How Tessl helps (product pitch)

- Slide "Reach the cutting edge — reliably and sustainably": batteries included ("A harness engineering agent that's always up to date with the latest best practice"), modular and open ("Factory building blocks on open standards — artifacts that you control"), automated improvements ("Background optimisation discovered from your own tickets and feedback") and incremental adoption, so that six months later you are "like 40% there to a software factory" without having stopped shipping (15:40–16:38) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).
- Control plane: a skills registry to publish and version workflows and automations with built-in governance (security reviews, quality reviews, controls on who can publish and update what); connectors from issue trackers to GitHub (currently Linear to a GitHub workflow); and code-review tools for agentic review standards and targeted checks. The demo shows a registry workflow scanned for security, quality and "how much it actually improves the agent's output" (16:38–17:37) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Code Review Agents]].
- **Tessl Agent** creates and maintains improvement loops: it mines PRs and issues for repeated work ("every week you do a hunt for flaky tests"), turns it into a skill and puts it in automation on a GitHub Action, one workflow at a time; it ships out-of-the-box weekly maintenance scans (architecture quality, code duplication, test-suite quality, security vulnerabilities) installable in one click (17:38–18:47) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). The demo (slide "Set up your improvement loops": discover the work, maintenance agents, code review feedback, `tessl launch skill`) writes preference files under `.tessl/memory/preferences/` (agents, plugins, source control and CI, issue tracking) and a goals file, here "spend less time on code review", with the bottleneck "agents violating visual design guidelines", then suggests `/find-optimizations` or `/plugin-creator` as the next step (18:12–18:24, frames).
- **Tessl Launch** turns any skill into an automated workflow: pick a coding agent (Tessl Agent, or for most coding tasks Codex, Claude Code or Gemini), and Tessl runs it in a sandbox with appropriate permissions, possibly long-running, with GitHub tokens to open a PR and answer review comments. Slide: "Model- & agent-agnostic runs, with observability built in." (18:47–19:37) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]).

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-15-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-12.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-18-24.jpg]]

### Metrics: hill climbing

- Slide "Hill climbing: Track these four — and always prioritise your current bottleneck": **manual takeovers** ("PRs that require a human to take over", drive down), **human PR comments** ("Comments a person still has to leave", drive down), **auto-initiated PRs** ("PRs the factory opens on its own", drive up, a sign of more automation) and **quality signals** ("Hold constant first — then drive up over time") ([19:39](https://www.youtube.com/watch?v=X6l4lpA0_NY&t=1179s)) ([[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox/00-20-04.jpg]]

## Entities

- [[Dru Knox]] (speaker), [[Tessl]] (his company). [[Patrick Debois]], also at Tessl, describes the internal factory in a later talk ([[2026-12-14 Multiplayer Software Factories]]).
- Passing mentions: Linear, GitHub (PR review, GitHub Actions), Codex, Claude Code, Gemini, Microsoft (session sponsor on the slides).

## Concepts

- [[Software Factory]], [[Harness Engineering]], [[Loop Engineering]], [[Inner Loop and Outer Loop]], [[Feedback Loops]], [[Guides and Sensors]], [[Agent Readiness]], [[Agent Skills]], [[Gardening Loops]], [[Self-Improvement Loop]], [[Code Review Agents]], [[Factory Metrics]].

## Notable Quotes

- "Everyone on your team effectively becomes internal tool builders, and then you're building a system that produces your product." (02:38)
- "You can have high autonomy in the sense that agents frequently are one-shotting the problems you're giving them, but low automation because you don't trust it yet." (03:25)
- "With a software factory, the idea of a backlog kind of goes away." (04:59)
- "The ultimate payoff is you should see better quality in the code that you're producing." (05:32)
- "Harness engineering is fundamentally unplanned work." (09:45)
- "I promise it's worse than you think." (13:15, on making a stack agent-ready)

## Transcript Corrections

- 00:14 "Drew Knox" → "Dru Knox" (slide, description)
- 00:14 onward "Tesselo", "Tessell", "Tessel", "Tesla" → "Tessl" (slide, description, VOCABULARY.md); "at Tesla we believe" (05:32), "as far as Tesla is concerned" (11:33) and "at Tesla, we have" (11:33) all refer to Tessl.
- 04:33 "a little bit of sloth" → "a little bit of [slop]". Inference: context (shipping more features at some cost in quality).
- 14:23 "inner outer metal loop", "your metal loop" → "meta loop" (slide "Meta loop", context)
- 17:06 "linear" → "Linear" (the issue tracker; VOCABULARY.md)
- 17:38 "Tesla Agent" → "Tessl Agent" (description, chapter title)
- 18:47 "Tesla Launch" → "Tessl Launch" (description, chapter title; slide `tessl launch skill`)
- 18:47 "Cloud Code" → "Claude Code" (VOCABULARY.md)

## Open Questions

- Which loop drives autonomy and which automation? In speech the inner loop drives autonomy (correcting the agent without human intervention) and the outer loop takes over human verification, which in his definitions is automation (06:52–07:57); the slide says the inner loop "drives automation" and the outer loop "drives autonomy" (06:52). He also flipped the two pillar definitions once and corrected himself (03:25). Kept both; the speech follows his own definitions more closely.
- "Also called loop engineering": Knox treats loop engineering as a new name for harness engineering, while this wiki's [[Loop Engineering]] (from the [[AI Engineering Disciplines]] deck) is a separate discipline about the agent's own cycle and stop rules ([[2026-11-03 AI Engineering Disciplines Deck]]). See [[Harness Engineering#Open Questions]].
- Speed or quality? Knox argues quality is the lasting payoff and speed short-term; [[Armin Ronacher]]'s atelier argues the same direction ([[2026-11-22 Build the Workshop Before the Software Factory]]), while most throughput figures on [[Factory Metrics]] measure speed. Not a direct conflict.
- The slides date the talk 2 Jul 2026 (World's Fair) though it was posted on 6 Oct 2026; product details (Linear-only connector, "more connectors coming soon") are as of July.
- No numbers back the quality payoff or the "40% there in six months" example; both are claims.
