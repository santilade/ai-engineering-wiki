---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]", "[[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]", "[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]", "[[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]"]
related: ["[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[2026-04-19 The Future of MCP]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[MCP Tasks]]", "[[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]", "[[Tool Engineering]]", "[[OpenAI]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[Agentic Web]]", "[[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, generative-ui, agent-standards]
aliases: [MCP App, MCP Applications, MCP UI, MCP-UI, Apps SDK, OpenAI Apps SDK]
---

MCP Apps are an extension of the [[Model Context Protocol]] that lets a server ship an interactive user interface along with its tools, rendered by the client inside the conversation. The same server gives the human a UI and the model tools over the same data ([[2026-04-19 The Future of MCP]]).

## Explanation

- Listed in the research notes as the example of the extensions framework added in MCP spec 2025-11-25 ([[2026-11-30 Tool Engineering Research]]).
- David Soria Parra ([[Anthropic]]): "an agent shipping its own interface", not through a plugin, an SDK, a model-rendered UI or hardcoded product code, but served over MCP, so one server works in Claude, ChatGPT, VS Code and Cursor. It needs protocol semantics on both sides so the client knows a UI is coming and how to render it. His timeline dates MCP Apps to Q1 2026 ([[2026-04-19 The Future of MCP]]).
- Only web-based clients will support it: "if you're a CLI, you just have a hard time rendering HTML" ([[2026-04-19 The Future of MCP]]).
- When to use one (his slide): "When interaction wants a canvas, send one through the wire instead of forcing it through text" ([[2026-04-19 The Future of MCP]]).
- Part of the extension model of the stateless 2026 spec, alongside the Tasks extension ("server-rendered UIs through MCP Apps", slide in Cornelia Davis's talk, July 2026) ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).
- Three rules from building MCP Apps at Indeed (Dustin Mihalik, World's Fair 2026): (1) anything shown to the user must reach the model as data, so return `structuredContent` alongside the `_meta.ui.resourceUri` of the HTML and keep them in sync, and push clicks back with `app.updateModelContext()`; (2) say in the tool description that "results are automatically displayed to the user as UI components", or the model narrates them again; (3) "separate data processing from UI rendering" (wording from OpenAI's Apps SDK docs), which supersedes the others ([[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]).
- The co-creator's view (Liad Yosef, World's Fair 2026): MCP Apps is the spec behind ChatGPT apps, Claude apps and other chat apps, with Claude the first client and Gemini not yet supporting it (his claims). Everybody wins: providers keep brand and UI rather than being "reduced to a database", users see whom they deal with, hosts gain capabilities they would never build. It solves the "last mile" where a human still chooses the hotel or the seat, which he sees as the piece that opened the [[Agentic Web]] ([[2026-09-16 Rebuilding the Web for Agents]]).
- How hosts render views safely (Frédéric Barthelet, Alpic, June 2026): a view is HTML named in a tool's metadata and listed at `tools/list`; ChatGPT renders it in a double iframe. `srcdoc` alone inherits the host's CSP (scripts blocked) or, with a relaxed CSP, its cookies and storage; `sandbox` removes storage and `allow-same-origin` is the sandbox escape; `src` would need an unbounded `frame-src` list. So an outer frame on a per-app subdomain of a host sandbox domain runs one loader that injects the view via `srcdoc` into an inner frame with the app's CSP, the pattern Facebook used for its app marketplace ([[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]).

## Examples

- Excalidraw MCP drawing a diagram inside Claude; a Claude feature that draws interactive explanations is "nothing but an MCP application" ([[2026-04-19 The Future of MCP]]).
- Indeed's job search (2026): a results widget made Claude search once and stop, where text results had it run 10 to 15 searches and build a table. The fix is a plain `search_jobs` tool the model calls freely plus a `render_jobs_widget` that takes a few chosen IDs, optionally with the model's reason each job fits. The UI also solved branding and linking, which hosts resist ("they don't want you to leave their environment") ([[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]).
- Declare every domain (Barthelet): `_meta.ui.csp` lists `connectDomains`, `resourceDomains`, `frameDomains` and `baseUriDomains`; missing ones are a common cause of ChatGPT app store rejections and production breakage, which Alpic's Skybridge CSP inspector catches by diffing declared against actually called domains ([[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]).
- See [[Generative UI]] for model-generated views alongside server-provided ones.

## Related Ideas

- [[Agent Tool Protocols]] (hub), [[Model Context Protocol]].
