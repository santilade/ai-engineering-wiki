---
type: entity
created: 2026-11-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]", "[[raw/software-factories/ai-engineer/2026-11-09-i-let-agents-refactor-my-codebase-for-3-weeks-then-i-read-th]]", "[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]"]
related: ["[[Anthropic]]", "[[Claude Code]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[Context Compaction]]", "[[Loop Engineering]]", "[[OpenAI Agents SDK]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-11-30 Loop Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[Thariq Shihipar]]", "[[Bash Is All You Need]]", "[[Agentic Search]]", "[[Agent Skills]]", "[[Deterministic Agent Guardrails]]", "[[Multi-Agent Systems]]", "[[Agent Sandboxing]]", "[[Structured Outputs]]", "[[Prototyping]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[Tool Engineering]]", "[[Code Mode]]", "[[Agent Verification]]", "[[Issue Triage]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Claude Managed Agents]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-10-05 From Vibes to Production]]", "[[Arize AI]]", "[[Agent Observability]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]", "[[2026-05-14 Ship Real Agents]]", "[[Antigravity]]", "[[Laurie Voss]]", "[[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-04-27 Gateways Are All You Need]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-frameworks, llm-agents, evals, tools]
aliases: [Claude Code SDK, Agent SDK]
---

The Claude Agent SDK is [[Anthropic]]'s general-purpose agent harness, with built-in context management such as compaction ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). It was formerly called the Claude Code SDK and is built on top of [[Claude Code]]; Anthropic presents it as an opinionated stack whose main opinion is that bash and the file system beat bespoke tools ([[2026-01-05 Claude Agent SDK Workshop]]).

## Details

- It compacts the context as the context limit nears ([[2026-11-30 Loop Engineering Research]]).
- Compaction alone was not enough for long work: Opus 4.5 looping across windows with only the prompt "build a clone of claude.ai" fell short of a production-quality app ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). Anthropic's answer was an initializer agent plus a coding agent that work across many context windows on top of the SDK ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- The fetched version of "Building Effective Agents" lists it among agent frameworks, next to the advice to start with LLM APIs directly and understand the code under any framework ([[2024-12-19 Building Effective Agents]]).

### Design and opinions (Thariq Shihipar's workshop)

- Built on [[Claude Code]] because "we kept rebuilding the same parts over and over again" when building agents at Anthropic; as Claude Code improves, SDK users "get those wins out of the gate" ([[2026-01-05 Claude Agent SDK Workshop]]).
- The harness it packages: tools (MCP, custom, file system), prompts (core agent, custom, workflows), a file system (process files, JIT code, outputs), skills over all three, and enhancements (subagents, web search, research mode, auto compacting, hooks, memory), on Haiku, Sonnet or Opus. "Focus on your unique value" is the slide's advice to builders ([[2026-01-05 Claude Agent SDK Workshop]]).
- "Quite opinionated": the main opinion is that "the bash tool is the most powerful agent tool" (see [[Bash Is All You Need]]); lessons from deploying Claude Code, such as tool-use errors and compacting, are baked in ([[2026-01-05 Claude Agent SDK Workshop]]).
- Both agents and workflows run on it; workflows end in [[Structured Outputs]], which the SDK had just added. Anthropic's GitHub and Slack automations, including an issue-triage bot, run on it ([[2026-01-05 Claude Agent SDK Workshop]]).
- The loop it is designed around: gather context, take action, verify work; it ships to-do tools the agent maintains and checks off ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Loop Engineering]].
- Subagents are "a great primitive in the agent SDK"; asking for parallel subagents works, and Anthropic solved the bash race conditions this causes ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Multi-Agent Systems]].
- Hooks fire as events and are registered in the SDK, for deterministic verification or inserting context ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Deterministic Agent Guardrails]].
- Skills need bash and a file system, so the SDK is "basically the only way to really use skills to their full extent right now"; Claude Code's plugin marketplace also works with it ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Agent Skills]].
- Every agent needs a container or a local machine with a file system and bash. Ship it as a local app or as a sandbox per user at a provider (Cloudflare's example: start a sandbox, run `bun agent.ts`) ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Agent Sandboxing]].
- A minimal agent is about 50 lines: `query()` from `@anthropic-ai/claude-agent-sdk` with a model, working directory, prompt and hooks ([[2026-01-05 Claude Agent SDK Workshop]]).
- Recommended path: prototype the agent in Claude Code with scripts, libraries and a custom CLAUDE.md, then productionize with the SDK ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Prototyping]].
- Thariq calls the agent SDKs "the React of agent frameworks": the sandbox container is annoying, "but it just works" ([[2026-01-05 Claude Agent SDK Workshop]]).

### History and primitives (Anthropic Applied AI, May 2026)

- The Claude Code SDK shipped with Claude Code GA in May 2025 as "the harness powering Claude Code"; it was renamed the Agent SDK around Sonnet 4.5 (September 2025) because "it's much more general purpose than actually just for coding" ([[2026-05-18 Build Agents That Run for Hours]]).
- Its primitives as listed by Andrew Wilson: the core agent loop (Claude chooses tools, some from MCP servers), sub-agents, context from CLAUDE.md, skills and slash commands, and a permission system, expected to change as models improve; Opus 4.5 era additions were programmatic tool calling, tool search, structured outputs and client-side compaction ([[2026-05-18 Build Agents That Run for Hours]]).
- Where it differs from [[Claude Code]] for long runs: the same harness, but the SDK can run in a cloud sandbox for long periods, while Claude Code "would just have to run on your machine"; prototype a harness in Claude Code, then build it on the SDK and deploy it ([[2026-05-18 Build Agents That Run for Hours]]). See [[Generator-Evaluator Loop]].

- Place among Anthropic's APIs ([[Lance Martin]], June 2026): "basically a way to programmatically call Claude Code", Anthropic "giving you a harness" without deployment, grouped on the slide with Tool Runner; the Messages API has neither harness nor deployment, and [[Claude Managed Agents]] has both ([[2026-07-22 Claude for Long-Horizon Tasks]]).
### Tracing and evaluating an SDK agent (Arize workshop, World's Fair 2026)

- [[Laurie Voss]] ([[Arize AI]]) built a two-turn financial analyst on `ClaudeSDKClient` with `ClaudeAgentOptions(model="claude-haiku-4-5-20251001", allowed_tools=["WebSearch"], permission_mode="acceptEdits")`; the OpenInference instrumentor for the Claude Agent SDK emitted a span per LLM and tool call with no change to application code ([[2026-10-05 From Vibes to Production]]).
- The SDK sent the research and write turns as separate traces, so he wrapped both in one OpenTelemetry span ([[2026-10-05 From Vibes to Production]]).
- With edits accepted, 3 of 13 runs tried to save the report as a markdown file in a Colab notebook with no usable file system; the write failed silently and the answer said the report was saved. Voss calls this the "catch" in the tool and permission choices, found only by reading traces ([[2026-10-05 From Vibes to Production]]). See [[Agent Observability]].
- The first version of the demo (May 2026) was the same Python agent: `ClaudeSDKClient` keeps the research turn's context for the write turn, Haiku was picked because it is "reliably dumb", and `acceptEdits` was set because the agent "kept trying to prompt me" for file changes, the choice that later produced the failed file writes ([[2026-05-14 Ship Real Agents]]).

### The TypeScript remake (Arize Phoenix workshop, October 2026)

- Voss rebuilt the agent in TypeScript (`@anthropic-ai/claude-agent-sdk`): each turn is one `query()` call and the write turn resumes the research turn's session ID; permission mode "don't ask" (Inference: `dontAsk`) for unattended runs. The OpenInference instrumentor must use `manuallyInstrument(ClaudeAgentSDKModule)` because ES module exports are read-only; every file imports the SDK from the instrumentation module ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- Because the SDK runs the same engine as [[Claude Code]], an agent developed inside Claude Code "tends to pick up the options ... and the tools and the skills" of the developer's copy, making runs non-deterministic, and "the two versions of Claude Code tend to try to cooperate with each other and that makes them cheat the eval"; the repo isolates the SDK's configuration. 13 of 16 write turns still tried to save the report to a file ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).
- Chosen as the runtime behind one Runner interface in Keiji Kanazawa's personal agent platform (July 2026), over Codex app-server, Copilot CLI and Pi; every turn traced, costed and judged ([[2026-11-09 I Let Agents Refactor My Codebase for 3 Weeks]]).

## Relationships

- Made by [[Anthropic]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Loop choice: keep one context and compact it (Codex, Claude Agent SDK) vs restart with fresh context each cycle and keep state in files and git (Ralph, Cursor) ([[2026-11-30 Loop Engineering Research]]). See [[Loop Engineering]] and [[Context Compaction]].
- Base for the [[Long-Running Agents]] harness pattern ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- [[Thariq Shihipar]] works on it and gave the full workshop on it ([[2026-01-05 Claude Agent SDK Workshop]]).
- Built on [[Claude Code]] ([[2026-01-05 Claude Agent SDK Workshop]]).
- See also: [[Antigravity]].
- A local SDK loop in the customer VPC or on a laptop can use the same MCP gateway as Claude Managed Agents, sending only prompts and completions to Claude inference (Sampath, April 2026) ([[2026-04-27 Gateways Are All You Need]]).
