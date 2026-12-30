---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-02-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-03-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-07-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-09-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-10-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-12-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-13-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-16-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-17-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-18-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-19-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-21-48.jpg]]"]
related: ["[[Tereza Tížková]]", "[[Factory AI]]", "[[Factory Missions]]", "[[Model Routing]]", "[[Agent Readiness]]", "[[Software Factory]]", "[[Prompt Caching]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Definition of Done]]", "[[METR Time Horizon]]", "[[METR]]", "[[Long-Running Agents]]", "[[Reward Hacking]]", "[[Multi-Agent Systems]]", "[[Agent Verification]]", "[[Validation Engineering]]", "[[Progressive Disclosure]]", "[[Tool Search]]", "[[Context Failure Modes]]", "[[Model Context Protocol]]", "[[Agent Skills]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[Factory Metrics]]", "[[Theory of Constraints]]", "[[2026-06-15 Factory 2.0]]", "[[2026-07-18 Inside the Software Factory]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-09-30 The State of AI in Software Development]]", "[[DX]]", "[[Computer Use]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[2026-07-11 State of the Union Why Local Why Now]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, model-routing, autonomy, context-engineering, vendor-talk]
aliases: [What It Actually Takes to Build a Software Factory, Tereza Tížková World's Fair Talk]
---

A 23-minute talk by [[Tereza Tížková]] of [[Factory AI|Factory]] at the AI Engineer World's Fair 2026, San Francisco (posted 27 Sep 2026). She defines the software factory as the whole software lifecycle run autonomously, not a swarm of coding agents, and gives three principles with a Factory product for each: stay **agnostic** (automatic [[Model Routing|model routing]], caching), be **autonomous** ([[Factory Missions|Missions]]: an orchestrator, workers in sequence and validators bound by a validation contract), and keep **improving** (a deferred context engine, [[Agent Readiness|agent readiness]] checks, plugins). It is a vendor talk: most numbers are Factory's own ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). Video: https://www.youtube.com/watch?v=vGCJ7diEtrw

## Key Points

### What a software factory is, and is not

- Questions the talk sets out to answer (slide "No one knows what software factory means"): what it is, build your own or outsource, how it works, what works in production, at what cost (00:54, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Factory says it has been building the concept "for quite a long time", and the technology now makes it possible "in production for enterprises like EY or Adobe" (01:08) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Definition (slide): "The software factory is the whole cycle of developing software that runs autonomously", drawn as signal → triage → plan → execute → validate, with an arrow back labelled "iterate". In speech: collect signals (user feedback, logs), prioritize, orchestrate, execute, validate, test in production, iterate, and keep improving and gaining knowledge and skills (01:25, slide with Factory's "Software Factory dashboard") ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Software Factory]].
- Why now (slide "The software factory wasn't possible two years ago"): a timeline from autocomplete (Copilot 2021) through code generation (ChatGPT, GPT-4, Cursor, first Factory, bigger context windows, first Devin) to the software factory (better reasoning, persistent environments, long-running Factory Missions, Claude Code, "token cost wars"). AutoGPT and BabyAGI had the continuous-loop idea in 2023, but hallucination, short context, weak reasoning and the lack of isolated environments for agents stopped it (02:06, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-02-06.jpg]]

- What it is not: "not just coding agent and it's not even a swarm of coding agents, even thousands of agents", because "writing code, that's the easy part"; and not a consultancy or abstract strategy. Factory's view is that an organization should "rebuild ... from ground up" to become a software factory rather than "invite a consultancy and just throw something in the middle" (02:55–03:48) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Slide "Adopting AI is not the same as being built on AI": 80% of engineering time is not writing code; a 12x gap between AI leaders and laggards, "still widening. You can't just SOMEHOW transform"; Accenture's cash-flow multiple fell from 30x to 10x in recent years (chart "AI Implementor Loses Its Sheen", a16z); 2x revenue for firms that "rewire around AI, not just adopt it" (a16z, 515 startups). Sources on the slide: METR time horizons, agent tool-call domain mix, a16z, Denisov-Blanch, Agarwal, Azaletskiy et al. (Stanford, ASE 2026), GitClear, DX (03:48, slide; not discussed in speech) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-03-48.jpg]]

- Three principles, compared with building a team of humans so that many agents testing, validating and iterating do not "end up as a big chaos": 1 Agnostic (independent of LLM choices and of how the organization already works), 2 Autonomous (give agents the right trust, permissions and governance, and let them run a long time), 3 Always improving (onboard agents like new hires with codebase understanding, structure and documentation, and let them gain and share knowledge) (03:50–05:06, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- She cites predictions that agents will run "even a year or more years without the human in the loop"; "that sounds ambitious", but Missions already run for weeks (04:22) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

### 1. Agnostic: routing and caching

- Builders of factory primitives must fit how people already work: across interfaces (slide: "Cloud, local, CI, or IDE — one agent"; "Switch environments, no rewrite"; "Portability beats lock-in"), connected to Slack and GitHub, and with "your subscriptions" (bring your own model keys, bring your own machine), because new frontier models and benchmarks arrive constantly and no one can predict which will win. A chart (Factory, Anthropic) shows agent tool calls by domain, about half in software engineering (05:10–05:42, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Coinbase example, slide "Token optimization is winning over just cost saving": a chart tweeted by Coinbase's CEO (Brian Armstrong, X, June 2026) shows AI spend (bars) falling while total company tokens (line) kept rising. The levers on the slide: better default models (GLM 5.2), not the frontier model for everyone; cache hit rate from 5% to 60%; "no limits on spend, but needs impact"; and routing (05:45–06:45, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Prompt Caching]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-36.jpg]]

- Factory's automatic model routing picks the most suitable model first and switches to another if the task fails ("it usually doesn't happen"). It helps more than cost: reliability (failover between providers), model fallbacks weighted by price and uptime, and speed, since open models are often faster (06:46, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Model Routing]].
- Benchmark, which she calls "very conservative" (slide: "Enterprise engineering benchmarks · Factory Router vs. Claude Opus 4.7"; full-session cost averaged over runs): on Terminal-Bench 2 the router reaches 99% of Opus 4.7's pass rate at 20% lower cost per session (80.5% of Opus cost per successful run); on Legacy-Bench 96% of the pass rate at 25% lower cost (78.8% per successful run). Slide headline: "Automatic routing can save over 25% of cost easily". Sources named: Mixture-of-Agents (Together AI), RouteLLM (LMSYS), Factory (07:18–07:46, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-06-46.jpg]]

- How the router works, in four parts: (1) assign the task; organizations can set permissions and default models per group (marketing, sales, engineering); (2) classify the task's difficulty from the prompt, the codebase, the tools in use and similar factors, "the magic of the routing"; (3) set a threshold of what is enough for the task; (4) pick the cheapest model predicted to clear it (07:46–08:40) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Slide "The magic of routing is in the classifier": for "Refactor auth middleware to use JWT validation", a `router-classifier` (about 2 s) reads the first user message, recent tool calls and repo signals and emits a scalar quality probability per model. Signal weights: message 0.30, recent tools 0.20, repo size 0.15, language mix 0.20, difficulty 0.15. Candidate scoring, sorted cheapest first against a threshold of 0.78: Kimi K2.6 ($, 0.81, chosen), MiniMax-M2.7 ($$, 0.88), Claude Opus 4.7 ($$$, 0.95). Kimi K2.6 then edits the middleware, writes 7 tests and opens a PR (07:46, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-07-46.jpg]]

- Questions users asked at launch (slide "Yes, but what if the routing is wrong?"): classification overhead, misrouting, is it slower or more expensive, what if it needs to upgrade to a better model, and how open models compete on caching. The hard part is to classify well enough not to switch often; even with a mid-task upgrade to a stronger model "you still overall are faster probably" (08:41) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Caching (slide "We pass caching discounts on end users"): Factory hosts open models on dedicated compute with US-based providers and uses caching on that compute. Diagram (recreated from a LangChain Deepagents article): turn 1 bills 5,200 tokens (system prompt, tools, skills) at full price; on turn 2 those 5,203 tokens are cached and billed at 10%, so "the second message can be 10x cheaper". Her point: open models can cache too when self-hosted, and the price passed to users "is just a pricing decision", not a technical challenge (09:21–10:10, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Prompt Caching]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-09-26.jpg]]

### 2. Autonomous: loops, done, and Missions

- Autonomy is "the core of the software factory". Slide "Loops have always been here, they just moved level up": each era had a loop with its own "done": mathematical induction (base case holds, inductive step proves k→k+1), the 1950s code loop (a boolean you hand-wrote evaluates true), the 2010s training loop (loss stops improving on held-out data), the 2023 tool loop, ReAct (model decides, or max steps reached), and the 2025 software factory loop ("spec passes tests + review + deploy"). "Core of loop is the same ... Even for nondeterministic agent, the scaffolding around it is still same primitives." She names the [[Ralph Loop]] as the known form; the question "is not the loop itself" but how you define done (10:10–10:46, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Loop Engineering]] and [[Definition of Done]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-10-16.jpg]]

- Open-ended example (slide "Example of the loop", a post by Dmytro Yaroshenko of Factory): "750mm Factory rotor logo, wall-mounted, on my Bambu X1C". From one prompt, Droid pulled the SVG, wrote parametric OpenSCAD, split the logo into 3×3 printable tiles with joinery, then "pushed back with a better design"; "hours of CAD replaced". Old loops had clear exit criteria; now tasks are nondeterministic, "basically open world", even physical, and verifying that the task was accomplished is "the difficult part" (10:46) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Slide "Loops aren't enough, they need to be verifiable": task length doubles about every 7 months, "but only at 50% reliability" (the METR time-horizon chart, which she calls "the scary chart"); reliability over long horizons is unsolved; problems of cheating, broken loops and unclear conditions. Cheating: if "done" is written wrongly, the agent tries to pass your tests instead of doing the work. Slide footnote: "Production missions: 14% run >24h, longest ran 16 days" (Factory, factory.ai/news/missions, 2026) (11:20–12:02, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[METR Time Horizon]] and [[Reward Hacking]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-12-02.jpg]]

- Factory Missions are long-running agent sessions ("we send the agent to the mission") that loop on a task until it is done, "even for weeks". The main agent is an orchestrator; it writes the conditions for done and assigns work to worker agents; validators review (12:03–12:35) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Factory Missions]].
- In a real 16-hour customer mission, validation took "even 40% of the whole process" (12:35) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Workers run "in a sequence. So they don't work in a swarm or parallel": each finishes something and passes it to the next, which gives "more fresh context and kind of fresh head", like a colleague checking your code. Each worker may still run parallel subagents for smaller tasks (web research, building files). Validators review the output and send feedback back to the beginning (12:35–13:40) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Multi-Agent Systems]].
- Slide "Neither validator wrote the code it's judging": the orchestrator writes a **validation contract** "before any code". Two validators check against it. The **scrutiny validator** is "a fresh reviewer that reads the code and trajectory: tests, typecheck, lint, and code review. Sees the code, but didn't write it." The **user-testing validator** is "the true black box: never reads the source. Drives the running app via computer-use and checks behavior against the contract. Example: Dummy dashboard vs functioning dashboard" (Factory, Missions architecture) (13:40–14:05, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Agent Verification]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-13-50.jpg]]

- Why the black-box validator matters: an engineer migrating codebases with Droid found that other products "created the product but it didn't work and wasn't interactive. It was just a dummy result"; the validator that clicked through the app showed it worked "and not just looking good in the code". She credits progress in computer use and persistent virtual machines for agents (14:05–15:07) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Slide "Example of a real mission watched live: 15h 43m" (a post by Vaibhav Nilkhan, shared with permission, showing Mission Control). The loop on the slide: orchestrator turns a goal into milestones and then commit-size features; workers ship in sequence; validators test and flag anything that should come back as new fix features; milestones are re-validated; it repeats until the quality bar is met (15:10, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- "Factory Missions run loops in the loop": a mission is one big loop made of the agents' smaller loops (15:22, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-10.jpg]]

### 3. Always improving: context, readiness, plugins

- "Context is the elephant in the room". Context bloat (slide): every MCP tool schema in every prompt, attention dilution, wrong tool picks between similar-sounding tools, and a window that fills faster and loses evidence to compaction. Enterprises use "hundreds" of tools (Figma, Notion, Gmail, Drive, Slack). Slide numbers: about 330 tools and about 47,000 tokens in a typical enterprise stack; 5.4% of sessions ever call an MCP tool (from 16.6% that start one) (15:39–16:28, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Context Failure Modes]] and [[Model Context Protocol]].
- Factory's **deferred context engine** applies progressive disclosure to tools: a compact capability index (names, sources, short descriptions), then 1. discover, 2. promote, 3. reuse: "full schemas load on demand, then stay warm in cache". "Nothing removed — the whole context graph stays reachable, just deferred until needed." Sources on the slide: Factory, Deferred Context Engine (May 2026); The Context Window Problem (Aug 2025) (16:35–17:15, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Progressive Disclosure]] and [[Tool Search]].
- Savings grow with the number of hidden tools (chart "Savings by hidden tool count, past 5 days", average tool-context reduction for MCP-triggered sessions): 1–5 tools −2.1% (a small cost), 5–20 15.4%, 20–50 21.0%, 50–100 30.5%, 100+ 50.8%. Speech: "you can save 50% of tokens or more" (16:46–17:22, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-15-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-16-46.jpg]]

- "In AI adoption, you either succeed big or fail big", "a bit of power law": with an unstructured codebase, turning into a software factory "can actually make you end up worse" and the code degrades, and AI mess compounds and is hard to undo. Slide: the gap between leaders and laggards has been 12x in the last 3 years and keeps growing; structured AI coding practices cut code-quality degradation from AI by 3x; a 30x productivity gap between leaders and laggards. Charts: "Impact of AI on Software Engineering Productivity" (median gain rising from April 2023 to April 2026, Q1–Q3 spread from 4.8% to 59% in July 2025, "widening gap: 12x increase"; 46 teams) and productivity gain by adopter quartile in April 2026 (+3.2%, +15.9%, +45.2%, +108.5%). Sources: Denisov-Blanch, Agarwal, Azaletskiy et al., Stanford (ASE 2026); GitClear; DX (17:25–18:18, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Factory Metrics]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-17-56.jpg]]

- **Agent readiness**, "a hygiene check of your codebase": there is "nice correlation" between the state of a codebase and how productive AI adoption becomes. Slide "Agent readiness is measurable": "We codified the 'reading between the lines' context for agents" in eight areas: 1. style and validation, 2. build system, 3. testing, 4. documentation, 5. dev environment, 6. observability, 7. security, 8. task discovery. The dashboard shows a level score over time, a pass rate by category, and checks such as naming consistency, cyclomatic complexity, large-file detection, dead-code detection, duplicate-code detection, code modularization enforcement and technical-debt tracking. Bigger customers run all checks and then follow recommended fixes (18:20–19:20, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Agent Readiness]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-18-18.jpg]]

- Unwritten team rules: you keep repeating to agents how you want things done, as a new hire learns rules "not really codified anywhere" by observing. Slide "Stop repeating to agents how you want things done": **Plugins**, reusable skill packages (prompts, tools, context in one install; dedicated skills for bug reports or risky actions); **Autowiki**, "auto-generated, always-fresh docs from your codebase"; **Context engine**, deferred context, scoped tools, structured user preferences. The screenshot shows `droid plugin list` and a plugin marketplace (19:20–20:20, slide) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Agent Skills]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-19-20.jpg]]

### What happens to humans

- Her answer to "will humans just lose jobs": humans move up levels, as before: from human computers, to programming languages, to coding agents with humans "very closely" in the loop, to software factories where people manage orchestrator, worker and validator agents "and we just monitor and decide what to build" (20:20–21:29) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). See [[Human-in-the-Loop]].
- "We should be as humans deciding what to build in the software, not how to build it" (21:30) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]).
- Slide "This could be agents instead": "Enterprises spend >50% of every workday on internal alignment" (meetings, alignments, decks, politics), with a "Coordination Tax Curve" in which productive time falls from about 90% of the day at 10 employees to about 30% at 100,000+. She expects AI to take "the annoying stuff" (getting context from everyone, status, syncs), not "the cool stuff" (21:48) ([[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]). The chart's source is not shown. See [[Theory of Constraints]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-21-48.jpg]]

## Entities

- [[Tereza Tížková]] (speaker), [[Factory AI]] (her company; products named: Droid, automatic model routing / Router, Missions and Mission Control, deferred context engine, Agent Readiness, plugins, Autowiki), [[Factory Missions]].
- [[METR]] (time-horizon chart), [[Model Context Protocol]] (tool schemas).
- Passing mentions: Claude Code and Cursor (timeline), EY and Adobe (customers), Coinbase and Brian Armstrong (spend chart), Accenture, a16z, Stanford (Denisov-Blanch et al.), GitClear, DX, Together AI (Mixture-of-Agents), LMSYS (RouteLLM), LangChain (caching diagram), Devin, AutoGPT, BabyAGI, Copilot, ChatGPT, GPT-4, models on slides (Claude Opus 4.7, Kimi K2.6, MiniMax-M2.7, GLM 5.2), Terminal-Bench 2, Legacy-Bench, Figma, Notion, Gmail, Drive, Slack, GitHub, Dmytro Yaroshenko and Vaibhav Nilkhan (authors of posts on slides).

## Concepts

- [[Software Factory]]: the whole autonomous lifecycle, not a swarm of coding agents.
- [[Model Routing]]: classifier, threshold, cheapest qualifying model, failover.
- [[Prompt Caching]]: caching discounts on self-hosted open models; Coinbase's 5% → 60% hit rate.
- [[Loop Engineering]], [[Ralph Loop]], [[Definition of Done]]: loops are old; "done" is the hard part.
- [[METR Time Horizon]], [[Long-Running Agents]], [[Reward Hacking]]: long runs, 50% reliability, cheating.
- [[Multi-Agent Systems]]: workers in sequence, not a swarm.
- [[Agent Verification]] and [[Validation Engineering]]: validation contract, scrutiny and user-testing validators.
- [[Context Failure Modes]], [[Progressive Disclosure]], [[Tool Search]]: context bloat and the deferred context engine.
- [[Agent Readiness]], [[Factory Metrics]]: codebase hygiene predicts AI adoption outcomes.
- [[Agent Skills]]: plugins as packaged skills.
- [[Human-in-the-Loop]], [[Progressive Autonomy]], [[Theory of Constraints]]: humans decide what to build; coordination overhead as the target.

## Notable Quotes

- "Software factory is not just coding agent and it's not even a swarm of coding agents ... generating code, writing code, that's the easy part." (02:55)
- "The question is not the loop itself but the question is how you define what it means to be done in the loop." (10:16–10:40)
- "They don't work in a swarm or parallel. The agents work in sequence." (12:35)
- "Neither validator wrote the code it's judging." (slide, 13:50)
- "Nothing removed — the whole context graph stays reachable, just deferred until needed." (slide, 15:54)
- "When adopting AI you either succeed big or you can fail big." (17:25)
- "We should be as humans deciding what to build in the software, not how to build it." (21:30)

## Transcript Corrections

- 00:36, 01:08 "Teresa", "Theresa" → "Tereza" (description, title).
- 02:06 "CH GPT lounge" → "ChatGPT launch" (context; slide timeline names ChatGPT).
- 02:06 "autog baby agi" → "AutoGPT, BabyAGI" (context: early continuous-loop agents of 2023).
- 02:06, 06:36, 07:18 "LMS", "LM provider" → "LLMs", "LLM provider" (VOCABULARY.md).
- 06:00 "token maxing" → "tokenmaxxing" (slide meme "TOKENMAXXING").
- 06:13 "to stop preferring the stuff every time" → "to stop prefilling the stuff every time" (Inference: context; the caching slide's "Skipping the prefill").
- 06:46, 14:05 "factory", "droid" → "Factory", "Droid" (wiki page [[Factory AI]], aliases).
- 13:50 "the liners types tests" → "the linters, types, tests" (slide: "tests, typecheck, lint").
- 15:39 "context blo" → "context bloat" (slide "Context bloat").
- 15:54 "log descriptions" → "long descriptions" (Inference: context, tool schemas and descriptions).
- 18:20 "llinters", "keep codebased screen" → "linters", "keep the codebase clean" (Inference: context).
- 19:55 "codify or auto which is automatically updating our documentations" → "codify, or Autowiki, which is automatically updating our documentation" (slide "Autowiki: auto-generated, always-fresh docs").

## Open Questions

- Sequence or parallel? Here Missions workers run "in a sequence ... not in a swarm or parallel", with parallel subagents only inside a worker; [[2026-06-15 Factory 2.0]] describes Missions as multi-agent execution "with work split into parallel tracks". Both are Factory sources three months apart. Inference: "parallel tracks" may refer to the subagents inside each worker, but neither source says so. See [[Factory Missions]]. The earlier May 2026 Factory talk also says features run serially, with parallelism only for read-only work ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- The routing headline ("save over 25% of cost easily") is the better of two results; the other benchmark shows 20%, and quality was 96–99% of Opus 4.7, not equal. Both are Factory's own benchmarks; Legacy-Bench is not described.
- The deferred context engine's "50% or more" applies to sessions with 100+ hidden tools; with 1–5 tools it costs 2.1%. The chart covers only MCP-triggered sessions over five days.
- The talk's slides cite "factory.com" while the description links factory.ai; the wiki's other Factory sources use factory.ai.
- The "Coordination Tax Curve" (21:48) and the agent-readiness correlation claim have no source shown; the 12x and 30x leader-laggard gaps are attributed to Stanford, GitClear and DX together, so which number comes from which study is unclear.
- DX's own talk at the same event reports a median PR-throughput gain of 7.7%, top performers "in the 70% range" and "nobody hit 2x", which does not obviously match the +108.5% top quartile on this slide; the metrics and studies differ ([[2026-09-30 The State of AI in Software Development]]; [[DX]]).
- 40% of a 16-hour mission spent on validation is one customer run; no distribution is given.
