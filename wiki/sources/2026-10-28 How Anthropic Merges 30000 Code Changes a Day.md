---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-00-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-02-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-02-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-03-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-09-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-10-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-12-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-13-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-14-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-17-44.jpg]]"]
related: ["[[Addy Osmani]]", "[[Sonar]]", "[[Anthropic]]", "[[Claude Code]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Validation Engineering]]", "[[Guides and Sensors]]", "[[Factory Metrics]]", "[[Merge Queue]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Shadow AI]]", "[[Agent Instruction Files]]", "[[Answerability]]", "[[Progressive Autonomy]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-12-06 Faros AI Engineering Report 2026]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, verification, code-review, metrics]
aliases: [Who Verifies the Software Factory, How Anthropic Merges 30000 Code Changes a Day, Kapur and Osmani Sonar Session]
---

A 19-minute conversation at AI Engineer New York (leadership session, 14 Oct 2026; posted 28 Oct 2026), slide title "Who verifies the software factory?", between Manish Kapur (VP Product Marketing & DevRel, [[Sonar]]) and [[Addy Osmani]] (Member of Technical Staff, [[Anthropic]]). Its claim: writing code is solved and checking it is the constraint. Osmani describes how Anthropic reviews its 30,000 changes a day: Claude reviews first and must try the change the way a user would, and people check the agent's evidence. Kapur presents Sonar survey data and Sonar's view that verification should be "zero trust and multilayered" in every loop ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). Video: https://www.youtube.com/watch?v=AnsXWH2_EBU

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-00-16.jpg]]

## Key Points

### The problem: checking, not writing

- Slide "Writing code is no longer the constraint. Checking it is.": CI throughput is up 59%, "the largest increase CircleCI has ever recorded", yet "~3 in 10 attempts to merge into production now fail" (source on the slide: CircleCI 2026 State of Software Delivery, 28 million CI workflows) (01:58). Kapur says he sees the same trend at most customers he talks to (02:20) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Merge Queue]], [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-02-20.jpg]]

- Slide "Coding is solved. Verification is not." (Sonar State of Code Developer Survey, n=1,026, a preview of the upcoming State of Code report): 85% of organizations use coding agents to write code today; 95% expect to within a year; 76% of developers generate AI code faster than they can verify it; 53% now spend more time reviewing code than writing it (03:52) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-03-52.jpg]]

### Light and dark factories

- The slide quotes Osmani: "A software factory is harnessing loops at scale." (Addy Osmani, "Software Factories, Light and Dark", July 2026, not in raw/) (02:30) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Software Factory]].
- Osmani's two types (02:54–03:49, [&t=174s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=174s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]):
  - A **lights-on factory**: agents help you plan, build, check and ship code again and again, "but you as a person still apply your judgment and taste inside the picture".
  - A **dark software factory**, closer to a car factory with robotics: it scopes, builds and checks constantly, and "you as the person move down further to thinking about intent", pulled in only for "the greatest of exceptions".
  - Most teams sit somewhere on this spectrum, working out how to get "further and further into automation in a way that I can trust it". See [[Dark Factory]].
- Later (10:47): "The more that the agents are able to generate verification and give you confidence, the more that you can get to that place where you go dark." Most people are not yet "at that dark point" ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- Kapur's version (11:00): a production line from intent and specifications through code, with each SDLC step automated at scale; in a light factory people take part in every or most steps, while the goal of a dark factory is "to turn off the lights and let the factory run independently 24/7" ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-02-30.jpg]]

### Confidence is the scarce part

- Asked what engineering leaders most want: "how do we enable you to ship code faster ... with confidence". Agents can now generate the things that give confidence (good tests, benchmarks, specs) "much more cheaply than ever before", and "those checks are one of the most important things we should be spending our time on" (04:24) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Agent Verification]].
- "If you are hoping to get the best quality output from your agents, you need to give your agents a way to verify that the work is correct." With that in place, so that code is correct and complete, it "can easily two- to three-[x] the quality of your outcomes" (04:58, [&t=298s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=298s)). No measurement is given for the figure ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- Kapur: Sonar has been running an ad, "code confidence is scarce" (Inference: wording partly garbled), and teams must build it up "now that the coding problem is solved" (05:27) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

### How Anthropic reviews 30,000 changes a day

- Kapur read an Anthropic post the night before: Anthropic merges about 30,000 code changes a day, up from about 2,500 a few months earlier (05:38). Osmani confirms "about 2,500 changes all the way back in May" (06:05, [&t=365s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=365s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Factory Metrics]].
- The recent claude.ai refresh, which Anthropic's case study says "three-by'd" its performance, was done by merging about 3,000 pull requests "in a very short space of time", with engineers, product designers and other functions contributing (06:05) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- The workflow (06:35–07:55, [&t=395s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=395s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]):
  - **Claude does a first-pass review.** It must be able to "try the experience out similar to a real user": end-to-end tasks, opening the experience in a browser, running tools, linting and any other checks that build confidence. See [[Code Review Agents]].
  - **Hooks on every edit.** When a bug or a gap in functionality turns up, hooks run on any edits and "study the diffs", so the PR is corrected in a fast loop.
  - Claude Code does the review, and Anthropic also has a code review product ("It's pretty good"); "we're trying to automate code review as much as possible", and use it internally. See [[Claude Code]].
  - **Codify taste.** Teams should write down what they consider best practice and taste in shared files such as `CLAUDE.md` and `AGENTS.md`, "anywhere where the agent can then consult during code review". See [[Agent Instruction Files]].
  - **People check the agent's evidence.** For browser UI, test it in the browser and maybe generate "a video of that experience where it's been clicking around"; for mobile or desktop, screenshots or videos. "You want to get to a place where the agent's giving you as much verification evidence as possible." See [[Agent Verification]].
- The Claude Code team ships "a couple of times every single day" (01:34) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

### Survey findings and where gains come from

- Slide "Fast to write is not fast to ship": 84% say AI gets features and fixes to production faster (Sonar State of Code survey preview); 51% larger pull requests and 31% more code reaching production with no review (both credited on the slide to Faros AI, 2026). "A lot of AI-written code is reaching production without verification." Kapur flags regulated and mission-critical applications (08:30–08:55) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). The two Faros figures match the Faros report's +51.3% average PR size and +31.3% PRs merged without any review ([[2026-12-06 Faros AI Engineering Report 2026]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-09-24.jpg]]

- Osmani: the next gains come from "really nailing verification" together with model quality, but model quality (Opus 5.5) "has already gotten to a place where it's pretty good". "Just verify the work" invites "what does that even mean?", so the conversation must move to which kinds of tests are useful. Anthropic leans on end-to-end tests, property tests and visual verification tests, "things that can help us just get that confidence to merge those changes in automatically" (09:24–09:53, [&t=564s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=564s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- Slide "Light factories want to go dark" (share of organizations running software factories, with agents working autonomously): 5% today, 34% in a year, 39% in financial services in a year (10:02). A show of hands found "a handful" of the room running software factories (10:16) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-10-16.jpg]]

### Zero-trust, multi-layered verification (Sonar's view)

- Slide "Verification should be zero trust and multilayered. And in every loop" (11:42–13:14, [&t=702s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=702s)), which Kapur ties to the keynote by Sonar's CEO that day: verify agent output inside the agentic loop, inside the CI verification loop and during code maintenance ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Validation Engineering]], [[Guides and Sensors]].
  - **Deterministic verification**: "repeatable, deterministic assessment based on structural rules and known patterns": syntax and style; known dependency analysis (SCA); data flows and control flows; taint analysis; structure and architecture; secrets. Spoken examples: bugs, security issues, SQL injection, buffer overflows.
  - **Agentic verification**: "deliberate, context-aware reasoning to verify intent and discover anomalies": intent; emergent anomaly detection; business logic; deep semantics; performance optimization; state and environment. Agents catch "logic and intent issues which the deterministic layer is not well suited to catch".
  - Spoken third layer: **software supply chain security** (CVEs, malware detection, malicious package detection).
  - "Each layer is tuned and optimized to catch a certain type of issue."

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-12-52.jpg]]

### Controls, permissions and sandboxes

- Slide "Most teams have agents. Fewer have guiderails.": 28% have approved agents with few shared controls; 5% run software factories with agents working autonomously (13:19) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- Osmani: a few months earlier, companies let engineering teams play with agents until there were "hundreds, thousands of agents in some cases, and they just didn't know what they were doing", touching systems, accessing data, maybe deploying to production. Enterprises now think about agent identity and telemetry. The three biggest concerns: control, permissions and the sandbox ("how are we making sure that the agent isn't jumping out of the sandbox") (13:38–14:05, [&t=818s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=818s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Shadow AI]], [[Agent Permissions]], [[Agent Sandboxing]].
- Kapur: Sonar says "guiderails" instead of guardrails: guide agents along a specific path and keep them from going out of bounds or out of the sandbox, and govern them (14:05–14:34) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-13-38.jpg]]

### Lightning round

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-14-50.jpg]]

- **Light or dark factory for most teams by the end of 2027?** Osmani: "light factories with some dark corners"; not everyone fully dark, "but it's going to be something close to that". Kapur guesses Anthropic will get there "this year or next year" (14:50–15:14) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- **Should agent-written code be labeled in the PR?** Osmani: yes. Engineers used to take pride in "I wrote this thing", but at Anthropic "we don't really mind so much if Claude is ... labeled" as the author, because the focus is on outcomes; a label also tells you which constraints and extra checks to keep. Kapur: label PRs for at least the next 6 to 9 months "till we are confident enough in our factories", for tracking and for auditability in financial services. Osmani: the owner of the change is still labeled; "I might have kicked off a [Claude] run ... but I'm still on the hook. If something goes wrong, I have to go and fix it" (15:14–16:26, [&t=914s](https://www.youtube.com/watch?v=AnsXWH2_EBU&t=914s)) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]). See [[Answerability]].
- **One skill to build this year?** Leaders should push teams "to really think hard about what verification means" and find the gap between today's testing and agents signing off on code "good enough to merge on their own"; juniors should get experience with the different kinds of tests (end-to-end, property tests) (16:57) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).
- **The agent opened the PR; it is safe to merge when?** Osmani: "You have full confidence nothing's going to go wrong or that you have mitigated that as much as possible" (17:24) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]).

### Takeaways

- Slide "Shipping fast, not shipping blind" (17:44–18:11) ([[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]):
  - "Writing code is the fastest part": strong review and verification are how teams keep that speed.
  - "Fast to write is not fast to ship": "Count what gets merged and stays in production, not what agents generate." See [[Factory Metrics]].
  - "Autonomy is earned": "Put independent, automated verification inside the loops before the factory goes dark." See [[Progressive Autonomy]].

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-17-44.jpg]]

## Entities

- [[Addy Osmani]] (Anthropic), [[Sonar]] (Manish Kapur's company; Kapur has no page of his own), [[Anthropic]], [[Claude Code]].
- Passing mentions: CircleCI (State of Software Delivery report), Faros AI (see [[2026-12-06 Faros AI Engineering Report 2026]]), Opus 5.5, claude.ai, Google (Osmani's 14 years there).

## Concepts

- [[Software Factory]], [[Dark Factory]], [[Agent Verification]], [[Code Review Agents]], [[Validation Engineering]], [[Guides and Sensors]], [[Factory Metrics]], [[Merge Queue]], [[Agent Permissions]], [[Agent Sandboxing]], [[Shadow AI]], [[Agent Instruction Files]], [[Answerability]], [[Progressive Autonomy]].

## Notable Quotes

- "A software factory is harnessing loops at scale." (Osmani, quoted on the slide, 02:30)
- "If you are hoping to get the best quality output from your agents, you need to give your agents a way to verify that the work is correct." (Osmani, 04:58)
- "People are responsible for checking on the agent's evidence." (Osmani, 07:29)
- "The more that the agents are able to generate verification and give you confidence, the more that you can get to that place where you go dark." (Osmani, 10:47)
- "I think we're going to see light factories with some dark corners." (Osmani, 14:50)
- "I might have kicked off a [Claude] run to complete a piece of work, but I'm still on the hook." (Osmani, 16:26)
- "Autonomy is earned." (slide, 17:44)

## Transcript Corrections

- 00:42 "Manish Kapoor" → "Manish Kapur" (slide, video title)
- 02:30, 02:49, 13:19, 14:05, 15:58, 18:30 "Adi", "Addie" → "Addy" [Osmani] (slide, video title)
- 03:52 "75% of the the 76%" → "76%" (slide)
- 04:58 "can easily two to three by like the quality" → "two- to three-[x] the quality" (Inference: context)
- 05:27 "we have been running an ad code confidence is scarce" → Sonar has been running an ad, "code confidence is scarce" (Inference: context)
- 07:29 "Claude.md, agents.md" → `CLAUDE.md`, `AGENTS.md` (VOCABULARY.md)
- 08:55 "only 31% more code is reaching reaching the production without review" → "31% more code reaching production with no review" (slide)
- 09:24 "Opus 55" → "Opus 5.5" (VOCABULARY.md)
- 13:19 "28% ... companies have approved agents and shared controls and very few shared controls" → "28% approved agents with few shared controls" (slide)
- 14:05 "guide rails" → "guiderails" (slide)
- 16:26 "kicked off a cloud cloud run" → "kicked off a [Claude] run" (Inference: context and VOCABULARY.md, where "cloud" is a common mishearing of Claude)

## Open Questions

- Lights on or dark? In July 2026 Osmani's factory slide said "lights off fails here" and kept a human verdict before production ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]). Here, in October, he treats light and dark as a spectrum that teams move along as verification improves, and expects "light factories with some dark corners" by the end of 2027. Inference: he may be separating a fully dark factory, which he still rejects, from dark corners, which he accepts. Both kept on [[Dark Factory]] and [[Addy Osmani]].
- Survey attribution: Kapur presents the 84%, 51% and 31% figures together as State of Code findings (08:30), but the slide credits 51% and 31% to Faros AI. They match the Faros report's +51.3% average PR size and +31.3% PRs merged without any review, which are relative changes, not shares ([[2026-12-06 Faros AI Engineering Report 2026]]).
- "Changes" or PRs? Kapur and Osmani say "code changes" for the 2,500 to 30,000 figure, as [[Lydia Hallie]] did ([[2026-11-12 Rethinking Claude Code Best Practices]]); [[Patrick Debois]]'s slide says "merged changes" ([[2026-12-14 Multiplayer Software Factories]]). The Anthropic post Kapur read is not in raw/.
- The "two- to three-x" quality gain from giving agents verification comes with no measurement.
- Not in raw/: Osmani's "Software Factories, Light and Dark" (July 2026), the claude.ai refresh case study, the CircleCI 2026 State of Software Delivery report and Sonar's full State of Code report (the slides show a preview, n=1,026). Osmani's July keynote also cited a "Sonar State of Code Developer Survey report 2026" ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]); whether it is the same survey is not said.
- Kapur's "third layer" (supply chain security) is spoken only; the slide shows two layers and puts known dependency analysis (SCA) inside the deterministic one.
- Possible source to capture: the keynote by Sonar's CEO that day on multi-layered verification. Another capture shows a lower third for "In the Land of AI Agents, the Verifiers Are King" (Tariq Shaukat, CEO, Sonar) ([[2026-07-06 Field Guide to Fable]]); Inference: that may be the same keynote.
