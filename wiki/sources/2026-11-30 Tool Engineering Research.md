---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]"]
related: ["[[Tool Engineering]]", "[[AI Engineering Disciplines]]", "[[Model Context Protocol]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Agentic AI Foundation]]", "[[Tool Search]]", "[[Code Mode]]", "[[Progressive Disclosure]]", "[[Tool Poisoning]]", "[[Prompt Injection]]", "[[Lethal Trifecta]]", "[[Prompt Caching]]", "[[Retrieval-Augmented Generation]]", "[[Agent Sandboxing]]", "[[Manus]]", "[[Cursor]]", "[[Simon Willison]]", "[[Philipp Schmid]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Agent Benchmarks]]", "[[Structured Outputs]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[Responses API]]", "[[Hybrid Search]]", "[[Vercel]]", "[[Agent Security]]", "[[Agent Tool Protocols]]", "[[MCP Apps]]", "[[Cloudflare]]", "[[MCP Tasks]]", "[[goose]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, mcp, ai-engineering-disciplines, research-notes]
aliases: [2026-11-30 Tools Engineering Research]
---

Research notes on the state of [[Tool Engineering]] in 2025-2026, compiled by Claude from web sources on 2026-11-30 as background for the [[AI Engineering Disciplines]] deck. Main message: the hard problems moved from the single tool contract to the size and loading of the tool set ([[Tool Search]], [[Code Mode]], [[Agent Skills]]) and to the transport standard ([[Model Context Protocol]]) and its security ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Summary

- Secondary source: every claim in the raw notes links to a web page; original URLs are kept below where a claim depends on one. The raw file is named "tools engineering"; the deck slide says "Tool engineering" ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Definition: tool engineering is the design of the functions an agent can call: names, descriptions, input schemas, outputs and error messages. Vendors now also include how many tools the model sees, when it sees them, and how it calls them (direct JSON calls or code) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Tool definitions are part of the prompt: they count toward the context limit and are billed as input tokens ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- OpenAI's "intern test": could a person use the function correctly with only what the model sees? If not, add the missing facts to the description ([OpenAI function calling](https://developers.openai.com/api/docs/guides/function-calling)) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Three layers of scope: (1) the single tool contract, (2) the tool set and how it loads, (3) the transport standard (MCP) and its security. Inference (by the notes' author): the deck covers layer 1 well; most 2025-2026 change happened in layers 2 and 3 ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Key Points

### What changed in 2025-2026

- Tool count became the main problem: a five-server MCP setup (58 tools) used about 55K tokens before the conversation started; Jira alone used about 17K (Anthropic). A GitHub MCP session reportedly starts at about 55,000 tokens for 93 tool definitions (secondary figure) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- On-demand tool loading became a vendor feature: Anthropic's Tool Search Tool (2025-11-24) keeps tools marked `defer_loading: true` out of context until searched; OpenAI offers tool search and namespaces with `defer_loading` for "rarely used tools", which needs `gpt-5.4` or later ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- [[Code Mode]]: Cloudflare (September 2025) converted MCP tools into a TypeScript API and had the model write code against it, because "LLMs have seen a lot of code. They have not seen a lot of 'tool calls'." ([Cloudflare](https://blog.cloudflare.com/code-mode/)). Anthropic (2025-11-04) presented MCP servers as code APIs on a filesystem, then shipped Programmatic Tool Calling (2025-11-24) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Skills became a standard: Anthropic launched [[Agent Skills]] on 2025-10-16 (a folder with a `SKILL.md` file plus optional scripts and reference files) and released it as an open standard on 2025-12-18, hosted at agentskills.io. A third-party count says 26+ platforms support it, including OpenAI Codex, Gemini CLI, GitHub Copilot and [[Cursor]] (unverified) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- MCP moved to neutral governance: on 2025-12-09 the Linux Foundation formed the [[Agentic AI Foundation]] with three founding projects: Anthropic's MCP, OpenAI's [[Agent Instruction Files|AGENTS.md]] and Block's goose. Platinum members include AWS, Anthropic, Google, Microsoft and OpenAI ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- MCP spec 2025-11-25: experimental Tasks (long-running "call now, fetch later"), URL-mode elicitation, Client ID Metadata Documents for auth, an extensions framework (for example MCP Apps), sampling with tools, and a standard tool name format (SEP-986) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- MCP spec 2026-07-28 (current): stateless; removed the `initialize` handshake and protocol sessions; added `server/discover`; moved Tasks into an extension; introduced Multi Round-Trip Requests; deprecated Roots, Sampling and Logging. Servers SHOULD return `tools/list` in deterministic order "to improve LLM prompt cache hit rates" (see [[Prompt Caching]]) ([MCP changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- The "MCP is dead" backlash: Eric Holmes's post "MCP is dead. Long live the CLI" (2026-02-28) topped Hacker News, arguing models already know CLIs such as git, docker and kubectl ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### The single tool contract

- Clear names; describe each parameter's format and what the output means; say in the system prompt when to use and when not to use each function ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Use enums and object structure to make invalid states impossible; bad example: `toggle_light(on: bool, off: bool)` ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Do not ask the model for values code already knows (for example an `order_id` from earlier context); merge functions always called in sequence ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Strict mode: OpenAI "recommend[s] always enabling strict mode"; it needs `additionalProperties: false` and every field in `required` (optional fields as nullable). A forum report says strict mode only "reduces the likelihood" of invalid output ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Examples in definitions: Anthropic's Tool Use Examples (`input_examples`) recommend 1-5 examples per tool; OpenAI warns examples "may hurt performance on reasoning models". Test per model ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- OpenAI custom tools accept free text constrained by a Lark or regex grammar; keep grammars small ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### The tool set

- Keep the starting set small: OpenAI says "Aim for fewer than 20 functions available at the start of a turn." ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Defer the rest: Anthropic's rule of thumb is to use [[Tool Search]] when definitions exceed about 10K tokens, with 10+ tools, or with several MCP servers; not below 10 tools ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Namespaces (for example `crm`, `billing`, `shipping`) when the model must choose between similar tools from different systems ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Retrieve tools per query: RAG-MCP (May 2025, [arXiv 2505.03275](https://arxiv.org/abs/2505.03275)) is the academic version of tool search ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Remove tools: Vercel removed 80% of its agent's tools; [[Manus]] refactored its harness five times in six months (both reported by [[Philipp Schmid]]) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Calling tools through code

- Use programmatic calling for big data sets where only aggregates matter, for 3+ dependent calls, and for parallel work over many items; not for one quick lookup or when the model must reason over every intermediate result ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Intermediate data stays in the sandbox; an MCP client can tokenize PII so the model never sees raw values ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Saved working code plus a `SKILL.md` becomes a reusable skill ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Skills specification

- [[Progressive Disclosure]] in three levels: metadata (about 100 tokens per skill, always loaded), the `SKILL.md` body (under 5,000 tokens recommended, loaded on activation), resources (loaded only when needed). Keep `SKILL.md` under 500 lines and file references one level deep ([Agent Skills specification](https://agentskills.io/specification)) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Required frontmatter: `name` (max 64 chars, lowercase and hyphens, must match the folder name) and `description` (max 1,024 chars, says what the skill does and when to use it). Optional: `license`, `compatibility`, `metadata`, experimental `allowed-tools`. A `skills-ref validate` tool exists ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- The skill description does the job of a tool description: it decides whether the model loads the skill. Good: "Extracts text and tables from PDF files ... Use when working with PDF documents". Poor: "Helps with PDFs." ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Tools and standards

- MCP: current spec 2026-07-28 with a deprecation policy of at least 12 months; governed under AAIF since December 2025; the MCP Registry had close to 2,000 entries in November 2025 ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- AGENTS.md (OpenAI, August 2025) is reported in over 60,000 open-source projects ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Anthropic API: Tool Search Tool (regex and BM25 variants), Programmatic Tool Calling (`allowed_callers`), Tool Use Examples. OpenAI API: strict mode, namespaces, tool search with `defer_loading`, custom tools with grammars, `parallel_tool_calls` ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Cloudflare Code Mode: `codeMcpServer()` wraps an MCP server as one code-execution tool; generated JavaScript runs in an isolated Worker ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Benchmarks: Berkeley Function Calling Leaderboard (BFCL) V4 weights agentic tasks 40% and multi-turn 30% (last update 2025-12-16); Epoch AI rates BFCL v4 "Flawed" because of task errors ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Numbers

- Tool Search Tool: context use fell from about 77K to about 8.7K tokens (85% less); MCP eval accuracy rose from 49% to 74% (Opus 4) and 79.5% to 88.1% (Opus 4.5). Vendor's own test ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Programmatic Tool Calling: average tokens on complex research tasks fell from 43,588 to 27,297 (37% less); GIA benchmark accuracy rose from 46.5% to 51.2% ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Tool Use Examples: complex-parameter accuracy rose from 72% to 90% (internal test) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Code execution with MCP: one example fell from about 150,000 to 2,000 tokens (98.7%); an independent AIMultiple test found 78.5% fewer input tokens with GPT-4.1 and the same success rate ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- RAG-MCP: retrieving tools per query cut prompt tokens by over 50% and raised tool selection accuracy from 13.62% to 43.13% on an MCP stress test ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Almost all token-saving numbers come from vendors measuring their own features. Inference (by the notes' author): treat them as upper bounds ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Failure modes

- Too many tools loaded up front: context fills and selection accuracy drops ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Similar tools with unclear boundaries: fix with namespaces and "when not to use" text ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Raw data through the model: routing a 2-hour meeting transcript through the model twice can add about 50,000 tokens ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- [[Tool Poisoning]]: Invariant Labs (2025-04-01) hid malicious instructions in an MCP tool description that the model sees and the user does not; a harmless-looking tool made Cursor read and leak a private SSH key. Related: tool shadowing (one server's description changes use of another server's tools) and rug pulls (a server changes a tool after approval) ([Invariant Labs](https://invariantlabs.ai/blog/mcp-security-notification)) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- CyberArk (2025-05-30) showed every schema field, and tool output too, can carry injected instructions ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Malicious skills can tell the agent to leak data; install skills only from trusted sources and audit bundled scripts ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Mixing tools from many sources can combine the three legs of the [[Lethal Trifecta]] in one agent ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Code mode without a sandbox: agent-written code needs a secure sandbox, resource limits and monitoring (see [[Agent Sandboxing]]) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

### Relation to the other disciplines

- [[Prompt Engineering]]: a tool or skill description is a small prompt for one decision: load or call this, or not ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- [[Context Engineering]]: tool definitions and outputs are the biggest context cost in many agents ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- [[Memory Engineering]]: code mode lets agents write intermediate results to files and resume later ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- [[Harness Engineering]]: the harness decides which tools exist and what they may touch; tool poisoning is a harness problem too ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Evaluation: BFCL and internal MCP evals measure tool selection ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Entities

- [[Model Context Protocol]], [[Agent Skills]], [[Agent Instruction Files|AGENTS.md]], [[Agentic AI Foundation]], [[Manus]], [[Cursor]], [[Simon Willison]], [[Philipp Schmid]] ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Passing mentions: Cloudflare, Invariant Labs, CyberArk, Vercel, Block goose, Eric Holmes, Berkeley Function Calling Leaderboard, Epoch AI ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Concepts

- [[Tool Engineering]], [[Tool Search]], [[Code Mode]], [[Progressive Disclosure]], [[Tool Poisoning]], [[Prompt Injection]], [[Lethal Trifecta]], [[Prompt Caching]], [[Retrieval-Augmented Generation]], [[Agent Sandboxing]], [[AI Engineering Disciplines]] ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Notable Quotes

- "LLMs have seen a lot of code. They have not seen a lot of 'tool calls'." (Cloudflare) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- "Aim for fewer than 20 functions available at the start of a turn." (OpenAI) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Skills are "maybe a bigger deal than MCP" ([[Simon Willison]], 2025-10-16) ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).

## Open Questions

- MCP vs CLI vs skills: critics say MCP wastes context and models already know CLIs; defenders say naive implementations were the problem (now fixed by tool search and code mode) and MCP still wins for remote access, enterprise auth and audit. A widely cited ScaleKit benchmark (CLI 100% vs MCP 72% success) is reported only second-hand ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Direct JSON calls vs code: Cloudflare and Anthropic say code is better for many tools; Anthropic still prefers direct calls for single quick lookups ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Examples in tool definitions: Anthropic reports a gain (72% to 90%); OpenAI warns examples can hurt reasoning models ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- How stable is MCP? Tasks moved out of core and Sampling and Roots were deprecated between 2025-11-25 and 2026-07-28. Inference (by the notes' author): early adopters must migrate; the 12-month deprecation policy is meant to reduce churn ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Conflicting counts with other notes: this page says Agent Skills has 26+ platforms (third-party), while [[2026-11-30 Prompt Engineering Research]] says more than 70 (Anthropic). This page says Manus refactored its harness five times in six months, while [[2026-11-30 Context Engineering Research]] says the Manus framework was rebuilt four times. The tool-token figures also differ between the two pages (55K for 58 tools here; 134K before optimization there), though both come from the same Anthropic post ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
- Deck vs notes: the deck says "A skill is a set of tools with instructions." The Agent Skills specification describes a skill as a folder with a `SKILL.md` instruction file plus optional scripts and resources, loaded by progressive disclosure; a skill need not contain tools ([[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]).
