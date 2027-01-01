---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-04-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]", "[[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]", "[[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]"]
related: ["[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Anthropic]]", "[[Code Mode]]", "[[Tool Engineering]]", "[[Agentic Search]]", "[[Progressive Disclosure]]", "[[Agent Skills]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Agent Permissions]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Harness Engineering]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Philipp Schmid]]", "[[Gemini]]", "[[Token Efficiency]]", "[[Jason Liu]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[2026-09-14 Agents Without Code]]", "[[Antigravity]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-05-08 Agentic Search for Context Engineering]]", "[[Elastic]]", "[[Text-to-Query]]", "[[2026-05-12 Give Your Agent a Computer]]", "[[Vercel]]", "[[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]", "[[2026-05-17 Fighting AI with AI]]", "[[2026-10-09 Designing CLIs for Agents Not Humans]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, agent-harness, anthropic, retrieval, evals, tools]
aliases: [Bash Tool, Tools vs Bash vs Code Generation, Unix Primitives for Agents, Code Generation for Non-Coding]
---

The opinion, central to the [[Claude Agent SDK]], that a general bash tool plus a file system beats a growing set of bespoke tools for most agent work, coding or not. [[Thariq Shihipar]] calls bash "the first code mode" and says "bash is what makes [[Claude Code]] so good" ([[2026-01-05 Claude Agent SDK Workshop]]).

## Explanation

- Bash lets the agent store tool results in files, keep memory, generate scripts and call them, compose `grep`, `tail` and pipes, and use existing software (FFmpeg, LibreOffice) ([[2026-01-05 Claude Agent SDK Workshop]]).
- Instead of one tool per use case (search, lint, execute), Claude Code runs `grep`, finds the package manager and runs `npm run lint`, or installs ESLint when there is no linter ([[2026-01-05 Claude Agent SDK Workshop]]).
- It explains why Claude Code spread to finance, data science and marketing: "it's like the bash tool" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Composability gives verification for free: save results to a file, grep prices with line numbers, add them, and trace each number back ([[2026-01-05 Claude Agent SDK Workshop]]).
- "Code generation for non-coding": the agent writes scripts that compose APIs (weather API plus IP location plus a recommendation subagent) and keeps them for reuse ([[2026-01-05 Claude Agent SDK Workshop]]).

### Tools, bash or code generation

| | Pros | Cons | Use for |
|---|---|---|---|
| Tools | Highly structured, highly reliable | High context usage, not composable | Atomic actions that need control or approval: write a file, send an email, irreversible changes |
| Bash | Composable, static scripts, low context usage | Longer discovery time, slightly lower call rate | Searching folders, GitHub, linting, memory |
| Code generation | Highly composable, dynamic scripts | Needs linting and possibly compilation, careful API design | Dynamic logic, composing APIs, data analysis, deep research |

- Pros and cons from the slide; the "use for" column from the follow-up slide and his examples ([[2026-01-05 Claude Agent SDK Workshop]]).
- A tool is right for a very structured database holding sensitive data, where inputs and outputs must be fixed; full SQL is better through bash or code, because the model fixes queries by running them and reading errors ([[2026-01-05 Claude Agent SDK Workshop]]).
- "There's no single best practice ... This is kind of a system design problem"; read the transcripts and see what the agent wants ([[2026-01-05 Claude Agent SDK Workshop]]).

## Examples

- Email agent: "How much did I spend on ride sharing this week?" A search tool returns 100 emails to reason over; a Gmail search script plus `grep` and arithmetic gives a checkable answer ([[2026-01-05 Claude Agent SDK Workshop]]).
- Earnings call: find every mention of "quarterly results" with FFmpeg slicing and `jq` analysis ([[2026-01-05 Claude Agent SDK Workshop]]).
- Custom scripts: put them in the file system, mention them in the system prompt, give each a `--help` so the agent discovers subcommands progressively. See [[Progressive Disclosure]] ([[2026-01-05 Claude Agent SDK Workshop]]).
- Pokémon demo: Claude Code wrote a script over the PokéAPI that checked 200+ Pokémon, where the tools-only agent made one call per Pokémon ([[2026-01-05 Claude Agent SDK Workshop]]).
- Measured tool mix, same harness ([[Armin Ronacher]]'s [[Pi Coding Agent]] sessions, March to November 2026): GPT-5.3 Codex, GPT-5.5 and GPT-5.6 spend 30 to 38% of calls on the read tool and 12 to 15% on the edit tool; Opus 5.5 spends 6% on the read tool and 43% on `sed`, `cat`, `grep` and `rg` through bash, plus 16% `python`/`node`, 8% `git` and 18% other bash. Pi started from "bash is everything that you have to run", "and this is still largely what we believe" ([[2026-11-22 Build the Workshop Before the Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]
- A chat model says no Pokémon name ends in "aw"; Claude Code "fetches every Pokémon and writes a script to filter for 'aw'" and finds Croconaw and Drednaw. [[Thariq Shihipar]] uses it as his example of [[Capability Overhang]] ([[2026-07-06 Field Guide to Fable]]).
- [[Philipp Schmid]]'s 1-tool agent (Google DeepMind, November 2026): the whole tool list is `bash` ("Each call is a clean subshell starting in the working directory"; commands still running after 120 s move to the background and return a pid and log path; output keeps 400 head and 400 tail lines, the full output saved as a file), with `command`, `description` and `async_after_ms` parameters. Subagents are the agent's own CLI run through bash; plans and memory are markdown files ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-04-18.jpg]]

- Measured on his own 350+ task eval (Gemini 4 Argon, one run per task): bash only scored 74.9%, bash plus a `view_media` tool 72.7%, and 8 and 7 file tools 69.4% and 72.7%; bash plus media was cheapest per task ($2.33), bash only the most expensive ($5.33). Bash alone cannot show the model an image, so one media tool stays ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Stronger models get more out of bash: on six tasks Gemini 4 Carbon used 1.4–3.0x fewer tokens with bash only than with default tools and chained 2.2–3.7 commands per call, writing one Python heredoc that edits every file; Gemini 3.5 Flash chained 1.3–1.8 and gained little on code edits, so for it the tool set "doesn't matter" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-12-24.jpg]]

- No tool definitions at all ([[Philipp Schmid]], July 2026): his third PR-review agent replaces the GitHub tools with one line in `AGENTS.md` (use the GitHub CLI wrapper at `/workspace/bin/gh`; "you can run shell commands, write scripts, or inspect the filesystem") and a bash script that installs the CLI on first run. It reviews the PR with the CLI and "its already existing knowledge about how it works", and, unlike the two tool-defined versions, answers an off-task weather question through search ([[2026-09-14 Agents Without Code]]).

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-10-42.jpg]]
- [[Tejas Kumar]]'s workshop registry (November 2026) keeps `bash` next to `read_file`, `list_files`, `write_file` and `edit_file`, and puts `bash` behind the ask-first gate with the writing tools because it "changes something"; asked to delete the repo, Claude Haiku 5.5 reached for `bash find ...` rather than the file tools, and the gate stopped it ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

- Retrieval on the coding trajectory (Jo Kristian Bergum, [[Hornet]], World's Fair 2026): put retrieved documents in a file-system workspace and let the model use grep, ripgrep, sed and file reads, "the primitive tools that it's really good at using". He calls it "kind of a hack": labs optimize models for coding, bash and tool use, so the task improves with each new model ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).
- Shell over a folder of conference-session files ([[Elastic]] workshop, April 2026): GPT-5.4 nano listed folders, grepped, widened the grep and read the file; for a semantic question it chained synonyms into grep patterns and still found the answer, which Monigatti calls "cheating at semantic search" and not efficient. Adding the `jina-grep` CLI was only a system-prompt section ([[2026-05-08 Agentic Search for Context Engineering]]).
- [[Vercel]]'s AI SDK workshop (Nico Albanese, April 2026) builds the whole agent on one bash tool in a persistent sandbox: "bash is all you need in a lot of cases"; memory files are searched with find, grep and glob, and repeatable tasks become saved Python scripts the agent reuses ([[2026-05-12 Give Your Agent a Computer]]).
- Bare agent as an architecture probe (ZS Associates, July 2026): instead of redesigning a failed multi-agent pipeline, the team gave Claude Code an empty directory, bash and the database, watched the traces, and turned its repeated actions (write a function, query the database) into a tool ([[2026-07-23 Why We Killed Our Multi-Agent Pipeline]]).
- Debug UIs as files (incident.io, 2026): instead of an MCP server or UI-driving agent, incident.io downloads every AI debugging view as a file tree so coding agents can grep it; "File systems are exceptionally good agent context" ([[2026-05-17 Fighting AI with AI]]).
- Airbyte's agent CLI (Pedro Lopez, June 2026): what helps humans (many flags, interactive prompts) blocks agents; JSON in and out for pipes and `jq`, consistent noun-verb commands, a bundled skill with per-command references, headless auth. He keeps an MCP server too, for non-technical users ([[2026-10-09 Designing CLIs for Agents Not Humans]]).

## Related Ideas

- [[Code Mode]]: Cloudflare's and Anthropic's code execution over MCP; Thariq calls bash its first form ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Tool Engineering]]: the per-tool and tool-set design that bash partly replaces ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agentic Search]]: bash and code are how the agent gathers its own context ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agent Permissions]]: the cost of a general bash tool is a harder permission problem; Anthropic built an AST parser for bash commands ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agent Skills]]: skills assume bash and a file system ([[2026-01-05 Claude Agent SDK Workshop]]).

## Open Questions

- The argument comes from the vendor whose harness is built on it; this wiki has no independent comparison of bash-first and tool-first agents on the same task. Inference: the Pokémon demo is an illustration, not a measurement.
- Partly answered (November 2026): [[Philipp Schmid]] compares bash-only and structured-tool harnesses on the same tasks and models, but on Google's own models and his own eval set, with one run per task ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Not independent of a vendor either.
- [[Jediah Katz]] poses the limit case: a harness with only a shell and all your secrets in a file. He accepts that it may solve coding tasks (two studies found harness choice barely moved scores), but says nobody should give the model all their API keys: trust, scoped permissions and cost guardrails still need a harness ([[2026-10-19 Is the Agent Harness Dead]]).
- Katz's room versus Schmid's data: most of [[Jediah Katz]]'s audience said a shell-only harness would not match a sophisticated one on coding evals ([[2026-10-19 Is the Agent Harness Dead]]); Schmid's bash-only harness had the highest score on his set ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Katz's objection was trust (all keys in a file), which Schmid answers with a proxy that keeps keys and policy on the host and typed MCP tools that are easier to audit than bash calls ([[2026-12-07 I Deleted 90 Percent of My Harness]]).
- Toolbox or computer? [[Jason Liu]] (OpenAI, June 2026) tells Codex users to pick a structured plugin when an app exposes fields or actions and to use computer use only "when structured tools cannot do it" ([[2026-07-24 Setting Yourself Up for Success]]); Schmid says "give the model a computer, not a toolbox" ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Inference: Liu's surfaces are signed-in apps on a personal computer, Schmid's tasks run in a sandbox; the scopes differ, but the advice points opposite ways.
- Bash plus a database tool: Monigatti recalls a Vercel blog post ("Testing if bash is all you need") in which an agent with both beat bash-only and database-only agents, apparently by querying the database and verifying with the shell; secondhand, no numbers ([[2026-05-08 Agentic Search for Context Engineering]]).
