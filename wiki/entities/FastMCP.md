---
type: entity
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-01-12-your-mcp-server-is-bad-and-you-should-feel-bad-jeremiah-lowi]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[MCP Tasks]]", "[[Code Mode]]", "[[2026-01-12 Your MCP Server Is Bad]]", "[[2026-04-19 The Future of MCP]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, frameworks]
aliases: [fastmcp, Fast MCP]
---

FastMCP is a Python framework for building MCP servers and clients, created by Jeremiah Lowin (founder and CEO of Prefect) days after MCP launched in November 2024. A version went into the official Python SDK; FastMCP is now the high-level interface while the SDK keeps the low-level primitives ([[2026-01-12 Your MCP Server Is Bad]]).

## Details

- Adoption: Lowin showed a daily download chart and said it was downloaded "a million and a half times yesterday" (November 2025, vendor-reported) ([[2026-01-12 Your MCP Server Is Bad]]). David Soria Parra ([[Anthropic]]), who wrote the official Python SDK, says FastMCP "is just way better" than it and that SDK v2 draws on its lessons ([[2026-04-19 The Future of MCP]]).
- Features named in the sources: a decorator-based tool API, OpenAPI-to-MCP generation (popular, and the reason for Lowin's post "Stop Converting Your REST APIs to MCP"), middleware that can mask tools per user, deserializing string-encoded objects because Claude Desktop sent them that way, and a code-mode extension heading for an experimental flag ([[2026-01-12 Your MCP Server Is Bad]]).
- Cornelia Davis (Temporal) built her durable MCP tasks client and server on FastMCP and plans to implement the tasks protocol in it ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).

## Relationships

- Lowin's design rules for servers built with it are summarized in [[Tool Engineering]] and [[2026-01-12 Your MCP Server Is Bad]].

## Open Questions

- Download figures are the maintainer's own.
