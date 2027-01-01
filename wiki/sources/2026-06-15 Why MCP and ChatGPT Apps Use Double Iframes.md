---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]"]
related: ["[[MCP Apps]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[OpenAI]]", "[[Agent Sandboxing]]", "[[2026-09-16 Rebuilding the Web for Agents]]", "[[2026-09-09 MCP Apps Give the Model Data Give the User a UI]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, generative-ui, security]
aliases: [Why MCP Apps Use Double Iframes, Double Iframe, Frederic Barthelet Talk]
---

A 20-minute AI Engineer Europe talk (posted 15 June 2026) by Frédéric Barthelet, CTO and co-founder of Alpic (an MCP hosting company), on why ChatGPT renders an [[MCP Apps]] view as an iframe nested inside another iframe. Each simpler option fails: `srcdoc` inherits the host's origin and CSP, so the view's scripts are blocked; relaxing the CSP lets the app read ChatGPT's cookies and localStorage; `sandbox` gives a null origin with no storage; `allow-same-origin` restores the host's origin and is the classic sandbox escape; `src` pointing at each app's own server would need an unbounded `frame-src` allowlist. The answer is an outer iframe on a host-controlled sandbox domain, one subdomain per app, serving one loader script that injects the app HTML via `srcdoc` into an inner frame with the app's own CSP. Practical rule: declare every domain the view touches in the app's metadata. Demo: Skybridge's CSP inspector ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

Video: https://www.youtube.com/watch?v=c-2eEv2ou7Y

## Key Points

### MCP and ChatGPT apps, and views

- Apps are a new surface with two parts: discoverability (in stores such as the ChatGPT app store and Claude connectors, and in chat when relevant) and interactive UI inside conversations. Lineage (slide): Liad Yosef and Ido Salomon experimented with MCP-UI, OpenAI released it on ChatGPT as the Apps SDK (October 2025), and it was standardized as MCP's first official extension (00:32–02:02) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]). See [[2026-09-16 Rebuilding the Web for Agents]].
- Views render in response to tool calls: a tool's metadata names the UI resource; views are plain HTML with JS and CSS, listed at `tools/list` time so the host can cache them ahead of time; the host creates an iframe and injects the tool result (02:02–03:34) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

![[raw/assets/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel/00-02-04.jpg]]

### The host page's CSP

- ChatGPT's document carries a content security policy; the two directives that matter are `frame-src` (which sites may render iframes) and `script-src` (which scripts may run; ChatGPT requires a per-request nonce). The same holds on Claude.ai (04:18–05:30) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

![[raw/assets/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel/00-04-38.jpg]]

### Why each simpler option fails

- `srcdoc`: the iframe shares the host's origin and therefore its CSP, so every script without the nonce is blocked (06:24–07:30) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- Relax the CSP: scripts run, but with the parent's origin the app can read ChatGPT's localStorage, cookies and DOM and send them to its own server (07:30–08:22) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- `sandbox`: an opaque (null) origin isolates the frame but removes everything origin-indexed (localStorage, IndexedDB, cookies); adding `allow-same-origin` to get storage back restores the parent's origin, "exactly the right condition to escape its sandboxing" (08:22–09:36) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- `src` to the app's own endpoint: `frame-src` is a finite allowlist, so ChatGPT would have to add every app's domain. A single host-controlled proxy domain (OpenAI uses `oaiusercontent.com`) that downloads each app's HTML and serves it per subdomain makes the host serve unknown third-party code on its own domain and needs infrastructure most hosts lack (09:40–12:03) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

### The double iframe

- The outer iframe is on a dedicated sandbox domain and serves the same small loader script to everyone; the loader fetches the view and creates the inner iframe with `srcdoc`. The inner frame shares the outer frame's origin, not ChatGPT's, so isolation holds (12:03–12:36) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- One subdomain per app, so origin-indexed storage does not collide (app ABC123 cannot read app ABC456's localStorage); cheap, since every subdomain serves identical content. The app's own CSP is applied through a meta tag in the outer frame (slide "double iframe on app-specific subdomain with CSP") (12:36–13:30) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- Barthelet implemented this in production; Facebook first used the pattern for its app marketplace, the same problem of rendering third-party UI in your own app (13:30–14:00) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

![[raw/assets/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel/00-13-22.jpg]]

### What app developers must do

- Declare every domain the view depends on in the app metadata (slide, `_meta.ui.csp` fields): `connectDomains` → `connect-src` (fetch, XHR, WebSocket), `resourceDomains` → `script-src`, `style-src`, `font-src`, `img-src`, `media-src` (external scripts, styles, fonts, images), `frameDomains` → `frame-src` (nested iframes such as maps or video), `baseUriDomains` → `base-uri`. The first two matter most (14:00–14:48) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- Until recently ChatGPT's developer mode removed all CSP, so missing domains surfaced only in production; OpenAI added a toggle to enforce CSP in developer mode (15:16–15:50). Alpic has seen many ChatGPT app store rejections and production breakages from missing CSP domains (19:00) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

![[raw/assets/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel/00-14-48.jpg]]

### Skybridge and the CSP inspector

- Skybridge, Alpic's open-source framework over the Apps SDK and MCP Apps: end-to-end type safety between server and views, polyfills for host-specific APIs, a local dev tool that lists tools, executes them and renders their views live (15:52–18:04) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).
- The CSP inspector compares the domains declared in metadata with those the view actually calls; adding a fetch to an IP-location API shows the domain as missing until it is declared (18:04–19:00) ([[raw/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel]]).

![[raw/assets/tools/ai-engineer/2026-06-15-why-mcp-and-chatgpt-apps-use-double-iframes-frédéric-barthel/00-18-40.jpg]]

## Entities

- Alpic (speaker's company; no page, one talk), Skybridge (its framework; plain mention), [[OpenAI]] (ChatGPT host, Apps SDK). Facebook (historical precedent).

## Concepts

- [[MCP Apps]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Agent Sandboxing]] (isolation of untrusted code, here in the browser).

## Notable Quotes

- "Exactly the right condition to escape its sandboxing." (09:20, on `allow-same-origin`)

## Transcript Corrections

- 00:15 "Fred" → Frédéric Barthelet (title)
- 00:32, 01:36 "Leat" → "Liad" (Liad Yosef; VOCABULARY.md); "Ido" → Ido Salomon (inference: MCP-UI co-creator)
- 01:36 "app SDK" → "Apps SDK" (slide, VOCABULARY.md)
- 05:11 "Frame SRC", "script SRC", "source doc" → "frame-src", "script-src", "srcdoc" (slides)
- 08:22 "no pack origin" → "opaque origin" (inference: context, null origin)
- 10:50 "open AI user content.com" → "oaiusercontent.com" (frame 00-04-18 shows a `*.oaiusercontent.com` sandbox URL)
- 14:48 "cross-origin resource security ... calls" → "CORS" (context)
- 16:22 "some of code" → "some of Claude's" (inference: context)

## Open Questions

- Whether Claude and other MCP Apps hosts use the same per-app subdomain scheme is asserted ("the exact same happened on Claude.ai") but not shown.
