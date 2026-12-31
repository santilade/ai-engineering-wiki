---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-15-48.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-08-16.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]", "[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]"]
related: ["[[AI Engineering Disciplines]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Memory Engineering]]", "[[Evaluation Engineering]]", "[[Model Context Protocol]]", "[[Agent Skills]]", "[[Tool Search]]", "[[Code Mode]]", "[[Tool Poisoning]]", "[[Progressive Disclosure]]", "[[Lethal Trifecta]]", "[[Agent Sandboxing]]", "[[Retrieval-Augmented Generation]]", "[[Deterministic Agent Guardrails]]", "[[Build the Lever]]", "[[Manus]]", "[[Philipp Schmid]]", "[[Claude Code]]", "[[Anthropic]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 Memory Engineering Research]]", "[[Domain-Driven Design]]", "[[Ontology Engineering]]", "[[Prototyping]]", "[[Agent Benchmarks]]", "[[Structured Outputs]]", "[[2026-12-06 Why Software Factories Fail]]", "[[Bash Is All You Need]]", "[[Thariq Shihipar]]", "[[Claude Agent SDK]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Grok Bot]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Codex]]", "[[Computer Use]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[2026-09-14 Agents Without Code]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[2026-09-16 Design Agents as Knowledge Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, ai-engineering-disciplines, mcp, retrieval]
aliases: [Tools Engineering, Agent Tool Design, Tool Design, Agent-Computer Interface, ACI, Poka-yoke Tools]
---

Tool engineering is the design of the functions an agent can call: their names, descriptions, input schemas, outputs and error messages. It is the third of the [[AI Engineering Disciplines]] ([[2026-11-03 AI Engineering Disciplines Deck]]). Since 2025 the field also covers how many tools the model sees, when it sees them, and whether it calls them with JSON or with code ([[2026-11-30 Tool Engineering Research]]).

## Explanation

### Deck definition

- The deck defines tool engineering as the design of the functions the model can use: names, descriptions, inputs and error messages. Each tool description is a small prompt the model reads before it uses the tool ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "Which tools can the model use?" Analogy: labels on the drawers of a workshop, so a new apprentice finds the correct tool at the first attempt ([[2026-11-03 AI Engineering Disciplines Deck]]).
- The tool description is in the context window, so tool engineering is [[Prompt Engineering]] for one decision: use this tool or not ([[2026-11-03 AI Engineering Disciplines Deck]]).
- The deck says "A skill is a set of tools with instructions" ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- Definition in the research notes: design of callable functions (names, descriptions, input schemas, outputs, errors); vendors also include how many tools the model sees, when, and how it calls them ([[2026-11-30 Tool Engineering Research]]).
- Tool definitions are part of the prompt: they count toward the context limit and are billed as input tokens ([[2026-11-30 Tool Engineering Research]]).
- Three layers of scope: (1) the single tool contract, (2) the tool set and how it loads ([[Tool Search]], deferral, [[Agent Skills]]), (3) the transport standard ([[Model Context Protocol]]) and its security. The notes' author infers that the deck covers layer 1 well and that most 2025-2026 change happened in layers 2 and 3 ([[2026-11-30 Tool Engineering Research]]).
- OpenAI's "intern test": could a person use the function correctly with only what the model sees? If not, add the missing facts to the description ([[2026-11-30 Tool Engineering Research]]).

### Layer 1: the single tool contract

- Use clear names; describe each parameter's format and what the output means; say when to use and when not to use each function ([[2026-11-30 Tool Engineering Research]]).
- Use enums and object structure to make invalid states impossible; a bad example is `toggle_light(on: bool, off: bool)` ([[2026-11-30 Tool Engineering Research]]).
- Do not ask the model for values code already knows; merge functions that are always called in sequence ([[2026-11-30 Tool Engineering Research]]).
- Strict mode: OpenAI recommends always enabling it (`additionalProperties: false`, all fields required, optional fields as nullable); a forum report says it only "reduces the likelihood" of invalid output ([[2026-11-30 Tool Engineering Research]]).
- Anthropic's Tool Use Examples (`input_examples`, 1-5 per tool) raised complex-parameter accuracy from 72% to 90% in an internal test; OpenAI warns that examples "may hurt performance on reasoning models" ([[2026-11-30 Tool Engineering Research]]).
- OpenAI custom tools accept free text constrained by a Lark or regex grammar ([[2026-11-30 Tool Engineering Research]]).
- Anthropic's earlier guidance: tools are a contract between deterministic systems and non-deterministic agents, so design them for agents, not like APIs for developers ([[2025-09-11 Writing Effective Tools for Agents]]).
- Prefer targeted tools that consolidate work (`search_contacts` over `list_contacts`, `schedule_event`) over thin API wrappers; give each tool a distinct purpose; namespace by service and resource (`asana_search`) ([[2025-09-11 Writing Effective Tools for Agents]]).
- Return high-signal context (names over UUIDs); offer a `response_format` enum (concise used about a third of the tokens in Anthropic's Slack example); paginate, filter and truncate; Claude Code caps tool responses at 25,000 tokens by default; error messages give actionable guidance, not opaque codes ([[2025-09-11 Writing Effective Tools for Agents]]).
- Write descriptions as for a new hire; small description refinements gave Claude Sonnet 3.5 state-of-the-art on SWE-bench Verified ([[2025-09-11 Writing Effective Tools for Agents]]).
- The agent-computer interface (ACI) deserves as much effort as human-computer interfaces: docstrings for a junior developer, many test inputs, "poka-yoke" design; requiring absolute file paths removed a class of SWE-bench mistakes ([[2024-12-19 Building Effective Agents]]).

### Layer 2: the tool set

- Keep the starting set small: OpenAI says "Aim for fewer than 20 functions available at the start of a turn." ([[2026-11-30 Tool Engineering Research]]).
- Defer the rest with [[Tool Search]] above about 10K tokens of definitions, 10+ tools or several MCP servers; use namespaces for similar tools from different systems; retrieve tools per query; remove tools (Vercel removed 80% of its agent's tools; [[Manus]] refactored its harness five times in six months, both reported by [[Philipp Schmid]]) ([[2026-11-30 Tool Engineering Research]]).
- Token cost: a five-server MCP setup (58 tools) used about 55K tokens before the conversation started; Jira alone about 17K ([[2026-11-30 Tool Engineering Research]]).
- Bloated tool sets with ambiguous decision points are a common failure; good tools are token-efficient, self-contained, robust to error and have minimal overlap ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- RAG over tool descriptions fetches only relevant tools; papers report a 3-fold gain in tool selection accuracy ([[2025-07-02 LangChain Context Engineering for Agents]]).
- [[Code Mode]] lets the model write code that calls tools, so data is filtered in a sandbox before it reaches the model ([[2026-11-30 Tool Engineering Research]]).
- Tools, bash or code generation: [[Thariq Shihipar]]'s slide rates tools "Highly structured, highly reliable" but "High context usage, not composable"; bash "Composable, static scripts, low context usage" but slower to discover; code generation "Highly composable, dynamic scripts" but needing linting and "careful API design". Keep tools for atomic actions that need control or approval (write a file, send an email, irreversible changes) ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Bash Is All You Need]].
- Fit the tools to the training: [[Codex]] edits files with `apply_patch` because models since GPT-5 were trained on it, and ships ripgrep because the model reaches for it in the shell ([[Dominik Kundel]]) ([[2026-08-10 How Codex Works]]).
- An agent with 50 or 100 tools "gets a little bit confused", and there is no discoverability; a CLI with `--help` trades context for discovery latency ([[2026-01-05 Claude Agent SDK Workshop]]).
- Tools are not neutral add-ons, and they exist "to overcome ceilings" (Benjamin Clavié, [[Mixedbread]], World's Fair 2026): a tool decides whether a task is cheap enough to scale, so build a better one when performance hits a ceiling, not before. His example: with GPT-5 on BrowseComp-Plus, an untuned BM25 needed 25.1 searches per question for 59.8%, a hybrid tool 8.6 for 90.2% (vendor-run). Co-design tools with the agent: models reach for grep-style queries from their training data, so the harness and the model must know that grep, BM25 and semantic search are separate primitives ([[2026-09-16 Design Agents as Knowledge Agents]]).
- Extensible primitives over integrations: [[Grok Bot]] uses one subscriptions framework and one tool (`subscribe(trigger)`, then `wake(event)`) for email, Slack mentions, PR reviews, PagerDuty alerts and schedules, with permissions, routing, dedupe and noise filtering inside. [[Jediah Katz]]: primitives let you add features "without making things more complicated for the agent" and remove them without a complicated refactor ([[2026-10-19 Is the Agent Harness Dead]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-27-54.jpg]]

### Layer 3: transport and security

- [[Model Context Protocol]] is the transport standard; its security risks include [[Tool Poisoning]], malicious skills and mixing tools from many sources into a [[Lethal Trifecta]] ([[2026-11-30 Tool Engineering Research]]).
- The harness decides which tools exist, what they can touch and whether a call needs approval; tool poisoning is stopped at the harness, not in the description ([[2026-11-30 Harness Engineering Research]]).

### Process: evaluate and improve tools

- Prototype, then evaluate with realistic tasks that may need dozens of tool calls; track runtime, number of calls, tokens and tool errors; read transcripts; paste them into Claude Code to refactor tools; keep held-out test sets ([[2025-09-11 Writing Effective Tools for Agents]]).
- A tool-testing agent that rewrote a flawed MCP tool description cut later agents' task time by 40% ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- Benchmarks: the Berkeley Function Calling Leaderboard (BFCL) V4 weights agentic tasks 40% and multi-turn 30%; Epoch AI rates BFCL v4 "Flawed". Almost all token-saving numbers are vendors measuring their own features ([[2026-11-30 Tool Engineering Research]]).

## Examples

- Deck before/after: `get_data(query: string)` "Gets data." leaves the model unsure of the query format, so it gets nothing and stops; `get_order_status(order_id: "ORD-1234")` "Gives the status, ETA and carrier of one order. Use this tool when the customer asks about the location of an order." is selected and used correctly ([[2026-11-03 AI Engineering Disciplines Deck]]).
- poteto wraps mechanical steps in a CLI (glue around Playwright and the Chrome DevTools Protocol), so the skill stays a thin wrapper that every agent reuses ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Claude needlessly appended "2025" to web search queries until the tool description was improved ([[2025-09-11 Writing Effective Tools for Agents]]).
- [[Tejas Kumar]] lists the tool registry first among a harness's parts. His demo tools follow the OpenAI SDK shape (name, description, parameters, `execute`) over a small `BrowserSession` class that calls Playwright directly rather than through Playwright MCP ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Amazon teams adopting [[Frontier Development]] improved existing tools' error messages "so that the model knew what was going on when it failed", built new tools and MCP servers, and some moved from Python or JavaScript to TypeScript or Rust for compiler errors the model can act on ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Tool-set reduction measured: [[Philipp Schmid]] went from a ReAct agent with 10+ tools, 6 MCP servers and 47k tokens of tool definitions (October 2025) to one bash tool plus `view_media` (August 2026). With structured tools Gemini 4 Carbon made one edit per turn (47 model calls, 4.2M tokens on a DeepSWE task); with bash it wrote one script (18 calls, 1.7M tokens) ([[2026-12-07 I Deleted 90 Percent of My Harness]]). See [[Bash Is All You Need]].

- Three generations of tool definition ([[Philipp Schmid]], July 2026): hand-written JSON schemas, then schemas generated from function signatures and docstrings by a framework ([[Google ADK]]), then no definitions, only a CLI named in `AGENTS.md` and general tools in a sandbox ([[2026-09-14 Agents Without Code]]).
- Minimal registry ([[Tejas Kumar]], November 2026): a tool is name, description, input schema and an `execute` function in one array; the harness looks the model's chosen name up with `tools.find` and throws if none matches. "The model never touches the disk. It asks; your code decides." Every `tool_use` gets exactly one `tool_result`, and errors go back as results "so the model can recover from an error it can see"; a refused permission returns "The person said no. Ask them what to do instead.", and an oversized result is cut with "[cut: N more characters. Ask for a smaller part.]", which he calls agent experience ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Same registry, new domain: replacing the coding tools with browser tools (`workspace`, `navigate`, `read_text`, `extract`, `act`) turned his coding harness into a browser agent with the rest unchanged; "the tool registry is always going to be unique to you", so it is the part he says to build rather than buy ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Adding a tool is not enough (Xander Song, [[Arize AI]], October 2026): agents paginated through REST and GraphQL to answer aggregate questions; a new read-only SQL tool left them unsure which of three APIs to use until one prompt line said aggregates are "one analytics SQL statement (executeSql); reach for GraphQL only for what SQL cannot express". A [[Harbor]] job before and after showed SQL recall up to .98 and tool calls down with correctness unchanged (vendor-reported) ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]).

## Related Ideas

- [[Prompt Engineering]] and [[Context Engineering]]: a tool or skill description is a small prompt; tool definitions and outputs are often the biggest context cost ([[2026-11-30 Tool Engineering Research]]).
- [[Agent Skills]]: a skill description decides whether the model loads the skill, the same job a tool description does ([[2026-11-30 Tool Engineering Research]]).
- [[Harness Engineering]] and [[Agent Sandboxing]]: code mode needs a secure sandbox, resource limits and monitoring ([[2026-11-30 Tool Engineering Research]]).
- Inference: [[Build the Lever]] and [[Deterministic Agent Guardrails]] cover the choice to script a mechanical step as a tool instead of leaving it to the model.
- [[Bash Is All You Need]]: Anthropic's opinion that a general bash tool replaces many bespoke tools ([[2026-01-05 Claude Agent SDK Workshop]]).

## Open Questions

- Deck vs notes: the deck says "A skill is a set of tools with instructions." The Agent Skills specification describes a folder with a `SKILL.md` instruction file plus optional scripts and resources; a skill need not contain tools ([[2026-11-30 Tool Engineering Research]]).
- Deck vs notes: the deck covers only the single tool contract; tool-set size and loading, code mode and MCP security are absent ([[2026-11-30 Tool Engineering Research]]).
- Examples in tool definitions: Anthropic reports a gain (72% to 90%); OpenAI warns examples can hurt reasoning models. Unresolved; test per model ([[2026-11-30 Tool Engineering Research]]).
- Fit the tools to the training, or train past it? [[Codex]] ships ripgrep because the model reaches for it ([[2026-08-10 How Codex Works]]); Clavié says that same reflex makes agents write grep queries where semantic search over PDFs is needed, and wants models trained on every search primitive ([[2026-09-16 Design Agents as Knowledge Agents]]).
- MCP vs CLI vs skills: critics say MCP wastes context and models already know CLIs; defenders say MCP still wins for remote access, enterprise auth and audit. See [[Model Context Protocol]] ([[2026-11-30 Tool Engineering Research]]).
