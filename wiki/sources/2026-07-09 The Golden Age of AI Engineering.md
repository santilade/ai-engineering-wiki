---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-01-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-02-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-03-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-03-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-04-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-04-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-08-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-11-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-12-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-20-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-23-18.jpg]]"]
related: ["[[Alexander Embiricos]]", "[[Romain Huet]]", "[[Peter Steinberger]]", "[[OpenAI]]", "[[Codex]]", "[[Responses API]]", "[[Agent Instruction Files]]", "[[OpenCode]]", "[[Computer Use]]", "[[Context Compaction]]", "[[Harness Engineering]]", "[[Capability Overhang]]", "[[Loop Engineering]]", "[[Inner Loop and Outer Loop]]", "[[Orchestration Engineering]]", "[[Long-Running Agents]]", "[[Human-in-the-Loop]]", "[[Theory of Constraints]]", "[[Model Routing]]", "[[Software Factory]]", "[[Factory Missions]]", "[[Assistance vs Automation]]", "[[Agent Verification]]", "[[Agent Sandboxing]]", "[[Prototyping]]", "[[Jason Liu]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-08-10 How Codex Works]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-09-30 The Death of the Code Review]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-06 Cooking with Codex]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, openai, agent-loops, agent-orchestration]
aliases: [The Golden Age of AI Engineering, Embiricos Huet Steinberger Keynote, OpenAI World's Fair 2026 Keynote]
---

A 25-minute [[OpenAI]] keynote at AI Engineer World's Fair 2026 (posted 9 July 2026) by [[Alexander Embiricos]] (Head of Enterprise Product) and [[Romain Huet]] (Head of Developer Experience), with a closing segment by [[Peter Steinberger]] (OpenClaw creator, now OpenAI Member of Technical Staff). Embiricos and Huet argue engineering is returning to its roots rather than ending, describe [[Codex]] as an open, layered stack OpenAI builds on itself (models, [[Responses API]], open-source harness, app server, app, plugins), and give new cost and speed figures for the GPT-5.6 preview models; Steinberger describes moving from juggling ten terminals to managing a long-running manager agent, and names human attention as the new bottleneck ([video](https://www.youtube.com/watch?v=pMggiOb18tc)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

## Key Points

### Engineering is not going away (Embiricos and Huet)

- The opening slide collects "engineers are going away" headlines (Hacker News "Software engineering may no longer be a lifetime career"; SF Standard "AI writes the code now. What's left for software engineers?"; Fortune "Software engineers could go extinct this year, says Claude Code creator"; NYT "Coding After Coders"). Their answer (01:10): "software ate the world. And then AI ate software", and now "AI engineers are eating the world"; engineering "was never about writing code" but about solving problems by combining the latest science with design, taste, judgement and imagination, "a return to the roots of engineering" (01:42) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-01-10.jpg]]

- Release cadence ([02:16](https://www.youtube.com/watch?v=pMggiOb18tc&t=136s)): OpenAI "used to ship a new model every 15 months or so, and now it's about roughly every 6 weeks"; the preview of the GPT-5.6 series launched the week before. The slide plots releases from "OpenAI Founded" (2015) through GPT-1 to GPT-4, Sora, GPT-4o, o1-preview, GPT-5, 5.2, 5.3, 5.4 and 5.5 on a steepening curve ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-02-16.jpg]]

- Phases of coding help, each "mind-blowing" the first time (02:42): completion, inline prediction, Command-K edits that did not test their work, models that test their work, and now "models taking on long, hard goals until they're done" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Long-Running Agents]].
- The build-and-test loop "was not even part of the models just 2 years ago" (03:10): at Dev Day 2024 Huet built a drone-control interface live with o1-preview, which could not run the code or verify its work, so the demo worked "most of the time, but surely not all of the time"; by Dev Day 2025 models tested their own work well enough that he controlled a whole camera and lighting system live ([03:14](https://www.youtube.com/watch?v=pMggiOb18tc&t=194s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-03-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-03-44.jpg]]

### What Codex shipped in 2026, and before and after the coding

- Slide "2026" (04:08), a selection of what Codex shipped so far that year: Team config, Codex app for macOS, GPT-5.3-Codex, GPT-5.3-Codex-Spark, Codex app for Windows, GPT-5.4, Fast mode, Automations GA, `/goal`, 100+ plugins in Codex, Sub agents, Computer use, Image gen in Codex, Rich file previews, In-app browser use, Auto review, GPT-5.5, Codex Chrome extension, Codex on AWS, Codex mobile, Remote SSH, Deploy sites with Codex, Role-based plugins, In-app annotations. Embiricos's favourites: the Codex app, goal mode and remote ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-04-08.jpg]]

- OpenAI uses Codex to build Codex. Agents "can do any task that you can do on your own computer", so they help before the coding and after it (slide: Plan → Build → Review → Deploy): connecting the agent to why the work has to be done lets it begin more work, and connecting it to review and deploy lets it land more work ([04:22](https://www.youtube.com/watch?v=pMggiOb18tc&t=262s)). For Embiricos as a product person the main gain is better decisions about what to build: more prototypes and more time with users ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Prototyping]].

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-04-22.jpg]]

### Product shape: empower engineers, chat plus a workbench (Embiricos)

- "If you pick like a medium length computer task and you give me and the model the same amount of time ... the model will do a better job than me for the average task" (05:32) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).
- Two questions from OpenAI's mission ("AGI that benefits all of humanity"): how agents act in the world (what they are connected to, where they run) and how people use them. "The goal is squarely not to automate engineers"; the product shape should "maximally empower engineers" ([06:00](https://www.youtube.com/watch?v=pMggiOb18tc&t=360s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Assistance vs Automation]].
- Two modalities: chat ("I know some people think chat is dead. I think chat is underrated"), a single entity you can ask for help with anything, anywhere; and a powerful collaborative UI to inspect, steer or shape things yourself. The analogy is a team: mostly you talk and "let them cook", and now and then you dig into the weeds together; the product should keep "this feeling of mastery" of the work (06:29–07:59) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).
- The Codex app is the first version of that shape: a simple chat for coding and anything else, plus the ability to point at a specific element and ask for a change or make it yourself. Demo: Romain's World Cup prediction app in the app's browser with annotation mode, beside pinned threads (Chief of Staff, EOD Missed Replies, Morning Market Brief) and a "5.6 Medium" model picker (08:16) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-08-16.jpg]]

- Why an app rather than the CLI or IDE ([08:41](https://www.youtube.com/watch?v=pMggiOb18tc&t=521s)): people told him "I will never leave my terminal" and now use it; "you can't really build that collaborative interface for any kind of work in a CLI. It's mostly chat. And then in an IDE, the order is wrong": you start with the code, while working with teammates means chat first and digging in when needed ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

### Codex as an open, layered stack (Huet)

- "Codex cannot be a closed product that only OpenAI can improve", so it is a set of layers anyone can build on (slide, bottom up: Models, Responses API, Codex Harness, App Server, App, Plugins) ([09:44](https://www.youtube.com/watch?v=pMggiOb18tc&t=584s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]):
  - **Models and [[Responses API]]**: the Codex app uses the same models through the same API developers get; when Codex needs something new, OpenAI bakes it into the API first. Example: Codex needed to compact long contexts for long-running tasks, so compaction went into the API, and "your agents can use the same primitives that we built for ourselves" (10:12). See [[Context Compaction]].
  - **Codex harness**: open source, to inspect, fork and adapt. OpenAI's models are the default but "not hard coded", so you can keep the agent loop with an open model; and the harness is brought into post-training, so the models learn to call tools and navigate an environment that is open source (10:42).
  - **AGENTS.md**: instead of a new Codex-only instruction format, OpenAI picked "a name that other agents can actually use as well" (10:42). See [[Agent Instruction Files]].
  - The [[OpenCode]] team inspected the reference implementation, reused what made sense and made different choices elsewhere, for example reading how Codex does sign in with ChatGPT; "better than having developers reverse engineering" it (11:16).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-11-16.jpg]]

  - **App server** (11:43): built because OpenAI needed one way to control the harness from both a VS Code extension and the Codex app, and to let people sign in with an existing Codex subscription; it is open source and "not kind of a community adapter, it's really the path that we use for our own products". Thomas, known as Dimillian on X, built a native app, Codex Monitor ("The next-generation IDE. Without a text editor built in, because you don't need it"), on the app server before the Codex app launched; he now works on the Codex team and built Codex for iOS ([12:14](https://www.youtube.com/watch?v=pMggiOb18tc&t=734s)).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-12-30.jpg]]

  - **App and plugins** (12:31): extensible primitives such as the in-app browser and plugins; browser use and [[Computer Use]] "were built as plugins using the exact same extension points" available to everyone; new role-specific plugins (data science, design) are open source too.
- Subscriptions now work in more places: OpenCode, Pi, Droid, OpenClaw, Xcode and JetBrains IDEs (13:04). Takeaway: "We're not building one system for [OpenAI] and a second system that's simplified for developers. At every layer, we actually use the thing that we give to you" ([13:33](https://www.youtube.com/watch?v=pMggiOb18tc&t=813s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Harness Engineering]].

### Value maxing: cost and speed

- "Not token maxing" but "value maxing": the themes engineering leaders raise (14:20). Cost efficiency: on Terminal-Bench the top model is GPT-5.6 Sol; GPT-5.6 Terra "brings GPT 5.5 level intelligence, but at half the cost"; Luna "beats some pretty notable models in this eval" at $1 per million input tokens and $6 per million output tokens (14:51–15:18). No frame of the chart was kept, so the figures are as spoken ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).
- Speed (15:48): GPT-5.3-Codex-Spark "showed you what speed can unlock", but people want frontier intelligence; GPT-5.6 Sol running on Cerebras reaches 750 tokens a second, "next month". "Kind of like having a pretty substantial PR written in like 10 seconds"; the point is what speed allows, for example an agent trying five or six approaches in parallel and picking the best in the time one would have taken, "much more like a coworker that's like already showing you the results as it goes" ([16:13](https://www.youtube.com/watch?v=pMggiOb18tc&t=973s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Model Routing]].

### No more local versus cloud (Embiricos)

- People keep laptops open so agents keep working; "what we really want is to be able to shut our computers" and run many tasks in parallel, each isolated on its own box (16:51). Codex Cloud was OpenAI's first major Codex launch and is "due for some major upgrades coming soon"; the future should not have "this awkward distinction between like a local task and a cloud task": you talk to one agent anywhere, and it picks the environment ([17:20](https://www.youtube.com/watch?v=pMggiOb18tc&t=1040s)). Asked about a Theo tweet predicting this within six months, Embiricos said the "vibe" will arrive "much sooner" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Agent Sandboxing]] and [[2026-07-13 From Fork to Fleet]], where [[Abhishek Bhardwaj]] makes the same laptops-left-open observation.

### From ten terminals to a manager agent (Steinberger)

- In January he juggled 10 or more terminal windows, waiting for one to finish so he could steer the agent and queue new work: "I thought I was orchestrating. Really, I was polling. I was the scheduler, the router, and the memory." With one agent he paired; with ten he managed "10 direct reports". Now he mostly talks to "a long-running manager, which delegates work to a team", and drops down to pair with a worker only for tricky work: "I manage the manager of a small company of agents" ([18:56](https://www.youtube.com/watch?v=pMggiOb18tc&t=1136s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Orchestration Engineering]].
- His slide is his tweet of 7 June 2026: "Here's your monthly reminder that you shouldn't be prompting coding agents anymore. You should be designing loops that prompt your agents." (8.4M views) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-20-02.jpg]]

- Three changes made the manager possible ([20:02](https://www.youtube.com/watch?v=pMggiOb18tc&t=1202s)): (1) server-side compaction "made long-running tasks reliable enough that I stopped optimizing around [fresh] sessions"; (2) coordination, so one thread can create and steer the right workers; (3) automation that wakes the same manager when something happens. "So, we have persistent context, delegation, and triggers. There's your loop" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Loop Engineering]] and [[Context Compaction]].
- The bottleneck keeps moving (20:32): last year tokens (fixed "by joining OpenAI ... the strategy does not scale"), then compute (parallel threads made his MacBook sound "like a jet engine", mostly fixed by running tests on separate test machines), now attention: "unlike tokens or compute, I can't simply add more of it. So, the most important skill ... today is deciding where to spend it" ([21:19](https://www.youtube.com/watch?v=pMggiOb18tc&t=1279s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Theory of Constraints]].
- Watching agents: with earlier models you had to watch and hit escape to steer, but "the latest generation of models is so good at understanding intent that it's a little bit of a waste of time to watch the agent generate code" (21:49) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Human-in-the-Loop]].
- Worked loop for his open-source projects ([22:08](https://www.youtube.com/watch?v=pMggiOb18tc&t=1328s)): an issue is filed; the manager wakes, reads it against the project's goals, notes and vision, and decides whether it fits; if so it creates a worker that investigates, implements, runs the tests, and another agent reviews. He does not consume intermediate messages; when the manager needs him it returns a PR with the issue, the diff, maybe a video or a running build he can VNC into. "I review once, I leave a note, I maybe approve, the loop continues, and it can land after the checks pass." "The agent runs the inner execution loop. I set the direction and I make decisions in the outer loop" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Inner Loop and Outer Loop]] and [[Software Factory]].
- Paul Solt already runs a version: a pinned Chief of Staff thread scheduled every 10 minutes coordinates his GitHub work and creates threads in the sidebar he can jump into (slide: Solt's tweet of 29 June 2026, "8 new features ready for release in my app", annotated "Scheduled every 10 min" and "PRs, Code Reviewed, + Tested"; he thanks Dimillian, emanueledpt and steipete) ([23:18](https://www.youtube.com/watch?v=pMggiOb18tc&t=1398s)) ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). Compare [[Jason Liu]]'s Chief of Staff thread ([[2026-07-24 Setting Yourself Up for Success]]).

![[raw/assets/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain/00-23-18.jpg]]

- Where the manager lives (23:45): tying a long-lived manager to a laptop "feels wrong". Codex can already move work between hosts and OpenClaw has a gateway and nodes, "but neither feels like the final form": the agent should reach any of his machines, know which work fits the cloud and which needs his local machine, and be an agent he can text, steer from Slack or hear from anywhere, not "a session trapped inside your app" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]).
- Close ([24:13](https://www.youtube.com/watch?v=pMggiOb18tc&t=1453s)): "why can't I talk to my agent and have it design the whole loop for me? We haven't solved that yet. Models are advancing faster than the harnesses and organizations around them. Designing those things is the next engineering problem ... The future is not 20 terminals. It's better loops" ([[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]). See [[Capability Overhang]] and [[Harness Engineering]].

## Entities

- [[Alexander Embiricos]], [[Romain Huet]], [[Peter Steinberger]] (speakers); [[OpenAI]], [[Codex]], [[Responses API]], [[Agent Instruction Files|AGENTS.md]], [[OpenCode]].
- Passing mentions: Microsoft (event presenter), Cerebras, Terminal-Bench, Theo, Thomas (Dimillian) and Codex Monitor, Paul Solt, OpenClaw, Pi, Droid, Xcode, JetBrains, VS Code, Vim, Emacs, Codex Cloud, Codex for iOS, GPT-5.6 Sol, Terra and Luna, o1-preview.

## Concepts

- [[Harness Engineering]], [[Capability Overhang]], [[Context Compaction]], [[Loop Engineering]], [[Inner Loop and Outer Loop]], [[Orchestration Engineering]], [[Long-Running Agents]], [[Human-in-the-Loop]], [[Theory of Constraints]], [[Model Routing]], [[Computer Use]], [[Software Factory]], [[Assistance vs Automation]], [[Agent Verification]], [[Agent Sandboxing]], [[Prototyping]].

## Notable Quotes

- "Engineering was never about writing code." (Huet, 01:42)
- "The goal is squarely not to automate engineers." (Embiricos, 06:00)
- "I know some people think chat is dead. I think chat is underrated." (Embiricos, 06:29)
- "In an IDE, the order is wrong." (Embiricos, 08:41)
- "At every layer, we actually use the thing that we give to you." (Huet, 13:33)
- "I thought I was orchestrating. Really, I was polling. I was the scheduler, the router, and the memory." (Steinberger, 19:23)
- "We have persistent context, delegation, and triggers. There's your loop." (Steinberger, 20:02)
- "Models are advancing faster than the harnesses and organizations around them." (Steinberger, 24:13)
- "The future is not 20 terminals. It's better loops." (Steinberger, 24:41)

## Transcript Corrections

- 02:42, 03:14 "01 in preview" → "o1-preview" (slide 00-02-16)
- 07:59 "Homan's predicted score" → "Romain's predicted score" (speaker name; demo shows "Romain")
- 10:42 "Agent MD" → "AGENTS.md" (description, VOCABULARY.md)
- 11:16 "the open code team" → "the OpenCode team"; 13:04 "Open Code" → "OpenCode" (wiki page)
- 11:16 "signing with ChatGPT" → "sign in with ChatGPT" (context; 11:43 "sign in with their existing Codex subscription")
- 12:14 "Toma, ... aka Demilyan on X" → "Thomas, aka Dimillian on X" (slide 00-23-18 shows @Dimillian; "Thomas" is Inference: the French spelling of the heard "Toma")
- 13:04 "Droids, Open Claw" → "Droid, OpenClaw" (VOCABULARY.md; Droid is Factory's agent, Inference from context)
- 13:33 "Open AI" → "OpenAI" (context)
- 14:51 "terminal bench" → "Terminal-Bench" (context)
- 15:48 "GPT 5.3 could spark" → "GPT-5.3-Codex-Spark" (slide 00-04-08)
- 15:48 "GPT 5.6 Soul" → "GPT-5.6 Sol" (context: the same model is "Sol" at 14:51; no slide shows the spelling)
- 18:16 "the claw father" → "the Clawfather" (slide 00-20-02 name card)
- 18:56 "so I could steal the agent" → "steer the agent" (context)
- 20:02 "stopped optimizing around first sessions" → "fresh sessions" (Inference: context)
- 23:04 "Paul Paul thought" → "Paul Solt" (slide 00-23-18)

## Open Questions

- Unclear wording: Steinberger's second change, "Coordination lets one thread create and steer the right projects [?]" (20:02); the meaning is clearly delegation to workers, but the object noun may be misheard. His "test boxes" (20:57) is kept as heard: separate machines where agents run tests.
- The GPT-5.6 Sol, Terra and Luna names and prices come from speech only; the chart slide was not captured as a frame. 750 tokens per second for GPT-5.6 Sol on Cerebras sits below the "over 1,000 tokens per second" cited for GPT-5.3-Codex-Spark ([[2026-08-10 How Codex Works]]); not a contradiction (different models; Sol is pitched as frontier intelligence at speed), but the figures should not be compared as one series.
- Tweet date: Steinberger's slide shows the "designing loops" tweet at 1:58 PM on 7 June 2026; the workbook's table dates it 8 Jun 2026 ([[2026-10-13 Modern AI Engineering Workbook]]). Inference: a time-zone difference; the screenshot is the primary evidence.
- Compaction: Steinberger says server-side compaction made long tasks reliable enough to stop optimizing for fresh sessions, agreeing with [[Jason Liu]] ([[2026-07-24 Setting Yourself Up for Success]]); [[Anthropic]] (May 2026) says compaction does not equal coherence and other harness makers clear instead ([[2026-05-18 Build Agents That Run for Hours]]). Recorded on [[Context Compaction#Open Questions]].
- Loops: Steinberger (July 2026) says "the future is ... better loops"; [[Stanislav Zmiev]] dates the end of loop engineering to GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Recorded on [[Loop Engineering#Open Questions]].
- Harness: Steinberger calls designing harnesses and organizations "the next engineering problem" because models outrun them; Zmiev lists harness engineering as killed ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Recorded on [[Harness Engineering#Open Questions]].
- Watching agents: Steinberger calls watching code generation "a waste of time" with current models; [[Geoffrey Litt]] and [[Thariq Shihipar]] argue for staying in the understanding loop ([[2026-07-10 Understanding Is the New Bottleneck]], [[2026-07-06 Field Guide to Fable]]). Recorded on [[Human-in-the-Loop#Open Questions]].
- Chat: Embiricos calls chat "underrated" and builds the Codex app chat first; Factory's [[Luke Alvoeiro]] says a chat interface does not fit work that lasts days and built Mission Control instead ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Recorded on [[Factory Missions#Open Questions]].
- Automation: "the goal is squarely not to automate engineers" sits against factory sources where no human writes or reviews code ([[Software Factory]]); recorded on [[Software Factory#Open Questions]]. Inference: Steinberger's own loop (one review per PR, human decides in the outer loop) is the middle position.
- Kundel's talk mentions a community app on the Codex app server heard as "Remote X" [?] ([[2026-08-10 How Codex Works]]); this talk names Codex Monitor. Whether they are the same project is unknown. Kundel's 1 July talk names "Remote X" [?] again, still without a slide ([[2026-10-09 Building on the Codex Harness]]).
- The same week's Codex workshop by [[Charlie Guo]] and [[Gabriel Chua]] demos several items on the 2026 shipping list (Sites, Chrome extension, computer use, `/goal`, mobile) and the app server ([[2026-10-06 Cooking with Codex]]).
