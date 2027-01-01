---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]"]
related: ["[[MCP Tasks]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Durable Execution]]", "[[Human-in-the-Loop]]", "[[MCP Apps]]", "[[Agentic AI Foundation]]", "[[2026-04-19 The Future of MCP]]", "[[FastMCP]]", "[[2026-09-09 ACP the Universal Remote Control for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, durable-execution, agent-standards]
aliases: [MCP Tasks Async, Why Aren't Any Agents Supporting MCP Tasks, Cornelia Davis Talk]
---

A 24-minute talk in the Context Engineering track of AI Engineer World's Fair (1 July 2026, posted 2 August 2026) by Cornelia Davis, principal technologist at Temporal and author of *Cloud Native Patterns*, on why almost no MCP clients support [[MCP Tasks]], the asynchronous, long-running tool calls of the November 2025 spec. Her answers: the builders are smart (the spec was experimental and about to change radically) and tasks are involved, because the spec requires them to be durable across network blips, crashed processes and humans on vacation. She demos an invoice-processing MCP tool that waits for human approval, with her own durable client built as a Temporal workflow, and walks through the July 2026 v2 changes: a stateless core, tasks as an extension, `tasks/list` removed, `tasks/update` in place of a long-lived elicitation session, and clients that should persist task IDs ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

Video: https://www.youtube.com/watch?v=s4r6nk5WsZw

## Key Points

### Why no clients support tasks

- "Because the builders are all pretty smart": the tasks specification of November 2025 was marked experimental, and a new version was due in July 2026 with "pretty radical changes"; and "because it's pretty involved" (00:22–01:10) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

### The example: purchase orders and an invoice tool

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-02-58.jpg]]

- A purchase-order process records goods received, then in parallel does back-office work (inventory, notifications) and pays invoices through an invoice-processing MCP server. That tool has its own steps: validate against the ERP, request human approval, reconcile against the ERP, further human review, pay line items. It is long-running and cannot work request-response (02:24–03:23) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).
- The code snippets show Temporal's "reject or approve" signal into a long-running process: "this is all about asynchronous" (03:30–04:03) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-03-30.jpg]]

### What a task is, and why it is hard

- Invoke a tool and get back a handle instead of a response, then interact with the handle until a result arrives. Over long horizons, network blips, humans who go away and crashing agents or servers all break it (04:03–05:38) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-05-38.jpg]]

- The spec itself says tasks "can't disappear": "Tasks are **durable** state machines that carry information about the underlying execution state of the request they wrap" (slide quoting the spec). Once launched, a task must survive disconnections and restarts and be reachable again when infrastructure returns. The server side was the subject of her MCP Dev Summit talk in March 2026; this talk is about the client side (05:38–06:57) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]). See [[Durable Execution]].

### Demo: an invoice task that waits for a human

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-20-16.jpg]]

- A dashboard submits purchase orders; the submission went through even before she had started the MCP server and client ("it has to work even when the servers aren't running"). The client uses FastMCP. The invoice task moves from submitted to working to `input_required`; the Temporal UI shows the backend invoice workflow waiting for approval and the PO workflow with a "task tracker workflow", her own MCP client implementation, since "nobody's implemented this on the client side". After she approves, the signal reaches the backend, which retries the flaky ERP a few times, pays the line items and completes. Killing the server halfway "would have continued exactly" (07:04–11:18) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

### Tasks v1 (November 2025)

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-11-20.jpg]]

- Semantics (slide; "there are 11 in the spec"): a tool invocation with task augmentation returns a handle; task IDs are created by the receiver and unique within the server; a task has a lifecycle (working, `input_required` and back to working, then terminal completed, failed or cancelled); a TTL suggested by the client, after which the server may delete the task; and obtaining input and delivering results, which "are intertwined in an interesting way" (11:18–12:10) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-12-10.jpg]]

- Methods: `tools/call` unchanged except for metadata asking for async; `tasks/get`, `tasks/cancel` and `tasks/list` request-response; `tasks/result` keeps a connection open (12:10–12:35) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).
- Two problems. `tasks/list` is stateful and has no filter: fine for ten tasks, not for "a million tasks at the back end"; "just because you can doesn't mean you should". And `input_required` is tunneled through `tasks/result`: a long-running connection over which the server elicits a response from the client, which must survive the connection dying mid-way. That is why no client supports it: "super involved" (12:35–15:51) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-14-54.jpg]]

- Her architecture: task protocol handlers on both sides. The AI application is a Temporal workflow with an MCP client protocol handler (FastMCP); the MCP server has an MCP protocol handler (FastMCP) in front of the business logic, a Temporal workflow reached through run, signal and query (14:54–15:22) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

### v2: the protocol goes stateless

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-16-34.jpg]]

- In May 2026 Angie Jones (developer experience at the [[Agentic AI Foundation]], where MCP now lives) announced the next spec: a stateless core that scales on ordinary HTTP infrastructure; extensions, including server-rendered UIs through [[MCP Apps]] and long-running work through the Tasks extension; authorization aligned with OAuth and OpenID Connect deployments; a formal deprecation policy. "Stateful protocols are the absolute worst thing in large-scale distributed systems" (16:00–17:04) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-17-06.jpg]]

- Tasks v1 → v2: `tasks/list` removed; `tasks/update` added so the client sends input as an update (like a Temporal signal) instead of over a long session; `tasks/result` stays but without the session-based protocol; the lifecycle is unchanged, "that's actually sound". Server implementers map the task lifecycle onto their own domain state machine (the invoice's) (17:06–18:50) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-18-50.jpg]]

- With list gone, durability moves to the client: "Clients SHOULD persist task IDs to durable storage so that polling can resume after a crash or restart" (spec quote). The spec notes that without persistence there is no way to get an ID back, so she does not see why it is not a MUST (18:50–19:22) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).
- In the v1 reference implementation, several tasks in `input_required` were answered FIFO on the client, so only the first could be answered; her client works around that. In v2 her client protocol handler is a workflow with start-task, poll-task, handle-elicitation and update-task steps, "much much cleaner" (20:09–21:40) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-21-40.jpg]]

### What you need to do

![[raw/assets/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli/00-21-48.jpg]]

- Make sure servers are durable; make sure clients hold on to handles, and lots of them; execute the many steps of the MCP client as a workflow; and make it efficient (21:48–22:02) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]).
- Still does not scale to millions: a million tasks means a million clients polling `tasks/get`. The spec's notifications part, a single endpoint that says which task changed, looks promising. She plans to implement all of this in FastMCP within a month or two (22:02–23:24) ([[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]). Code: the repository linked from the talk (t.mp/durable-async-mcp, on her slide).

## Entities

- Temporal (speaker's company; no page). [[FastMCP]] (her client and server). Angie Jones, [[Agentic AI Foundation]] (plain mentions or existing page).

## Concepts

- [[MCP Tasks]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Durable Execution]], [[Human-in-the-Loop]], [[MCP Apps]].

## Notable Quotes

- "Just because you can doesn't mean you should." (13:35)
- "Stateful protocols are the absolute worst thing in large-scale distributed systems." (16:14)

## Transcript Corrections

- 01:10 "Weave Works" → "Weaveworks" (context)
- 07:50 "fast MCP" → "FastMCP" (VOCABULARY.md)
- 16:00 "the Agoric AI Foundation" → "the Agentic AI Foundation" (VOCABULARY.md, wiki page)
- 16:37 "MCPUI" → "MCP UI", meaning MCP Apps (context; the earlier talk in the room)
- 22:18 "MCPC task specification" → "MCP tasks specification" (context)

## Open Questions

- Her demo client is her own; she says no production agent client supported tasks as of July 2026. The wiki has no source yet on client adoption after v2.
- Whether the notifications mechanism she mentions is in the 2026-07-28 spec is not stated; the wiki's research notes list the stateless spec and Tasks as an extension but not notifications ([[2026-11-30 Tool Engineering Research]]).
