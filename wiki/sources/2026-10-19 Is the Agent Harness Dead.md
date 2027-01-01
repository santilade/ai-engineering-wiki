---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-01-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-01-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-03-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-04-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-05-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-09-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-10-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-12-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-12-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-13-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-14-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-15-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-16-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-17-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-17-48.jpg]]"]
related: ["[[Jediah Katz]]", "[[SpaceX AI]]", "[[Cursor]]", "[[Grok Bot]]", "[[poteto]]", "[[Thariq Shihipar]]", "[[Harness Engineering]]", "[[Data Flywheel]]", "[[Bitter Lesson]]", "[[Stanislav Zmiev]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Philipp Schmid]]", "[[Bash Is All You Need]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Agent Benchmarks]]", "[[Orchestration Engineering]]", "[[Software Factory]]", "[[Long-Running Agents]]", "[[Agent Permissions]]", "[[Prompt Caching]]", "[[Tool Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Gardening Loops]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[Fable]]", "[[2026-07-06 Field Guide to Fable]]", "[[Model Routing]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[2026-07-13 From Fork to Fleet]]", "[[Agent Sandboxing]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[2026-09-27 Orchestras Not Factories]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-07-26 State of Data]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Codex]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, coding-agents, bitter-lesson]
aliases: [Is the Agent Harness Dead, The Model Ate the Coding Harness, Jediah Katz Harness Talk]
---

An 18-minute talk by [[Jediah Katz]] ([[SpaceX AI]], formerly [[Cursor]]'s longest-tenured agent-harness engineer) at AI Engineer New York (14 Oct 2026; posted 19 Oct 2026), slide title "The Model Ate the Coding Harness. Now What?". His answer to "is the agent harness dead?": the parts that made agents smarter at coding are dead, because a [[Data Flywheel]] teaches models what harnesses used to patch in; but the harness still opens the next frontier of tasks (his example is [[Grok Bot]]) and owns what models cannot absorb: infrastructure, trust and security, and efficiency ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). Video: https://www.youtube.com/watch?v=7Y4sbZgBdnc

## Key Points

### What a harness is

- Job titles moved from "prompt engineer" (early 2023) to "context engineer" (mid-2025, someone who "programmatically puts the best context for the model together on the fly"), and only at the start of 2026 did the industry land on "agent harness" and "harness engineering" for work his team had been doing for a while (01:09) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Prompt Engineering]], [[Context Engineering]], [[Harness Engineering]].
- "The harness is like the eyes and the hands for the model": it wraps the model, steers it and connects it to the world. Users reach the harness through apps; the harness connects the model to computers and to third-party services such as MCPs (01:40) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- Two layers (02:02, slide). The **runtime** (slide: "Loop · State · Transport · Auth · Triggers · Observability") is the foundation: where the core agent loop runs and how state is stored so work can resume; building it "is a lot like traditional software engineering". The **context and orchestration** layer (slide: "Prompts · Tools · Memory · Compaction · Model Routing · Guardrails") is "the wild west": which models are called when and what context they see. Around the harness the slide puts Environments, Inference, Apps and Connectors. Katz works mainly in the context layer ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-01-48.jpg]]

### Peak harness, and the backlash

- "Peak harness" came at the new year: Cursor announced a browser built from scratch with a new long-running harness ("Grind Swarm" [?]) that orchestrated many agents and machines, was very expensive to run, and "actually took down Cursor maybe once or twice" (02:59). The slide is Michael Truell's tweet of 14 Jan 2026: "We built a browser with GPT-5.2 in Cursor. It ran uninterrupted for one week", 3M+ lines across thousands of files, a from-scratch Rust rendering engine with a custom JS VM; "It *kind of* works!" ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Long-Running Agents]].
- Within months people said the harness was dead: [[Thariq Shihipar]] of Anthropic described killing much of Claude Code's system prompt; Garry Tan (YC) thought the harness would fade and only skills would matter (03:28) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- Katz and a colleague (Stefan) wrote about removing guardrails that Cursor had added to patch gaps in model intelligence: a small model just to apply code edits to a file, because frontier models were bad at it, and coding-specific instructions on how to explore the codebase and check your work (03:54) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- Thought experiment: a harness with only a shell and all your secrets in a file (slide: "BASH +" an `.env`-style list of keys). Asked whether it would do as well on coding evals as a sophisticated one, most of the room said no (04:28) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-04-34.jpg]]

### What the research says

- UC Berkeley: "Harness choice barely moved SWE-Bench-Lite success rate." Seven frontier models were run in Pi, Codex and Claude Code; the slide's chart gives success rates within a few points per model (for example Claude Fable 5: 96.7%, 96.7%, 97.8%; Claude Haiku 4.5: 60.0%, 57.8%, 52.2%; Kimi K3: 72.2%, 74.4%, 76.7%) (05:02, slide) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Agent Benchmarks]].
- Apple and EPFL: "Dedicated MLE harnesses did not improve MLE-Bench success rate over a minimal one." The slide shows Pedro Domingos's tweet ("Tl;DR: Harnesses are useless.") over the paper "How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering?" (Brilliantov, Hernández-Cano, Abbé; dated 30 Sep 2026), whose highlighted abstract says that under an equal time budget open-source state-of-the-art harnesses give no advantage over a minimal-harness agent, "pointing to the backbone as the primary driver for performance" (05:02, slide) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- His reading: "A fancy harness in this day and age no longer adds coding intelligence." Things harnesses did to patch the model's "raw coding muscle memory" (how to explore a codebase, how to work persistently for a long time with things like `/goal`, how to run tests to check work) "the model has natively absorbed" (05:36–06:00) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-05-02.jpg]]

### The data flywheel

- The harness makes itself obsolete through what he calls the data flywheel: the harness brings harder coding tasks within reach; more users productively attempt them with agents; more coding data is shared with the labs; models learn the skills natively; the harness can then delete what it needed to make those tasks work (06:16) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Data Flywheel]].
- The full cycle (10:30, slide "The model eats the harness. The harness opens the next frontier."): harness unlocks capabilities → agents take on new tasks → tasks become training data → model absorbs the ability → harness deletes the scaffolding → back to the start. When a capability like coding is commoditized by the model, "it's actually the harness which unlocks a new frontier for the model to then solve and kicks off that flywheel again" (09:54) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- "This is the core idea that I would like you to understand, this flywheel and how the model and the harness together drive it" (10:30) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-10-30.jpg]]

### Reason 1: the harness unlocks the next frontier

- [[Grok Bot]] is "our autonomous colleague who gets work done for you", for all kinds of knowledge work, not just coding (07:34) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- Its harness runs not on one-off chats but on long-lived coordinator bots that orchestrate a fleet of worker agents, like a high-powered lawyer who deals with you and owns strategy but farms tasks out to paralegals (slide: one node over four workers) (08:02) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Orchestration Engineering]].
- Where Cursor removed prompting and guardrails as models got smarter, the Grok Bot team found itself "putting back a lot of these things, adding new prompting, adding new guardrails", because the new domains have tasks the models "have not nailed yet" (08:29) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- Current focus areas: key website flows (making slide decks, booking travel); communication (keeping you up to date without overwhelming you); acting versus asking (risky actions such as emailing colleagues, done only the way you intended); learning how you work through memories. None is new to people who pushed coding agents, but for Grok Bot everyone needs them, "and right now in [Grok Bot], it is the harness that is making these tasks feasible" (09:01–09:28) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- The frontier can also be the parts of software engineering beyond pure coding: "the more senior you get, the less coding you're actually doing" (10:30) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- The [[Software Factory]], multiple agents coordinating over the full development life cycle, is "far from a solved vision". Internal example: a bug posted in a channel is auto-triaged by an automation, which starts a cloud agent to fix it; the agent shows before-and-after videos to prove the fix; once merged and deploying, the Rollouts product starts another agent to watch production for issues. "You can think of all this as almost like a meta harness, which is orchestrating many agents together" (10:56–11:36) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- "A frontier harness is needed to be at the frontier of agentic tasks" (11:36) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-09-00.jpg]]

### Reason 2: what models can't absorb

- **Infrastructure and runtime.** Agents went from working minutes, to hours, to days and longer on a typical task in about a year; "there's just no way that this can work on one person's laptop, which might go to sleep. It has to be running in the cloud if you really want an autonomous colleague" (12:07–12:24) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Long-Running Agents]].
- **Trust and security.** The bash-plus-keys harness can solve coding tasks, but your head of security would object. Companies need permissions scoped to specific agents and people (slide: "Agent would like to access Slack / control this Mac / access GitHub" dialogs), and everyone needs guardrails against waking up to a catastrophic action "or to a $10,000 API fee" (12:24–12:56) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Agent Permissions]].
- **Efficiency.** Both studies that found no score difference between harnesses found "a significant difference in cost per task". Katz spent the past month on Grok Bot harness efficiency (cache hit rate, token efficiency, model mix) and cut cost and latency "without any hit to quality" (13:21) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). His tweets on the slide: on 5 Sep, after two weeks on "routing, caching, dynamic context usage, and overall token efficiency", usage goes "On average 10%, and up to 35% more effective usage for certain heavy users"; on 1 Oct, Grok Bot is "3x faster", with time to reply down 65% at P50 and 72% at P90 (13:30, slide) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Prompt Caching]].
- "The more and more that you use agents to do your work ... the more valuable it will be for you to have the most efficient harness" (13:58) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-12-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-13-30.jpg]]

### What's next for the harness

- The flywheel is speeding up, and "the product is once again moving faster than the model", so harnesses will get messier before they get cleaned up (14:30) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- **"Harnesses will be designed to be deleted"** (slide), easy to ship and unship features in (14:42) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]):
  - "Show users outcomes, not harness inner workings (Hyrum's law)": anything exposed, users come to depend on; showing less costs visibility but cuts change management, so teams iterate faster. Grok Bot and similar products expose less and less.
  - "Design extensible primitives for agents": building-block interfaces that compose into features, so features can be added without complicating things for the agent and removed without a complicated refactor. "It's just good engineering" (15:18).
- **Subscriptions**, an example primitive across their harnesses: agents need to wake on events (slide: "Email to the bot", "Slack mention", "PR review", "PagerDuty alert", "Weekday 9am"). Instead of one integration per source there is one framework and one tool: the agent calls `subscribe(trigger)` and gets `wake(event)`; the subscriptions layer handles permissions, routing to the right agent, dedupe and noise filtering (15:43–15:48, slide) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Tool Engineering]].
- **Shims**: deterministic guardrails that patch bad model behaviour, for example nudging Grok Bot ("Hey, user's waiting on you") when it is slow to reply. "They're kind of like hacks", but they would rather fix things now than wait for the next model checkpoint. All shims are tracked centrally and every firing is logged (slide: a "Firings by shim" dashboard with entries such as `await_task_id_alias`, `mcp_missing_required_arguments`, `mcp_schema_key_spelling`); a bot watches the dashboard and, when a shim stops firing, opens a PR saying it can be cleaned up (15:48–16:58) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]). See [[Deterministic Agent Guardrails]], [[Gardening Loops]].
- **"The harness moves up a level: agents are the new building blocks"** (slide): yesterday's harnesses composed LLM calls; Grok Bot and the software factory use agents as the core building block (16:58) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).
- **"Within 6 months, 90% of agent work runs off the laptop"** (slide), which he sees as necessary for truly autonomous agents (17:06–17:24) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-15-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-16-24.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-17-24.jpg]]

### Conclusion

- "Is the harness dead? The parts that made it smarter at coding, yes, that is the flywheel at work." But the harness is how agents unlock the next frontier, and "the trust, the efficiency, the infrastructure that the harness brings, those things are not going anywhere." Slide: "~~The harness is dead.~~ Long live the agent harness." (17:36–17:49) ([[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]).

## Entities

- [[Jediah Katz]] (speaker), [[SpaceX AI]] (his employer, shown on the slide as "SpaceX Super Intelligence"), [[Cursor]] (acquired by SpaceX, per the talk), [[Grok Bot]], [[Thariq Shihipar]].
- Passing mentions: Anthropic, Claude Code, Codex, Michael Truell, Garry Tan, Stefan (colleague), Pedro Domingos, UC Berkeley, Apple, EPFL, Pi (harness), Kimi K3, SWE-Bench-Lite, MLE-Bench, Hyrum's law, PagerDuty.

## Concepts

- [[Harness Engineering]], [[Data Flywheel]], [[Bitter Lesson]], [[Context Engineering]], [[Prompt Engineering]], [[Bash Is All You Need]], [[Agent Benchmarks]], [[Orchestration Engineering]], [[Software Factory]], [[Long-Running Agents]], [[Agent Permissions]], [[Prompt Caching]], [[Tool Engineering]], [[Deterministic Agent Guardrails]], [[Gardening Loops]].

## Notable Quotes

- "The harness is like the eyes and the hands for the model." (01:40)
- "A fancy harness in this day and age, no longer adds coding intelligence." (05:36)
- "It turns out the harness is actually making itself obsolete through what I call the data flywheel." (06:20)
- "In [Grok Bot], we've actually found ourselves putting back a lot of these things, adding new prompting, adding new guardrails." (08:29)
- "A frontier harness is needed to be at the frontier of agentic tasks." (11:36)
- "There's just no way that this can work on one person's laptop, which might go to sleep." (12:24)
- "Yesterday's harness may be dead, but long live the agent harness of tomorrow." (17:49)

## Transcript Corrections

- 00:12 "Jedidiah" → "Jediah [Katz]" (slide, description)
- 00:12 "SpaceX" → [[SpaceX AI]] as the company name (video title "SpaceXAI"; slide "SpaceX Super Intelligence"; VOCABULARY.md)
- 03:06 "multimodal harness" → "multi-agent harness" (Inference: context, it "orchestrated a lot of agents and a lot of machines")
- 03:28 "Tariq from Anthropic" → "Thariq [Shihipar]" (VOCABULARY.md, wiki page)
- 05:02 "Cloud Code" → "Claude Code" (slide, VOCABULARY.md)
- 05:02 "SweetBench light" → "SWE-Bench-Lite" (slide)
- 05:02 "MLEBench" → "MLE-Bench" (slide)
- 06:00 "slash goal" → `/goal` (Inference: context, a slash command for long persistent work)
- 07:34 onward "Grockbot", "Grokbot", "GrokBot" → "Grok Bot" (slide, VOCABULARY.md)
- 11:36 "rollouts product" → "Rollouts" (Cursor's product, wiki page [[Cursor]])

## Open Questions

- "Grind Swarm" [?] (03:06): the name of Cursor's long-running browser harness as heard; no slide shows it.
- Browser size: the tweet on the slide says 3M+ lines "across thousands of files" (Michael Truell, 14 Jan 2026), while [[Cursor]] cites Wilson Lin's post of the same date as 1M+ lines and about 1,000 files ([[2026-11-30 Loop Engineering Research]]). They may count different things.
- Conflict with [[Stanislav Zmiev]]: Katz agrees that harnesses no longer add coding intelligence, but argues the harness is not dead (frontier tasks, infra, trust, efficiency), while Zmiev lists harness engineering as killed by Opus 5.5 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). Kept both on [[Harness Engineering]] and [[Bitter Lesson]].
- Conflict with harness-only gains: LangChain Deep Agents gained 13.7 points on Terminal Bench 2.0 by changing only the harness ([[2026-11-30 Harness Engineering Research]]), against the two studies Katz cites. The benchmarks and dates differ, so the results may not contradict each other.
- The two studies and the efficiency numbers are shown as slides and tweets only; the papers are not ingested. The Berkeley study's title and the cost-per-task figures are not shown.
- The "90% of agent work off the laptop within 6 months" prediction (made October 2026) can be checked around April 2027.
- Possible tangent for another line: Grok Bot as a knowledge-work agent (slide decks, travel booking, acting versus asking) is outside the software-factories line.
- Contrast with [[Tejas Kumar]] (May 2026): his demo makes GPT-3.5 Turbo succeed through harness code alone and argues a great harness lets cheap models go far ([[2026-05-17 Harnesses in AI a Deep Dive]]), while the studies Katz cites find harness choice barely matters for frontier models. Different models and tasks, so not clearly a conflict.
- The Thariq Shihipar claim Katz cites (03:28) is now ingested: in July 2026 Shihipar said Claude Code "removed 80% of the system prompt" for the newest models, framed as unhobbling rather than the harness dying ([[2026-07-06 Field Guide to Fable]]).
- `/goal`: Katz names it as something models absorbed (06:00), while [[Dominik Kundel]] (July 2026) shows Codex's `/goal` as a harness continuation prompt plus an `update_goal` tool ([[2026-08-10 How Codex Works]]). See [[Harness Engineering#Open Questions]].
- Related security argument for leaving the laptop: [[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]] (Coder) moves agents to cloud development environments to cut the lethal trifecta, not for long runs.
- Measured answer to the bash-only thought experiment (04:28): [[Philipp Schmid]] (November 2026) ran four harnesses on 350+ tasks; bash only scored highest (74.9%), all within 6 points, but tokens differed by 39% and plain bash only cost the most per task ([[2026-12-07 I Deleted 90 Percent of My Harness]]). It agrees with Katz that harnesses differ in cost, not score, and disagrees on the source of efficiency: Schmid deletes tools, Katz adds routing and caching. See [[Token Efficiency]].
- The Cursor internal flow at 10:56 (bug in a channel, cloud agent fix, before-and-after videos as proof) matches [[Cognition]]'s Slack flow described a month later, where Devin replies to a forwarded bug report with a PR and a recording ([[2026-11-18 40x More Merged PRs at Cognition]]).
