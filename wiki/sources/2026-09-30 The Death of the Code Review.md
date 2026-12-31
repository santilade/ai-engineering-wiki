---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-01-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-01-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-02-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-02-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-04-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-05-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-08-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-09-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-10-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-15-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-16-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-16-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-19-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-20-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-21-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-23-06.jpg]]"]
related: ["[[Laurie Voss]]", "[[Arize AI]]", "[[Code Review Agents]]", "[[Agent Benchmarks]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Theory of Constraints]]", "[[Factory Metrics]]", "[[Prompt Injection]]", "[[Agent Verification]]", "[[Evaluation Engineering]]", "[[Loop Engineering]]", "[[AI Slop]]", "[[Graph Engineering]]", "[[Cognition]]", "[[METR]]", "[[Cursor]]", "[[OpenAI]]", "[[Codex]]", "[[Anthropic]]", "[[Dex Horthy]]", "[[Andrej Karpathy]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[Answerability]]", "[[Peter Steinberger]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[2026-10-05 From Vibes to Production]]", "[[Verifier's Law]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[Bun]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, code-review, evals]
aliases: [The Death of the Code Review, Death of the Code Review, Death of the Code Review Talk]
---

A 25-minute talk by [[Laurie Voss]] (head of developer relations at [[Arize AI]], co-founder of npm, Inc.) at the AI Engineer World's Fair 2026 (Leadership track "AI Architects: Tokenmaxxing", 1 Jul 2026 on the slides; posted 30 Sep 2026). It reviews what the industry does about the review bottleneck: reviewing harder fails (the Cisco study), passing tests is not mergeability (METR, [[Cognition]]'s FrontierCode), automated reviewers work in production but are trained on human acceptance and can be fooled, and the projects that took humans out of the loop (Carlini's C compiler, Bun's Zig-to-Rust port, [[OpenAI]]'s zero-human-code product) moved review into a human-built system rather than deleting it. His conclusion: code review is being rebuilt as an engineered system, production is the last reviewer, and the practical step is to stop reviewing PRs and build a review harness ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). Video: https://www.youtube.com/watch?v=_mi3alkqy4s

This is the earlier of Voss's two ingested talks; his AI Engineer New York talk ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]) reuses its opening numbers (741%, Cisco, Dex Horthy) and points back to it. Most numbers are spoken without on-screen citations; the wiki relays them as stated.

## Key Points

### The bottleneck by the numbers

- Three economists tracked more than 100,000 GitHub developers against telemetry showing when each started using AI: developers who turned on autonomous agents wrote +741% lines of code but shipped only +30% more software. "Coding 8x faster to ship 1.3x faster is a gigantic waste of effort"; the study's authors are "blunt that review was the bottleneck", because the route to production still runs through human steps (01:37–02:18, slides) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Theory of Constraints]] and [[Factory Metrics]].
- "The cost of producing plausible code has collapsed. The cost of knowing whether to trust it has not." Trust is still expensive, "especially if you have sensitive code with a blast radius" (02:18, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- "Generation is no longer the bottleneck": Stripe, in Anthropic's launch materials for Fable, reported migrating a 50-million-line Ruby codebase in a single day, work estimated at over two months for a team; Bun (Inference: "now part of [Anthropic]", the name is cut off in the captions) migrated over a million lines of Zig to Rust in six days. Developers merge agent-built apps "feeling guilty" about unread diffs (02:42–03:22) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-01-58.jpg]]

### Why "review harder" fails

- Assigning people to review all day burns them out fast, and the numbers say it can't work: the best study (Cisco, about two decades ago; 10 months, 2,500 reviews, 3.2 million lines) found reviewers stop finding defects effectively past 400 lines in one sitting, and effectiveness "falls off a cliff" past 450 lines an hour (03:22–03:53) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- At that pace a 10,000-line agent PR takes three to four working days of real human review: one PR from one agent, when 10,000 lines is "an expectable number" and a developer can run a dozen agents at once ("although I tend to be suspicious of the people who do") (04:16, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-04-16.jpg]]

### Stop reading the code? Loops and OpenAI

- [[Peter Steinberger]] (creator of OpenClaw) says you should not prompt coding agents but design the loops that prompt them; [[Andrej Karpathy]] makes the same argument for taking yourself out of the loop because the human holds the system back (04:53) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Loop Engineering]].
- [[OpenAI]] (February 2026) built an internal product with "no manually written code": an empty repository, about a million lines and about 1,500 merged PRs five months later, three engineers; even the scaffolding for agents reviewing agents was agent-written. "Humans may review pull requests, but aren't required to"; review effort is pushed "agent to agent" (05:12–05:39, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[2026-02-11 OpenAI Harness Engineering]].
- Voss's reading: OpenAI did not say what the product does and did not release it as open source with "this is how you should do it", which "suggests to me that there are still holes in that strategy". The bet is that loop design substitutes for inspection, and that depends entirely on "what the loop can see" (05:39–06:40) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-05-12.jpg]]

### Passing tests is not mergeable

- [[METR]] (March 2026) tested the industry's proxy, passing tests, directly: four active maintainers of the open-source projects SWE-bench draws from reviewed PRs that had already passed SWE-bench; they would merge them only about half the time. The failures were code quality and changes that quietly broke other code, things external to the test suite. METR's caveat (agents got no chance to iterate on feedback) does not matter here, since iterating on maintainer feedback puts a human back in the loop (06:42–08:01) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- [[Cognition]]'s FrontierCode (launched June 2026) asks the maintainer's question, "would you merge this?": more than 20 maintainers built 150 tasks from their own repositories, each over 40 hours of expert work, graded on behavioural correctness, regression safety, scope discipline, test quality and maintainability, "a human review rubric made machine checkable" (08:01–08:16, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Agent Benchmarks]].
- Fable 5 ("before it got pulled and then unpulled") scores 88% on SWE-bench Pro but only 29% on the hardest slice of FrontierCode, 51 points lower for the same model on the same job; GPT-5.5 scores under 6% on the same set. "The strongest models we have are nowhere near passing human review reliably" (08:16–09:11) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-08-16.jpg]]

### Mergeability as the next training signal

- Nobody has written down what "mergeable" means yet. Sarah Guo (AI investor) wrote that solving a benchmark of genuine mergeability will be a critical turning point for coding models: models got good at code fast because a compiler and a test suite are free verifiers, and "anything cheap to verify gets beaten, gets trained on" (09:11–09:36, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- So a mergeability benchmark would not only measure; it would immediately become a training signal. The moment someone has reliable tests for maintainability, scope discipline and regression safety, the big models will be trained on them: "Whoever writes the definition of good writes next year's models" (10:08, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Evaluation Engineering]].
- Prior art: OpenAI's CriticGPT (2024) caught bugs in model-written code; humans working with it beat both the model alone and humans alone, and the review signal it created is now built into the models. Mergeability standards are still in the future: there is no rubric that captures everything a human weighs when deciding to merge (10:08–11:05) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-09-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-10-08.jpg]]

### Automated review in production

- GitHub Copilot's reviewer has done 60 million reviews and accounts for more than one in five code reviews on GitHub: machine review is "the mainstream default" on the largest code host (11:06) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- [[Cursor]] published its reviewer's architecture. Version one ran eight review passes over each diff and shuffled the reviewers' order, because order changed the outcome; the point was filtering false positives, since a reviewer that flags good code "is going to get ignored". A Peking University team found the same idea independently: several passes, keep what they agree on, up to 44% better review quality. "The multipass trick keeps getting rediscovered because false positives are the thing that kill a reviewer" (11:35–12:30) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Code Review Agents]].
- Cursor's rebuild is agentic: the model reasons over the diff, calls tools and decides where to dig. They had to tell it to be suspicious: it tended to say "that looks good to me, so ship it", like a human would, so it is told not to trust the code by default and to assume something is wrong (12:30–13:16) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- Review is fusing with repair: Cursor's reviewer spawns a fix agent from its findings and hands back a diff to approve (another human in the loop); next, Cursor wants the reviewer to run the code to prove its bug report is real (13:16–13:51) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- A crowded field: CodeRabbit, the largest dedicated reviewer, has reviewed over 13 million PRs; Greptile builds a graph of the whole repository so the reviewer sees how a change lands in distant code; Graphite builds its evaluation set from which of its suggestions developers accept or reject (13:51) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- All of them define success the same way: does a human accept the answer. Cursor calls it the resolution rate and drove it from 52% to over 70%. The reviewers are trained on human accept judgments every day at scale, "a preview of what the models are going to do". Status quo: generate automatically, review automatically, "but humans still need to review the reviews" (14:16–14:45) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

### Taking the human out: two experiments

- [[Anthropic]]'s Nicholas Carlini (February 2026) had 16 agents build a C compiler in Rust from scratch that compiled the Linux kernel, across about 2,000 sessions with no human in the loop. But "there was still a human on the loop": the test harness and feedback systems that checked the code were written by a human. Carlini's own warning: it is easy to watch the tests pass and assume the job is done, and it rarely is (15:00–16:00, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Human-in-the-Loop]] and [[Agent Verification]].
- Bun ported its runtime from Zig to Rust, about a million lines by agents in six days; "A million lines of rust. Nobody read the diff." The gate was the existing test suite, 99.8% of which passed. The final PR deleting all the Zig code was flagged by another bot as AI slop (16:00–16:40, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[AI Slop]].
- "Thirteen thousand assertions nobody checked": the port has 13,044 `unsafe` blocks against 73 in a comparable hand-written project (spoken as "about 74"), three orders of magnitude more. An unsafe block is where the author asserts rather than proves that memory is handled correctly; tests certify behaviour at the public interface and cannot certify assertions they were never designed to look for (16:40–17:30, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-15-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-16-40.jpg]]

### OpenAI moved review, it did not delete it

- [[Codex]] reviews its own changes, then calls more agents to review those reviews, in a loop until every agent reviewer is satisfied. OpenAI made the app bootable per change so Codex can run a copy, look at the UI and check the bug is fixed, and exposed the whole logging stack to the agent. Their writeup echoes the Cisco lesson: when something failed, the fix was almost never "try harder" (17:30–17:56) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- For a while the team spent every Friday cleaning up AI slop by hand; that did not scale, so they trained agents to find and remove it. Lesson: "review didn't disappear... it got rebuilt as a system, and that system is built by humans" (18:00–18:45) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

### "Please, please read the code"

- [[Dex Horthy]] spent six months telling people not to review the code (famously at the previous year's AI Engineer conference); in March 2026, on stage, he took it back: "We tried not reading the code for like six months. It did not end well." They had to rip out and replace large parts of the system. "That is not a benchmark. That is somebody who ran this experiment for real" (18:45–19:25, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- Sarah Guo's explanation: passing the tests never told you the change was the right one, that a module exists because three external users rely on it, or that "there's this cron job that nobody will admit to writing" that depends on it. There is context outside the test suite that tests can't find (19:30) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-19-00.jpg]]

### Where the human checkpoint survives

- The human checkpoint keeps moving but survives in predictable places: where correctness isn't cheaply checkable, where the blast radius is large (security-conscious environments give "an immediate no" to dropping human review), and wherever someone has to put their name on the result (19:55–20:21) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Sampled Review]].
- The human role moves up the stack, possibly several levels, from inspecting code to designing and tuning the systems that inspect code and designing the definition of good (20:21–20:34) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

### Who reviews the reviewers?

- "Someone still has to review the reviewers", and the answer is humans. [[Anthropic]]'s automated security reviewer says in its README: "this action is not hardened against prompt injection attacks and should only be used to review trusted PRs". So the reviewer "can be talked out of its findings by the very thing that it is reviewing" (20:34–21:06, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Prompt Injection]].
- A March 2026 study: vulnerable code dressed up in an innocent commit message fooled an autonomous review agent in 88% of attempts, and a human reviewer in 35%. "You don't just lose a reviewer, you lose the thing that was hard to fool." Automated reviewers fall for confidently framed bad code, which is exactly what agents are good at producing (21:06–21:33, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- The field does not agree on how to grade the graders: benchmark scaffolds have been caught leaking answers, and researchers disagree on how to measure review quality at all (21:33–22:00) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-20-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-21-06.jpg]]

### Production, and what to do today

- Production is the reviewer you can't automate and can't skip: once pre-merge review is all machines, watching what the code actually does is "the last reviewer standing". After shipping, the trajectory (what the system did step by step against the real world) matters more than test results; for automatically reviewed code, production review systems become indispensable (22:04–22:44) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Evaluation Engineering]].
- Code review isn't dead but is being rebuilt as an engineered system; humans move from the engine (reading code line by line) to its pilots, "probably the right trade". Every layer (benchmark, classifier, rubric, test suite, eval) is itself unreviewed (Inference: "unreed" in the captions) until somebody makes it their job. "The teams that win will be the ones who can trust what they shipped", with evidence (22:44–23:29, slide) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]).
- Practical advice: stop reviewing PRs, "the wrong level of abstraction for 2026". Put your time into a reliable review harness: codify your definitions of good, company context and domain knowledge, then crank up the agents. Concentrating effort higher up the stack of reviewers, rules and evals goes "much faster than one-third faster" (23:29–24:08) ([[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]). See [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau/00-23-06.jpg]]

## Entities

- [[Laurie Voss]]: speaker; head of developer relations at Arize AI, co-founder of npm, Inc.
- [[Arize AI]]: the speaker's company; production observability as the last reviewer (he declines to pitch it).
- [[METR]]: maintainers would merge about half of SWE-bench-passing PRs.
- [[Cognition]]: FrontierCode, the "would you merge this?" benchmark.
- [[Cursor]]: published reviewer architecture, multi-pass, suspicion by default, fix agents, resolution rate.
- [[OpenAI]] and [[Codex]]: the zero-human-code product; review moved into an agent loop.
- [[Anthropic]]: Carlini's C compiler; the security reviewer's prompt-injection caveat.
- [[Dex Horthy]]: "Please, please read the code".
- [[Andrej Karpathy]]: cited for taking yourself out of the loop.
- Passing mentions: swyx, Notion, Stripe, Fable, Bun, Peter Steinberger, OpenClaw, Sarah Guo, CriticGPT, GitHub Copilot, Peking University, CodeRabbit, Greptile, Graphite, Nicholas Carlini, Cisco.

## Concepts

- [[Code Review Agents]]: multi-pass review against false positives, default suspicion, review fusing with repair, acceptance as the shared metric.
- [[Agent Benchmarks]]: tests-pass vs would-merge (METR, FrontierCode 88% vs 29%); mergeability as a future training signal.
- [[Human-in-the-Loop]]: in the loop vs on the loop; where the human checkpoint survives; humans move up the stack.
- [[Sampled Review]]: review kept for what is not cheaply checkable, high blast radius, or needs a name on it.
- [[Theory of Constraints]] and [[Factory Metrics]]: +741% code vs +30% shipped; the Cisco review limits.
- [[Prompt Injection]]: automated reviewers fooled 88% vs humans 35%.
- [[Agent Verification]]: tests certify the public interface, not 13,044 unsafe blocks or unseen context.
- [[Evaluation Engineering]]: the definition of good becomes the training signal; production as the last reviewer; build a review harness.
- [[Loop Engineering]]: designing loops instead of prompting; "what the loop can see".
- [[AI Slop]]: Friday slop cleanups at OpenAI; the Bun deletion PR flagged as slop.
- [[Graph Engineering]]: the Bun port's numbers differ from the wiki's existing account.

## Notable Quotes

- "The cost of producing plausible code has collapsed. The cost of knowing whether to trust it has not." (02:18, slide)
- "Anything cheap to verify gets beaten, gets trained on." (09:36, slide)
- "Whoever writes the definition of good writes next year's models." (10:08, slide)
- "False positives are the thing that kill a reviewer." (12:30)
- "There was still a human on the loop." (15:34, slide)
- "You don't just lose a reviewer, you lose the thing that was hard to fool." (21:06)
- "Stop reviewing PRs. It is the wrong level of abstraction for 2026." (23:29)

## Transcript Corrections

- 00:18 "Lori" → "Laurie" (description)
- 00:18 "Arise AI" → "Arize AI"; 22:04 "a rise" → "Arize" (description, slides, VOCABULARY.md)
- 00:18 "Swix" → "swyx" (VOCABULARY.md)
- 02:42 "Anthropics" → "Anthropic's"; "Zigg" → "Zig" (description)
- 04:53 "Andre Karpathy" → "Andrej Karpathy" (wiki page)
- 06:42 "Meter" → "METR" (description, VOCABULARY.md)
- 06:42, 07:13 "Swebench", "SWEBench is greater", "SweetBench" → "SWE-bench" (description; Inference: "is greater" may be "Verified", which the wiki's other METR source names)
- 08:01 "Devon" → "Devin" (context: Cognition's agent)
- 08:01, 08:16 "frontier code", "Frontierbench" → "FrontierCode" (description)
- 08:16 "Swebench Pro" → "SWE-bench Pro" (description)
- 09:11, 19:25 "Sarah Guo", "Sarah Quo" → "Sarah Guo" (context)
- 10:08 "critic GPT" → "CriticGPT" (context)
- 11:35 "Curser" → "Cursor" (wiki page)
- 12:03 "PKing University" → "Peking University" (context)
- 13:51 "Code Rabbit" → "CodeRabbit"; "Graptile" → "Greptile"; "poll requests" → "pull requests" (VOCABULARY.md, description, context)
- 15:00, 15:34 "Nicholas Carini", "Carini" → "Nicholas Carlini" (description)
- 16:40 "Rush codebase" → "Rust codebase" (context)
- 17:30 "codeex" → "Codex" (wiki page)
- 18:45 "Dexter Horthy" → "Dex Horthy" (slide context, VOCABULARY.md, wiki page)
- 23:06 "unreed" → "unreviewed" (context; Inference)

## Open Questions

- FrontierCode numbers: this talk (July 2026) gives Fable 5 at 88% on SWE-bench Pro vs 29% on FrontierCode's hardest slice; Voss's October talk shows 80% on tests vs 54% when judged by a maintainer, spoken "from 87%" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). Inference: the 29% is the hardest slice and the 54% may be the full set, but neither talk says so.
- Cisco limits: here 400 lines per sitting and 450 lines an hour, so three to four working days for 10,000 lines; the October talk says about a week ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Bun port: about a million lines in six days here; the wiki's research note says about 750,000 lines and 99.8% of tests in eleven days with Claude Code dynamic workflows ([[2026-11-30 Graph Engineering Research]]). The talk's "Bun, which is now part of [?]" leaves the owner unstated.
- "Fable 5 before it got pulled and then unpulled" [?]: no wiki source describes Fable 5 being withdrawn.
- The March 2026 prompt-injection study (88% vs 35%), the Peking University multi-pass study (up to 44%) and Sarah Guo's essay are named without titles; not checked here.
- Stripe's "50 million line Ruby codebase in a single day" is relayed as spoken; no slide.
