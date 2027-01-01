---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]"]
related: ["[[FastMCP]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[Tool Search]]", "[[Code Mode]]", "[[MCP Tasks]]", "[[Progressive Disclosure]]", "[[Human-in-the-Loop]]", "[[Claude Code]]", "[[2026-04-19 The Future of MCP]]", "[[goose]]", "[[2026-09-09 LinkedIn Playbooks 500 Skills Zero Fine-Tuning]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, context-engineering]
aliases: [Your MCP Server Is Bad and You Should Feel Bad, Jeremiah Lowin Talk, Agentic Product Design]
---

A 54-minute session at the AI Engineer Code Summit (22 November 2025, posted 12 January 2026) by Jeremiah Lowin, founder and CEO of Prefect and creator of [[FastMCP]], on "agentic product design": an MCP server is a user interface for an agent and should be designed like a product, not generated from a REST API. Agents differ from human developers in discovery (expensive, every session), iteration (slow, every call resends history) and context (small), so "the most important word in the universe for MCP developers is curate". He walks a bad server through five fixes (outcomes not operations, flatten arguments, instructions are context, respect the token budget, curate ruthlessly) and asks people to stop shipping converted REST APIs, a feature of his own framework ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

Video: https://www.youtube.com/watch?v=96G7FLab8xc

## Key Points

### Vantage point: FastMCP

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-02-18.jpg]]

- Lowin led Prefect (data automation and orchestration) for seven or eight years, was on the Apache Airflow PMC, and built the agent framework Marvin. He released FastMCP days after MCP launched; David [Soria Parra] of Anthropic asked to put a version into the official SDK, and FastMCP is now positioned as the high-level interface while the SDK keeps the low-level primitives (the "FastMCP" name is to be removed from the low-level SDK). It was downloaded "a million and a half times yesterday" (vendor-reported download chart, 01:20–03:28) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Agents deserve their own interface

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-05-28.jpg]]

- The pushback "if a human can use an API, why can't an AI?" assumes AIs are oracles, and "humans don't use APIs ... humans use products": we put websites, SDKs, clients and apps between us and APIs (04:42–05:48) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-05-48.jpg]]

- Three differences (06:01–08:46) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]):
  - Discovery: a human reads the docs once; an agent enumerates every tool and description at every handshake, which costs tokens.
  - Iteration: a human scripts three calls and reruns; for an agent "iteration is the enemy", since each call resends the whole history.
  - Context: the model remembers its last ~200,000 tokens, "a very small brain", like Apollo 11's tiny memory.

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-08-46.jpg]]

- "Agents can find a needle in a haystack. But only by examining every piece of hay." An MCP server is the interface to that problem, so the key verb is curate (08:46–09:36) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- MCP gives a standard, controllable way to say how information is discovered and acted on, with "a big asterisk": client implementations "are not amazing" and some are not spec-compliant (09:36–10:14) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-10-48.jpg]]

### We need MCP best practices

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-17-38.jpg]]

- Many servers are bad products, not only wrappers; as with bad websites, the fix is good examples. He recommends Block's MCP playbook ("if you hate this talk read their blog post") and GitHub's guidance; Block's key line: "Design top-down from workflows, not bottom-up from API endpoints" (10:48–13:20, 17:12) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Fix 1: outcomes, not operations

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-15-20.jpg]]

- The bad server exposes `get_user()`, `list_orders()`, `get_status()`: which order, which argument formats, at least three round trips. The trap is atomic operations (REST best practice) and "agent as glue": agents can orchestrate but it is "expensive and slow and annoying and hard to debug and stochastic", so use an LLM as orchestrator only when you do not know the algorithm. The fix: `track_latest_order(email)`, "one tool == one agent story", the server handles composition, and tools are named for the agent (verb plus intent) (13:28–17:12) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-18-24.jpg]]

### Fix 2: flatten your arguments

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-20-58.jpg]]

- Trap: `config: dict` or `filters` objects, "mystery meat" arguments, over-configuration, and complex arguments explained in a system prompt or subagent definition that drifts from the tool ("a doubly documented tool ... and one is wrong"). Fix: top-level primitives (`limit`, `status`, `email`), typed enums via `Literal["open", "closed"]` (models rarely write this unprompted), strong defaults; avoid tightly coupled arguments where one argument decides the valid values of another (18:24–21:44, 43:03) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- Claude Desktop sent object arguments as strings, so FastMCP now deserializes a string given for a clearly structured argument, which he "really hate[s]" having to do (19:51–20:58) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-21-44.jpg]]

### Fix 3: instructions are context

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-22-16.jpg]]

- Trap: empty docstrings, no examples (the agent guesses the format), generic "Bad Request" errors, implicit permissions. Fix: docstring and schema saying what, when and the return shape; examples, which "are contracts" (with two tags in the example "you will never get 10 tags"; an audience member suggests out-of-distribution examples); errors as prompts; annotations as explicit safety flags (21:44–27:23) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- "Errors are prompts": whatever the tool returns is the agent's next prompt, so a cryptic error with an integer code wastes it. An option he mentions without fully endorsing: document recovery from the most common failures in error messages rather than every case in the docstring, "a very weird form of progressive disclosure". Errors that are too scary can make the agent avoid a tool for good (24:07–26:12) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]). See [[Progressive Disclosure]].
- `readOnlyHint`: an MCP tool annotation, highlighted by Block; ChatGPT's developer mode asks for extra permission when a tool lacks it, presuming side effects (26:12–27:23) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- The server's own `instructions` field documents the whole server but is not respected by every client (44:22–45:17) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Fix 4: respect the token budget

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-28-44.jpg]]

- "The meme right now" is that the GitHub server ships about 200,000 tokens at handshake; that is a problem for framework and client builders to solve, since "the answer can't always be do less". A large, forward-thinking customer wanted to expose 800 endpoints: at 200,000 tokens that is about 250 tokens per tool, a quarter of the context gone "just by saying hello", and one more tool would overflow. Clients typically download all descriptions at once (27:24–30:06) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-35-32.jpg]]

- Slide: trap, context pollution to say hello, full DB rows or raw JSON dumps, walls of text in errors; fix, a budget ("I have 50k tokens. How do I spend them?"), summaries plus IDs only, targeted instructions in errors, and "verbose" tools or resources for more detail (35:24) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- Q&A on progressive schemes: an audience member describes meta-tools that describe each tool on demand for about 95% less context; Lowin likes it but warns that tools for learning about tools and calling tools reintroduce complex arguments and need careful design. Claude Desktop hashes the tools it gets on first contact into SQLite and ignores spec-allowed updates such as notifications. Per-user tool masking is not in the spec; FastMCP exposes it as middleware and Prefect's commercial products offer it. If you control the client, far more is possible; for an external server there is "not a good solution" (30:06–35:24) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]). See [[Tool Search]].
- He expects that "a year from now we will be talking about context products as opposed to MCP servers" (34:19) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Fix 5: curate ruthlessly

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-37-16.jpg]]

- About 50 tools per agent (not per server; he corrected his slide) is where he expects performance problems; 5 to 15 per server is the aspiration. GitHub's roughly 170 tools are "a smell", not proof of a bad server; ask whether admin and user tools are mixed, whether namespaces or two servers would help. Slide: one server = one job ("Triage", "Deploy"); prune unused tools based on logs (35:32–37:16) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-38-00.jpg]]

- A pair of blog posts a month apart by a former colleague now at Fivetran (slides): one builds a Fivetran MCP server up to many tools, the next curates it down; Lowin says from about 188 to five. Together they show "making something work and then making something work well" (37:16–38:00) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Stop converting REST APIs to MCP servers

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-38-58.jpg]]

- FastMCP can generate servers from OpenAPI, one of its most popular features, and Lowin wrote "Stop Converting Your REST APIs to MCP" to say "please stop". Converting is a good bootstrap (mirror a couple of key endpoints to see whether an agent will use the tool at all) but "just don't end up ship[ping] the REST API to prod as an MCP server" (38:16–40:02) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-40-02.jpg]]

- Slide: trap, `POST /v1/search` → `post_v1_search`, "lazy design = broken agents"; fix, bootstrap with generators, refactor (flatten, document, annotate), curate (delete 90% of the endpoints), ship "a product, not a pipe" (40:02) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

![[raw/assets/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi/00-42-08.jpg]]

- "You aren't building a tool. You're building an interface" (42:08) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

### Q&A

- Skills versus server docs: if you control the client (he uses [[Claude Code]]), document infrequent workflows as files or Claude skills to keep them out of context; otherwise assume the worst client and document everything in docstrings (43:29–45:17) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- SEP-1686 adds asynchronous background tasks for every MCP operation, opt-in by the client, so the design rules do not change; the server author only decides whether a client should block on it (45:40–47:36) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]). See [[MCP Tasks]].
- Elicitation asks the client for structured input mid-tool, most often approvals for irreversible actions; it beats a `confirm=False` argument but client support is weak and hard to define for automated clients (48:30–50:27) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]). See [[Human-in-the-Loop]].
- For an agent whose loop you fully own, plain framework tools are fine; he expects MCP's edge within a year to be observability of tool-call failures, which frameworks tend to swallow; the same design rules apply to any Python tool (50:27–51:54) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).
- [[Code Mode]] (Cloudflare first, then Anthropic) sidesteps many of these problems but brings sandboxing issues; a colleague wrote a FastMCP extension the day it came out, headed for an experimental CLI flag (52:17–53:53) ([[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]).

## Entities

- [[FastMCP]] (his framework). Prefect (his company), Marvin, Block (MCP playbook; makers of [[goose]]), GitHub MCP server, Fivetran, Claude Desktop, ChatGPT developer mode, [[Claude Code]] (plain mentions).

## Concepts

- [[Tool Engineering]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Tool Search]], [[Code Mode]], [[MCP Tasks]], [[Progressive Disclosure]], [[Human-in-the-Loop]].

## Notable Quotes

- "Humans don't use APIs. Very rarely do humans use APIs. Humans use products." (05:28)
- "Agents can find a needle in a haystack. But only by examining every piece of hay." (slide, 08:46)
- "You aren't building a tool. You're building an interface." (slide, 42:08)

## Transcript Corrections

- 01:53 "fastmcp", 02:43 "fast MCP", 03:15 "fast MTP", 38:34 "FastMPP" → "FastMCP" (slide, VOCABULARY.md)
- 02:18 "MVP servers" → "MCP servers" (context)
- 02:43 "David atropic" → "David [Soria Parra] of Anthropic" (context; [[2026-04-19 The Future of MCP]])
- 03:56 "a gentic product design" → "agentic product design" (slide)
- 11:04 "MCB", 11:30 "NCB" → "MCP" (context)
- 11:30 "AI rubbers", "rappers" → "API wrappers", "wrappers" (context)
- 19:51 "cloud desktop", "clog desktop" → "Claude Desktop" (context)
- 19:51 "pyantic model" → "Pydantic model" (context)
- 26:12 "chatbt", 27:05 "chat GBT" → "ChatGPT" (context)
- 26:12 "readonly hint" → "`readOnlyHint`" (MCP spec annotation; context)
- 26:39 "d- yolo or d-dangerous disable permissions" → "`--yolo` or `--dangerously-skip-permissions`" (VOCABULARY.md)
- 29:40 "NCP server" → "MCP server" (context)
- 31:38 "Cloud code" → "Claude Code" (VOCABULARY.md)
- 33:28 "Prefix commercial products" → "Prefect commercial products" (context)
- 37:16 "Fiverr" → "Fivetran" (slides: "Building a Fivetran MCP Server")
- 43:55 "cloud skills" → "Claude skills" (context)
- 46:06 "SEP 1686" → "SEP-1686" (context)
- 50:27 "Dangra open SDK" → probably "LangGraph or OpenAI SDK" (inference, context)
- 52:17 "Entropic" → "Anthropic" (context)
- 52:46 "codeex" (unclear; left out)

## Open Questions

- 37:16 "Kelly KFl" [?]: the Fivetran blog author's name is not legible on the slides.
- 188 to five tools (speech) against "25+ Fivetran Tools" in the first blog post's title (slide): the numbers differ; the posts were not ingested.
- Tool limits: Lowin puts the line at about 50 tools per agent, LinkedIn's Ajay Prakash at 30 to 40 ([[2026-09-09 LinkedIn Playbooks 500 Skills Zero Fine-Tuning]]); Anthropic suggests tool search from about 10 ([[Tool Search]]). All experience-based.
- GitHub MCP size: "like 200,000 tokens" at handshake (called a meme) and about 170 tools here, against 67 or 93 tools elsewhere in the wiki ([[Model Context Protocol#Open Questions]]).
