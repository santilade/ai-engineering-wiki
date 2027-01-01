---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-16-50.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-18.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-10-18-stop-telling-agents-how]]", "[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]", "[[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]", "[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]"]
related: ["[[Tool Engineering]]", "[[Model Context Protocol]]", "[[Tool Search]]", "[[Agent Skills]]", "[[Agent Sandboxing]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Anthropic]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[Progressive Disclosure]]", "[[Bash Is All You Need]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Pi Coding Agent]]", "[[Codex]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Responses API]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Computer Use]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Philipp Schmid]]", "[[Token Efficiency]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-04-19 The Future of MCP]]", "[[Agent Tool Protocols]]", "[[2026-04-25 MCP Mega Context Problem]]", "[[Cloudflare]]", "[[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[FastMCP]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, context-engineering, mcp, retrieval, tools]
aliases: [Programmatic Tool Calling, Code Execution with MCP]
---

Code mode lets the model write code that calls tools, instead of emitting one JSON tool call per step. Intermediate data stays in a sandbox, so only filtered results reach the model ([[2026-11-30 Tool Engineering Research]]).

## Explanation

- Cloudflare (September 2025) converted MCP tools into a TypeScript API and had the model write code against it, because "LLMs have seen a lot of code. They have not seen a lot of 'tool calls'." Its `codeMcpServer()` wraps an MCP server as one code-execution tool; generated JavaScript runs in an isolated Worker ([[2026-11-30 Tool Engineering Research]]).
- Anthropic (2025-11-04, "Code execution with MCP") presented MCP servers as code files on a filesystem; the agent loads only the tools it needs and filters data before it reaches the model ([[2026-11-30 Context Engineering Research]]).
- Anthropic then shipped Programmatic Tool Calling (2025-11-24, `allowed_callers`) ([[2026-11-30 Tool Engineering Research]]).
- When to use it: big data sets where only aggregates matter, 3+ dependent calls, parallel work over many items. When not: one quick lookup, or when the model must reason over every intermediate result ([[2026-11-30 Tool Engineering Research]]).
- Side benefits: an MCP client can tokenize PII so the model never sees raw values; saved working code plus a `SKILL.md` becomes a reusable skill; agents can write intermediate results to files and resume later ([[2026-11-30 Tool Engineering Research]]).
- Cost: agent-written code needs a secure sandbox, resource limits and monitoring ([[2026-11-30 Tool Engineering Research]]).
- [[Thariq Shihipar]] calls bash "the first code mode": it stores tool results in files, generates and calls scripts, and composes `grep` and `tail`; "bash is ostensibly a code gen tool" ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Bash Is All You Need]].
- [[Armin Ronacher]] (November 2026) credits the idea to Cloudflare: instead of putting thousands of tools into the context, give the agent JavaScript next to bash and route its tool calls through JavaScript so they can be orchestrated. It went "from a curiosity ... to something that is fundamentally shockingly useful"; [[Codex]] already does it, and the [[Pi Coding Agent]] and many other harnesses can ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- His slide "Codemode: expressiveness in the tool call": "Bash composes programs, not the harness's own tools"; "Loops and concurrency without going through the context"; "Runs on the harness side, state lives in the transcript". The driver is demand to orchestrate sub-agents and to call models that are not LLMs ([[2026-11-22 Build the Workshop Before the Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache/00-16-50.jpg]]
- [[Philipp Schmid]] (Google DeepMind, November 2026) puts code mode after bash: "1-tool harnesses evolve: bash for files and processes, exec(code) for everything else"; "MCP comes back, typed: input and output schemas, so code can chain results"; "Security at the proxy: keys and policy stay on the host, never in the sandbox". In his example one `exec(code)` call lists Linear projects and issues through typed MCP tools, archives the unassigned ones, and "only this line enters the context" ([[2026-12-07 I Deleted 90 Percent of My Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid/00-14-18.jpg]]

## Examples

- A Google Drive to Salesforce workflow fell from about 150,000 to about 2,000 tokens (98.7%) with code execution over MCP ([[2026-11-30 Context Engineering Research]]).
- Programmatic Tool Calling: average tokens on complex research tasks fell from 43,588 to 27,297 (37% less); GIA benchmark accuracy rose from 46.5% to 51.2% (vendor test) ([[2026-11-30 Tool Engineering Research]]).
- An independent AIMultiple test found 78.5% fewer input tokens with GPT-4.1 and the same success rate ([[2026-11-30 Tool Engineering Research]]).
- Routing a 2-hour meeting transcript through the model twice can add about 50,000 tokens; code mode avoids passing raw data through the model ([[2026-11-30 Tool Engineering Research]]).
- Ride-share spending from email: a search tool returns 100 emails to read; a Gmail search script piped to `grep` and summed gives a checkable total ([[2026-01-05 Claude Agent SDK Workshop]]).
- Classifier models in a workflow: for 3,000 incoming customer support requests, the agent writes an on-demand workflow in code mode whose every `if` (hand to an agent, or ask the customer for more) goes through a cheap, fast classifier model, which needs no warm KV cache; thousands of issues are processed in little time where they used to take hours ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Codex]] browser use ([[Dominik Kundel]], July 2026): the original Responses API `computer` tool issued one fixed command at a time on a computer you implemented; recent models do computer use through code execution in JavaScript or Python. Codex's agent drives a persistent Node REPL across turns and writes Playwright code against Chromium, so after reading one page it can script scraping of the next ones, which "speeds up these actions significantly" ([[2026-08-10 How Codex Works]]).
- In Ronacher's Pi data, codemode calls show up only in the Opus 5.5 sessions, because the feature was added then ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- [[Anthropic]]'s programmatic tool calling (Opus 4.5 era): instead of pulling every tool result into context, the model writes code that runs a series of tool calls and returns only the final result, "all just to improve the usage of the context window" ([[2026-05-18 Build Agents That Run for Hours]]).

- [[Uber]] (June 2026) auto-installs a code mode skill that creates Python scripts on the fly to "hyper optimize" the top MCP token-consuming use cases; it is the cheapest of four caller patterns on its MCP gateway slide, after direct MCP, Omni MCP and a CLI projection of every MCP. Together the patterns saved more than 40% fleet-wide ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[OpenProse]] (October 2026) says its contracts need sub-agents but not bash: "We can run these in VM isolates in code mode, too" ([[2026-10-18 Stop Telling Agents How]]).

- Retrieval through code mode: Jo Kristian Bergum ([[Hornet]], World's Fair 2026) says a harness can expose search to the model either through tool calling or through code mode, as an earlier speaker had shown for retrieval infrastructure ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).
- Soria Parra ([[Anthropic]], April 2026) asks every harness for programmatic tool calling: a REPL tool over a V8 isolate, Monty or a Lua interpreter, with MCP's structured output giving the model return types to compose calls (or a cheap model extracting the expected type). On the server side the Cloudflare MCP server exposes an execution environment instead of tools ([[2026-04-19 The Future of MCP]]).
- Cloudflare's whole API through code (Matt Carey, April 2026): its OpenAPI spec is 2.3M tokens and about 1.1M as naive tools; 16 per-product MCP servers cut context but needed user selection and left coverage incomplete. The Cloudflare MCP server instead gives the model a TypeScript SDK generated from the OpenAPI spec for all 2,500-plus endpoints, "an entire API in a thousand tokens" (vendor-reported), and runs the code in a dynamic worker with no secrets in the environment and network access granted per domain by the server ([[2026-04-25 MCP Mega Context Problem]]). See [[Cloudflare]].
- Chrome DevTools' CLI (2026): the agent greps the accessibility tree and pipes a control's ID into a click command, so post-processing happens on the machine, not in the model ([[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]).
- Lowin (FastMCP, November 2025) sees code mode as a sidestep of most server-design problems but not a wholehearted recommendation because of sandboxing; a FastMCP extension for it was written the day Cloudflare's post came out ([[2026-01-12 Your MCP Server Is Bad]]).

## Related Ideas

- [[Tool Search]] hides tool definitions until needed; code mode hides tool data. Both answer the context cost of large tool sets ([[2026-11-30 Tool Engineering Research]]).
- [[Agent Sandboxing]]: code mode without a sandbox is listed as a failure mode ([[2026-11-30 Tool Engineering Research]]).
- [[Memory Engineering]]: code mode lets agents keep intermediate results in files ([[2026-11-30 Tool Engineering Research]]).
- [[Agent Skills]]: working code saved with a `SKILL.md` becomes a skill ([[2026-11-30 Tool Engineering Research]]).
- [[Bash Is All You Need]]: the same composability argument made for bash ([[2026-01-05 Claude Agent SDK Workshop]]).

## Open Questions

- Direct JSON calls vs code: Cloudflare and Anthropic say code is better for many tools; Anthropic still prefers direct calls for single quick lookups ([[2026-11-30 Tool Engineering Research]]).
- Most savings numbers are vendor self-measurements; only the AIMultiple test is independent ([[2026-11-30 Tool Engineering Research]]).
- Why clients lagged (Carey, April 2026): eight or nine months after Cloudflare's post, clients had not implemented code mode because "running untrusted code is mega mega scary"; he expects isolates (workerd, Deno, Pydantic Monty) to remove that blocker and predicts programmatic tool calling plus saved mini-scripts in every client ([[2026-04-25 MCP Mega Context Problem]]).
