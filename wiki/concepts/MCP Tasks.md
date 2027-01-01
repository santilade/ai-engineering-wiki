---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]", "[[raw/tools/ai-engineer/2026-09-09-acp-the-universal-remote-control-for-ai-agents-alex-hancock]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Durable Execution]]", "[[Human-in-the-Loop]]", "[[MCP Apps]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[2026-04-19 The Future of MCP]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[FastMCP]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, durable-execution, agent-standards]
aliases: [MCP Task, Async MCP Tools, Asynchronous MCP Tools, Tasks Extension, io.modelcontextprotocol/tasks]
---

MCP Tasks let an MCP tool call run long: the client invokes a tool and gets a handle instead of a result, then polls, supplies input when the task asks for it, and fetches the result later. The spec requires tasks to be durable state machines, which is why almost no clients supported them through mid-2026 ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).

## Explanation

### History

- Introduced as experimental in spec 2025-11-25 ("call now, fetch later") ([[2026-11-30 Tool Engineering Research]]); SEP-2663 moved them to an extension, `io.modelcontextprotocol/tasks` ([[2026-11-30 Orchestration Engineering Research]]), which the 2026-07-28 spec shipped ([[2026-11-30 Tool Engineering Research]]).
- David Soria Parra ([[Anthropic]], April 2026) listed improving tasks on the 2026 roadmap, calling the primitive "a very fancy way to say we just want to have agent-to-agent communication", with "very few clients" supporting the experimental version ([[2026-04-19 The Future of MCP]]).
- SEP-1686 (November 2025) added asynchronous background tasks for every MCP operation, opt-in by the client; Lowin says server design rules do not change, only whether a client should block ([[2026-01-12 Your MCP Server Is Bad]]).

### Semantics

- Lifecycle: working, `input_required` (and back to working), then completed, failed or cancelled; task IDs created by the receiver; a client-suggested TTL after which the server may delete the task ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- v1 methods: `tools/call` with async metadata, `tasks/get`, `tasks/cancel`, `tasks/list`, and `tasks/result`, which held a connection open and tunneled elicitation for `input_required`. v2: `tasks/list` removed, `tasks/update` added for client input, `tasks/result` without the session, lifecycle unchanged ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- Durability: servers must keep tasks across crashes; in v2 clients "SHOULD persist task IDs to durable storage", since without `tasks/list` a lost ID cannot be recovered. Cornelia Davis (Temporal) builds both sides as durable workflows and maps the task lifecycle onto the tool's domain state machine ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]). See [[Durable Execution]].

### Why clients lag

- The spec was experimental and changed radically between v1 and v2; `tasks/list` did not scale (no filter); long-lived elicitation sessions break when connections drop; the v1 reference client answered several `input_required` tasks only FIFO ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- Polling still does not scale to millions of tasks; a notifications mechanism that reports which task changed is the next step she names ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- Client maintainers' view: Alex Hancock (Block, MCP Rust SDK) answered Davis's "because they're smart" with "I'm an MCP client maintainer. I can tell you it's just because I'm lazy" (July 2026) ([[2026-09-09 ACP the Universal Remote Control for AI Agents]]).

## Examples

- An invoice-processing MCP tool that validates against an ERP, waits for human approval through `input_required`, retries a flaky ERP and pays line items, surviving a server that was not running when the order was submitted (Temporal demo, July 2026) ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).

## Related Ideas

- [[Human-in-the-Loop]]: `input_required` is the protocol's way to pause a tool for a human.
- [[Agent Tool Protocols]] (hub), [[Model Context Protocol]], [[MCP Apps]] (the other major extension).

## Open Questions

- Client adoption after the v2 spec is not yet covered by any source.
