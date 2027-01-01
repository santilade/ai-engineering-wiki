---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-01-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-02-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-04-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-05-42.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-06-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-07-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-16.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-13-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-58.jpg]]"]
related: ["[[Philipp Schmid]]", "[[Gemini]]", "[[Pi Coding Agent]]", "[[Harness Engineering]]", "[[Bash Is All You Need]]", "[[Token Efficiency]]", "[[Bitter Lesson]]", "[[Code Mode]]", "[[Model Context Protocol]]", "[[Tool Engineering]]", "[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Prompt Caching]]", "[[Data Flywheel]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Skill Evals]]", "[[Claude Code]]", "[[Jediah Katz]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-07-14 Don't Ship Skills Without Evals]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[2026-09-14 Agents Without Code]]", "[[Antigravity]]", "[[Jason Liu]]", "[[DeepSWE]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, harness-engineering, coding-agents, tool-engineering, bitter-lesson, google-deepmind]
aliases: [I Deleted 90% of My Harness, I Deleted 90 Percent of My Harness and It Got Better, Philipp Schmid Bash-Only Harness Talk]
---

A 16-minute talk by [[Philipp Schmid]] (Google DeepMind, Member of the Technical Staff) at AI Engineer Code Summit (given 11 November 2026; posted 7 December 2026). He rebuilds a coding-agent harness from scratch about every six months to see how much of it the model still needs; the latest rebuild has one tool (bash), under 600 tokens of context at turn 0, and a computer. On his own eval set of 350+ tasks the four harnesses he compares land within 6 points on score but differ by 39% in tokens, so his message is to measure tokens per solved task, not only accuracy, and to "build to delete your code before the model does" ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). Video: https://www.youtube.com/watch?v=AnUH-wLTizU

The evidence is a vendor engineer's own experiment on his own models and eval set, with each task run once (08:15), so treat the numbers as one measured experiment, not a benchmark result.

## Key Points

### Context: Gemini 4 Carbon

- The opening slides are a launch update: a timeline "Six months of shipping, May to November" (Gemini 3.5 Flash in May through 3.6, 3.7 and 3.8 Flash, Gemini 4 Argon in October, Gemini 4 Carbon on 10 November, plus Managed Agents, Antigravity Agent, Computer Use, Gemini API CLI and a Decisions API), and "Gemini 4 Carbon is now available: our strongest model for long-horizon agentic work", #1 on CursorBench 4.0, Perplexity WANDR and Zapier AutomationBench "at over 2x lower cost per task" (00:20–00:42, slides) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Gemini]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-00-42.jpg]]

### How models learn agentic work

- Post-training in outline (01:40, slide "How do models get this good at agentic work?"): a task, a model with a set of tools, a sandbox and a verifier; the model tries to solve the task, the verifier scores it and the model is updated. "No one tells the model which tool to pick. What reaches the reward gets reinforced" (slide) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Data Flywheel]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-01-40.jpg]]
- "Two paths to the same reward" (02:12–02:40, slide), on the prompt "Rename amount to amount_cents in charge_customer and update every caller": Path A uses file tools in 10 turns (grep, three reads, four edits, a check, an answer), about 60k input tokens because "each turn re-sends the context"; Path B is one inline bash script (a Python heredoc that edits four files, then `ruff`, `pyright`, `pytest`) in 2 turns and about 7k input tokens. Both pass; "B fits the budget more often". The slide marks it as an illustrative example with estimated token counts. Spoken: about 10x more tokens for the same result ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-02-40.jpg]]

### Four rebuilds: each time the model ate another layer

- "A coding agent in 2025: ~16 tools and the rules to use them" (03:10, slide): Task, Bash, BashOutput, KillBash, Glob, Grep, LS, Read, Edit, MultiEdit, Write, NotebookEdit, WebFetch, WebSearch, TodoWrite, ExitPlanMode, with system-prompt rules such as "You MUST avoid using search commands like find and grep. Instead use Grep, Glob, or Task to search" and "You MUST answer concisely with fewer than 4 lines." The slide does not name the product. Inference: the tool names and rules are [[Claude Code]]'s 2025 set ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-10.jpg]]

- His four rebuilds (03:42–03:54, slide "Four rebuilds: each time the model ate another layer") ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]):
  - Feb 2025, **workflow**: 4 fixed steps (query, search, reflect, answer; "the code picks the order"), typical of the RAG applications of the time.
  - Oct 2025, **ReAct agents**: 10+ built-in tools including planning and a to-do list, plus 6 MCP servers, "47k tokens of tool definitions". Model ate: the fixed order.
  - Dec 2025, **coding agent**: about 10 tools, separate ones to read, edit, search and run commands. Model ate: planning, to-do lists, retrieval.
  - Aug 2026, **1-tool agent**: bash plus an image viewer, "under 600 tokens at Turn 0". Model ate: file and search tools.

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-03-54.jpg]]

### The one-tool agent

- "A 1-tool agent: a computer instead of a toolbox" (04:18, slide): prompt → model ("decides the next step") → command → bash ("the only tool") → a computer ("a sandbox with a file system": cat, sed, rg, python, git, pytest, curl, other agents) → output → repeat, until done. "Reading, searching, editing and testing are just commands" ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).
- The whole tool list (slide): `bash`, "Run a command in the current workspace. Each call is a clean subshell starting in the working directory. A command still running after 120 seconds moves to the background and keeps running: the call returns its pid and log path. Inspect the log with tail, stop it with kill. Output keeps 400 head and 400 tail lines, the full output is saved as a file." Parameters: `command`, `description` (a short summary, so the user can see what the model is doing) and `async_after_ms` (default 120000); `command` and `description` are required (04:18–04:57) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-04-18.jpg]]

- "Subagents, background work, memory: bash and files" (05:20–05:42, slide). Long-running work: `pnpm build` is backgrounded after 120 s and the model tails its log. Subagents: if the agent is a CLI it calls itself (`ga run "Review src/auth for race conditions" > notes/review.md`), "so there's practically no need to create sub agent tools". Plans and memory: the model appends a checklist to `notes/plan.md` and reads it back, so no dedicated planning or memory tools ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-05-42.jpg]]

- System prompts shrank the same way: a chart (one dot per about 100 tokens) showed mid-2025 coding agents sending a lot of context on every request; the question is what the model still needs and what is "now basically part of the model" (05:42–06:11) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). The chart frame was not captured.

### Harness accuracy versus cost

- "Same model, same task: 47 model calls or 18" (06:38, slide): a DeepSWE 1.1 task (add snapshots to aiomonitor: a snapshot CLI group, web endpoints and a /snapshots page) with Gemini 4 Carbon at medium thinking. With 8 structured tools (read, edit, grep, todo...) it took 47 calls and 4.2M tokens; bash only took 18 calls and 1.7M tokens; both pass. Reads happen in parallel at the start, but with structured tools the model then makes one edit per turn ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-06-38.jpg]]

- "Scores land within 6 points. Tokens differ by 39%." (07:16, slide; Gemini 4 Argon, 350+ tasks across coding, terminal and office work, score averaged over three benchmarks, baseline Bash + media) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]):

| Harness | Tools | Score | Tokens/task | vs base | Cache hit | $/task |
|---|---|---|---|---|---|---|
| Bash + media | bash, view_media | 72.7% | 3.82M | 1.0x | 89% | $2.33 |
| Bash only | bash | 74.9% | 5.30M | 1.39x | 72% | $5.33 |
| Structured tools A | 8 file tools | 69.4% | 5.19M | 1.36x | 76% | $4.68 |
| Structured tools B | 7 file tools | 72.7% | 5.01M | 1.31x | 84% | $3.01 |

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-07-16.jpg]]

- Why `view_media`: with bash alone the model cannot see an image (`cat screenshot.png` returns binary that fills the context), so he added one tool that returns images in a form the model can see (07:16–07:47) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).
- His reading: on score alone "it would basically not really matter which one of those we would pick"; the small score differences may be noise because each task ran once. Published evals are "always mostly about score", but tokens and dollars per task change the picture: the Bash + media baseline is "almost 2x cheaper" than the more complex harnesses (08:15–09:11) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Token Efficiency]], [[Agent Benchmarks]].

### Demos: change the model and the tools

- In the [[Pi Coding Agent]], which "makes it super simple" to choose the tools, he ran one rename prompt in four lanes, recorded and accelerated: Gemini 3.5 Flash and Gemini 4 Carbon, each with Pi's default tools and with bash only (09:14–09:48). On the demo screen (11:04): 3.5 Flash default tools 22 model calls, 21 tool calls, 113.7k tokens; 3.5 Flash bash only 22, 21, 112.7k; 4 Carbon default tools 10, 19, 65.3k; 4 Carbon bash only 7, 6, 28.9k; all pass. Screen summary: bash only gives 1.0x fewer tokens on 3.5 Flash and 2.3x fewer tokens on 4 Carbon ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-04.jpg]]

- "When models get better, they roughly need less tools": 3.5 Flash does the same work either way (cat to read, inline scripts to edit, git); 4 Carbon with default tools already parallelizes; 4 Carbon with bash writes one Python script that makes all the changes in one go (09:48–11:04) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

### Why stronger models chain more commands

- "How bash pays off with 4 Carbon" (11:16, slide), six tasks (rename a parameter, rebrand 42 docs, bisect a flaky test, top 5xx in logs, roll up 59 CSVs, incident report), default tools → bash only: 4 Carbon uses 1.4–3.0x fewer tokens with bash only (rename: 65.3k → 21.5k, 3.0x; incident report: 333k → 164k, 2.0x); 3.5 Flash gains about 1x on rename, rebrand and bisect and up to 1.7x on the data tasks; 4 Carbon chains 2.2–3.7 commands per bash call against 1.3–1.8 for 3.5 Flash. Spoken: "up to 3x less tokens" ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-11-16.jpg]]

- "Default tools: a call per file. Bash: one program." (12:02, slide, 4 Carbon on the rename task, recorded verbatim from the demo): 15 tool calls in 5 model calls (search, read each file, one edit per file, then the checks, 17.2k tokens) versus one model call that edits all four files with a `replace_in_file` helper in a Python heredoc, shows the diff and runs ruff, pyright and pytest (3.8k tokens) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-02.jpg]]

- "Same tool, same task: 4 Carbon chains, 3.5 Flash steps" (12:24, slide): 3.5 Flash with bash only makes 21 bash calls with 31 commands (1.5 per call, 22 model calls, 112.7k tokens), reading files one `cat` at a time; 4 Carbon makes 6 bash calls with 13 commands (2.2 per call, 7 model calls, 28.9k tokens), finding the edit sites with ripgrep instead of reading every file. So for 3.5 Flash it "doesn't matter" whether it has read, write, edit and bash tools or only bash, because it uses bash for single-step commands (12:24–13:10) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-24.jpg]]

### Measuring token efficiency

- "Models will keep eating the harness. 2027 is about tokens per solved task." (13:12, slide): −34% tokens per task from a better model (same bash-only harness, Argon to Carbon) and +39% tokens per task from the harness alone (same model, heaviest versus leanest harness) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Token Efficiency]].
- "Harnesses can look the same on accuracy because our models are now very good. So if your harness is more complex to use, the model will work around it, will find solutions around it, but needs more turns and more tokens to achieve the same results" (13:39) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-13-12.jpg]]

### What comes after bash

- "What comes after bash? One tool that runs code." (14:06–14:58, slide): "1-tool harnesses evolve: bash for files and processes, exec(code) for everything else"; "MCP comes back, typed: input and output schemas, so code can chain results"; "Security at the proxy: keys and policy stay on the host, never in the sandbox." The code example is one `exec(code)` call in which typed MCP tools run in a sandbox (list Linear projects, list their issues, archive the unassigned ones) and "only this line enters the context": `Archived N issues` ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Code Mode]], [[Model Context Protocol]].
- He calls himself "a big fan of MCP". MCP servers can now return structured outputs, so the model can write better scripts that take more actions per turn, and a typed layer helps security: "bash calls are very hard to understand", but with an abstraction layer in TypeScript he can watch every command executed and check it is secure (14:18–14:58) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]). See [[Agent Permissions]], [[Agent Sandboxing]].
- He plans to rerun the experiment in six months (13:58) ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-18.jpg]]

### Takeaways

- "Build to delete your code before the model does" (14:58, slide): (1) "Give the model a computer, not a toolbox: bash and a file system." (2) "When a new model ships, rebuild, delete a layer, and run your evals." (3) "Measure tokens per solved task, not only accuracy." Spoken: be ambitious and ask "what if I remove my complete harness and just give it one tool?" Links on the slide: philschmid.de/superhuman-bash and philschmid.de/code-mode ([[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-58.jpg]]

## Entities

- [[Philipp Schmid]] (speaker), [[Gemini]] (Gemini 3.5 Flash, Gemini 4 Argon, Gemini 4 Carbon), [[Pi Coding Agent]] (demo harness), [[Claude Code]] (Inference: the unnamed 2025 coding agent on the 16-tool slide).
- Passing mentions: Google DeepMind, Antigravity, AI Studio, Google AI Ultra, CursorBench, Perplexity WANDR, Zapier AutomationBench, DeepSWE, aiomonitor, Linear, ruff, pyright, pytest, ripgrep.

## Concepts

- [[Harness Engineering]], [[Bash Is All You Need]], [[Token Efficiency]], [[Bitter Lesson]], [[Code Mode]], [[Model Context Protocol]], [[Tool Engineering]], [[Agent Benchmarks]], [[Evaluation Engineering]], [[Prompt Caching]], [[Data Flywheel]], [[Agent Sandboxing]], [[Agent Permissions]].

## Notable Quotes

- "How much of the harness do I really need to achieve the same tasks and what is overhead to the model." (02:54)
- "If we would just evaluate model in an agent harness looking at the score, it would basically not really matter which one of those we would pick." (07:47)
- "Models will keep eating the harness." (13:12)
- "If your harness is more complex to use, the model will work around it, will find solutions around it, but needs more turns and more tokens to achieve the same results." (13:39)
- "Bash calls are very hard to understand." (14:18)
- "[Build to] delete your code before the model does. Give your model [a] computer, not a toolbox." (14:58)

## Transcript Corrections

- 00:20 "Gemini four carbon", "Gemini carbon", "Carbon" → "Gemini 4 Carbon" (slide)
- 00:42 "Cursor bench eval" → "CursorBench 4.0" (slide)
- 00:42 "the Perplexity benchmark" → "Perplexity WANDR" (slide)
- 03:42 "Rock applications" → "RAG applications" (context: the slide's workflow is query, search, reflect, answer; VOCABULARY.md)
- 04:18 "some async parameters" → `async_after_ms` (slide)
- 06:18 "Deep SVE" → "DeepSWE" (slide "DeepSWE 1.1")
- 07:16 "Gemini 4 Argon" kept as heard (slide)
- 07:47 "view media tool" → `view_media` (slide)
- 08:41 "bash media" → "Bash + media" harness (slide)
- 09:14 "the Pi harness" → [[Pi Coding Agent]] (wiki page, VOCABULARY.md)
- 09:48 "3.5 Flash PC" → "3.5 Flash" (Inference: context, the lane is 3.5 Flash with default tools)
- 12:24 "a retool" → "a read tool" (Inference: context, "a write tool, a edit tool and a bash tool")
- 12:52 "rip crap" → "ripgrep" (slide shows `rg`)
- 14:58 "for you build totally delete your code" → "Build to delete your code" (slide)

## Open Questions

- Speech versus slide on cost: the speech says that "if we just use bash" tokens per task fall and the cache hit rate rises, and that tasks are "almost 2x cheaper" (08:41). The table (07:16) shows that this holds for the Bash + media baseline ($2.33, 89% cache hit), while plain Bash only is the most expensive harness ($5.33, 72% cache hit, 1.39x tokens) despite the best score. Inference: the "+39% from the harness alone" on the 13:12 slide is Bash only against Bash + media, so the one added `view_media` tool is what made bash cheap on this mixed set (it includes office work), and "delete everything but bash" is not what the table supports. The "2x" holds against Structured tools A ($4.68) but not B ($3.01).
- One run per task, one vendor's models, and the speaker's own eval set: the 6-point spread may be noise, as he says (08:15). No independent replication is in this wiki.
- Conflict with [[Jediah Katz]] (October 2026): Katz asked whether a bash-only harness would match a sophisticated one on coding evals and most of his room said no ([[2026-10-19 Is the Agent Harness Dead]]); Schmid's bash-only harness scored highest (74.9%) on his 350+ tasks. The two agree that harness choice barely moves scores and that efficiency is where harnesses differ, but Katz counts efficiency as something the harness must add (routing, caching, model mix), while Schmid gets it by removing tools. Both kept; see [[Harness Engineering#Open Questions]].
- Conflict with [[Jason Liu]] (June 2026): Liu's [[Codex]] practice adds surfaces (plugins and connectors with structured fields, Appshots that carry the accessibility tree, the in-app browser, [[Computer Use]]) and says to use a structured plugin when an app exposes one, computer use "when structured tools cannot do it"; he works with unlimited tokens ([[2026-07-24 Setting Yourself Up for Success]]). Schmid says "give the model a computer, not a toolbox" and that 2027 is about tokens per solved task. Inference: the two describe different jobs (Liu's personal knowledge work across signed-in apps, Schmid's coding and office tasks in a sandbox), and Schmid himself expects typed MCP tools to come back inside code mode; but on how many tools to give an agent they point opposite ways.
- The title's "90%" is not computed on any slide. Inference: it fits roughly 16 tools down to 1 or 47k tokens of tool definitions down to under 600.
- `ga run` on the subagents slide: the agent's own CLI is called "ga" there; the harness is not named or published in the talk.
- The system-prompt chart (05:42) was not captured as a frame, so its numbers are not in this wiki.
- "Gemini Decision one" [?] and "a similar model to Chef" [?] (01:00): the speaker announced a new Gemini Decisions API (slide: "Decisions API", November) and a decision model; it takes multimodal input and up to 1,000 questions per request, at 150–250 ms end-to-end latency and 10 cents per 1M tokens (spoken). The model's exact name and what it is compared to are unclear. Possible source for another line (classifier models), not compiled here.
- "at protoscope" [?] (07:16): unclear phrase introducing the 350-task eval; not used.
- Earlier version (July 2026): in [[2026-09-14 Agents Without Code]] Schmid already runs a general-tools agent in Google's hosted [[Antigravity]] sandbox with credentials injected at a network proxy, so "Security at the proxy" (14:58) describes a design Google had shipped, not only a forecast. Inference.
