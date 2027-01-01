---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-00-30.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-01-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-02-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-04-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-06-08.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-06-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-07-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-15-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-16-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-19-18.jpg]]"]
related: ["[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[Software Atelier]]", "[[Software Factory]]", "[[Michelin Kitchen]]", "[[Harness Engineering]]", "[[Bitter Lesson]]", "[[Bash Is All You Need]]", "[[Code Mode]]", "[[Durable Execution]]", "[[Long-Running Agents]]", "[[Human-in-the-Loop]]", "[[Theory of Constraints]]", "[[Factory Metrics]]", "[[Disposable vs Durable Software]]", "[[Reward Hacking]]", "[[AI Slop]]", "[[Formal Verification]]", "[[Codex]]", "[[Code Explainers]]", "[[Cognitive Debt]]", "[[2026-07-10 Understanding Is the New Bottleneck]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Cloudflare]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, agent-harness, code-quality, metrics]
aliases: [The Software Atelier, Build the Workshop Before the Factory, Armin Ronacher Atelier Talk]
---

A 20-minute talk by [[Armin Ronacher]] (CTO of Earendil, which builds the [[Pi Coding Agent]]) at the AI Engineer Code Summit, posted 22 Nov 2026, slide title "The Software Atelier: A year of harnesses, models and machines". His case: Pi's core harness has not changed in a year, yet it does far more because the models improved; human attention has not grown, so instead of a [[Software Factory]] that produces more software, build a workshop ([[Software Atelier]]) that produces excellent software. He backs it with his own Pi session data and ends with where the harness can still evolve: durable agents and [[Code Mode]] with classifier models ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). Video: https://www.youtube.com/watch?v=JNexz3Tbiu8

## Key Points

### The thesis: the atelier before the factory

- Slide "Before the factory, the atelier": "Everyone is trying to build software factories"; "Most of us, me included, have not learned to use these tools well in the workshop"; "I care about excellent software that aims higher, not mass-produced slop" (00:30, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Software Atelier]].
- The analogy: an artist with CNC machines, 3D printers and good power tools can raise the ambition of their art. Software can be seen the same way: "less about building much more software and just building way more ambitious and high quality software" (00:30–01:07) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-00-30.jpg]]

### Stable harness, better models

- Slide "The machine got better": "Most prompting ideas were replaced by better models"; "Basic Pi did not change"; "Yet I am much more capable today" (01:24, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- The Pi coding agent "has not really changed in a year on the core harness. It still has the same tools today as it did in December last year", yet it is much more powerful "purely as [an] effect of the models getting better"; "we're all simultaneously getting better even without landing any significant changes" (01:24–01:43) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Harness Engineering]], [[Bitter Lesson]].
- Of the prompting and harness tricks of the last year and a half, "very few of them are still necessary". His example: a Pi autoresearch plugin that let an agent drive toward a goal such as improving performance; with a present-day frontier model "the entire plugin is no longer necessary" (02:17–02:28) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- Slide "I step in less with every model" (02:40), from his Pi sessions outside temp folders, March to November 2026, grouped by the model that made most calls, in the order he switched; corrections by keyword heuristic, aborts counted when he pressed ESC ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]):

| Model | Corrections per 100 prompts | ESC aborts per 100 prompts |
|---|---|---|
| GPT-5.3 Codex | 8.5 | 13.1 |
| GPT-5.5 | 7.2 | 12.0 |
| GPT-5.6 | 5.3 | 10.6 |
| Opus 5.5 | 3.9 | 7.2 |

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-02-40.jpg]]

- At the 90th percentile, an agent ran about two and a half minutes per task he gave it in December last year; with the latest models it runs "14 minutes and more" at P90. "That does actually change something about how you want to work with a harness", though nothing in Pi changed (03:17) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Long-Running Agents]].
- Slide "Tool use by model, same harness" (03:52): the GPT models mostly use Pi's read tool (30–38% of calls) and edit tool (12–15%); Opus 5.5 uses the read tool for 6% and bash for most work (43% `sed`, `cat`, `grep`, `rg`; 16% `python`, `node`; 8% `git`; 18% other bash). Codemode appears only in the Opus 5.5 sessions ("Codemode was not yet in Pi before the Opus 5.5 sessions"). "Nothing has changed in how we configure [it] ... there's a lot more emergent behavior coming from the models" (03:52–04:17) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]

### The human did not change

- Slide "The human did not": "Human attention is limited, and we do not have more humans"; "Starting got fast, finishing and maintaining did not"; "We tax systems that were never taxed: GitHub, npm, random third-party websites, ..." (04:38, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- "I don't want to say we're the bottleneck, but we are the thing that paces what they can do"; human attention is "the limiting factor", also in how coding agents are deployed in teams (04:47) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Theory of Constraints]].
- Agents load external systems that were "not supposed to be part of this revolution": more commits and repositories on GitHub, and established websites that agents now hit and that are "totally not ready for the new volume" (05:14–05:43) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- Slide "Agent-hours per day and my prompts per day" (06:08): his prompts per day stay roughly flat (126, 148, 103, 117, 137, 117, 182, 190, 120 from March to 1–9 November), while agent-hours per day (parallel agents counted separately) rose from 6 h in March to 14.4 h in October and 43.7 h for 1–9 November, "many times my working day" ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-06-08.jpg]]

- Slide "Projects started and projects I keep working on" (06:46): git repositories started, cumulative, went from 24 in March to 141 in October; projects he worked on for 5+ days in a month stayed between 6 and 13 (10 or 11 since August). An informal survey of friends shows the same trend: "maintaining something regularly is tricky" ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Disposable vs Durable Software]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-06-46.jpg]]

- A friend fully automated an open source project (an agent reviews incoming issues, commits and replies), then turned it off because he stopped caring about the project and wanted his tokens for other things: "our attention to an open source project matters even if maybe we have automated [it] entirely" (07:19–07:47) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

### What the workshop needs

- Slide "What the workshop needs": "Being able to say 'not like this'"; "True skill vs. agent skill"; "Moderating speed by one's understanding" (07:58, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- **Saying "not like this".** Knowing when to push back is "a crucial skill because an agent is really rewarded in just completing a goal", as an RL environment rewards a model in training; success at the goal is easy to check, but that does not mean the result is something "we are intrinsically happy with over a longer period of time". As commits pile up it is easy to build "the Simpsons car" of features; keeping internal complexity from exploding still needs a human working with the agent (07:58–08:57) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Reward Hacking]].
- **True skill vs. agent skill.** An experienced engineer gets different results from the same agent than a non-engineer: his son sends him pull requests on a shared project, and "there's a very clear quality difference" though they prompt the same system. It is frustrating when, in a meeting that matters, others just ask their agent and no longer understand their system or the problem (08:57–10:02) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- **Moderating speed.** "You kind of have to moderate the speed in which you're doing things to still work within your understanding." As his commits "started going through the roof", he hooked into his session trajectories before verification (typically about 70% through) and prompts the agent to produce a short executive summary and a typeset HTML page explaining what it did. "This is one way in which I found to balance out that I'm basically no longer reading the code in a lot of cases" (10:02–10:38) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-07-58.jpg]]

### Uncontrolled growth and shared formats

- He favours few dependencies and writing more code yourself, and likes agents for that, but warns of uncontrolled growth (a German word, Inference: "Wildwuchs") in software that must work together. Example: a recent blog post on a tar archive crafted so that different tar implementations read it differently (11:08–11:58) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- Collaboration needs standards, common specifications and file formats. An agent can implement any format, but implementations will differ, and agreeing on what a format means "is not a technical challenge as much as" a human one. "You can imagine there is a future where we all have our own little Photoshop clones, but we'll no longer be able to send file formats to each other because we have diverged too much" (11:58–12:36) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- "Collaboration between humans is as hard as it has ever been." Resist having the agent solve the problem when the problem calls for working with other people; in open source he sees little human collaboration now and "gazillions of forks because it's just easier to have a fork happen than to try to upstream changes" (12:36–13:31) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

### Spend the power on excellence

- Slide "Spend the power on excellence": "More software that is verified"; "More software that is faster"; "More software in memory-safe languages" (15:00, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- There has been "a pretty big explosion recently of verified software"; the stack is not ready yet, but it is worth pushing toward for more stable software (13:31) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Formal Verification]].
- He welcomes rewrites in native languages instead of "another electron wrapper", and the trend toward memory-safe software such as Rust, given what good models now find in security; people who would never have picked Rust try it because its value "can in quote come for free" (14:00–14:26) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-15-00.jpg]]

### Where the harness can still evolve

- **Durable agents.** A two-minute task can be babysat and restarted by hand; "if you now have automated agents running on thousands of issues overnight you want to have an agent actually be able to restart itself". Earendil believes in durable agents, and durable agents that create durable workflows when they orchestrate themselves: start, stop, suspend, bring back (15:17–15:49) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Durable Execution]].
- The second reason is cost: "we are all compute constrained". Paying raw token prices gets a significant discount with flex scheduling, but then no token may arrive for minutes, so you want to suspend the agent and its sandbox and not waste other expensive resources (15:49–16:49) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- **Code mode.** Slide "Codemode: expressiveness in the tool call": "Bash composes programs, not the harness's own tools"; "Loops and concurrency without going through the context"; "Runs on the harness side, state lives in the transcript" (16:50, slide) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]). See [[Code Mode]].
- When Pi came out the motto was that bash is everything you need, "and this is still largely what we believe". Now there is demand to orchestrate sub-agents and to use models that are not LLMs (decision or classifier models), which needs composed workflows. The idea he credits to Cloudflare: give the agent JavaScript in addition to bash and route its tool calls through JavaScript, so they can be orchestrated. It went "from a curiosity ... to something that is fundamentally shockingly useful"; Codex already does it, and Pi and many other harnesses can (16:52–17:47) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).
- **Classifier models.** Through code mode the harness can call classifier models, which do not suffer from lacking an active KV cache and are very cheap and fast, so problems that were too expensive or slow become feasible. Example: for 3,000 incoming customer support requests, the agent writes an on-demand workflow whose every `if` decision (hand to an agent, or ask the customer for more information) goes through a classifier, crunching through thousands of issues in little time where it used to take hours (18:12–19:06) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-16-50.jpg]]

### Close

- Slide "We can build anything, but should we?" "Now that we can build everything, maybe we should not", but push toward "much more enjoyable and ... much more ambitious software than we have been doing before" (19:18–19:32) ([[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-19-18.jpg]]

## Entities

- [[Armin Ronacher]] (speaker), [[Pi Coding Agent]] (Earendil's harness), [[Codex]] (named as already using code mode).
- Passing mentions: Earendil (his company), Cloudflare (credited with code mode), GitHub, npm, Rust, Electron, Opus 4.6, GPT-5.3 Codex, GPT-5.5, GPT-5.6, Opus 5.5, AI Engineer Code Summit (presented by Google DeepMind).

## Concepts

- [[Software Atelier]], [[Software Factory]], [[Michelin Kitchen]], [[Harness Engineering]], [[Bitter Lesson]], [[Bash Is All You Need]], [[Code Mode]], [[Durable Execution]], [[Long-Running Agents]], [[Human-in-the-Loop]], [[Theory of Constraints]], [[Factory Metrics]], [[Disposable vs Durable Software]], [[Reward Hacking]], [[AI Slop]], [[Formal Verification]].

## Notable Quotes

- "I care about excellent software that aims higher, not mass-produced slop." (00:30, slide)
- "[Pi] has not really changed in a year on the core harness. It still has the same tools today as it did in December last year." (01:24)
- "I don't want to say like we're the bottleneck, but we are the thing that paces what they can do." (04:47)
- "An agent is really rewarded in just completing a goal." (08:29)
- "You kind of have to moderate the speed in which you're doing things to still work within your understanding." (10:02)
- "There is a future where we all have our own little Photoshop clones, but we'll no longer be able to send file formats to each other." (12:36)
- "Now that we can build everything, maybe we should not." (19:18)

## Transcript Corrections

- 01:24 "Arendelle" → "Earendil" (slide footer "EARENDIL INC.", lower third)
- 01:24 "PyCoding agent" → "Pi coding agent" (description, slide "Basic Pi did not change")
- 01:43 onward "Py" → "Pi" (slides, description)
- 02:17 "PyAutoResearch" → "Pi autoresearch" plugin (Inference: context; the plugin's exact name is not on a slide)
- 03:08 "how often I'm onboarding it" → "how often I'm aborting it" (slide "ESC aborts per 100 prompts")
- 04:17 "code mode" → "Codemode" as the Pi feature name (slides "codemode*", "Codemode: expressiveness in the tool call"); the wiki page is [[Code Mode]]
- 07:46 "token specs" → "tokens" (Inference: context, "wanted his tokens to use them for other things")
- 11:32 the German word is missing from the captions; Inference: "Wildwuchs" ("uncontrolled growth")

## Open Questions

- "I used chef to analyze this" (02:40) and "classifier models like Jeff" (17:19, 19:06) [?]: probably the same name, a classifier or decision model or tool he uses, but no slide shows it.
- "What's missing here is Astra and Soul" [?] (03:52): two models he says behave like Opus but had too little data; the names are unclear.
- The P90 duration baseline is "Opus 4.6 in December last year" (03:17), while the captured slides cover March to November 2026 and start with GPT-5.3 Codex. The duration chart itself was not captured as a frame, so the 2.5 and 14 minute figures are from speech only.
- His P90 of 14 minutes per task is far below the "hours" and "days" quoted by [[Jediah Katz]] and [[Lydia Hallie]] ([[2026-10-19 Is the Agent Harness Dead]], [[2026-11-12 Rethinking Claude Code Best Practices]]). Inference: his figure is per interactive prompt in his own sessions, theirs is for autonomous cloud tasks; not a conflict, but not comparable.
- "Basically no longer reading the code in a lot of cases" (10:38) sits against [[Laurie Voss]]'s report that [[Dex Horthy]] reversed "don't read the code" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). Ronacher replaces reading with executive summaries and moderated speed; kept both on [[Human-in-the-Loop]].
- All numbers are one engineer's sessions with keyword heuristics, not a controlled comparison: models were used in sequence over time, so task mix changed too.
- Possible tangent for another line: open file formats and standards as a casualty of agent-built clones (the tar-parsing example, "own little Photoshop clones") is about software ecosystems rather than factories.
