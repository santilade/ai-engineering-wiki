---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-01-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-05-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-10-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-12-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-13-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-14-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-19-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-20-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-22-00.jpg]]"]
related: ["[[Bun]]", "[[Claude Code]]", "[[Anthropic]]", "[[Fable]]", "[[Agent Verification]]", "[[Property-Based Testing]]", "[[Factory Metrics]]", "[[Multi-Agent Systems]]", "[[Long-Running Agents]]", "[[AI Slop]]", "[[Capability Overhang]]", "[[Graph Engineering]]", "[[Disposable vs Durable Software]]", "[[Software Factory]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-11-30 Graph Engineering Research]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-verification, testing, multi-agent, coding-agents]
---

A 22-minute keynote by Jarred Sumner, creator of [[Bun]] and now at [[Anthropic]], at the AI Engineer Code Summit (posted 24 November 2026). He merged a multi-million-line, agent-written PR that adds an ahead-of-time (AOT) compiler to Bun, the runtime behind [[Claude Code]]. Over 46 days the compiler went through five designs; the shipped one makes Claude Code start 2.2x faster with 4.4x less memory (Anthropic-reported). His thesis: on a large agent project, how you verify the code decides the approach, and the only tests you can trust are tests that predate the project ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). Video: https://www.youtube.com/watch?v=TvsF67C2F54

## Key Points

### The goal and the first prompt

- The opening prompt (slide, 01:22, 27 Sep): "Build sound types and AoT into bun and webkit. … Give Claude Code Go-like performance and memory usage. Modify WebKit freely to do so. Be ambitious!" Bun runs on JavaScriptCore, WebKit's engine ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Why JavaScript is slow (slide, 02:42): the JIT (47% of CPU time is compiling, measured type-checking Effect with TypeScript 6 in Bun's JIT on a MacBook Pro) and threads (1 of 16 cores runs your JavaScript). A JIT compiles while your code runs; AOT compiles before (03:27) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-01-22.jpg]]

### Testing decides the approach

- "The approach you go with for how to build it is entirely driven by how do you verify that it actually is going to work and not be buggy and that you can trust it" (02:27) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Agent Verification]].
- Why not rewrite Claude Code in Rust, as the team rewrote Bun (Zig → Rust in 11 days, per the slide)? Bun's tests are written in TypeScript and spawn `bun`, so the same tests ran on the Zig and the Rust builds with 0 skipped or deleted. Claude Code's tests import its source, so they would have to be ported too: "as soon as you're rewriting the tests, then you can't really trust the tests anymore" (04:16–04:42). Hence: "What if we just made JavaScript faster?" (`bun compile app.ts`) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Slide "How would you test it?" (07:04): tests are "already there" for the Bun port and for `bun compile`, but "rewrite first" for Claude Code in Rust; the comparison target is Bun in Zig, "harder", or the JIT; fuzzing covers "every parser", is "harder to trust", or covers "any program" ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-04.jpg]]

### Tests that predate the project, and three builds that must agree

- Slide "Tests that predate this project" (07:40): Claude Code 560,000 tests, test262 53,578 tests, WebKit 11,852 tests, Bun 2,188 test files, Node.js 3,656 test files. "We can largely trust that the tests that predate the project work"; `bun test --aot` compiles the tests and the code they test, so any test suite tests the compiler (07:48) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- "Any JavaScript program is a test" (08:16): run it with the JIT (`bun run`), AOT-compiled, and AOT with types removed; "the output has to be the same". CI runs 18,454 such programs on every pull request ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Types are predictions: TypeScript types need not be correct, so the compiler treats them "as predictions instead of trusting them"; "types only affect performance" (06:22–06:42) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Fuzzing (08:40): "Our own fuzzers find most of the bugs": 352 generators, 49 million programs in 5 days (named generators include `arrays-shifted-during-gc` and `closures-tested-before-escape`), plus Fuzzilli, Google's fuzzer for JavaScript engines, extended to TypeScript types. "It's also important to check that the tests actually catch things because it's really easy to fool yourself that it's finding bugs when it's not" (17:44) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Property-Based Testing]].
- "None of these tests for the most part are things that are made up … they predated the project so that way we know that the agent couldn't have messed with it" (17:19) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-07-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-16.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-08-40.jpg]]

### Scale and three modes of working

- Slide (08:54): in 46 days, +14,742,060 and −10,160,904 lines; 1.1 million lines are compiler, "most of the rest is tests". Another slide (01:48) counts 28,547 agents, one dot per agent and one color per compiler ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Three modes (10:04): **large structured batches** (write a lot of code at once, "1 build": "you don't want to run builds … otherwise you're going to spend all your time compiling"); **long-running continuous work** (many individual agents, many builds); **keeping track** (the same scorecard every hour) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- "Writing a compiler in one night" (12:22, third compiler): design docs → review the design docs → 140 agents, one file each → adversarial review, about 400,000 lines; then get it to build and run: Bun builds → `console.log(1 + 2)` prints 3 → Claude Code runs ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-10-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-12-22.jpg]]

### Five designs, and why four were deleted

- Slide "Why we deleted them" (14:28): (1) bytecode, "1 GB, and types didn't help" (Claude Code at 1,036 MB, was 330 MB; 2% less CPU; "it wasn't much faster than the JIT"); (2) own type inference, "wrong in a day"; (3) the type checker, "fast, but slop" (2.2x faster startup, 3.4x less memory); (4) whole-program analysis, "slow to compile" (2.3x, 4.2x); (5) "one walk", "still here" ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Tests passed, but the third design was slop: any object that accessed a property called `archive` was assumed to use the `Bun.Archive` API, because it did "a text search over property names"; Claude deleted 127,553 lines. Planning also produced design-doc sprawl: "About 7,600 [markdown files] if I stick to the plan" ("1500 markdown files is insane slop") (11:22–11:54) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[AI Slop]].
- Build time drifted: Claude Code's public build took 283 s on 19 Oct, 33 s on 25 Oct, then 54–55 s by 1 Nov, when "this used to take 20s". The agent's own answer on the slide: "I let it happen: nothing ever failed when the build got slower" (13:04–13:30). He also asked "is the design actually any different, or did we just write a crap ton of code for no reason?" when a rewrite made it bigger (900,000 lines). The fifth design builds in under 20 seconds (14:13) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Self-assessment is unreliable: Claude "will try to size up everything to judge whether or not it's worth working on, but it's really easy to convince yourself that your measurements are good when they're not" (13:30). Slide "Trying lots of ideas" (15:20): 551 worked, 1,364 didn't help, 3,277 rejected before being built; he thinks many rejections should be retried (14:44) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-11-46.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-13-30.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-14-28.jpg]]

### From dynamic workflows to long-lived subagents

- Slide (16:08): with Opus 4.5 to 4.8 he used Claude Code **dynamic workflows** (research → plan → write → review → benchmark, "a new agent every step"); with Opus 5.5 and [[Fable]] 5.2 he uses **subagents**, "one agent per idea, for days". Long-lived subagents "keep all the context of the relevant code … in the context window", which is "less wasteful", except in the initial all-at-once writing batch (15:22) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Long-Running Agents]] and [[Graph Engineering]].
- The compiler emits a direct field access when it can prove a value's type is monomorphic, otherwise a check (16:10); slide counts in TypeScript 6: known type 12,160, maybe 10,568, unknown 33,554 property accesses ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-08.jpg]]

### Hourly scorecard and results (Anthropic-reported)

- An agent posted an hourly scorecard to Slack, "same rows, same order, every hour", with the previous and current values side by side (16:52). Final slide values, `bun compile` vs JIT: Claude Code startup 194 vs 430 ms, CPU 633 vs 1,815 ms, memory 36 vs 158 MB; OpenClaw startup 2.75 vs 6.66 s; OpenCode first frame 434 vs 649 ms; TypeScript 4.2 vs 14.5 s ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Factory Metrics]].
- Claude Code starts 2.2x faster and uses 4.4x less memory (2.9x less CPU time, 4.2x fewer instructions) (05:18). Single-threaded TypeScript 6 compiled with `bun compile` (4.2 s) beats single-threaded TypeScript 7, the hand-written Go port (4.8 s), though not the multi-threaded Go build (2.4 s) (05:40) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Command-line tools up to about 2x faster than Bun's JIT (Prettier on one file 2.6x), but UglifyJS is 2.8x slower, because code that leans on `eval` or `new Function` falls back to the interpreter (18:07). JetStream 3: 1.6x faster than the JIT, 52 of 62 benchmarks faster (446 vs 279 for Bun's JIT and 203 for Node.js) (20:24). Limitation: `Object.prototype` can't be modified, which blocks prototype-pollution attacks and helps performance (18:56) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Self-hosting loop: Claude Code builds `bun compile`, and runs as a build compiled by it (20:49) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-05-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-16-52.jpg]]

### What the human does all day

- Slide (19:18): about 5,500 messages in 46 days; the most frequent were "continue" (34x), "hows" (32x), "commit" (9x), "sounds good" (9x) and "laptop died please resume" (3x) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]).
- Concretely: leading questions ("why are we doing this?", "can we do this?", "what's taking so long?"), because the agent "talks itself into making up rules" and "tends to underestimate what it can do". A sample prompt (20:02): "I don't think you're being nearly ambitious enough … you're not believing in yourself enough, Claude." Without ambition "the models will start having 0.1% improvements instead of 10% improvements" (21:41) ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Capability Overhang]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-19-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-20-02.jpg]]

### Lessons

- Slide (22:00), "Large, open-ended projects with Claude": design for testability first; test your tests; what you don't measure regresses; tests don't catch bad design; rewrite instead of refactor ("easier for large projects like this that haven't shipped yet"); be ambitious ([[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]). See [[Disposable vs Durable Software]].

![[raw/assets/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s/00-22-00.jpg]]

## Entities

- [[Bun]]: the runtime; `bun compile` is the AOT compiler.
- [[Claude Code]]: both the workload being sped up and the tool doing the work.
- [[Anthropic]]: Sumner's employer; Bun is now part of Anthropic.
- [[Fable]]: Fable 5.2 named with Opus 5.5 for the long-lived subagent phase.
- Jarred Sumner: no page of his own (single source); see [[Bun]].
- Plain mentions: WebKit and JavaScriptCore, Node.js and V8, test262, Fuzzilli, JetStream 3, TypeScript 7 (Go port), OpenClaw, OpenCode, Prettier, UglifyJS, Slack.

## Concepts

- [[Agent Verification]] (tests that predate the project; three builds that must agree), [[Property-Based Testing]] (fuzzing generators), [[Factory Metrics]] (hourly scorecard), [[Multi-Agent Systems]] (140 agents per batch), [[Long-Running Agents]] (subagents for days), [[Graph Engineering]] (dynamic workflows), [[AI Slop]], [[Capability Overhang]], [[Disposable vs Durable Software]] (rewrite over refactor), [[Software Factory]].

## Notable Quotes

- "As soon as you're rewriting the tests, then you can't really trust the tests anymore" (04:42).
- "We can largely trust that the tests that predate the project work" (07:04).
- "It's really easy to fool yourself that it's finding bugs when it's not finding bugs" (17:44).
- "If you're not actively re-measuring, then it's going to get worse" (21:05).
- "It's easier for large projects like this that haven't shipped yet to rewrite than it is to refactor" (21:05).

## Transcript Corrections

- 00:01 "Jared" → "Jarred" (slide, title)
- 00:01 and throughout "Cloud code" → "Claude Code" (slide, VOCABULARY.md)
- 07:31 "test 262" → "test262" (slide)
- 07:31 "Cloudflare Codes tests" → "Claude Code's tests" (slide "Tests that predate this project" lists Claude Code first)
- 10:56 "Bun Check" → "`bun check`" (slide)
- 12:51 "the code was not slow" → "the code was not slop" (Inference: context; the slide contrasts compiler 3 "Fast, but slop" with compiler 4 "Slow to compile")
- 17:36 "V8 Zilly" → "Fuzzilli" (slide "Plus Fuzzilli, Google's fuzzer for JavaScript engines")
- 18:07 "uglify JS" → "UglifyJS" (slide)
- 20:24 "JetStream three" → "JetStream 3" (slide)

## Open Questions

- All performance numbers are Anthropic-reported on its own builds (Linux x64 or MacBook Pro, per slide footnotes); the AOT compiler was dogfooded internally and "shipping next week" at the time of the talk.
- Bun's Zig-to-Rust port took 11 days per Sumner's slide, which matches the research note's "eleven days" ([[2026-11-30 Graph Engineering Research]]) and not [[Laurie Voss]]'s "six days" ([[2026-09-30 The Death of the Code Review]]). See [[Graph Engineering#Open Questions]].
- Sumner moved from dynamic workflows (a new agent every step) to long-lived subagents with newer models; the wiki's earlier accounts present dynamic workflows as the state of the art for large ports ([[2026-11-30 Graph Engineering Research]]). Inference: the shift is model-dependent (Opus 5.5, Fable 5.2), not a verdict on workflows in general.
- "Tests don't catch bad design": design 3 passed the inherited suites and was still slop. Who caught it was Sumner reading code; the talk gives no automated check for design quality.
