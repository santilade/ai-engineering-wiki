---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-06-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-08-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-17-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-20-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-22-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-27-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-29-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-23-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-28-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-30-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-32-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-35-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-35-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-37-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-39-26.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-43-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-43-34.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-44-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-48-48.jpg]]"]
related: ["[[Thariq Shihipar]]", "[[Anthropic]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Bash Is All You Need]]", "[[Agentic Search]]", "[[Harness Engineering]]", "[[Tool Engineering]]", "[[Code Mode]]", "[[Loop Engineering]]", "[[Agent Verification]]", "[[Deterministic Agent Guardrails]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Context Engineering]]", "[[Context Compaction]]", "[[Memory Engineering]]", "[[Multi-Agent Systems]]", "[[Code Review Agents]]", "[[Agent Permissions]]", "[[Agent Sandboxing]]", "[[Lethal Trifecta]]", "[[One-Way and Two-Way Doors]]", "[[Retrieval-Augmented Generation]]", "[[Agent Instruction Files]]", "[[Prototyping]]", "[[Structured Outputs]]", "[[Issue Triage]]", "[[Bitter Lesson]]", "[[Error Analysis]]", "[[2026-07-06 Field Guide to Fable]]", "[[Computer Use]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[Text-to-Query]]", "[[Bun]]", "[[Lovable]]", "[[Cloudflare]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, agent-harness, tool-engineering, workshop, anthropic]
aliases: [Claude Agent SDK Full Workshop, Thariq Shihipar Agent SDK Workshop, Agent SDK Workshop]
---

A hands-on workshop of about 1 h 52 min by [[Thariq Shihipar]] of [[Anthropic]] on the [[Claude Agent SDK]] (posted 5 Jan 2026 by the AI Engineer channel; the on-screen clock in the demo reads Saturday 22 November). About an hour and a half is his "Anthropic way to build agents" with audience Q&A: Unix primitives (bash and the file system) over bespoke tools, the gather context / take action / verify work loop, and creative design of the agent's search interface. The last half hour prototypes a Pokémon agent in [[Claude Code]] and wraps it in a 50-line SDK script ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). Video: https://www.youtube.com/watch?v=TqC1qOfiVcQ

The video's chapter titles and AI summary do not match the talk (there is no "XML parsing" step, no Agent class built from scratch, no "ReadOnly vs ReadWrite" section), so this page follows the transcript and the slides, not the chapters. See Open Questions.

## Key Points

### From features to workflows to agents

- AI features evolved from single LLM calls ("categorize this"), to workflows with fixed structure (label an email; index a codebase for RAG and return the next completion), to agents. Agents "build their own context, ... decide their own trajectories, are working very very autonomously"; [[Claude Code]] is "the canonical agent" and, for him, the first true agent, the first time he saw an AI work for 10, 20 or 30 minutes (01:58–03:46) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The SDK supports both. An agent is like Claude Code: you talk to it in natural language and it acts flexibly. A workflow is like Anthropic's GitHub Actions: inputs and outputs are defined closely ("take in a PR and give me a code review"). Structured outputs had just been released for the SDK (20:38–21:31; frame 00:20:38) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Structured Outputs]].
- Anthropic builds even workflow-like automations as agents: its issue-triage bot is "a pretty workflow-like thing", but to triage it needs to clone the codebase, sometimes spin up a Docker container and test, so the middle steps are "free-flowing" and only the end is structured output (11:48–12:39) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Issue Triage]].

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-20-38.jpg]]

### Why the SDK is built on Claude Code

- The SDK "is actually built on top of Claude Code", because when building agents at Anthropic "we kept rebuilding the same parts over and over again" (03:46–04:18) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- After Claude Code shipped, engineers used it, then finance, data science and marketing people did: "people were using Claude Code for non-coding tasks". The reason it works for non-coding tasks: "spoiler alert, it's like the bash tool" (07:03–07:38) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Lessons from deploying Claude Code at scale (tool-use errors, compacting) are baked in, so "the Claude Agent SDK is quite opinionated"; "one of the big opinions is the bash tool is the most powerful agent tool" (07:38–08:26) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The architecture slide (frame 00:06:04, "9/ Application"): Your Application on top of the Claude Agent SDK; a harness of **Tools** (MCP, Custom, File System), **Prompts** (Core Agent, Custom, Workflows) and **File System** (Process Files, JIT Code, Ex Output), all under **Skills**; **Enhancements** (Subagents, Web Search, Research Mode, Auto Compacting, Hooks, Memory); models Haiku ("Fastest with near-frontier intelligence"), Sonnet ("Smartest for complex agents/coding") and Opus ("Exceptional model for deep thought"). The slide's advice: "Focus on your unique value - build the user experience and domain workflows that differentiate your product" ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Harness Engineering]].
- "One of the key insights we had through Claude Code" is that context is "not just a prompt, it's also the tools, the files, the scripts that it can use"; the file system is "a way of context engineering" (05:15) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Context Engineering]].
- Popular uses he lists: software agents (reliability, security, incident triage, bug finding), site and dashboard builders, Office agents, legal, finance and health care agents (06:04–06:36) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "Every agent has a container or is hosted locally", because it needs a file system and bash: "a very very different architecture" from serving one web app to a million people; Claude Code on the web gives each user their own container (09:20, 48:36–49:30) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- His analogy: the agent SDKs are "the React of agent frameworks". Like React's JSX and bundler, the sandbox container is annoying, "but it just works", and Anthropic builds its own agents on it (39:18–40:25) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Claude.ai is converging: doc creation spins up a file system and generates spreadsheets and PowerPoint files with code, and with skills and the memory tool it is "more and more file system built"; "we're in the midst of ... merging our agent loops" (42:54–43:24) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-06-04.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-08-26.jpg]]

### Bash is all you need

- "The Anthropic way to build agents" on the SDK: Unix primitives (bash and the file system), agents that build their own context, and code generation for non-coding tasks such as generating docs, querying the web and data analysis (08:26–09:20) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Bash Is All You Need]].
- "Bash is what makes Claude Code so good." Bash "was the first code mode": it lets the agent store tool results in files, store memory, generate scripts and call them, compose `tail` and `grep`, and use existing software such as FFmpeg or LibreOffice (15:45–16:45) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Code Mode]].
- A naive harness adds a search tool, a lint tool, an execute tool, "n tools", one per new use case. Instead Claude uses `grep`, finds your package manager and runs `npm run lint`, and offers to install ESLint if you have no linter (16:45–17:12; slide "Bash is all you Need": "instead of having Search, Lint, Execute, etc. tools. We have: grep, tail, npm run lint") ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Email example: "How much did I spend on ride sharing this week?" With only a search tool the agent gets 100 Uber and Lyft emails and must reason over them, like reading a stack of papers. With bash and a Gmail search script it can save results to a file, `grep` for prices, add them, and check its work by storing prices with line numbers and tracing each back (17:26–18:51) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Other examples: combine an inbox API and a contacts API to list who emailed this week ("enough bash that it is code gen"; "bash is ostensibly a code gen tool"); find every moment an earnings call mentions "quarterly results" by slicing the video with FFmpeg and analyzing with `jq` (19:54–20:19) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Code generation for non-coding, explained: asked for the weather and what to wear, Claude Code may write a reusable script that calls a weather API, gets your location from your IP, and calls a subagent for recommendations; "composing APIs is ... the high-level way to think about it" (10:24–11:23) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Anti-pattern: hosting the bash tool in a separate virtualized place that does not share the agent's file system, so bash cannot read a file a tool result saved. Custom scripts should sit in the file system, be named in the system prompt, and have a `--help` so the model can discover subcommands progressively (40:52–41:56) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Progressive Disclosure]].
- His habit: save every tool call's result to the file system and have the tool return the path, so the agent can search across it and recheck its work; long outputs are moving to the file system in Claude Code too (29:40–30:38) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-17-26.jpg]]

### Tools vs bash vs code generation

- The slide (frame 00:27:54): **Tools**: pros "Highly structured, highly reliable"; cons "High context usage, not composable". **Bash**: pros "Composable, static scripts, low context usage"; cons "Longer discovery time, slightly lower call rate". **Code Gen**: pros "Highly composable, dynamic scripts"; cons "Needs linting & possibly compilation, careful API design" ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Tool Engineering]].
- Tools give the fastest output with the fewest errors and retries, but an agent with 50 or 100 tools fills its context and "gets a little bit confused", with no discoverability. Bash costs discovery time: with a Playwright CLI the agent must run `playwright --help` every time, which saves context but adds latency (25:47–27:15) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Use tools for atomic actions that need a lot of control: Claude Code writes files with a write tool, not bash, so the user can see and approve the output, and write is not composed with other things. Sending an email, and any irreversible change, belongs in a tool. Use bash for composable actions (search a folder, GitHub, lint, memory). Use code generation for highly dynamic logic and composing APIs: data analysis, deep research, reusing patterns (27:54–29:11; frame 00:29:12) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Database example: a query tool fits a very structured database holding user-sensitive data, where inputs and outputs must be fixed and the rest masked. For full SQL use bash or code gen, because the model fixes its query mistakes by running it, reading errors and iterating. His default: give the agent as much database access as possible, limit write access with specific rules, and give feedback when it tries something it cannot do (43:56–46:02) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "We built a bash tool parser, and that's a super annoying problem, but we need to solve that in order to let the agent work generally"; the same holds for understanding what a database query does (46:02–46:32) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "Unfortunately, there's no single best practice ... This is kind of a system design problem" (44:22) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-27-54.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-29-12.jpg]]

### The agent loop: gather context, take action, verify work

- "The number one ... meta learning for designing an agent loop to me is just to read the transcripts over and over again": every run, ask what the agent is doing, why, and how you can help it (21:31–22:03) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Error Analysis]].
- The loop slide (frame 00:22:20, "Claude Agent SDK Loop"): Gather context → Take action → Verify work, and back. "Not the only way to build an agent, but ... a pretty good way to think about it." Gathering context is the step people "skip ... or underthink" (22:20–23:17) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Loop Engineering]].
- Verifiability picks good agent candidates: "if you can verify its work, it's like a great candidate for an agent". Code verifies by linting, compiling and running; deep research is less verifiable, and citing sources is one step toward it. "The ones that are closest to being very general are the ones with the verification step that is very strong" (23:17–24:16) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Agent Verification]].
- Plans are optional: insert one between gathering context and taking action; it helps step-by-step thinking but adds latency. The SDK ships to-do tools the agent maintains and checks off, which you can display (24:45–25:20) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- You do not enforce the steps: Claude Code's prompt just says gather context, read files, run linting. A read-only question needs no verification step, so "let the agent be intelligent" (01:22:13–01:23:00) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Give the agent a computer, not papers: locked in a room for six months and sent tasks, "I'd rather just be like, 'Hey, just give me a computer, give me the problem, let me search it and figure it out'" (01:04:39–01:05:33) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-22-20.jpg]]

### Designing agentic search: the spreadsheet exercise

- Exercise: a spreadsheet agent. What is the best way to search it, take action in it, and verify (lint) it? (50:54–51:26) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Agentic Search]].
- Ideas from the room and from him: `grep` the headers, `awk`, convert the CSV so SQLite can query it, a search interface that takes range strings like `B3:B5` (syntax the model knows from spreadsheet formulas), or XML queries, since XLSX files are XML underneath (53:22–01:00:15) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "If you can translate something into an interface that the agent knows very well, that's great": a data source turned into SQL is one the agent "really knows how to search" (55:40) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Preprocessing improves search: translate the data into a queryable format, or have another agent annotate the spreadsheet with metadata the main agent can search (57:25–58:01) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "Gathering context is really really creative": "if you've only tried one iteration, it's probably not enough"; try SQL, grep, awk, keep a few tests across the variants, "see what the agent likes"; "it's going to be different for each case" (01:00:15–01:01:18) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Make the problem "as in-distribution as possible": the model knows what a DCF is and what SQL is; your problem is out of distribution somewhere, and the job is to "massage it" toward what the model knows; a skill can add knowledge (01:01:18–01:02:19) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Taking action often wants the same API as gathering context (insert into an array, run SQL, edit XML) (01:02:50) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Huge spreadsheets: never read the whole sheet into context; do what a person does: Ctrl-F "revenue", check each hit, keep a scratch pad sheet with references, navigate to other sheets. Accuracy drops as data grows, as Claude Code "is worse in larger codebases than it is in smaller codebases" (01:12:46–01:15:10) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "Models are grown and not designed"; building the loop is "kind of like riding a horse", an organic feel for signals rather than a science (56:31–56:58, 01:02:19) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Verification everywhere

- "The best form of verification is rule-based": a null-pointer check, does it lint, does it compile; "as many rules as you can, try and insert them" (01:07:45–01:08:10) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Claude Code example: if the agent tries to write a file it has not read (not in the read cache), the harness throws an error: "you haven't read this file yet. Try reading it first". A deterministic check inserted into verification (01:08:10–01:08:41) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Deterministic Agent Guardrails]].
- Then subagents can check the main agent's work. Avoid context pollution: do not fork the context, start a new session and prompt it adversarially, for example "this output was made by a junior analyst at McKinsey ... critique it" (01:08:41–01:09:39) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Code Review Agents]].
- Where to verify: "everywhere you can", not only at the end. Rules mid-loop (search under 1,000 or 10,000 columns, do not insert a huge row): "throw an error and give it feedback", because "the great thing about the model is it listens to feedback" (01:20:58–01:22:13) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Hooks are "a way of doing deterministic verification in particular, or inserting context", fired as events and registered in the SDK. Examples: verify the spreadsheet each time; after every tool call, insert the changes the user made to the spreadsheet meanwhile, as live context (01:47:07–01:48:03) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- When the model "knows" an answer and skips your data (it answered from memory instead of running a script), a hook can check that a script was written and reply "please make sure you write a script, please make sure you read this data", like Claude Code's read-before-write rule (01:49:13–01:50:20) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Reversibility and state

- "How reversible is the work" is "a really good intuition" for which domains suit agents. Code is reversible through git ("I don't type git commands anymore"). Computer use is not: order a Pepsi instead of a Coke on DoorDash and you cannot click back; the state machine has grown and mistakes compound (01:10:36–01:11:42) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[One-Way and Two-Way Doors]].
- The engineer's question: "can you turn this into a reversible state machine", with checkpoints the user, or even the model, can return to. Someone gave a coding agent a "time travel tool" (01:11:42–01:12:43) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Context: subagents, clearing, memory

- Subagents are "a very very important way of managing context": they do a lot of work and return only the answer. A search subagent for "revenue in 2026" can search the internet and the spreadsheet; the main agent "just needs to see the final result" (01:06:00–01:07:19) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Multi-Agent Systems]].
- Parallel subagents: "spin up three sub agents to do this task" works in Claude Code and the SDK; for a big spreadsheet, one read subagent per sheet returns a summary, and the main agent may spin off more. Parallel bash in subagents raised race conditions Anthropic had to solve; "sub agents are great primitive in the agent SDK and I haven't seen anyone do it as well" (01:18:14–01:19:44) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Think at the level of "what sub agents do I need", "how do I create an agentic search interface", "how do I verify its work", not how to spawn a process or build a compactor: "any time you spend ... solving lower-level problems, you're probably not delivering value to your users" (01:19:44–01:20:30) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- On compaction: people tell him "I'm on my fifth compact"; he has "almost never done a compact" and forces one only to test the UX. He clears often, because in code the state is in the files: "look at my outstanding git changes ... help me extend it". For non-technical users the harness must do it: reset per question, compact on its own, keep state in the artifact, store preferences. "You probably don't need ... million contexts ... You just need good context management UX design" (01:15:39–01:17:35) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Context Compaction]].
- Memory: he does not know the memory tool's implementation, but it uses the file system; in the SDK "I would just create like a memories folder or something and tell it to write memories there" (47:33–48:08) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Memory Engineering]].

### Skills

- Skills let the agent take on longer, complex tasks by loading context; they are "just a collection of files", folders the agent can `cd` into and read, which makes them file-system and bash built. Asked for a docx, the agent reads the SKILL.md, writes scripts and keeps going (31:13–33:40) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Agent Skills]].
- Good for "repeatable instructions that need a lot of expertise": the front-end design skill is "a very detailed and good prompt" from Anthropic's best AI front-end engineer (31:44–32:13) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- "Skills are a form of progressive context disclosure", like preferring bash over plain tool calls. Skill vs API, or SKILL.md vs CLAUDE.md: no general rule, "read the transcript and see what your agent wants"; if it thinks about the API better as an `api.ts` file, do that (33:10, 36:48–37:43) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Progressive Disclosure]].
- Skills need bash and a (virtual) file system, so "the agent SDK is like basically the only way to really use skills to their full extent right now". Claude Code's plugin marketplace (`/plugins`) also works with the SDK, more "a discovery system" than a paid market (37:43–38:41) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Will skills be absorbed by the model? The model gets better at a wide range of tasks, and "skills are the best way to give it out of distribution task" (34:07–34:42) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The later deck slides visible in the sidebar are titled "Bundled Files", "Not just for Markdown..." and three "Progressive Disclosure" slides (frame 01:48:48) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Security: Swiss cheese defense

- Permissions on an all-powerful bash tool follow "the Swiss cheese defense": defenses on every layer that together block everything. Model layer: alignment (he points to Anthropic's recent reward-hacking paper). Harness layer: permissioning, prompting, and an AST parser for the bash tool, so the harness knows "fairly reliably what the bash tool is actually doing" ("definitely not something you want to build yourself"). Last layer: sandboxing of network requests and of file-system operations outside the allowed folder (12:39–14:35) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Agent Sandboxing]] and [[Agent Permissions]].
- He relates it to "the lethal trifecta" (admitting he gets the definition "a little bit wrong"): an attacker still needs to exfiltrate information, so sandboxing the network is a good defense (14:35–15:03) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Lethal Trifecta]].
- Hosting on a sandbox provider (Cloudflare, Modal, AWS, DigitalOcean) adds their security and keeps the agent off a machine with your secrets (15:03–15:32) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Role-based access: scope it where you provision credentials: temporary, scoped API keys per agent, sometimes a proxy that inserts the keys to prevent exfiltration, and back-end checks that give the agent its own feedback (46:32–47:33) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Anthropic internally does not run YOLO mode, "we just have a higher security posture" (19:18) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Prototype in Claude Code, then productionize

- The slide (frame 01:23:40, "Prototyping on the Agent SDK"): "We released the Agent SDK because we realized people at Anthropic were using it to do general tasks. Try and prototype your app using Claude Code first. E.g. write scripts, install libraries & scripts. Use custom claude.mds. You should be able to see functionality about this ... Using the Claude Agent SDK to productionize it." ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Prototyping]].
- "Your agent at the end should be simple, but simple is not the same as easy." Give Claude Code your API, a key and a task, watch what it does and iterate; this skips to the hard domain problems (data organization, agentic search, database guardrails), and "you should have high conviction by the end of it". The code should be small but "elegant ... what the model wants" (01:23:40–01:25:59) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- After prototyping: summarize what worked into the CLAUDE.md, keep the helper scripts, and write a short `agent.ts` to run it (01:48:39–01:49:13) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Agent Instruction Files]].

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-23-40.jpg]]

### The Pokémon demo

- Why Pokémon: thousands of Pokémon, each with many moves, behind a custom PokéAPI, a stand-in for the audience's own unusual APIs; the goal is an agent that chats about Pokémon and helps build a competitive team (01:25:59–01:27:18) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Step 1, by prompt only: "go search PokéAPI for its API and create a TypeScript library". Claude Code generated modules (Pokemon, Move, Berry, Evolution, Location, plus a Smogon module) and a CLAUDE.md that describes the SDK, tells the agent to write scripts in `examples/` and run them, and gives example snippets (listing with pagination, species then evolution chain, type effectiveness) (01:28:48–01:30:18; frames 01:28:48, 01:30:18) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- He prototypes in Bun because it runs TypeScript without a compile step and has linting built in, "so the agent doesn't need to remember to compile"; TypeScript is "better for generation, cuz it has types" (01:31:32) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The comparison: a tools-only version on the Messages API with tools Claude also generated (`get_pokemon`, `get_pokemon_species`, `get_pokemon_ability`, `get_pokemon_type`, `get_move`); "it doesn't want to make 100 tools". Asked for the generation 2 water Pokémon, it made one call per Pokémon and listed Totodile, Croconaw, Feraligatr. Logging every tool call "is very very important" (01:30:18–01:32:36; frame 01:32:10) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- In Claude Code, the first try answered from the model's own knowledge ("Oh, I think it just knows ... Pokémon is slightly in distribution"). Asked to "write a script", it wrote one that checked 200+ Pokémon against the PokéAPI and returned 18 generation 2 water types, saved as `gen2-water-pokemon.js` with error handling and rate limiting. It wrote JavaScript at the repo root rather than using his library, which he blames on an unspecific CLAUDE.md (01:33:42–01:37:36, 01:48:39; frames 01:35:20, 01:37:36) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Team building: a 130 KB Smogon text file of usage statistics (moves, teammates, counters) in `data/`. Prompt: "look at the data folder, I want to make a team around Venusaur, can you give me some suggestions based on the smogon data". Claude Code ran `find`/`ls`, grepped for Venusaur, which also surfaced Pokémon that mention it (teammates, counters), and wrote an analysis script; it proposed a move set and teammates (Snorlax, Clefable, Raikou, Tyranitar, Skarmory). "This is all based on a text file", which "is actually pretty good for Claude Code" (01:38:03–01:44:38; frames 01:39:26, 01:43:34, 01:44:10) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The SDK wrapper `agent.ts` is "like 50 lines ... mostly just random boilerplate": `import { query } from "@anthropic-ai/claude-agent-sdk"`, a call with model `sonnet-4-5`, a working directory, a prompt, and a hook that blocks writing `.js` or `.ts` files outside `custom_scripts` with the message "Security policy: Script files can only be written to the custom_scripts directory" (01:39:54–01:40:54; frame 01:43:14) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). Inference: the option and hook names on screen (`workingDirectory`, `preExecution`) were generated in the demo and may not match the SDK's documented API.
- "Claude Plays Pokémon" agentic variant: give the agent access to the ROM's memory (Pokémon Red is well reverse-engineered) so it can find its party and the map by searching memory; a Node.js Game Boy emulator exists. The real Claude Plays Pokémon is kept "a pure reasoning task" (01:36:36–01:37:32, 01:45:08) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-28-48.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-30-18.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-32-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-35-20.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-35-56.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-37-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-39-26.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-43-34.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-44-10.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-43-14.jpg]]

### Deploying an SDK agent

- Two ways to ship: a local app ("local apps might be coming back with AI", as Claude Code itself runs on your computer), or a sandbox per user at a provider; Cloudflare's example is roughly `sandbox.start` then `bun agent.ts` (01:40:54–01:42:15) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Adaptive UI: run a dev server in the sandbox that exposes a port; the agent edits code and it live-refreshes while the user works in the site. "This is how a lot of like site builders like Lovable ... work" (01:42:15–01:43:07) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Agents talking to agents: "we probably don't need to reinvent ... a new communication system"; agents are good with HTTP requests, bash tools, API keys and named pipes; someone built a virtual forum where agents post and reply (49:30–50:27) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- Monetization: agents are "kind of pricey" now, so charge fewer people more for hard problems; first make sure people want to pay; subscription or token-based depends on usage (Claude Code mixes rate limits with usage-based pricing beyond them). "Think about [it] up front ... because it's hard to walk back" (01:45:38–01:46:39) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### Large codebases and rewrite cadence

- For 50M+ line codebases where grep struggles: semantic search is "more brittle", needs indexing, and "the model's not trained on semantic search", while grep is. Customers with large codebases use good CLAUDE.md files, start in the right directory, and add verification steps, hooks and lints; Anthropic dogfoods Claude Code with no custom index. Will the custom index you build go away in a couple of months? "Generally yes" (01:50:31–01:51:58) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Retrieval-Augmented Generation]] and [[Agentic Search]].
- He rewrites his agent code about every six months, because he has "baked in some assumptions" that capabilities have overtaken; the SDK tries to "advance with capabilities" since it rides on Claude Code (34:42–35:25) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]). See [[Bitter Lesson]].
- "We can write code 10 times faster. You should throw out code 10 times faster as well." For startups this is the main advantage over large companies with six-month incubation cycles that are "stuck in the past" of agent capabilities (35:25–36:20) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

### References on screen

- "Useful resources" (frame 01:48:48): "Building agents with the Claude Agent SDK" (Anthropic Engineering, published Sep 29, 2025; https://www.anthropic.com/engineering/building-agents-with-the-claude-agent-sdk) and "Code execution with MCP: Building more efficient agents" (published Nov 04, 2025; https://www.anthropic.com/engineering/code-execution-with-mcp). Neither post is ingested in this wiki ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- The slide's speaker notes, visible on screen: "The model is already good at leaving notes for its future self. You can guide it through it, to write these notes in a specific Markdown file, but for checking things off a list we recommend a structured format, like a JSON file" (frame 01:48:48) ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).
- SDK docs from the description: https://platform.claude.com/docs/en/agent-sdk/overview ([[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/01-48-48.jpg]]

## Entities

- [[Thariq Shihipar]]: speaker, Anthropic; works on the Claude Agent SDK.
- [[Anthropic]]: builds its own agents and automations on the SDK.
- [[Claude Agent SDK]]: the subject; built on Claude Code.
- [[Claude Code]]: the canonical agent, the prototyping tool and the SDK's base.
- Mentioned in passing: Cloudflare, Modal, AWS, DigitalOcean (sandbox hosts), Lovable, PokéAPI, Smogon, Bun, FFmpeg, LibreOffice, jq, Playwright CLI, Claude Plays Pokémon, Adam Wolff (Inference; gave a QCon talk on the bash tool), Barry (Inference: Barry Zhang, a skills talk the day before).

## Concepts

- [[Bash Is All You Need]]: his central opinion; bash as the first code mode.
- [[Tool Engineering]] and [[Code Mode]]: tools vs bash vs code generation.
- [[Agentic Search]]: designing the search interface (SQL over CSV, range strings, preprocessing), grep vs semantic search.
- [[Loop Engineering]]: gather context, take action, verify work; read the transcripts.
- [[Agent Verification]] and [[Deterministic Agent Guardrails]]: rules first, verify everywhere, hooks, read-before-write.
- [[Code Review Agents]]: adversarial verification subagent in a fresh context.
- [[Harness Engineering]]: the SDK harness slide; spend time on domain problems, not harness plumbing.
- [[Context Engineering]], [[Progressive Disclosure]], [[Agent Skills]]: the file system as context; `--help`; skills as folders.
- [[Context Compaction]]: he almost never compacts; clear and read the git diff.
- [[Memory Engineering]]: a memories folder in the file system.
- [[Multi-Agent Systems]]: subagents to protect context; parallel read subagents.
- [[Agent Permissions]], [[Agent Sandboxing]], [[Lethal Trifecta]]: Swiss cheese defense, AST bash parser, scoped keys.
- [[One-Way and Two-Way Doors]]: reversibility as a test for agent domains.
- [[Retrieval-Augmented Generation]]: semantic search is brittle for coding agents.
- [[Agent Instruction Files]] and [[Prototyping]]: prototype in Claude Code with a custom CLAUDE.md, then productionize.
- [[Structured Outputs]]: workflows on the SDK end in structured output.
- [[Issue Triage]]: Anthropic's triage bot is a workflow built as an agent.
- [[Bitter Lesson]]: rewrite agent code every six months.
- [[Error Analysis]]: reading transcripts as the main loop-design method.

## Notable Quotes

- "One of the big opinions is the bash tool is the most powerful agent tool." (08:08)
- "Bash is what makes Claude Code so good." (15:45)
- "The way I think about code mode ... is that [bash] was like the first code mode." (15:45)
- "The number one thing that the meta learning for designing an agent loop to me is just to read the transcripts over and over again." (21:31)
- "If you can verify its work, it's like a great candidate for an agent." (23:17)
- "Hey, we can write code 10 times faster. You should throw out code 10 times faster as well." (35:25)
- "If you can translate something into a interface that the agent knows very well, that's great." (55:40)
- "Just give me a computer, give me the problem, let me search it and figure it out." (01:05:00)
- "Your agent at the end should be simple, but simple is not the same as easy." (01:23:40)

## Transcript Corrections

- Throughout: "Cloud Code", "cloud code", "cloud codes" → "Claude Code" (title, slides, context)
- Throughout: "Cloud Agent SDK", "cloud agent SDK" → "Claude Agent SDK" (title, slide 00:06:04)
- Throughout: "cloud.md", "claude.md", "Claude MD", "cloud dot MDs" → CLAUDE.md (frame 01:30:18 shows `CLAUDE.MD`)
- 01:23:40 "custom custom Cloud identity" → "custom CLAUDE.mds" (slide 01:23:40: "Use custom claude.mds")
- 01:29:48, 01:30:18, 01:35:46 "the Claude that I made" → "the CLAUDE.md that I made" (Inference: context; the file is open on screen at 01:30:18)
- 01:19:44, 01:24:40 "genetic search interface", "your genetic search" → "agentic search interface", "agentic search" (context; he says "agentic search interface" at 55:40 and 59:48)
- 01:45:08 "Cloud Play's Pokémon" → "Claude Plays Pokémon" (context; he says "Claude plays Pokémon" at 01:36:36)
- 01:26:22 "Poké API" → "PokéAPI" (browser tab "Documentation - PokéAPI" in frame 01:48:48)
- 01:35:20 "my Google API" → "my PokéAPI [library]" (Inference: context; the demo used his generated PokéAPI library)
- 01:28:48 "this is all by coded" → "this is all vibe coded" (Inference: context)
- 01:11:12, 01:16:06 "get history", "get diff", "get changes", "get commands" → git (context)
- 12:14 "three-flowing" → "free-flowing" (context)
- 50:02 "hash tools" → "bash tools" (context)
- 50:54 "the best way to link a spreadsheet" → "lint a spreadsheet" (Inference: context; the four questions are search, execute, take action, verify)
- 01:00:15 "actual X files are XML" → "XLSX files are XML" (Inference: context)
- 01:04:10 "Q&A agent" → "QA agent" (context: the questioner said "a separate agent for QA")
- 01:06:48 "the follow result" → "the final result" (context)
- 01:44:38 "TRQ212" → "trq212" (description: x.com/trq212)
- 01:18:14 "Adam Wolfe" → Adam Wolff (Inference: context only, an Anthropic engineer on the bash tool)
- 34:07 "Barry's talk" → Barry Zhang (Inference: first name only)
- 01:58 "single LM features" → "single LLM features" (context)
- 20:19 "JQ" → `jq` (context)
- 33:40 "skill.md" → SKILL.md (Agent Skills page)

## Open Questions

- The chapter list and AI summary in the video description do not match the talk: they describe building a harness from scratch with "XML parsing", a "Think" step, a "Monitor", "ReadOnly vs ReadWrite" access, and a "Context → Thought → Action → Observation" loop. The talk has none of these; the loop slide reads Gather context → Take action → Verify work. Timestamps on this page come from the transcript.
- Recording date: the on-screen clock reads Saturday 22 November, and he says skills "were released like two weeks ago" and Claude Code "eight or nine months ago". Inference: recorded 22 November 2025 at an AI Engineer event, published 5 January 2026.
- Thariq's claim that Claude Code runs parallel subagents (late 2025) adds to the evidence against Cognition's June 2025 statement that it never runs subtasks in parallel ([[2025-06-12 Don't Build Multi-Agents]]); see [[Claude Code#Open Questions]].
- The demo hook's API (`preExecution`, `operation.type === "Write"`, `blocked: true`) should be checked against the SDK docs before anyone copies it.
- Tangents with possible substance for other lines: monetizing agents (seat vs usage pricing) and local-first apps for agents.
