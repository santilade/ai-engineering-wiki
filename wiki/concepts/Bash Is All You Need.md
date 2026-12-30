---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-03-52.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]"]
related: ["[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Anthropic]]", "[[Code Mode]]", "[[Tool Engineering]]", "[[Agentic Search]]", "[[Progressive Disclosure]]", "[[Agent Skills]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Agent Permissions]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Harness Engineering]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, agent-harness, anthropic]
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

## Related Ideas

- [[Code Mode]]: Cloudflare's and Anthropic's code execution over MCP; Thariq calls bash its first form ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Tool Engineering]]: the per-tool and tool-set design that bash partly replaces ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agentic Search]]: bash and code are how the agent gathers its own context ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agent Permissions]]: the cost of a general bash tool is a harder permission problem; Anthropic built an AST parser for bash commands ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Agent Skills]]: skills assume bash and a file system ([[2026-01-05 Claude Agent SDK Workshop]]).

## Open Questions

- The argument comes from the vendor whose harness is built on it; this wiki has no independent comparison of bash-first and tool-first agents on the same task. Inference: the Pokémon demo is an illustration, not a measurement.
- [[Jediah Katz]] poses the limit case: a harness with only a shell and all your secrets in a file. He accepts that it may solve coding tasks (two studies found harness choice barely moved scores), but says nobody should give the model all their API keys: trust, scoped permissions and cost guardrails still need a harness ([[2026-10-19 Is the Agent Harness Dead]]).
