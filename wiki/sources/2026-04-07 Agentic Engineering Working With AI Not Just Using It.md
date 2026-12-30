---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-01-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-02-22.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-02-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-04-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-05-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-06-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-10-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-11-52.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-15-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-16-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-17-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-17-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-18-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-21-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-22-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-25-22.jpg]]"]
related: ["[[Kilo Code]]", "[[Research Plan Implement]]", "[[Context Engineering]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Context Compaction]]", "[[Phase Boundaries]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Model Context Protocol]]", "[[Tool Search]]", "[[Worktree Isolation]]", "[[Agent Permissions]]", "[[Progressive Autonomy]]", "[[Model Routing]]", "[[Human-in-the-Loop]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Armin Ronacher]]", "[[Andrej Karpathy]]", "[[OpenClaw]]", "[[Matt Pocock]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-11-30 Context Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]"]
supersedes: []
superseded_by: []
tags: [software-factories, coding-agents, context-engineering, agentic-engineering, vendor-talk]
aliases: [Agentic Engineering Working With AI, Brendan O'Leary Agentic Engineering Talk, Kilo Code Agentic Engineering Talk]
---

A 27-minute recorded talk by Brendan O'Leary (Developer Relations Engineer at [[Kilo Code]], formerly many years at GitLab) on the AI Engineer channel, posted 7 Apr 2026. His thesis: treat a coding agent as "an energetic, enthusiastic, extremely well-read, often confidently wrong junior developer", so the engineer's job is [[Context Engineering]] (cost, the dumb zone past about 50%, poisoned context) and the [[Research Plan Implement]] loop, backed by modes, rules, `AGENTS.md`, skills and sparing MCP use. Much of the second half is a Kilo Code feature tour ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). Video: https://www.youtube.com/watch?v=BEKc4P87XKo

## Key Points

### Working with AI, not using it

- Most engineers cannot explain how they work with AI ("what you hand off, what you keep, how you decide in between"), though about 90% use AI tools (00:26). The slide's figure is "90% of tech workers now use AI at work", credited to the Google DORA Report ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- His timeline (01:16, slide "From autocomplete to teammates"): line completion in 2020, copilots that suggest functions in 2022 (GitHub Copilot), and from 2025 agents that break a task down, change files, run the tests and return a pull request ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- [[Armin Ronacher]] (slide: "creator of Flask"): "We are no longer just using machines, we are now working with them" (02:22). O'Leary adds that Ronacher says he gained "more than 30% of time in his day", because he knows what to hand off and what to keep: "He's directing the work. And that's the difference between using AI and working with AI. And that's what agentic engineering actually means" (03:55) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). Inference: the talk does not credit the term "agentic engineering"; the wiki dates it to [[Andrej Karpathy]] in February 2026 ([[2026-10-13 Modern AI Engineering Workbook]]).
- Mental model ([02:58](https://www.youtube.com/watch?v=BEKc4P87XKo&t=178s)): the agent is a fast, tireless, ego-free junior developer with huge breadth but no judgment; it does not know your business context or why you made an architecture decision three months ago, and "will confidently write code that is technically correct and contextually wrong" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- Slide "The Agent-Model Architecture" (02:58): a three-way collaboration of You (direction and judgment, "the thinking"), Agent (runs locally in your IDE: Kilo Code, Cursor, Claude Code) and Model (runs in the cloud: Claude, GPT, Gemini). Warning box: "Agents are an illusion — models are stateless. The only way to get better output is to put better tokens in" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-02-58.jpg]]

### Three context problems

- He opens with [[Andrej Karpathy]]'s definition of context engineering, "the delicate art and science of filling the context window with just the right information for the next step" (04:28, slide) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Context Engineering]].
- **Problem 1: context is expensive** (04:58). The whole chat history is re-sent as input tokens on every turn. Slide: 10K tokens about $0.03, 200K about $0.60, 600K $1.50+, 1M+ shown as skulls; "More context ≠ better results. You're paying for noise, not signal" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). The slide names no model or price basis.
- **Problem 2: more context makes the model worse** ([05:20](https://www.youtube.com/watch?v=BEKc4P87XKo&t=320s)). "The quality can degrade as you get over about 50% full", which he calls the "dumb zone around 50% context"; always-on MCP servers each load more tokens and push you there ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Context Rot]], [[Phase Boundaries]].
- **Problem 3: bad context poisons everything** ([06:00](https://www.youtube.com/watch?v=BEKc4P87XKo&t=360s), slide: "Once bad information enters the context window, the model treats it as ground truth — and builds on it"). Common sources: task mixing (leftover context from an unrelated task), outdated comments (stale docs and TODOs), massive debug logs, and compounding hallucinations. Steering an agent back after a wrong path does not work well, because the earlier wrong turns stay in the context and "you see those negative patterns creeping back in". The fix: "Start a new session. You can't think your way out of a poisoned context. Don't try to fix it — reset it" (06:00–06:58) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Context Failure Modes]].

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-05-20.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-06-00.jpg]]

### Four strategies and one habit

- Four strategies for managing context (07:12–08:31) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]):
  - **Persist** information outside the window: scratch pads, memory files, `AGENTS.md`.
  - **Select** only what this step needs: the right @-mentions for files, no unneeded MCP servers, data the human has curated.
  - **Compress**: summarize and trim once a long debugging session has found the problem, then refocus the agent on the fix.
  - **Isolate**: split work across agents or sessions; he ties the rise of parallel agents "in the past six or eight months" to this.
  - Inference: these are [[LangChain]]'s write, select, compress and isolate under other names ([[2025-07-02 LangChain Context Engineering for Agents]]).
- They are what he would tell a new engineering manager about a junior engineer. His story (08:58–10:22): interns built a patient-history iPad prototype from his Balsamiq wireframe, and it came back in Comic Sans with smiley-face placeholders "because that's what the spec had in it"; it was his fault for not saying what mattered ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- The habit that ties it together ([10:38](https://www.youtube.com/watch?v=BEKc4P87XKo&t=638s), slide): you need one default behavior, not all four strategies on every task. "One task per session"; "Watch the meter: if you're past 50%, you're already in the dumb zone. Wrap up or restart"; "When in doubt, restart: something feels off? Don't debug the AI." To restart, ask the agent to summarize the session for a new agent, read it to check it matches your understanding, and start fresh with it: "AI is really great at writing prompts for AI". Slide: "Frequent new sessions aren't a sign of confusion — they're a sign of discipline" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-10-38.jpg]]

### Research, plan, implement

- Of the many published workflows he keeps coming back to "one of the simpler ones", the research-plan-implement loop (11:20; the dropped section card calls it "The workflow that went viral on HackerNews"). He says he has compiled such workflow patterns at "path.kilo.ai" [?] ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Research Plan Implement]].
- The classic mistake (11:52, slide): "Hey AI, implement this feature" → jump straight to code → wrong assumptions, wasted time, frustration. On joining Kilo Code he ruled that its website would never show "just prompt and a whole lot of code flying by". What works: research → plan → implement, "understand first, explicit steps, execute with confidence". [[Dex Horthy]] on the slide: "A bad line of research = potentially hundreds of bad lines of code" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- **Research** (13:44) runs in Kilo's Ask mode, which "can't actually do anything. It can only chat", maybe read files: learn how the system works today, which files are involved, which patterns to mirror, how data flows, which edge cases matter. The output is a research document the human reads and agrees with before planning ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- **Plan** ([15:06](https://www.youtube.com/watch?v=BEKc4P87XKo&t=906s), slide; Architect mode): outline exact steps (files, functions, sometimes code snippets, "but not always is it a good idea"), include testing (how to verify after every change), be explicit about scope (what will change, what won't). The output is a plan file, often in a `plans/` folder: step-by-step instructions, specific code changes, test commands for each step, a rollback strategy, "so clear that even a 'dumb model' couldn't screw it up", so a smaller, faster or cheaper model can implement it ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Model Routing]].
- **Implement** (16:10, slide; Code mode): a new session given only the plan; execute step by step "no improvising", keep context low (a fresh task per major step), review each change before the next, commit frequently in small reversible changes. He treats local git as "my own first pull request review with my agents" before a real PR ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- Key insight (slide, 16:10): "Human review at research and planning stages is the highest leverage use of your time. By the time you're implementing, the hard thinking is done." Horthy again (17:32, slide): "AI cannot replace thinking. It can only amplify the thinking you have done — or the lack of thinking you have done" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Human-in-the-Loop]].

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-11-52.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-15-06.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-16-10.jpg]]

### Configuring the agent

- Modes (17:44, slide "Same model, different instructions — modes define the AI's role"): Ask (questions and exploration, "prevents overeager changes"), Code (file editing and implementation, "the workhorse"), Architect (planning and design). Rules at three levels: global (all projects), workspace (project-specific) and mode rules (behavior per mode) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- Settings to tune as you learn (18:28, slide "Start with defaults, then tune as you learn what works for your workflow"): agent behavior (modes, MCP servers, rules and workflows, skills), auto-approve (check-in frequency, read/write permissions, execution controls) and autocomplete. Questions he poses: run several agents at once? use worktrees and merge locally before a PR? what may the agent do without approval: read files inside or outside the workspace, run tests? ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Agent Permissions]], [[Progressive Autonomy]].
- Three buckets (19:21): modes (role-based configuration), `AGENTS.md` and skills. `AGENTS.md` is "quickly becoming the de facto standard" for always-on rules, and should hold "a minimal amount of information": conventions, build and test commands, testing requirements and checks before committing. Skills are on-demand "reusable kind of playbooks" for repeated workflows (his examples: motion graphics with Remotion, a periodic changelog), loaded when you say "let's use this skill for this task", while `AGENTS.md` is almost always in context ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Agent Instruction Files]], [[Agent Skills]].
- Kilo Code tips (21:02, slide): `@file`, `@commit`, `@URL`, `@terminal` mentions; `/mode`, `/newtask` ("start fresh with clean context") and `/condense` ("compress context when it gets long"); highlight code and right-click to add it to context; autocomplete in prompts as well as code; beyond the IDE in a CLI, cloud agents and a Slack bot ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Kilo Code]].

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-17-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-21-02.jpg]]

### MCP and internal APIs

- MCP (22:46, slide): "The fundamental problem: AI models only receive text and return text"; MCP is an "open-source standard from Anthropic" that connects AI to external resources, one server working with all supporting agents. Slide examples: GitHub MCP ("67 tools for issues, PRs, workflows"), Context7 (up-to-date framework documentation, past the model's knowledge cutoff) and Amazon ("thousands of internal MCP servers") ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Model Context Protocol]].
- "Each MCP server adds to your system prompt. If you don't use it, disable it — this is context engineering applied to tooling." A Postgres MCP left on during front-end work wastes tokens and may confuse the agent about whether it should touch the database ([23:51](https://www.youtube.com/watch?v=BEKc4P87XKo&t=1431s)–24:19) ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).
- Four ways to give agents internal platform APIs (24:34): use an existing OpenAPI or Swagger spec; otherwise convert the docs to markdown saved in `AGENTS.md` or elsewhere in the repo; for fast-changing APIs, a reference URL the agent fetches each time; for complex multi-step, multi-system workflows, build your own MCP server ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-22-46.jpg]]

### Working alongside the agent

- Slide "Working Alongside Kilo" (25:22): the problem is editing the same files the agent is working on; the solution is Kilo's CLI parallel mode with git worktrees: "You work here" (main directory), "Kilo works here" (`.kilocode/worktrees/`), "Review Kilo's work as a separate PR", the way you would review a junior engineer's code ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]). See [[Worktree Isolation]].
- Close (26:16): pick one tool and get "lots of reps" to learn what you can trust the models to do; try the research, plan, implement, feedback loop. Some senior engineers say they are "having more fun programming now than I've had in years" ([[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]).

![[raw/assets/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda/00-25-22.jpg]]

## Entities

- [[Kilo Code]] (the speaker's employer and the product demonstrated); speaker Brendan O'Leary (no page of his own: one vendor talk).
- [[Armin Ronacher]], [[Andrej Karpathy]], [[Dex Horthy]] (quoted on slides), [[OpenClaw]] (Kilo's KiloClaw focus).
- Passing mentions: GitLab, GitHub Copilot, Google DORA Report, Cursor, Claude Code, Balsamiq, Context7, GitHub MCP, Amazon, Postgres MCP, Swagger, VS Code, JetBrains.

## Concepts

- [[Research Plan Implement]], [[Context Engineering]], [[Context Rot]], [[Context Failure Modes]], [[Context Compaction]], [[Phase Boundaries]], [[Agent Instruction Files]], [[Agent Skills]], [[Model Context Protocol]], [[Tool Search]], [[Worktree Isolation]], [[Agent Permissions]], [[Progressive Autonomy]], [[Model Routing]], [[Human-in-the-Loop]].

## Notable Quotes

- "Think about your AI agent as an energetic, enthusiastic, extremely well-read, often confidently wrong junior developer." (02:58)
- "They'll confidently write code that is technically correct and contextually wrong." (03:55)
- "He's directing the work. And that's the difference between using AI and working with AI." (03:55)
- "Turns out that AI is really great at writing prompts for AI." (10:38)
- "Human time at the planning and research phases is really the highest leverage use of your time." (16:41)
- Slide: "You can't think your way out of a poisoned context. Don't try to fix it — reset it." (06:00)

## Transcript Corrections

- 03:55 "Armand" → "Armin [Ronacher]" (slide at 02:22, wiki page)
- 17:32 "how we can figure our agents" → "configure our agents" (context)
- 19:21 "skills.md" → `SKILL.md` / skills (VOCABULARY.md, wiki page [[Agent Skills]]); kept as "skills" in prose
- 20:24 "making motion graphics with their motion" → "with Remotion" (Inference: context, a React motion-graphics framework with a published skill; VOCABULARY.md lists Remotion)
- 21:01 onward "Kilocode" → "Kilo Code" (slide, description)
- 23:16 "context seven" → "Context7" (slide, VOCABULARY.md)
- 24:34 "OpenAI open API spec" → "OpenAPI spec" (context, paired with "Swagger spec")
- 25:48 "Openclaw and Kiloclaw" → "[[OpenClaw]]" (wiki page) and "KiloClaw" (Inference: product name casing)

## Open Questions

- "path.kilo.ai" [?] (11:20): the site where he says he compiled workflow patterns, as heard; no slide shows it.
- Dumb zone threshold: O'Leary puts it at "about 50% full" (05:20, 10:38); [[Matt Pocock]] at "around 40%" or about 100K tokens, crediting [[Dex Horthy]] ([[2026-04-24 Full Walkthrough Workflow for AI Coding]]); HumanLayer keeps window use at 40-60% ([[2026-11-30 Context Engineering Research]]). Rules of thumb, none measured. Recorded on [[Context Rot]] and [[Phase Boundaries]].
- New session vs steering back: O'Leary says not to steer a derailed agent but restart with a summary; Anthropic's speakers (May 2026) moved to one continuous session with compaction, calling it "up to your use case and your evals" ([[2026-05-18 Build Agents That Run for Hours]]). Recorded on [[Context Compaction]].
- What `AGENTS.md` should hold: O'Leary lists conventions and build and test commands, and even internal API docs converted to markdown; [[Lydia Hallie]] (November 2026) keeps only what the agent "cannot see from your code" ([[2026-11-12 Rethinking Claude Code Best Practices]]). Recorded on [[Agent Instruction Files]].
- GitHub MCP size: the slide says 67 tools; the research notes report about 93 tools and 55,000 tokens per session ([[2026-11-30 Tool Engineering Research]]). Different versions or configurations, probably. Recorded on [[Model Context Protocol]].
- The cost slide gives no model or per-token price, so its dollar figures are illustrative.
- The Ronacher "more than 30% of time" figure is relayed with no source shown.
- A vendor talk: the tips and the roadmap (VS Code, a re-architected JetBrains extension, a new CLI, App Builder and Cloud Agents) are Kilo Code's own and are not compiled beyond [[Kilo Code]].
