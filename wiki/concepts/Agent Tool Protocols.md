---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]", "[[raw/tools/ai-engineer/2026-04-25-mcp-mega-context-problem-matt-carey]]", "[[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]", "[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]", "[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]", "[[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]", "[[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]", "[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]", "[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]", "[[raw/tools/ai-engineer/2026-07-08-building-an-acp-compatible-agent-live-bennet-fenner-zed]]", "[[raw/tools/ai-engineer/2026-11-30-scaling-enterprise-ai-platform-challenges-beyond-mcp-utkarsh]]", "[[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]", "[[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]", "[[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]"]
related: ["[[Model Context Protocol]]", "[[MCP Apps]]", "[[A2A Protocol]]", "[[Agent Skills]]", "[[Tool Engineering]]", "[[Tool Search]]", "[[Code Mode]]", "[[Computer Use]]", "[[Model Gateway]]", "[[Tool Poisoning]]", "[[Agentic AI Foundation]]", "[[Codex App Server]]", "[[2026-04-19 The Future of MCP]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-09-09 LinkedIn Playbooks 500 Skills Zero Fine-Tuning]]", "[[2026-04-25 MCP Mega Context Problem]]", "[[Cloudflare]]", "[[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]", "[[2026-04-27 Gateways Are All You Need]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[MCP Tasks]]", "[[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]", "[[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[FastMCP]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]", "[[Agent Client Protocol]]", "[[goose]]", "[[2026-07-08 Building an ACP-Compatible Agent Live]]", "[[Zed]]", "[[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]", "[[2026-10-09 Designing CLIs for Agents Not Humans]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[2026-04-28 Cross-App Access for MCP]]", "[[Cross-App Access]]", "[[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [tools, hub, mcp, agent-standards, tool-engineering]
aliases: [Tool Protocols, Agent Protocols, Agent Connectivity, Connectivity Stack, Agent Connectivity Stack]
---

Agent tool protocols are the hub of the wiki's `tools` line: the standards and patterns by which an agent reaches tools, data, other agents and users. The [[Model Context Protocol]] connects agents to tools and context, the [[A2A Protocol]] connects agents to each other, [[Agent Skills]] package the know-how for using them, and [[MCP Apps]] let a server ship a user interface with its tools. The sources agree that no single mechanism is enough: each layer solves a different part of connectivity ([[2026-04-19 The Future of MCP]]) ([[2026-11-30 Tool Engineering Research]]).

## Explanation

### The connectivity stack

- David Soria Parra ([[Anthropic]], April 2026) names three layers an agent needs in 2026 and says "the best agents use every available method" ([[2026-04-19 The Future of MCP]]):
  - [[Agent Skills|Skills]] for domain knowledge in a reusable file (needs a sandbox).
  - CLIs and [[Computer Use|computer use]] for local agents that can assume a sandbox and code execution; CLIs already in pre-training (git, GitHub) work best.
  - [[Model Context Protocol|MCP]] when you need rich semantics, UI, long-running tasks, resources, platform independence, or authorization and governance.
- The research notes' three layers of tool work are the single tool contract, the tool set and how it loads, and the transport standard and its security; most 2025-2026 change happened in the last two ([[2026-11-30 Tool Engineering Research]]). The single contract belongs to [[Tool Engineering]].

### Protocols

- [[Model Context Protocol]]: agent to tools, resources and prompts; the extension mechanism adds [[MCP Apps]] (UI), Tasks (asynchronous calls) and, planned for 2026, skills over MCP ([[2026-04-19 The Future of MCP]]).
- [[A2A Protocol]]: agent to agent, a sibling project under the [[Agentic AI Foundation]] ([[2026-11-30 Orchestration Engineering Research]]).
- [[Agent Client Protocol]] (ACP): client software to harness, the other direction from MCP; JSON-RPC sessions, tool-call notifications and permission requests, from [[Zed]] and JetBrains (minimal agent: four methods plus streamed session updates, [[2026-07-08 Building an ACP-Compatible Agent Live]]), with an HTTP and WebSocket transport from the [[goose]] team ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]); "a more generic protocol" than the [[Codex App Server]] ([[2026-10-09 Building on the Codex Harness]]).
- [[MCP Tasks]]: long-running, durable tool calls with a handle, a lifecycle and `input_required` pauses; an extension since the stateless 2026 spec ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).

### Loading and calling tools

- Context cost is the client's job: defer tool schemas with [[Tool Search]] and let the model compose calls in code with [[Code Mode]] (programmatic tool calling) ([[2026-04-19 The Future of MCP]]).
- Central control of tool traffic goes through an MCP gateway ([[Model Gateway]]); the main protocol-level risk is [[Tool Poisoning]] ([[2026-11-30 Tool Engineering Research]]).
- Anthropic's forward deployed engineers recommend an MCP gateway as the enterprise "root of trust" so any team can ship servers that focus on business logic, and so agents can be separated from where the data lives ([[2026-04-27 Gateways Are All You Need]]).
- Beyond the protocol (Netflix, November 2026): once every system has an MCP server, the hard problems are data ownership, ambiguous metrics and routing between overlapping connectors, settled by evals in CI and "three judges" (owners, evidence, intuition) ([[2026-11-30 Scaling Enterprise AI Platform Challenges Beyond MCP]]).
- MCP and CLI side by side (Airbyte, June 2026): both generated from OpenAPI specs over one platform; MCP for non-technical users in ChatGPT or Claude, the CLI plus a skill for coding agents ([[2026-10-09 Designing CLIs for Agents Not Humans]]).
- The [[Agentic Web]] (Liad Yosef, ora, June 2026): assistants as the entry point, sites nearly headless behind MCP and APIs, [[MCP Apps]] for the last mile, and a missing discovery layer (AI catalog files, Agentic Resource Discovery) ([[2026-09-16 Rebuilding the Web for Agents]]).
- Enterprise auth for MCP: [[Cross-App Access]] (XAA) replaces per-server consent screens with one SSO login brokered by the IdP ([[2026-04-28 Cross-App Access for MCP]]).
- Rendering third-party UI in a chat: the [[MCP Apps]] double iframe and its CSP metadata ([[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]).

## Examples

- Claude Code before and after progressive discovery: 56,000+ tokens of tool schemas every turn, then about 9,000 ([[2026-04-19 The Future of MCP]]).
- An Excalidraw MCP App drawing inside Claude, portable to ChatGPT, VS Code and Cursor ([[2026-04-19 The Future of MCP]]).
- LinkedIn serves 1,300+ tools and 600+ playbooks through one internal MCP server behind three meta-tools (search, get_schema, execute) (vendor-reported) ([[2026-09-09 LinkedIn Playbooks 500 Skills Zero Fine-Tuning]]).
- Cloudflare's path through the three discovery options (CLI, tool search, code mode): from 16 per-product servers to one code-mode server over its whole API (vendor-reported) ([[2026-04-25 MCP Mega Context Problem]]).
- Chrome DevTools for agents serves the same functions as an MCP server, a CLI (for piping) and skills, and measures each with tokens per successful outcome ([[2026-06-05 Building Agent Interfaces Chrome DevTools MCP]]).
- Indeed's MCP App splits a data tool from a render tool so the model can explore many results and show a few ([[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]).
- Reducto deleted its one-tool-per-endpoint MCP server and rebuilt it around workflow-shaped tools, a state snapshot and visible uncertainty ([[2026-10-08 Why We Deleted Our MCP Server and Rebuilt It]]).
- FastMCP's creator asks server authors to treat an MCP server as a product for agents: curate, flatten, document, budget tokens ([[2026-01-12 Your MCP Server Is Bad]]).
- Four movable pieces (goose team, July 2026): with remote transports for ACP, MCP and model APIs, client, harness, tools and model can each run on a different machine ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Related Ideas

- [[Tool Engineering]] (designing each tool), [[Agent Skills]], [[Computer Use]], [[Structured Outputs]].

## Open Questions

- MCP vs CLI vs skills: the sources so far argue "it depends" rather than measure; see [[Model Context Protocol#Open Questions]].
