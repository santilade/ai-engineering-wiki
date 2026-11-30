# Writing effective tools for agents — with agents

- URL: https://www.anthropic.com/engineering/writing-tools-for-agents
- Author / org: Ken Aizawa, Anthropic (Engineering), with contributions from colleagues across Research, MCP, Product Engineering, Marketing, Design and Applied AI
- Published: 2025-09-11
- Fetched: 2026-11-29

## Key points
- MCP can give LLM agents potentially hundreds of tools; the post covers how to prototype tools, evaluate them with agents, and let agents like Claude Code improve them, then gives principles for high-quality tools.
- Traditional software is a contract between deterministic systems; tools are a contract between deterministic systems and non-deterministic agents, which may call a tool, answer from general knowledge, ask a clarifying question, hallucinate, or misuse the tool.
- So tools and MCP servers should be designed for agents, not written the way one writes functions and APIs for other developers. Tools that are ergonomic for agents also tend to be intuitive for humans.
- Prototype first: give Claude Code the docs for the libraries/SDKs the tools rely on (for example `llms.txt` files), wrap tools in a local MCP server or Desktop extension, test them yourself, and collect user feedback.
- Evaluation tasks should be grounded in real-world uses and realistic data, not simplistic sandboxes; strong tasks may need many tool calls (potentially dozens). Each prompt pairs with a verifiable response; avoid verifiers that reject correct answers over formatting. Expected tool calls may be listed, but avoid overfitting to one strategy.
- Run evaluations programmatically with simple agentic loops (while-loops alternating LLM API calls and tool calls), one loop per task. Ask agents to output reasoning and feedback blocks before tool calls, or use interleaved thinking.
- Collect metrics beyond accuracy: runtime per tool call and task, number of tool calls, token consumption, tool errors. Tool-call tracking reveals common workflows and chances to consolidate tools.
- Analyze results by reading agent reasoning, feedback and raw transcripts; what agents omit can matter more than what they say. Many redundant calls suggest resizing pagination or token limits; many invalid-parameter errors suggest clearer descriptions or examples. Example: Claude needlessly appended "2025" to web search queries, fixed by improving the tool description.
- Agents can improve the tools: paste concatenated eval transcripts into Claude Code to refactor tools and keep descriptions self-consistent. Most advice in the post came from this process. Held-out test sets guarded against overfitting and showed gains beyond "expert" tool implementations.
- Choosing tools: more tools do not always help. A common error is tools that only wrap existing API endpoints. Agents have limited context, so prefer targeted tools (`search_contacts` over `list_contacts`, `search_logs` over `read_logs`) and tools that consolidate multi-step operations (`schedule_event`, `get_customer_context`).
- Each tool needs a clear, distinct purpose; too many or overlapping tools distract agents.
- Namespacing by service and resource (for example `asana_search`, `asana_projects_search`) helps agents pick the right tool. Prefix vs suffix naming had non-trivial effects that vary by LLM, so choose by your own evals.
- Return high-signal context: prefer `name`, `image_url`, `file_type` over `uuid`, `256px_image_url`, `mime_type`. Resolving UUIDs to meaningful language (or a 0-indexed ID scheme) significantly improved Claude's retrieval precision by reducing hallucinations.
- A `response_format` enum ("concise"/"detailed") lets the agent choose verbosity; in the Slack example concise responses used about a third of the tokens. Response structure (XML, JSON, Markdown) also affects performance; choose by evaluation.
- Token efficiency: use pagination, range selection, filtering and/or truncation with sensible defaults. Claude Code limits tool responses to 25,000 tokens by default. Truncation messages and error responses should steer agents with specific, actionable guidance instead of opaque codes or tracebacks.
- Prompt-engineer tool descriptions as for a new hire: make implicit context explicit, describe inputs/outputs clearly and enforce them with strict data models, name parameters unambiguously (`user_id`, not `user`).
- Small description refinements can yield dramatic gains: Claude Sonnet 3.5 reached state-of-the-art SWE-bench Verified after precise tool-description refinements.
- For MCP servers, tool annotations help disclose which tools need open-world access or make destructive changes.
- Looking ahead: effective tools are intentionally and clearly defined, use agent context judiciously, combine in diverse workflows, and let agents solve real tasks intuitively; an evaluation-driven process keeps tools evolving with agents and protocols.

## Quotes
- "Tools are a new kind of software which reflects a contract between deterministic systems and non-deterministic agents."
- "instead of writing tools and MCP servers the way we’d write functions and APIs for other developers or systems, we need to design them for agents."
- "what agents omit in their feedback and responses can often be more important than what they include."
- "More tools don’t always lead to better outcomes."
- "Too many tools or overlapping tools can also distract agents from pursuing efficient strategies."
- "For Claude Code, we restrict tool responses to 25,000 tokens by default."
- "When writing tool descriptions and specs, think of how you would describe your tool to a new hire on your team."
- "Even small refinements to tool descriptions can yield dramatic improvements."
