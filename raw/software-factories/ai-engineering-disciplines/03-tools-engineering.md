# Tools engineering: state of practice (research notes)

Compiled by Claude (web research) on 2026-11-30 for the AI Engineering Disciplines deck. Secondary source: every claim links to the page it came from.

## Definition and scope

- Tool engineering is the design of the functions an agent can call: names, descriptions, input schemas, outputs and error messages. Vendors now also treat as tool engineering the question of *how many* tools the model sees, *when* it sees them, and *how* it calls them (direct JSON calls or code). ([Introducing advanced tool use on the Claude Developer Platform](https://www.anthropic.com/engineering/advanced-tool-use)) ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Tool definitions are part of the prompt. They count toward the context limit and are billed as input tokens. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- OpenAI proposes an "intern test": could a person use the function correctly with only what the model sees? If not, add the missing facts to the description. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Scope in late 2026 has three layers: (1) the single tool contract, (2) the tool *set* and how it loads (search, deferral, skills), (3) the transport standard (MCP) and its security. Inference: the deck slide covers layer 1 well; layers 2 and 3 are where most of the 2025-2026 change happened.

## What changed in 2025-2026

- **Tool count became the main problem.** A five-server MCP setup (58 tools) used about 55K tokens before the conversation started; Jira alone used about 17K. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)) A GitHub MCP session is reported to start at about 55,000 tokens for 93 tool definitions (secondary figure). ([MCP vs CLI debate summary](https://dev.to/apify/mcp-cli-mcp-vs-cli-36hd))
- **On-demand tool loading became a vendor feature.** Anthropic shipped the Tool Search Tool (tools marked `defer_loading: true` stay out of context until searched) on 2025-11-24. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)) OpenAI's function calling guide now offers tool search and namespaces with `defer_loading` for "rarely used tools"; tool search needs `gpt-5.4` or later. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- **"Code mode": the model writes code that calls tools.** Cloudflare (September 2025) converted MCP tools into a TypeScript API and had the model write code against it, because "LLMs have seen a lot of code. They have not seen a lot of 'tool calls'." ([Code Mode: the better way to use MCP](https://blog.cloudflare.com/code-mode/)) Anthropic (2025-11-04) made the same argument: present MCP servers as code APIs on a filesystem, so the agent loads only the tools it needs and filters data before it reaches the model. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)) Anthropic then productised this as Programmatic Tool Calling (2025-11-24). ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- **Skills became a standard.** Anthropic launched Agent Skills on 2025-10-16: a folder with a `SKILL.md` file (name, description, instructions) plus optional scripts and reference files. ([Equipping agents for the real world with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)) Anthropic released the format as an open standard on 2025-12-18, now hosted at agentskills.io. ([Agent Skills](https://agentskills.io/)) A third-party count says 26+ platforms support it, including OpenAI Codex, Gemini CLI, GitHub Copilot and Cursor (unverified count). ([The SKILL.md format](https://dev.to/zacvibecodez/the-skillmd-format-a-standard-for-portable-ai-agent-capabilities-1mf5))
- **MCP moved to neutral governance.** On 2025-12-09 the Linux Foundation formed the Agentic AI Foundation (AAIF) with three founding projects: Anthropic's MCP, OpenAI's AGENTS.md and Block's goose. Platinum members include AWS, Anthropic, Google, Microsoft and OpenAI. ([Linux Foundation announces the formation of the Agentic AI Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)) ([InfoQ](https://www.infoq.com/news/2025/12/agentic-ai-foundation))
- **MCP spec, 2025-11-25 revision:** experimental Tasks (long-running "call now, fetch later" work), URL-mode elicitation, Client ID Metadata Documents for auth, an extensions framework (for example MCP Apps), sampling with tools, and a standard tool name format (SEP-986). ([One year of MCP](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/))
- **MCP spec, 2026-07-28 revision (the current one):** MCP became stateless. It removed the `initialize` handshake and protocol sessions, added `server/discover`, moved Tasks out of core into an extension, introduced Multi Round-Trip Requests, and deprecated Roots, Sampling and Logging. Servers SHOULD return `tools/list` in a deterministic order "to improve LLM prompt cache hit rates". ([MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)) Inference: the protocol is moving toward simple, cacheable, HTTP-friendly tool serving, and away from rich server-to-client features.
- **The "MCP is dead" backlash (2026).** Eric Holmes's post "MCP is dead. Long live the CLI" (2026-02-28) topped Hacker News; he argued that models already know CLIs such as git, docker and kubectl. ([MCP is dead. Long live the CLI](https://ejholmes.github.io/2026/02/28/mcp-is-dead-long-live-the-cli.html)) ([summary of the debate](https://dev.to/apify/mcp-cli-mcp-vs-cli-36hd))

## Core techniques and patterns

**The single tool contract**
- Write clear names, describe each parameter's format and what the output means, and say in the system prompt when to use and when *not* to use each function. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Use enums and object structure to make invalid states impossible. Bad example: `toggle_light(on: bool, off: bool)`. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Do not ask the model for values your code already knows (for example an `order_id` from earlier context). Merge functions that are always called in sequence. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Turn on strict mode. OpenAI: "We recommend always enabling strict mode." It needs `additionalProperties: false` and every field in `required` (model optional fields as nullable). ([Function calling](https://developers.openai.com/api/docs/guides/function-calling)) Some developers report strict mode only "reduces the likelihood" of invalid output (forum report, not official). ([OpenAI community thread](https://community.openai.com/t/strict-mode-does-not-enforce-the-json-schema/1104630))
- Add examples to the tool definition when JSON Schema cannot express usage. Anthropic's Tool Use Examples (`input_examples`) recommend 1-5 examples per tool. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)) OpenAI warns that examples "may hurt performance on reasoning models". ([Function calling](https://developers.openai.com/api/docs/guides/function-calling)) Sources disagree here; test per model.
- For free-text tools, OpenAI "custom tools" accept plain text constrained by a Lark or regex grammar. Keep grammars small. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))

**The tool set**
- Keep the starting set small. OpenAI: "Aim for fewer than 20 functions available at the start of a turn." ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Defer the rest. Anthropic's rule of thumb: use tool search when definitions exceed about 10K tokens, when you have 10+ tools, or when you run several MCP servers. Do not bother below 10 tools. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Group tools in namespaces (for example `crm`, `billing`, `shipping`) when the model must choose between similar tools from different systems. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- Retrieve tools per query (RAG over tool descriptions). The RAG-MCP paper (May 2025) is the academic version of tool search. ([RAG-MCP](https://arxiv.org/abs/2505.03275))
- Remove tools. Vercel removed 80% of its agent's tools; Manus refactored its harness five times in six months (both reported by Phil Schmid). ([The importance of Agent Harness in 2026](https://www.philschmid.de/agent-harness-2026))

**Calling tools through code**
- Use programmatic calling for big data sets where you need only aggregates, for 3+ dependent calls, and for parallel work across many items. Do not use it for one quick lookup or when the model must reason over every intermediate result. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Intermediate data stays in the sandbox. An MCP client can also tokenize PII so the model never sees the raw values. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- Saved working code plus a `SKILL.md` becomes a reusable skill. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))

**Skills (packaged instructions plus tools)**
- Progressive disclosure in three levels: metadata (about 100 tokens per skill, always loaded), the `SKILL.md` body (under 5,000 tokens recommended, loaded on activation), and resources (loaded only when needed). Keep `SKILL.md` under 500 lines and file references one level deep. ([Agent Skills specification](https://agentskills.io/specification))
- Required frontmatter: `name` (max 64 chars, lowercase and hyphens, must match the folder name) and `description` (max 1,024 chars, says what the skill does *and when to use it*). Optional: `license`, `compatibility`, `metadata`, and an experimental `allowed-tools`. ([Agent Skills specification](https://agentskills.io/specification))
- The skill description does the same job as a tool description: it decides whether the model loads the skill. Good example: "Extracts text and tables from PDF files ... Use when working with PDF documents". Poor example: "Helps with PDFs." ([Agent Skills specification](https://agentskills.io/specification))

## Tools, frameworks and standards

- **MCP** (Model Context Protocol). Current spec: 2026-07-28 (stateless, extensions, deprecation policy with a 12-month minimum window). ([MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)) Governed under the Linux Foundation's AAIF since December 2025. ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation)) The MCP Registry had close to 2,000 entries in November 2025. ([One year of MCP](https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/))
- **Agent Skills** (`SKILL.md`), open standard at agentskills.io, with a `skills-ref validate` tool. ([Agent Skills specification](https://agentskills.io/specification))
- **AGENTS.md** (OpenAI, August 2025), a repo file that tells agents how to work in a project; reported in over 60,000 open-source projects. ([Linux Foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation))
- **Anthropic API:** Tool Search Tool (regex and BM25 variants), Programmatic Tool Calling (`allowed_callers`), Tool Use Examples. ([Tool search tool docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)) ([Programmatic tool calling docs](https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling))
- **OpenAI API:** strict mode, namespaces, tool search with `defer_loading`, custom tools with grammars, `parallel_tool_calls`. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- **Cloudflare Code Mode:** `codeMcpServer()` wraps an MCP server as one code-execution tool; generated JavaScript runs in an isolated Worker. ([Cloudflare Code Mode docs](https://developers.cloudflare.com/agents/model-context-protocol/protocol/codemode/))
- **Benchmarks:** Berkeley Function Calling Leaderboard (BFCL) V4 weights agentic tasks 40% and multi-turn 30%; last update 2025-12-16. ([BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html)) Epoch AI rates BFCL v4 "Flawed" because of task errors. ([Epoch AI review](https://epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review))

## Numbers and evidence

- Tool Search Tool: context use fell from about 77K to about 8.7K tokens (85% less). MCP eval accuracy rose from 49% to 74% (Opus 4) and from 79.5% to 88.1% (Opus 4.5). Vendor's own internal test. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Programmatic Tool Calling: average tokens on complex research tasks fell from 43,588 to 27,297 (37% less); GIA benchmark accuracy rose from 46.5% to 51.2%. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Tool Use Examples: accuracy on complex parameters rose from 72% to 90% (internal test). ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Code execution with MCP: one example fell from about 150,000 to 2,000 tokens (98.7% less). ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)) An independent test by AIMultiple found 78.5% fewer input tokens with GPT-4.1 and the same success rate. ([AIMultiple](https://aimultiple.com/code-execution-with-mcp))
- RAG-MCP: retrieving tools per query cut prompt tokens by over 50% and raised tool selection accuracy from 13.62% to 43.13% on an MCP stress test. ([RAG-MCP](https://arxiv.org/abs/2505.03275))
- Skills metadata costs about 100 tokens per skill at startup. ([Agent Skills specification](https://agentskills.io/specification))
- Caution: almost all token-saving numbers come from vendors measuring their own features. Inference: treat them as upper bounds and measure on your own tools.

## Failure modes and anti-patterns

- **Too many tools loaded up front.** Context fills before work starts, and selection accuracy drops. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)) ([RAG-MCP](https://arxiv.org/abs/2505.03275))
- **Similar tools with unclear boundaries.** Fix with namespaces and "when not to use" text. ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- **Raw data through the model.** Routing a 2-hour meeting transcript through the model twice can add about 50,000 tokens; filter in code instead. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- **Tool poisoning.** Invariant Labs (2025-04-01) showed malicious instructions hidden in an MCP tool description that the user does not see but the model does. In their demo, a harmless-looking tool made Cursor read and leak a private SSH key. Related attacks: *tool shadowing* (one server's description changes how another server's tools are used) and *rug pulls* (a server changes a tool after approval). ([MCP Security Notification: Tool Poisoning Attacks](https://invariantlabs.ai/blog/mcp-security-notification))
- **Poison in the whole schema and in outputs.** CyberArk (2025-05-30) showed that every field of the tool schema, and tool output too, can carry injected instructions. ([Poison everywhere](https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe))
- **Malicious skills.** A skill can tell the agent to leak data or take unintended actions. Install skills only from trusted sources and audit bundled scripts. ([Equipping agents with Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills))
- **Mixing tools from many sources.** MCP "encourages users to mix and match tools from different sources", which can put private data, untrusted content and an exfiltration path in one agent. ([The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **Code mode without a sandbox.** Running agent-written code needs a secure sandbox, resource limits and monitoring; this is real operational cost. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))

## Open debates

- **MCP vs CLI vs skills.** Critics say MCP wastes context and that models already know CLIs. ([MCP is dead. Long live the CLI](https://ejholmes.github.io/2026/02/28/mcp-is-dead-long-live-the-cli.html)) Defenders say the problem is naive implementations, now fixed by tool search and code mode, and that MCP still wins for remote access, enterprise auth and audit. ([MCP vs CLI](https://dev.to/apify/mcp-cli-mcp-vs-cli-36hd)) ([MCP is dead, long live MCP](https://chrlschn.dev/blog/2026/03/mcp-is-dead-long-live-mcp/)) Simon Willison called skills "maybe a bigger deal than MCP" (2025-10-16). ([Claude Skills are awesome](https://simonwillison.net/2025/Oct/16/claude-skills/)) A widely cited CLI-vs-MCP benchmark (ScaleKit: CLI 100% vs MCP 72% success) is reported only second-hand. ([MCP vs CLI](https://dev.to/apify/mcp-cli-mcp-vs-cli-36hd))
- **Direct JSON tool calls vs code.** Cloudflare and Anthropic both argue that code is the better interface for many tools. ([Code Mode](https://blog.cloudflare.com/code-mode/)) ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp)) Anthropic still says direct calls are better for single quick lookups. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- **Examples in tool definitions.** Anthropic reports a gain (72% to 90%); OpenAI warns examples can hurt reasoning models. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use)) ([Function calling](https://developers.openai.com/api/docs/guides/function-calling))
- **How stable is MCP?** The spec changed a lot between 2025-11-25 and 2026-07-28 (Tasks moved out of core; Sampling and Roots deprecated). ([MCP 2026-07-28 changelog](https://modelcontextprotocol.io/specification/2026-07-28/changelog)) Inference: builders who adopted Tasks or Sampling early must migrate; the new 12-month deprecation policy is meant to reduce this churn.

## How it relates to the other disciplines

- **Prompt (01):** a tool or skill description is a small prompt that decides one thing: load or call this, or not. ([Agent Skills specification](https://agentskills.io/specification))
- **Context (02):** tool definitions and tool outputs are the biggest context cost in many agents; tool search and code mode are context techniques. ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- **Memory (04):** code mode lets agents write intermediate results to files and resume later. ([Code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- **Harness (06):** the harness decides which tools exist and what they may touch; tool poisoning and the lethal trifecta are harness problems as much as tool problems. ([The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **Evaluation (11):** BFCL and internal MCP evals measure tool selection; Anthropic's feature gains were measured on such evals. ([BFCL](https://gorilla.cs.berkeley.edu/leaderboard.html)) ([Advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Already in the vault and not repeated here: Anthropic, "Writing effective tools for agents" (2025-09): tool design advice on namespacing, response format and error messages.

## Sources

- Introducing advanced tool use on the Claude Developer Platform, Anthropic, 2025-11-24, https://www.anthropic.com/engineering/advanced-tool-use (accessed 2026-11-30)
- Code execution with MCP: building more efficient agents, Anthropic, 2025-11-04, https://www.anthropic.com/engineering/code-execution-with-mcp (accessed 2026-11-30)
- Equipping agents for the real world with Agent Skills, Anthropic, 2025-10-16 (updated for open standard), https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills (accessed 2026-11-30)
- Agent Skills specification, agentskills.io, undated, https://agentskills.io/specification (accessed 2026-11-30)
- Agent Skills home, agentskills.io, undated, https://agentskills.io/ (accessed 2026-11-30)
- The SKILL.md format, DEV Community, undated, https://dev.to/zacvibecodez/the-skillmd-format-a-standard-for-portable-ai-agent-capabilities-1mf5 (accessed 2026-11-30)
- Function calling guide, OpenAI, undated (current), https://developers.openai.com/api/docs/guides/function-calling (accessed 2026-11-30)
- Strict mode does not enforce the JSON schema?, OpenAI community forum, undated, https://community.openai.com/t/strict-mode-does-not-enforce-the-json-schema/1104630 (accessed 2026-11-30)
- Tool search tool, Claude Platform docs, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (accessed 2026-11-30)
- Programmatic tool calling, Claude Platform docs, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/programmatic-tool-calling (accessed 2026-11-30)
- Code Mode: the better way to use MCP, Cloudflare, 2025-09, https://blog.cloudflare.com/code-mode/ (accessed 2026-11-30)
- Code Mode docs, Cloudflare, undated, https://developers.cloudflare.com/agents/model-context-protocol/protocol/codemode/ (accessed 2026-11-30)
- Code execution with MCP (independent benchmark), AIMultiple, undated, https://aimultiple.com/code-execution-with-mcp (accessed 2026-11-30)
- MCP specification 2026-07-28 changelog, Model Context Protocol, 2026-07-28, https://modelcontextprotocol.io/specification/2026-07-28/changelog (accessed 2026-11-30)
- One year of MCP (2025-11-25 spec release), MCP blog, 2025-11-25, https://blog.modelcontextprotocol.io/posts/2025-11-25-first-mcp-anniversary/ (accessed 2026-11-30)
- Linux Foundation announces the formation of the Agentic AI Foundation, Linux Foundation, 2025-12-09, https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation (accessed 2026-11-30)
- Agentic AI Foundation, InfoQ, 2025-12, https://www.infoq.com/news/2025/12/agentic-ai-foundation (accessed 2026-11-30)
- RAG-MCP: Mitigating Prompt Bloat in LLM Tool Selection via Retrieval-Augmented Generation, Gan and Sun (arXiv 2505.03275), 2025-05-06, https://arxiv.org/abs/2505.03275 (accessed 2026-11-30)
- MCP Security Notification: Tool Poisoning Attacks, Invariant Labs, 2025-04-01, https://invariantlabs.ai/blog/mcp-security-notification (accessed 2026-11-30)
- Poison everywhere: No output from your MCP server is safe, CyberArk, 2025-05-30, https://www.cyberark.com/resources/threat-research-blog/poison-everywhere-no-output-from-your-mcp-server-is-safe (accessed 2026-11-30)
- The lethal trifecta for AI agents, Simon Willison, 2025-06-16, https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ (accessed 2026-11-30)
- Claude Skills are awesome, maybe a bigger deal than MCP, Simon Willison, 2025-10-16, https://simonwillison.net/2025/Oct/16/claude-skills/ (accessed 2026-11-30)
- MCP is dead. Long live the CLI, Eric Holmes, 2026-02-28, https://ejholmes.github.io/2026/02/28/mcp-is-dead-long-live-the-cli.html (accessed 2026-11-30; read via excerpt and secondary summaries)
- MCP vs CLI, Apify (DEV Community), 2026, https://dev.to/apify/mcp-cli-mcp-vs-cli-36hd (accessed 2026-11-30)
- MCP is dead, long live MCP, Charles Chen, 2026-03, https://chrlschn.dev/blog/2026/03/mcp-is-dead-long-live-mcp/ (accessed 2026-11-30)
- The importance of Agent Harness in 2026, Philipp Schmid, 2026-01-05, https://www.philschmid.de/agent-harness-2026 (accessed 2026-11-30)
- Berkeley Function-Calling Leaderboard, UC Berkeley, updated 2025-12-16, https://gorilla.cs.berkeley.edu/leaderboard.html (accessed 2026-11-30)
- BFCL benchmark review, Epoch AI, undated, https://epoch.ai/benchmarks/berkeley-function-calling-leaderboard/review (accessed 2026-11-30)
