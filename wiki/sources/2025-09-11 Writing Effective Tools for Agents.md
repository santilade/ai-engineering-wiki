---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]"]
related: ["[[Anthropic]]", "[[Tool Engineering]]", "[[Model Context Protocol]]", "[[Claude Code]]", "[[Evaluation Engineering]]", "[[Loop Engineering]]", "[[Prototyping]]", "[[Agent Benchmarks]]", "[[Structured Outputs]]", "[[Error Analysis]]", "[[Token Efficiency]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-design, mcp, evals]
---

Anthropic engineering post (Ken Aizawa, 2025-09-11) on building tools for agents: prototype, evaluate with agents, let Claude Code improve the tools from transcripts, and follow principles on tool choice, namespacing, response content, token efficiency and descriptions ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

## Key Points

### Tools as a new kind of software
- [[Model Context Protocol|MCP]] can give agents potentially hundreds of tools ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Traditional software is a contract between deterministic systems; tools are a contract between deterministic systems and non-deterministic agents, which may call the tool, answer from general knowledge, ask a question, hallucinate or misuse it ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- So design tools and MCP servers for agents, not like functions and APIs for developers; agent-ergonomic tools also tend to be intuitive for humans ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

### Process: prototype, evaluate, improve
- Prototype: give [[Claude Code]] the docs of the libraries the tools rely on (for example `llms.txt`), wrap tools in a local MCP server or Desktop extension, test them yourself, collect user feedback ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Eval tasks ([[Evaluation Engineering|Agent Evaluation]]): grounded in real uses and realistic data, not simple sandboxes; strong tasks may need dozens of tool calls; each prompt pairs with a verifiable response; avoid verifiers that reject correct answers over formatting; expected tool calls may be listed without overfitting to one strategy ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Run evals programmatically with simple agentic loops ([[Loop Engineering|Agent Loop]]): while-loops alternating LLM API calls and tool calls, one per task; ask for reasoning and feedback blocks before tool calls, or use interleaved thinking ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Metrics beyond accuracy: runtime per call and task, number of tool calls, token use, tool errors; tool-call tracking shows common workflows and chances to consolidate ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Read reasoning, feedback and raw transcripts; what agents omit can matter more than what they say; many redundant calls suggest resizing pagination or token limits; many invalid-parameter errors suggest clearer descriptions; example: Claude needlessly appended "2025" to web search queries until the description was improved ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Agents improve the tools: paste concatenated eval transcripts into Claude Code to refactor tools and keep descriptions consistent; most of the post's advice came from this; held-out test sets guarded against overfitting and showed gains beyond "expert" implementations ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

### Principles ([[Tool Engineering|Agent Tool Design]])
- More tools do not always help; a common error is tools that only wrap API endpoints; prefer targeted tools (`search_contacts` over `list_contacts`, `search_logs` over `read_logs`) and tools that consolidate multi-step operations (`schedule_event`, `get_customer_context`) ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Each tool needs a clear, distinct purpose; too many or overlapping tools distract agents ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Namespace by service and resource (`asana_search`, `asana_projects_search`); prefix vs suffix naming had non-trivial, model-dependent effects, so choose by your own evals ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Return high-signal context: `name`, `image_url`, `file_type` over `uuid`, `256px_image_url`, `mime_type`; resolving UUIDs to meaningful language or a 0-indexed scheme significantly improved retrieval precision by reducing hallucinations ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- A `response_format` enum ("concise"/"detailed") lets the agent pick verbosity; in the Slack example concise used about a third of the tokens; XML/JSON/Markdown structure also affects performance ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Token efficiency: pagination, range selection, filtering, truncation with sensible defaults; Claude Code limits tool responses to 25,000 tokens by default; truncation and error messages should give specific, actionable guidance, not opaque codes or tracebacks ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Prompt-engineer descriptions as for a new hire: make implicit context explicit, enforce inputs/outputs with strict data models, name parameters unambiguously (`user_id`, not `user`) ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- Small description refinements gave Claude Sonnet 3.5 state-of-the-art on SWE-bench Verified ([[raw/software-factories/web/anthropic-writing-effective-tools]]).
- MCP tool annotations disclose which tools need open-world access or make destructive changes ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

## Entities

- [[Anthropic]], [[Claude Code]], [[Model Context Protocol]] ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

## Concepts

- [[Tool Engineering|Agent Tool Design]], [[Evaluation Engineering|Agent Evaluation]], [[Loop Engineering|Agent Loop]] ([[raw/software-factories/web/anthropic-writing-effective-tools]]).

## Notable Quotes

- "Tools are a new kind of software which reflects a contract between deterministic systems and non-deterministic agents." ([[raw/software-factories/web/anthropic-writing-effective-tools]])
- "what agents omit in their feedback and responses can often be more important than what they include." ([[raw/software-factories/web/anthropic-writing-effective-tools]])
- "More tools don’t always lead to better outcomes." ([[raw/software-factories/web/anthropic-writing-effective-tools]])
