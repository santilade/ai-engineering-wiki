---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]"]
related: ["[[2026-09-16 Rebuilding the Web for Agents]]", "[[MCP Apps]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Computer Use]]", "[[Agent Readiness]]", "[[PostHog]]", "[[Cloudflare]]", "[[AI Product Engineering]]", "[[Generative UI]]", "[[A2A Protocol]]", "[[Claude Code]]", "[[OpenClaw]]", "[[Vercel]]", "[[Tool Engineering]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, generative-ui, agentic-web]
aliases: [Agent-Ready Web, Nearly Headless Web, Headless Web, Web Agent Readiness, Agent Experience AX, AX]
---

The agentic web is the view that personal assistants, not browser tabs, become the entry point to online services: agents reach sites headlessly through APIs and MCP servers, and a server-sent UI ([[MCP Apps]]) covers the "last mile" where a human must still choose. Sites then compete on how easily agents can find, understand, authenticate to and use them. The page rests mostly on one talk by the MCP Apps co-creator, whose company sells readiness tooling ([[2026-09-16 Rebuilding the Web for Agents]]).

## Explanation

- Atoms, not tabs: instead of learning each company's interface to express one intent, the assistant composes pieces of each service with its own context about the user ([[2026-09-16 Rebuilding the Web for Agents]]).
- Nearly headless: the agent works with the site headlessly; a custom UI rendered in the agent is "the last mile". The spectrum runs from autonomous with no UI to aggregated UI to branded UI ([[2026-09-16 Rebuilding the Web for Agents]]).
- "The new UX = AX + UAX": agent experience of the product plus the human's experience of that agent ([[2026-09-16 Rebuilding the Web for Agents]]).
- Readiness dimensions, as scored by ora: discovery, identity (does the agent understand you), auth and access, integration (can it do the work), and human user experience; auth and access carry the most weight (30 of 100 points) ([[2026-09-16 Rebuilding the Web for Agents]]).
- Measure, don't prescribe: on ora's runs agents used docs pages (88% when present) and homepages (84%) far more than `llms.txt` (46%), `.well-known` (34%), `openapi.json` (17%) or `agents.md` (8%), so "agents should define agent readiness, not humans" (vendor-reported) ([[2026-09-16 Rebuilding the Web for Agents]]).
- Discovery is the open layer: web search is tuned to humans, per-agent registries need many submissions, central registries need governance; proposed standards are a per-site AI catalog file and Agentic Resource Discovery (ARD) for directories ([[2026-09-16 Rebuilding the Web for Agents]]).
- Accessibility overlap: an LLM reads a site like a user with a vision disability, so accessibility work serves both ([[2026-09-16 Rebuilding the Web for Agents]]).

## Examples

- [[Claude Code]] recommended [[PostHog]] over Mixpanel for its better MCP and API, and the team switched despite a decade on Mixpanel ([[2026-09-16 Rebuilding the Web for Agents]]).
- Going headless (as cited by Liad Yosef, mid-2026): Sentry's "Designing for Agents" post (API-first), Salesforce, and Cloudflare CEO Matthew Prince's post that bot traffic passed human traffic ([[2026-09-16 Rebuilding the Web for Agents]]). See [[Cloudflare]].
- Google's WebMCP, where a page exposes JavaScript tools to an in-browser agent, is called "a short term bridge" ([[2026-09-16 Rebuilding the Web for Agents]]). See [[Computer Use]].

## Related Ideas

- [[MCP Apps]] (the last-mile UI), [[Model Context Protocol]], [[Agent Tool Protocols]] (hub), [[Computer Use]] (the browser-agent alternative it argues against).
- [[AI Product Engineering]]: what products to build when assistants are the entry point.
- [[Agent Readiness]] is the same word applied to codebases (Factory's checks); here it means sites and products.
- See also: [[A2A Protocol]], [[OpenClaw]], [[Vercel]], [[Tool Engineering]].

## Open Questions

- Evidence for assistants replacing websites is anecdotal in the source (family members, travel encounters); no usage data.
- The usage-rate figures come from the speaker's own product, with no sample sizes or agent list.
