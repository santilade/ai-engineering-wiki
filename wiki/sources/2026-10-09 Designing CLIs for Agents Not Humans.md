---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[Bash Is All You Need]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Human-in-the-Loop]]", "[[OpenAI]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, agent-skills]
aliases: [Designing CLIs for Agents, Pedro Lopez Talk, Airbyte Agent CLI Talk]
---

An 18-minute Expo Stage talk at AI Engineer World's Fair (30 June 2026, posted 9 October) by Pedro Lopez of Airbyte, which built both an MCP server and a CLI over its Context Store, a search-optimized index of a customer's SaaS data (Zendesk, Stripe, HubSpot, GitHub). Both are thin interfaces generated from OpenAPI specs over one platform. MCP lessons: keep the tool count small with progressive discovery, OAuth is the only realistic sign-in, users expect long-lived sessions, and URL-mode elicitation is not supported across clients yet. CLI lessons: JSON in and JSON out, consistent noun-verb commands, skills shipped with the tool, and no interactive prompts. MCP suits non-technical users and quick reports; the CLI suits technical users, long tasks and large outputs ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).

Video: https://www.youtube.com/watch?v=3wj6sgbi1YA

Airbyte's figures on the opening slide (18% of the Fortune 500 use Airbyte; 7,000+ daily active companies) are vendor-reported.

## Key Points

### Context Store and thin interfaces

- Airbyte began as open-source data movement from SaaS tools into analytics pipelines and now positions itself as "the data and action layer for your AI agents". The Context Store sits between agents and tools and gives a search-optimized index that agents can query and join across systems more efficiently than the tools' own APIs (00:32–01:36) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- Interfaces: SDK (for people building their own agents), web UI, and the two the talk covers, MCP and CLI, for existing agents such as ChatGPT and Claude. All expose three capabilities (slide): manage (organizations, workspaces, connectors), connect (authenticate third-party services without exposing credentials to the agent) and ask and act (search the Context Store, read and write live systems) (01:36–03:03) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- "Thin unified interfaces into our platform, not reimplementations": mostly presentational layers that call the platform and format results. The platform deploys more than 10 times a day, so OpenAPI specs are the source of truth the interfaces are built from (03:07–03:56) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).

![[raw/assets/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte/00-03-02.jpg]]

### MCP lessons

- MCP suits non-technical users who want their data in ChatGPT or Claude: listed in the ChatGPT app store, pending in Anthropic's directory, and otherwise installed with a hosted URL (03:57–04:52). Demo: "show five paying customers with Zendesk support tickets" cross-references Stripe and Zendesk through the Context Store (04:54–05:38) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- Keep the tool count small: for connector execution only two tools, describe (the connector's schema and how to query it) and execute (read, write, delete records), instead of one tool per entity and action across hundreds of connectors. Progressive discovery and short tool descriptions "really help with the performance" (05:52–06:52) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]). See [[Progressive Disclosure]].
- OAuth is the way: other mechanisms are technically possible, but the spec leans on OAuth and the main clients default to it; Anthropic's custom-connector registration has no field for a bearer token (06:52–07:56) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- Users expect long-lived sessions, like a mobile app rather than a web app that asks to sign in again, so MCP sessions are offline-capable and stored separately from web sessions with their own lifecycle (07:56–08:31) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- "Elicitation is not the way (for now)": to connect HubSpot, the server returns a link to a widget that runs the third-party OAuth flow, so credentials never pass through the agent. MCP elicitation was long form-only, unsuitable for credentials; the newer URL mode matches what Airbyte does, but client support varies and Claude Desktop replied that it does not support URL-mode elicitation, so Airbyte kept its own link flow (08:31–10:11) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).

![[raw/assets/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte/00-09-44.jpg]]

### CLI lessons: design for agents

- The same demo through the CLI in Claude Code: the agent loads a skill that describes the CLI, lists connectors, then queries and aggregates (10:26–11:11) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]). Things that help humans in a CLI "are going to be like blockers for agents" (11:11).
- JSON in, JSON out: every command takes a JSON payload as its primary interface alongside flags; agents construct complex query schemas in JSON "less guessy" than flags, and JSON output works with Unix pipes and `jq` for long responses (11:31–12:36) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- Consistency is key: a noun-verb structure (`connectors list`, `connectors create`, `workspaces list`) the same across every resource. "If agents keep making the same mistake, consider making the contract": repeated wrong calls mean the CLI is not obvious enough (12:36–13:51) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- Skills ship with the tool: without a skill an agent cannot know the CLI exists. Use references from one skill rather than frontloading the main `SKILL.md`; Airbyte's skill tells the agent to open `references/<command>.md` before running any command (13:51–15:06) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]). See [[Agent Skills]].
- Auth must be headless: no interactive prompts, since no human is present and the agent "will just get stuck"; take input through flags, and credentials through environment variables and config files set up out of band (15:06–16:01) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).

![[raw/assets/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte/00-11-36.jpg]]

![[raw/assets/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte/00-13-54.jpg]]

### MCP or CLI

- MCP downsides: the spec is not uniformly implemented, and providers add their own limits, such as Claude's 2 KB limit on server and tool descriptions and a cap on how long a tool can run, which makes long processes harder. CLI downsides: no always-updated hosted server, so versioning and package updates are on you, and with no limits at all an agent can loop and spin (16:01–17:11) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).
- "Both have their place" (slide): MCP for non-technical users, quick prototyping or one-off reports, and combining with other MCPs; CLI for more technical users, longer-running tasks and heavier requests, and large responses piped to `tail`, `jq` or a file (17:12–17:42) ([[raw/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte]]).

![[raw/assets/tools/ai-engineer/2026-10-09-designing-clis-for-agents-not-humans-pedro-lopez-airbyte/00-17-12.jpg]]

## Entities

- Airbyte (speaker's company; no page, one talk). Claude Desktop (no URL-mode elicitation), ChatGPT ([[OpenAI]]; app store listing), [[Claude Code]] (CLI demo host). Zendesk, Stripe, HubSpot, GitHub (connectors, plain mentions).

## Concepts

- [[Model Context Protocol]], [[Agent Tool Protocols]], [[Tool Engineering]], [[Bash Is All You Need]] (the CLI side), [[Agent Skills]], [[Progressive Disclosure]], [[Human-in-the-Loop]] (elicitation).

## Notable Quotes

- "Thin unified interfaces into our platform, not reimplementations of the platform." (03:07)
- "If you see agents making the same mistake over and over ... consider making that your contract." (13:08)

## Transcript Corrections

- 00:12 "Airbet", "Airbite", "air bite" → "Airbyte" (title, slides)
- 00:32 "Zenesk", "Zenes" → "Zendesk" (description)
- 00:32 "SAS tools" → "SaaS tools" (context)
- 01:02 "contact store" → "Context Store" (description)
- 01:36 "Chad GBT", "Chat DBT" → "ChatGPT" (VOCABULARY.md)
- 04:14 "Enthropic" → "Anthropic" (context)
- 06:52 "Olaf", "ooth", "OOTH", "OAF", "off" → "OAuth", "auth" (description, slide)
- 07:14 "beer off" → "bearer auth" (context; "bearer token" follows)
- 09:44 "cloud desktop" → "Claude Desktop" (VOCABULARY.md)
- 13:51 "are skills ship with" → "skills ship with the tool" (slide)

## Open Questions

- Claude's 2 KB limit on tool descriptions and the tool run-time cap are the speaker's statements of mid-2026 client limits; other sources in the wiki do not confirm them.
- Which MCP clients support URL-mode elicitation (added in the 2025-11-25 spec, see [[Model Context Protocol]]) is not listed; this talk reports Claude Desktop did not in June 2026.
