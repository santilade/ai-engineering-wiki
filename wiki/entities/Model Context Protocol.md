---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/ai-engineer/2026-09-27-no-thats-not-a-software-factory-ryan-cooke-workos]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/software-factories/ai-engineer/2026-09-14-harness-engineering-building-the-production-cage-for-powerfu]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/software-factories/ai-engineer/2026-10-20-a-bank-built-its-own-coding-agent-it-took-off-felippe-feliso]]", "[[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]", "[[raw/retrieval/ai-engineer/2026-12-03-from-filesystems-to-databases-joe-zein-soal-labs]]", "[[raw/retrieval/ai-engineer/2026-06-28-we-cut-94-of-ai-coding-tokens-with-a-local-code-index-rajkum]]"]
related: ["[[Agentic AI Foundation]]", "[[A2A Protocol]]", "[[Tool Engineering]]", "[[Tool Search]]", "[[Code Mode]]", "[[Tool Poisoning]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Lethal Trifecta]]", "[[Prompt Caching]]", "[[Durable Execution]]", "[[Ontology Engineering]]", "[[Anthropic]]", "[[Cursor]]", "[[Simon Willison]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[Warp Factories]]", "[[qmd]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Philipp Schmid]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Model Gateway]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[2026-09-27 No That's Not a Software Factory]]", "[[WorkOS]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-09-14 Building the Production Cage for Domain Agents]]", "[[Mike Chambers]]", "[[Amazon Bedrock AgentCore]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[verifiers]]", "[[Kilo Code]]", "[[2026-10-20 A Bank Built Its Own Coding Agent]]", "[[2026-11-10 Your Sub-Agents Are a Distributed System]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]", "[[2026-12-03 From Filesystems to Databases]]", "[[2026-06-28 We Cut 94 Percent of AI Coding Tokens With a Local Code Index]]"]
supersedes: []
superseded_by: []
tags: [software-factories, mcp, tool-engineering, agent-standards, self-hosting]
aliases: [MCP]
---

The Model Context Protocol (MCP) is an open protocol, started by [[Anthropic]], for serving tools and context to LLM agents. Since December 2025 the [[Agentic AI Foundation]] governs it ([[2026-11-30 Tool Engineering Research]]).

## Details

### Role in agent design

- Anthropic names MCP as one way to give the augmented LLM an easy, well-documented interface to tools ([[2024-12-19 Building Effective Agents]]).
- MCP can give agents potentially hundreds of tools; MCP tool annotations disclose which tools need open-world access or make destructive changes ([[2025-09-11 Writing Effective Tools for Agents]]).
- A tool-testing agent that rewrote a flawed MCP tool description cut later agents' task time by 40% ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- Anthropic's long-running coding agent used the Puppeteer MCP server for end-to-end browser testing ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Al Harris ([[Kiro]], November 2025): use MCP servers in every phase of a spec: requirements (pull acceptance criteria from a tracker such as Asana), design (security best practices, docs such as the AWS documentation server) and execution; but "any tool uses MCP servers. I actually don't think that's particularly interesting" ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).
- Internal platform APIs, four ways (Brendan O'Leary, [[Kilo Code]], April 2026): an existing OpenAPI or Swagger spec; docs converted to markdown in the repo; a reference URL fetched each time for fast-changing APIs; and only for complex multi-step, multi-system workflows, your own MCP server ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Serving agents and tools over MCP (AWS, July 2026): [[Mike Chambers]] created `mcp-lambda-handler` (2025) for serverless MCP serving, which he says is downloaded about 35,000 times a month; [[Amazon Bedrock AgentCore]] can serve a deployed agent over HTTP, MCP or AG-UI, and its generated agent connects to tools through a streamable HTTP MCP client. His case for config-only agents rests on MCP: "system prompt, connect to some MCP tools and we've got what we want" ([[2026-09-14 Building the Production Cage for Domain Agents]]).
- Monzo (Oct 2026) built an MCP gateway first, for local coding agents: internal services and knowledge sources behind one Monzo MCP server that handles authentication and authorization per agent and decides deterministically what to expose; its remote agent Agent Chip reuses it ([[2026-10-20 A Bank Built Its Own Coding Agent]]).
- Domain servers over a system of record (Soal Labs, 2026): a few MCP servers built with the official Python SDK (deals, people, portfolio, documents), split along permission boundaries so each tool menu stays small; each tool is one SQL query behind a type signature, reads go to Postgres and writes become proposals for human review. Zein also lists MCP as the second wave of context attempts: live access to systems that in private capital are "fragmented, messy and half empty", so the model does joins in its head and burns tokens ([[2026-12-03 From Filesystems to Databases]]).
- One retrieval server for many harnesses: Code Context Engine exposes five tools plus session memory over MCP to Claude Code, Cursor, VS Code / Copilot, Codex CLI, Gemini CLI, Tabnine and OpenCode, sharing one local index ([[2026-06-28 We Cut 94 Percent of AI Coding Tokens With a Local Code Index]]).

### Governance and spec history

- MCP became a founding project of the Linux Foundation's [[Agentic AI Foundation]] on 2025-12-09, with [[Agent Instruction Files|AGENTS.md]] and Block's goose ([[2026-11-30 Tool Engineering Research]]).
- Spec 2025-11-25: experimental Tasks (long-running "call now, fetch later"), URL-mode elicitation, Client ID Metadata Documents for auth, an extensions framework (for example MCP Apps), sampling with tools, and a standard tool name format (SEP-986). The MCP Registry had close to 2,000 entries in November 2025 ([[2026-11-30 Tool Engineering Research]]).
- SEP-2663 moved Tasks to an extension, `io.modelcontextprotocol/tasks` ([[2026-11-30 Orchestration Engineering Research]]).
- Spec 2026-07-28 (current): stateless; removed the `initialize` handshake and protocol sessions; added `server/discover`; Tasks moved into an extension; Multi Round-Trip Requests; Roots, Sampling and Logging deprecated; a deprecation policy with a 12-month minimum window. Servers SHOULD return `tools/list` in a deterministic order to improve prompt-cache hit rates (see [[Prompt Caching]]) ([[2026-11-30 Tool Engineering Research]]).
- The notes' author infers MCP is moving toward simple, cacheable, HTTP-friendly tool serving ([[2026-11-30 Tool Engineering Research]]).

### Context cost and fixes

- A five-server MCP setup (58 tools) used about 55K tokens before the conversation; one Jira server about 17K; a GitHub MCP session reportedly about 55,000 tokens for 93 tools ([[2026-11-30 Tool Engineering Research]]).
- Fixes: [[Tool Search]] and [[Code Mode]]; [[Cursor]] syncs MCP tool descriptions to a folder so only names load up front ([[2026-11-30 Tool Engineering Research]]) ([[2026-11-30 Context Engineering Research]]).
- Factory (Sep 2026): about 330 MCP tools and 47,000 tokens in a typical enterprise stack, yet only 5.4% of sessions ever call an MCP tool (from 16.6% that start one); its deferred context engine hides the schemas until needed ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

- [[Uber]] (June 2026) went through four caller patterns behind its MCP gateway, which its slide marks by cost: direct MCP ($$$$, N tool schemas in context), Omni MCP ($$$, one MCP that discovers and calls any server, "nothing in context"), the `aifx mcp call` CLI ($$, "JSON out, zero context cost", large results to disk) and an auto-installed code mode skill ($) that writes Python for the top token-consuming use cases. Result: 1,000+ MCP tools and more than 40% fleet-wide savings ([[2026-08-21 Building Blocks for Uber's Software Factory]]). See [[Model Gateway]].
- Changing MCP servers or tools mid-session busts the prompt cache, so Harris advises against tweaking the MCP config deep in a long session ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). See [[Prompt Caching]].
- "Each MCP server adds to your system prompt. If you don't use it, disable it — this is context engineering applied to tooling" (O'Leary's slide, April 2026). His example: a Postgres MCP left on during front-end work wastes tokens and may confuse the agent about whether to touch the database. Slide examples: GitHub MCP with 67 tools, Context7 for up-to-date docs, Amazon with "thousands of internal MCP servers" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

### The "MCP is dead" debate

- Eric Holmes's post "MCP is dead. Long live the CLI" (2026-02-28) topped Hacker News, arguing models already know CLIs such as git, docker and kubectl ([[2026-11-30 Tool Engineering Research]]).
- Defenders say naive implementations were the problem and MCP still wins for remote access, enterprise auth and audit. A ScaleKit benchmark (CLI 100% vs MCP 72% success) is reported only second-hand ([[2026-11-30 Tool Engineering Research]]).
- [[Philipp Schmid]] (Google DeepMind, November 2026), a self-described "big fan of MCP", expects it to "come back, typed" inside code mode: servers can now return structured outputs, so model-written code can chain results, and a typed layer is easier to watch than bash calls ("bash calls are very hard to understand") ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Code Mode]].
- An "MCP gateway" carries docs and tickets (Jira, Linear, docs) to [[Greptile]]'s review agent, on Gupta's slide (October 2026) ([[2026-10-26 How to Build an AI Code Review Agent]]).

- [[Paul Bakaus]] (June 2026) rarely uses MCP because "it polluted my context many times", and [[Impeccable]]'s browser integration uses a local poller script instead of an MCP server ([[2026-09-21 The Dark Arts of Skill Engineering]]).

### Security

- Risks: [[Tool Poisoning]], tool shadowing and rug pulls (Invariant Labs); injected instructions in every schema field and in tool output (CyberArk) ([[2026-11-30 Tool Engineering Research]]).
- MCP "encourages users to mix and match tools from different sources" ([[Simon Willison]]), which can create the [[Lethal Trifecta]] ([[2026-11-30 Tool Engineering Research]]).

- As a context source ([[Patrick Debois]], May 2026): MCP connectors (GitHub MCP Registry, Unblocked's MCP plugin) pull context from GitLab, GitHub, Slack and tickets; plugins can now also bundle MCP alongside skills ([[2026-05-03 Context Is the New Code]]).

- In RL environments: [[verifiers]] uses MCP as the back end for tools and for user simulators, which the model sees as a user rather than a tool ([[2026-07-13 Modern Post-Training Deep Dive]]).
- Distributed-systems gaps (Girish Konda, November 2026): `isError: true` marks a failed tool result, but a rate limit can arrive as one sentence of text the orchestrator never parses; the `idempotentHint` annotation is only a hint and defaults to false, so at-most-once effects must be built ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).

## Relationships

- Sibling standards under the [[Agentic AI Foundation]]: [[Agent Instruction Files|AGENTS.md]], goose, [[Agent Skills]] and, from 2026-08-17, the [[A2A Protocol]] ([[2026-11-30 Orchestration Engineering Research]]) ([[2026-11-30 Prompt Engineering Research]]).
- MCP connects agents to tools and A2A connects agents to each other, but neither carries shared meaning of terms; that gap belongs to [[Ontology Engineering]] ([[2026-11-30 Ontology Engineering Research]]) ([[2026-11-30 Orchestration Engineering Research]]).
- MCP and A2A standardize connections, not step order; no graph-format standard exists (inference by the notes' author) ([[2026-11-30 Graph Engineering Research]]).
- Microsoft Fabric IQ plans to expose its ontology through public MCP endpoints ("coming soon") ([[2026-11-30 Ontology Engineering Research]]).
- [[Agent Skills]]: [[Simon Willison]] called skills "maybe a bigger deal than MCP" (2025-10-16) ([[2026-11-30 Tool Engineering Research]]).
- [[WorkOS]] puts an internal MCP gateway in front of its factory and recommends it as the first investment; Devin and local Claude Code reach the factory's docs and tickets through MCP ([[2026-09-27 No That's Not a Software Factory]]). See [[Model Gateway]].

## Open Questions

- MCP vs CLI vs skills: no independent benchmark settles which way of exposing tools works best; the one cited comparison is second-hand ([[2026-11-30 Tool Engineering Research]]).
- Stability: Tasks moved out of core and Sampling and Roots were deprecated between 2025-11-25 and 2026-07-28; the 12-month deprecation policy is meant to reduce churn ([[2026-11-30 Tool Engineering Research]]).
- Needed for web apps? [[Stanislav Zmiev]] says GPT-5.6 Sol's computer and browser use made MCP servers optional for most websites and apps ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).
- Uber keeps MCP as the integration layer (a crawler projects internal APIs into MCP servers, SaaS MCPs are hosted centrally) but has agents call it through a CLI or code, which takes something from both sides of the "MCP is dead" debate ([[2026-08-21 Building Blocks for Uber's Software Factory]]). Its savings figure is self-reported and not broken down by pattern.
- GitHub MCP size: 67 tools on O'Leary's slide (April 2026) ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]), about 93 tools and 55,000 tokens per session in the research notes ([[2026-11-30 Tool Engineering Research]]). Probably different versions or toolset configurations.
