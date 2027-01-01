---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]", "[[raw/software-factories/web/horthy-why-software-factories-fail]]", "[[raw/software-factories/web/aie-why-software-factories-fail-talk]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-01-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-04-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-07-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-09-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-11-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-12-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-12-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-13-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-13-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-15-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-17-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-18-32.jpg]]"]
related: ["[[Dex Horthy]]", "[[HumanLayer]]", "[[StrongDM]]", "[[Dark Factory]]", "[[Software Factory]]", "[[Harness Engineering]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[AI Slop]]", "[[Agent Benchmarks]]", "[[Reward Hacking]]", "[[LLM-as-Judge]]", "[[Code Review Agents]]", "[[Tool Engineering]]", "[[Tracer Bullets]]", "[[Spec-Driven Development]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Bitter Lesson]]", "[[Context Compaction]]", "[[Forward Pressure and Back Pressure]]", "[[12-Factor Factories]]", "[[SlopCodeBench]]", "[[Claude Code]]", "[[Anthropic]]", "[[OpenAI]]", "[[Codex]]", "[[Cognition]]", "[[Simon Willison]]", "[[Matt Pocock]]", "[[Addy Osmani]]", "[[Stripe Minions]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[2026-08-12 show-me Skill Post]]", "[[Factory Metrics]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[Theory of Constraints]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]"]
supersedes: []
superseded_by: []
tags: [software-factories, essay, talk, dark-factory, code-review, benchmarks, reinforcement-learning, ai-slop]
aliases: [2026-12-06 Why Software Factories Fail, Why Software Factories Fail, Harness Engineering Is Not Enough, WSFF, Why Software Factories Fail Essay, "Harness Engineering is not Enough: Why Software Factories Fail"]
---

A 19-minute keynote by [[Dex Horthy]] (co-founder and CEO of [[HumanLayer]]) at AI Engineer World's Fair 2026, published 23 Jul 2026, with its companion essay "Why Software Factories Fail, or: harness engineering is not enough". The claim: the lights-off factory does not work, because coding models are trained on rewards that give no penalty for bad design, and no amount of harness or loop work repairs that; the answer for now is to keep human code review and to make it cheap with planning before the build ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). Video: https://www.youtube.com/watch?v=Ib5GBkD555M

## Summary

- Three raw files, one page. The video capture (auto-captions, 33 frames) is the talk itself; the essay is the written form, raw markdown from the HumanLayer repository without its images; the third file is the conference site's written version of the talk, written by the site, not the speaker ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]; [[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Date: the video was published 23 Jul 2026; the frames say "AI Engineer World's Fair, presented by Microsoft", lower third "Dex Horthy / Co-founder and CEO / humanlayer"; slides are at hlyr.dev/aiewf26-slides (18:54) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The first slide is a tweet dated 7 Jun 2026 (01:02), so the talk is from June or July 2026. This settles the old page's inference ("about July 2026", from an edit note citing a Hacker News thread of "July 23"), and the page is now named after the video, not the ingest date.
- The talk is a shorter form of the essay: the video skips the Ramp/Stripe/WorkOS/Brex list, the 40% one-shot estimate, the four-phase detail and the PR-rework section ("We'll skip this part", 16:50), which the essay keeps ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The author declares a bias: they run a company that builds tools for human and agent collaboration ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The essay and talk are aimed at people who solve hard problems in complex codebases, not at vibe coding (slide "this is not about vibe coding: hard problems in complex codebases", 08:06). The author still vibe codes many things ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- A later talk by the same author corrects how this one was read ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). See Open Questions.

## Key Points

### The narrative the talk argues against

- The prevailing story: lots has been said about loop engineering ("I guess we're doing loops now"); you are the bottleneck; the models are good enough; code is free; just ship more stuff (00:55–01:26). The opening slide shows [[Addy Osmani]]'s post "Loop Engineering" ("replacing yourself as the person who prompts the agent") and Peter Steinberger's tweet of 7 Jun 2026 ("you shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents", 8.3M views) (01:02, slide) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Loop Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-01-02.jpg]]

- Examples named: [[StrongDM]]'s lights-off factory, where no human reads or writes code (slide 01:06: [[Simon Willison]]'s post "How StrongDM's AI team build serious software without even looking at the code"); Ryan Lopopolo of [[OpenAI]], who wrote about harness engineering in February and gave a talk in April about OpenAI's factory, Symphony ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[2026-02-11 OpenAI Harness Engineering]] and [[Harness Engineering]].
- The promise rejected: "if tokenmaxxing isn't working, that's a skill issue; just spend more tokens" (slide 02:28); let go of reading the code, add "magic words" and adversarial review to PR bots, and get 10 to 100 times faster, high quality, and no code review (02:22–02:52) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The conference write-up notes that this promise is not a measured result ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Warning signs: "our friend Mario at AI Engineer Europe begged us to slow down", because companies have outages from coding-agent mishaps (the essay links a Financial Times article on Amazon); codebases fall apart faster than ever ([[Matt Pocock]] in the essay) (01:28) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- On StrongDM: the author found no definitive data on how the dark factory went. Its "weather report" has a few updates between February and June; an edit note adds a Hacker News conversation with the team on July 23 and says a formal update may come ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Faros AI report: "since we all picked up all these AI coding tools in January, maybe February", review quality is down (more and longer comments, many PRs merged with no review), incidents and bugs per developer are up (01:28–01:57). The essay's figures: +25% review comments, +22.7% longer comments, +31.3% for PRs that skip review, incidents per PR +242.7%, monthly incidents +57.9%, bugs per developer +54%, "more of a correlation signal than a verifiable smoking gun" that feels "directionally valid" ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[2026-12-06 Faros AI Engineering Report 2026]] for what the report measures.
- The thesis (slide "this is not a skill issue", 02:52): "no amount of harness engineering or loops maxxing can solve what is fundamentally a model training issue". That is "why we say the harness is not enough" (02:52) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- "Brownfield" used to mean a ten-year-old Java system (slide: "'brownfield' ~= 10 year old"). His feel is that agents start to struggle after about three to six months, "especially with the pace at which we can ship now" (08:06) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The write-up marks this as an observation from experience, not a general threshold ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- On vibe coding he quotes Addy Osmani verbatim: "A developer vibe coding a side project a dozen people will ever run, and a team keeping a 10-year-old enterprise system alive for another quarter share almost no constraints worth naming" (07:30) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).

### History of the software factory

- The term goes back to a NATO conference in 1968 ("I just learned this last week"), the same one that gave the name "software engineering". The essay also cites a 31-page DevSecOps reference design of the US Department of Defense (03:36) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The 2022 factory (before AI), slide "A Software Factory Circa 2022": people decide what to build; the work goes in a tracker (Linear, Jira, Beads, "some sort of state machine"); someone takes a ticket and builds it; a pull request gets automated checks and a human review; problems loop back to the build (loop #1); the change ships to prod; monitoring pages an engineer at 3 a.m.; users complain and ask for things (loop #2) (03:36–05:13, slide 04:48) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Software Factory]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-04-48.jpg]]

- Front-loaded alignment: build and review each take hours or days, so teams plan first (architecture proposals, sprint planning) to lower the chance of rework and the time spent reviewing (05:13–05:47; slide 05:18). The essay's slide text: about 1 hour of planning lowers rework and cuts review from 6 hours to 20 minutes ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The agentic factory: "every company and their mother is talking about how they built a coding agent factory that ships 75% of their code now" (05:52). The essay names Ramp, Stripe, WorkOS and Brex. Slide: "'someone builds the thing' becomes 'agent builds the thing'" (06:06) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Stripe Minions]].
  - Building falls to minutes or hours. Review still takes hours or days, so review is the bottleneck.
  - Teams add agentic code review and agentic regression testing; review is faster but probably still the bottleneck.
  - Teams route incidents and user feedback into the factory (slide "route user feedback straight into the factory", 06:46). Then the job is two questions: how much goes in the queue, and how fast the output can be reviewed and tested (06:06–06:46) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- The lights-off factory (slide "The lights-off software factory: how much can you stuff into the queue", 07:24): the essay credits Dan Shapiro for the term and [[Simon Willison]] for the account of StrongDM's version. The team drops human code review and invests in agent self-testing, sandboxes and orchestration, automated review, monitoring, rollout and user feedback signals. The job becomes one question: how much to ask the agent to build (06:46–07:25) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Dark Factory]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-07-24.jpg]]

- The write-up adds that at StrongDM humans still specify intent and constraints ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### HumanLayer's own lights-off experiment

- "I am going to posit that this does not work" (07:25); essay: "The lights off factory does not work" ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Slide "July 2025: we tried the lights-off thing" (08:20): HumanLayer went fully lights-off; people read only the specs and tickets, and background agents did all small and medium work ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- How it ends (slides 08:28–08:46): one issue is too hard for the agent, even with research and reproductions; a person must dig into a codebase "you stopped reading 3 months ago" while "your site was down, your users were pissed, you were miserable" reading "all this slop code" (08:28–08:46) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- The essay adds: the first time, the author spent most of two weeks in "claude spaghetti" and judged the risk worth the speed. At about the third time, in November, the team decided that a rewrite from scratch was easier; the co-founder spent two weeks in VS Code writing the patterns by hand ([[raw/software-factories/web/horthy-why-software-factories-fail]]).

### Models degrade codebase quality over time

- Slide "models have a shortcoming: can't maintain / improve codebase quality over time" (08:56): a model can do excellent refactors, but only when a person who understands the codebase steers it ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Maintainability here means one thing: it becomes very hard to change one part of the codebase without breaking another (Martin Fowler's "shotgun surgery"); slide "maintainability" with Clean Code, Refactoring, The Pragmatic Programmer and A Philosophy of Software Design; John Ousterhout "is actually here speaking this week" (08:56–09:24) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- "Better in some ways, ~the same in others" (slide 09:36): since 2024–2025 models got much better at one-off problems and new marketing sites, and "not much better" at improving codebase quality. The chart (09:46) shows "solving one-off problems" rising steeply from 2025 to 2026 and "improving codebase quality" barely moving. He cannot prove this: "there are no good benchmarks for a model's ability to maintain code base quality" (09:36–10:12) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Agent Benchmarks]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-09-46.jpg]]

### Why: the training signal

- [[Claude Code]] went from nothing to about $4B, "I think now they're at 9 billion", in revenue in under a year, although Aider, codebuff (and, in the essay, cline) came first with the same tool set (read, write, edit, grep, bash) (10:12) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up notes that the figures have no stated accounting basis and work as a growth anecdote ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- The explanation: "the first time that a model lab trained a model against the harness that they were going to distribute it to users in" (10:12–10:40) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The essay calls this the "canonically-accepted explanation" for [[Anthropic]].
- The SWE-Agent paper of 2024 showed that small changes in tool shape change agent behaviour, for example line numbers in file reads, or line-range edits in place of find and replace ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Tool Engineering]].
- An OpenAI talk of November: a harness builder that does not own the weights and cannot RL the model in its harness "will always be at a disadvantage" to one that owns both (10:40) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Codex]].
- "Coding agent RL in 60 seconds", using slides of Calvin French-Owen ("a MTS on Codex during the initial launch"; slide credit "Calvin French-Owen on the Future of Agentic Coding"): generate agent traces for a problem; score them on correctness; reinforce, making good traces more likely (slide "RL step 3: reinforce") (10:40–11:40) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-11-40.jpg]]

- The scoring is one-dimensional. Slide "SWE-Bench Multilingual: ~15 min tasks; OSS repos like redis, jq, django, etc; binary rewards on FAIL_TO_PASS + PASS_TO_PASS" (11:58): did you fix the asked problem, and without breaking anything else ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- Worked task `fastlane__fastlane-19304` (a Ruby project; slide problem statement: "'zip_command': undefined method 'empty?' for nil:NilClass — ZipAction crashes when the optional include / exclude parameters are omitted"): the human fix is two lines. The agent starts from the base commit and does not see the golden patch or the test patch. Slide steps: "Step 0: distill the agent's work into a patch" (`git reset --soft $BASE; git add -A; git diff --cached > model.patch`); "Step 1: throw away any edits to test files" (`git checkout HEAD -- "$f"` for each file in test.patch; "test-tampering is structurally undone"); then apply the test patch and run old and new tests (12:10–12:34) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
  - The grader discards test edits because "I'm sure you've seen models comment out tests just to get things working" (12:34) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Reward Hacking]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-12-34.jpg]]

- "There's no way in this system that we can penalize it for poor program design or for eroding the maintainability of our systems" (12:34). Result (slide "tests pass, on to the next one", 12:58): a try/catch around JSON parsing that logs and returns `undefined`, and lazy type casts, an example he credits to "Vaibhav" ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-12-58.jpg]]

- Slide "verifying code quality / maintainability is orders of magnitude harder than 'code runs, tests pass'" (13:18): the cost of bad architecture is measured in months and years, and no method exists to send the later signal back across the gap (slide: a training episode, "minutes, agent writes patch, reward lands here, tests pass", against the "real cost, months later") (13:18–13:32) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-13-32.jpg]]

- The essay adds: most benchmarks also give the whole problem at the start, so there is no reason to optimize for ease of change; and the author does not trust gains on current benchmarks as a sign that models stopped adding slop ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[AI Slop]].

### The frontier is getting better, slowly

- "The hype is outrunning the discipline" (a phrase the essay takes from a debate at the same conference) ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Benchmarks and verifiers must be separate data sets, but "they're shaped the same" (slide 13:44: benchmarks measure, on open data held out from training; verifiers teach, closed, over thousands or millions of runs; both "write code, run tests, reward") (13:44) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-13-44.jpg]]

- Three efforts that point the right way (13:44–14:36) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]):
  - SWE-Marathon (Abundant AI): tasks of about 400 hours, such as a clone of "all of Microsoft Excel, every single feature", with a compound reward channel in place of one pass or fail bit.
  - DeepSWE (Datacurve): large tasks on open-source repositories that were never built in the real world, so they cannot be in the training set. This solves contamination, not quality.
  - Frontier Code ([[Cognition]]): multi-PR tasks. It penalizes the model for tests that do not fail on the pre-patch code, and it runs a judge model over the diff against code quality rules.
- The write-up describes SWE-Marathon as a paper dated 2026-06-05 with 20 long-horizon tasks, and notes that the "about 400 hours" and the Excel example are the speaker's description ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- Slide "models judging quality can only go so far: if the model knew what good code looks like" (14:36): "it would probably write it in the first place". Reinforcement learning needs a fast and reliable oracle, and maintainability has none ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[LLM-as-Judge]].
- Review agents and more tokens "can raise the floor, but we're still constrained by what we can teach during RL" (14:36) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Code Review Agents]].
- A future model may solve this ("if you want to just keep yoloing prompts until you get to GPT-7"). Slide: "Bitter lesson be damned. We've got problems to solve" (14:58–15:06) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Bitter Lesson]].

### Turning the lights back on

- "For now we're stuck reading the code, but we can still move pretty fast" (14:36). Slide "Turning the lights back on" puts human review of the code back ("put the code review back") (15:10); the next slide, "Optimizing the lights-on software factory", adds product and architecture steps before "agent builds the thing" (15:52) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-15-52.jpg]]

- Four phases, each with AI help (15:10–16:50) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Spec-Driven Development]].
  1. Product review: what problem, what desired behaviour, with mockups ("here's a product review I was working on yesterday with a mock-up of a new feature"). Small things still go straight to the agent. The essay adds: a short document in the user's terms, rough HTML mockups instead of descriptions, technical ideas noted for later.
  2. System architecture: component contracts, data models, constraints; how services, endpoints, schemas, queues and stores talk to each other. The essay adds that Mermaid can give a false feeling of alignment, and that architecture alone is not enough for high-quality code.
  3. Program design, "really under-emphasized in agentic coding": types, method signatures, program layout and call stacks; "people assume that once you get the architecture right, the model can just cook". He cites Dillon Mulroy (Cloudflare) on call graphs in planning (15:52–16:22). The essay: call-stack trees in diff syntax, file-tree diffs and key signatures, each a decision that would otherwise be made during code review.
  4. Vertical slices: order of implementation, multi-repo coordination and checks along the way; models prefer "horizontal plans" (he points to his AI Engineer Miami talk) (16:22). The essay's order: API contract with mock data, then frontend, services, database, business logic, error handling, with a test at each step. See [[Tracer Bullets]].
- Slide "Model-Assisted Planning + Alignment" (from the Miami talk "everything we got wrong about rpi"): a pie of planning and aligning ("shorter because of AI + higher quality"), coding, code review / rework ("shorter because we did a good job aligning") and testing / verifying, marked "Speedup" (17:34). "Your alignment is shorter cuz you used AI ... your code review is faster because you aligned up front, and your coding is faster cuz AI did it", while you still read everything and own the code (17:34) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). See [[Research Plan Implement]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-17-34.jpg]]

- "30 minutes over here in pre-planning and alignment can save you hours in review. And so it's actually feasible to still read every line of code" (16:50) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The write-up marks this as a practical estimate, not a controlled measurement ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- From the essay only: not all work gets the full process (about 40% of tasks are done in one shot, or one shot with 1 to 2 rounds of light feedback; medium tasks get product and system design in one plan document; large tasks get all steps); reviews of these documents are opt-in (pick the person who would review the PR and go through the specs with them first); send a model to do 1 to 3 slices at a time and review between them, since 100 to 200 lines with a new direction is cheaper than 2,000 or more with no idea of what is broken; most frontier models do not make a vertical plan without human steering ([[raw/software-factories/web/horthy-why-software-factories-fail]]).

### Too many bad pull requests

- "You don't have too many PRs. If you're drowning in PRs, you actually have too many bad PRs. Because a good PR is a joy to review" (16:50–17:16) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]).
- A PR that needs even 20% rework ("which is generous for a lot of AI vibe coded slop") is an emotional and intellectual burden on the submitter and the reviewer (17:16). The essay guesses most one-shot AI PRs are closer to 50% ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]). The write-up marks the 20% as an illustration, not a measured average ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

### A theory of constraints

- Teams that try to go 10 to 100 times faster could accept the constraints and go 2 to 3 times faster, safely ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Theory of Constraints]].
- Closing advice: "we're engineers, and these are just constraints"; "use loops, they're great. Go solve hard problems. Seek leverage" (17:50); the essay adds "read the dang code" ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]; [[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Pitch (slide "HumanLayer is: an AI IDE and collaboration platform; building blocks for a faster, safer software factory; better verifiers for software quality", 18:24): "sort of a Figma for Claude Code and Codex-style collaborative workspace" that walks users through these workflows; design partners and founding engineers in San Francisco; free for small teams (18:15–18:44). The product screen (18:32) shows a task "CORE-571 support message queueing" in its implementation phase, with a TODO list and an artifact graph (research, design, structure, plan, implementation) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The essay says free for teams of up to 3 ([[raw/software-factories/web/horthy-why-software-factories-fail]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai/00-18-32.jpg]]

- The write-up adds that the quality verifiers are presented as future work, not as a working solution ([[raw/software-factories/web/aie-why-software-factories-fail-talk]]).

## Entities

- [[Dex Horthy]]: speaker and author; co-founder and CEO of HumanLayer at the time.
- [[HumanLayer]]: the author's company; ran the lights-off experiment from July 2025.
- [[StrongDM]]: the lights-off factory the talk starts from.
- [[OpenAI]] and [[Codex]]: harness engineering post, Symphony, and the talk on owning both harness and weights.
- [[Anthropic]] and [[Claude Code]]: the example of a model trained inside its harness.
- [[Cognition]]: Frontier Code benchmark.
- [[Simon Willison]]: wrote about StrongDM's factory.
- [[Matt Pocock]]: quoted in the essay on codebases that fall apart; talked with the author about vertical slices in January 2026.
- [[Addy Osmani]]: the "Loop Engineering" post on the first slide and the quote on vibe coding versus a ten-year-old enterprise system; gave feedback on the essay.
- [[Geoffrey Huntley]]: an essay footnote credits the loop technique to "an alleged goat farmer" and links to the Ralph post ([[raw/software-factories/web/horthy-why-software-factories-fail]]). See [[Ralph Loop]].
- [[Stripe Minions]]: one of four agent factories named in the essay.
- [[SlopCodeBench]]: not named in any of the three files. The later talk uses it as the benchmark of codebase quality over time ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- Passing mentions: Ryan Lopopolo, Dan Shapiro, Mario (@badlogicgames), Peter Steinberger, Calvin French-Owen, Dillon Mulroy, Vaibhav, Hamel Husain, @CyrusNewDay, @zeeg, @nayshins, @jeffreyhuber, Jake Nations, Faros AI, Ramp, WorkOS, Brex, Abundant AI, Datacurve, Aider, cline, codebuff, Linear, Jira, Beads, Martin Fowler, John Ousterhout, Robert C. Martin, The Pragmatic Engineer, Microsoft (conference presenter).

## Concepts

- [[Dark Factory]]: the target; "the lights off factory does not work".
- [[Software Factory]]: 1968 origin, the 2022 factory, the agentic factory.
- [[Harness Engineering]] and [[Loop Engineering]]: not enough to repair a missing training objective.
- [[Reward Hacking]]: models that weaken tests; the wider point that a pass or fail reward has no penalty for bad design.
- [[Agent Benchmarks]] and [[LLM-as-Judge]]: what current benchmarks can and cannot measure.
- [[Code Review Agents]]: raise the floor, do not move the ceiling.
- [[Human-in-the-Loop]] and [[Sampled Review]]: human code review before merge, the opposite of sampling after merge.
- [[Spec-Driven Development]] and [[Tracer Bullets]]: the four planning phases and vertical slices.
- [[AI Slop]]: "slop cannon", "slop code".
- [[Context Compaction]]: the author's earlier talk "Advanced Context Engineering for Coding Agents" (August 2025) is linked in the essay as the stage where the author also believed in more tokens and no code reading ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- [[Forward Pressure and Back Pressure]]: Inference: the steps "route incidents into the factory" and "route user feedback into the factory" are what the later talk names forward pressure; this talk does not use the term. The essay's resource list has an episode named "Learning Tests for better backpressure" ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- [[12-Factor Factories]]: the later list of practices from the same author.
- [[Theory of Constraints]]: accept review as the constraint for now.
- [[Bitter Lesson]]: named once, and set aside.

## Notable Quotes

- "No amount of harness engineering or loops maxxing can solve what is fundamentally a model training issue." (02:52)
- "There's no way in this system that we can penalize it for poor program design or for eroding the maintainability of our systems." (12:34)
- "If the model knew what good code looks like, it would probably write it in the first place." (14:36)
- "You don't have too many PRs. If you're drowning in PRs, you actually have too many bad PRs." (16:50)
- Essay: "Tests give you feedback in seconds, but the cost function of bad architecture is measured in weeks, months, maybe even years." ([[raw/software-factories/web/horthy-why-software-factories-fail]])
- "A harness cannot by itself repair a missing training objective." (the conference write-up's wording) ([[raw/software-factories/web/aie-why-software-factories-fail-talk]])

## Transcript Corrections

- 01:06 "StrongDM" kept (slide 01:06).
- 01:57 "Faros AI" kept (wiki page).
- 02:52 "loops maxing" → "loopsmaxxing" (essay spelling).
- 04:04 "a linear, a Jira, a beads" → "a Linear, a Jira, a Beads" (context; Beads is Steve Yegge's tracker).
- 06:46 "Dentsu Bureau coined this" → "Dan Shapiro coined this" (essay credits Dan Shapiro for the lights-off term).
- 07:56, 18:15 "Human Layer" → "HumanLayer" (lower third; VOCABULARY.md).
- 09:18 "John Osterhout" → "John Ousterhout" (slide 09:24, A Philosophy of Software Design).
- 10:12 "Code Buff" → "codebuff" (essay).
- 11:40 "SweetBench multilingual" → "SWE-bench Multilingual" (slide 11:58).
- 12:58 "Bybop" → "Vaibhav" (conference write-up).
- 13:44 "Sweep Marathon" → "SWE-Marathon", "Deep Sweep" → "DeepSWE", "Data Curve" → "Datacurve" (essay).
- 16:22 "Dylan Mulroy" → "Dillon Mulroy" (essay; slide of `dmmulroy/anti-slop` in [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- 18:24 "cloud code" → "Claude Code" (VOCABULARY.md).

## Open Questions

- Position change, not marked as superseded: this talk says "the lights off factory does not work" and "for now we're stuck reading the code" ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). In the later talk the same author says "I actually love software factories", that the earlier talk was misread, and that people may stop reading most code but still review a subset that depends on the stakes ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]). Inference: the two agree on the thesis (unattended models do not keep codebase quality), and differ on how much code a person must read.
- "There are no good benchmarks" for codebase quality over time (09:46) ([[raw/software-factories/ai-engineer/2026-07-23-harness-engineering-is-not-enough-why-software-factories-fai]]). The later talk presents [[SlopCodeBench]] as such a benchmark ([[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]).
- The main claim is not proven, and the author says so. The evidence is one company's experience (HumanLayer, July to November 2025), the shape of public benchmarks, and the Faros correlations ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- The essay's image text reads "+31.3% of PRs skip review entirely" ([[raw/software-factories/web/horthy-why-software-factories-fail]]). The report gives +31.3% as the change in PRs merged without review, not as a share of all PRs ([[2026-12-06 Faros AI Engineering Report 2026]]).
- Claims about how labs train models (Claude Code trained inside its harness, reward design) are the author's reading of public talks and papers; the essay gives no lab source for them ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- Name spelling: the essay writes "Dillon Mulroy", the conference write-up and the captions "Dylan Mulroy"; the essay links the person's own account, so "Dillon" is the likely correct form ([[raw/software-factories/web/horthy-why-software-factories-fail]]; [[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- The two written files link different Faros pages (the research report and a blog post of takeaways) and different StrongDM pages (the factory site and a blog post) ([[raw/software-factories/web/horthy-why-software-factories-fail]]; [[raw/software-factories/web/aie-why-software-factories-fail-talk]]).
- The author sells a product in this space; neither the talk nor the essay gives measured data for the "2-3x faster" figure ([[raw/software-factories/web/horthy-why-software-factories-fail]]).
- WorkOS's own account: Ryan Cooke (July 2026) says WorkOS's first sandbox factory was "pretty indistinguishable" from local Claude Code and argues against output measures such as share of code ([[2026-09-27 No That's Not a Software Factory]]); the essay's ~75% figure for WorkOS is not in that talk.
