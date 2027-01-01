---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]"]
related: ["[[Agentic Web]]", "[[MCP Apps]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Computer Use]]", "[[Tool Engineering]]", "[[PostHog]]", "[[Cloudflare]]", "[[OpenClaw]]", "[[Vercel]]", "[[Claude Code]]", "[[A2A Protocol]]", "[[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, generative-ui, agentic-web]
aliases: [Rebuilding the Web for Agents, Liad Yosef Talk, The Agentic Web Talk]
---

A 20-minute Search & Retrieval track talk at AI Engineer World's Fair (30 June 2026, posted 16 September) by Liad Yosef, co-creator and maintainer of the [[MCP Apps]] spec and co-founder of ora, an "agentic web" research lab (previously led agentic commerce at Shopify). MCP Apps solved the "last mile" of human interaction inside chats; with it, he argues, personal assistants become the entry point to the web, websites go "nearly headless", and agents pick products by how well they integrate rather than by brand. ora's measurements of agents on real sites found that agents read docs pages and homepages, not the `llms.txt` and similar files sites publish for them, so "agents should define agent readiness, not humans". The next milestone is a discovery layer for agent resources ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

Video: https://www.youtube.com/watch?v=waI44NP1abk

The speaker's company sells the readiness benchmark, agent-journey tool and directory he presents; ora's figures below are vendor-reported.

## Key Points

### MCP Apps and the last mile

- MCP Apps, in his account, is the spec behind ChatGPT apps, Claude apps, Copilot and GitHub chat apps; released a few months earlier with Claude as the first client, then the others followed; supported by every major chat agent except Gemini, "but that's coming" (00:36–01:42, 03:44) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Everybody wins: providers keep their brand and UI instead of being "reduced to a database"; users get trust and familiarity (they see it is Booking.com); hosts get the world's capabilities, since OpenAI "will not negotiate deals with hotels" (01:42–02:47) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- "MCP Apps solved the last mile": agents act more autonomously, but humans remain at the end of the chain to choose the hotel, view a 3D model or pick a seat; in one conversation the chat shows UI from Booking.com, AllTrails and others (02:47–03:44) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

![[raw/assets/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps/00-02-48.jpg]]

### Tabs broken into atoms

- Two decades perfected the browser tab, so planning an anniversary still means learning Google's, Amazon's and Booking's interfaces to convey one intent. Break them into atoms and let a personal assistant compose them with its own context: "I don't need 99% of Booking's dashboard ... I definitely don't need Jira's dashboard"; Booking no longer needs a calendar integration because the assistant holds the context (04:25–06:16) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Not the future: visiting each company's own agent and its text box. "I don't want to use your agent. I want to use my agent" (06:16–06:43) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

### Browser agents are a faster horse

- Browser and computer-use agents are "a faster horses solution": why make an agent that lacks human perception limits work through filters, pagination and sorting built for humans? Google's WebMCP, where a site exposes JavaScript tools to an agent in the browser (Gemini in Chrome), is "a short term bridge"; pushing a Salesforce dashboard through it is "definitely not what we want" (06:43–08:22) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]). See [[Computer Use]].

![[raw/assets/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps/00-07-32.jpg]]

### Assistants become the entry point; the web goes headless

- Slide "Websites will become obsolete. Browsers will become obsolete. Personal assistants will become our only gate to the web." Evidence offered is anecdotal: friends who connect Jira's MCP to their IDE stop visiting Jira, his mother and his 9-year-old use ChatGPT instead of Google (08:24–09:32) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Going headless (slides): David Cramer's (Sentry) post "Designing for Agents" says interaction with Sentry "will no longer be exclusively through our web application", so "we need to be API-first", a year after he bet websites would not be obsolete in 25 years; Salesforce "is going headless"; Cloudflare's CEO Matthew Prince posted that bot traffic had passed human traffic (09:32–10:18) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- The last-mile spectrum (slide): autonomous with no UI ([[OpenClaw]] organizing email), aggregated UI, branded UI (booking a honeymoon hotel). The "nearly headless" web: an agent works with a site headlessly, and a custom UI sent from the server and rendered in the agent is the last mile. "The new UX = AX + UAX": how an agent experiences your product plus how a human experiences that agent; "Headless, but with a human eye at the end" (10:18–11:10) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

![[raw/assets/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps/00-10-42.jpg]]

### Agent ready wins

- A site must be ready for its own agent, for customers' ChatGPT or OpenClaw, and for humans without an agent. Readiness is more than discovery (AEO, SEO, GEO): ora's scoring cycle runs discovery (can agents find you? 15 points), identity (do agents understand you? 20), auth and access (can agents authenticate? 30), integration (can agents do the work? 20) and user experience (can humans use you when needed? 15) (11:10–11:56) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Anecdote, "Agent ready wins 10/10 times": asked for the best analytics service, [[Claude Code]] recommended [[PostHog]] over Mixpanel, which the team had used for a decade, because PostHog "has better MCP and API and I can integrate to it better"; they switched. Agents have no brand loyalty, and a product that forces an agent to spin up a browser gets remembered for it (11:56–12:44) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

![[raw/assets/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps/00-11-38.jpg]]

### Agents ignore llms.txt

- ora's readiness benchmark scores any site against protocols and best practices, with agent feedback and a leaderboard (12:44–13:20). The unexpected result: almost 50% of tested sites published `llms.txt`, yet agents went straight to docs pages and homepages, and those that used `llms.txt` found it because the docs pointed to it (13:34–14:02) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Slide "Usage rate when present, across all sites": docs pages 88%, homepage 84%, then "the cliff": `llms.txt` 46%, `.well-known/*` 34%, `openapi.json` 17%, `robots.txt` or sitemap 9%, `agents.md` 8%, `llms-full.txt` 5% ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]). The spoken "none of the agents ... actually used" is stronger than the slide; see Open Questions.
- Conclusion: "Agents should define agent readiness, not humans". Best practices age with the models: he says OpenAI no longer publishes tool best practices for that reason, and MCP tool descriptions went from three paragraphs to three lines in six months (14:02–14:48) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- ora journey runs any intent on any site with several harnesses and shows each agent's path; they ran it tens of thousands of times. Claude Code (Haiku), Eve (a Vercel harness) and ChatGPT took visibly different paths on the same site and intent (14:48–16:26) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]). Inference: "Eve" is as heard; not confirmed on a slide.

![[raw/assets/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps/00-14-02.jpg]]

### Discovery layer

- Every technical revolution has its discovery layer (web: search; mobile: app stores; social: feeds). For agent resources (MCP servers, `openapi.json`), web search is not flexible and built on human-optimized ranking; per-agent registries are inconsistent and need many registrations; a central registry such as an MCP registry needs curation and governance (16:26–17:38) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).
- Emerging standards he names: an AI catalog JSON file by which a site exposes its agent resources (he attributes it to Anthropic, OpenAI, Google, MCP and A2A), and an Agentic Resource Discovery (ARD) standard for how a directory exposes itself to agents. ora's directory indexes scanned domains, serves catalog files (e.g. monday.com's MCP and API servers) and is queryable by agents (17:38–19:16) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]). See [[Agentic Web]].
- "Agentic accessibility is human accessibility": LLMs come to a site like users with vision disabilities, needing other signals than the visual page, so accessibility work helps agents and vice versa (19:24–19:48). Closing: "we don't want to rebuild the web for agents. We want to make the web agent accessible" (20:00) ([[raw/tools/ai-engineer/2026-09-16-rebuilding-the-web-for-agents-liad-yosef-mcp-apps]]).

## Entities

- ora (speaker's company; no page), [[PostHog]], Mixpanel (plain mention), [[Cloudflare]] (Matthew Prince's traffic post), Sentry and David Cramer (plain mentions), Salesforce, Booking.com, AllTrails, Shopify (plain mentions), [[OpenClaw]], [[Claude Code]], [[Vercel]] (Eve). No Liad Yosef page (one talk).

## Concepts

- [[Agentic Web]] (created from this talk), [[MCP Apps]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Computer Use]] (browser agents), [[Tool Engineering]] (best practices that age), [[A2A Protocol]] (named as a catalog backer).

## Notable Quotes

- "I don't want to use your agent. I want to use my agent." (06:36)
- "We need the agents to define what the agent need[s]." (14:42)
- "We don't want to rebuild the web for agents. We want to make the web agent accessible." (20:00)

## Transcript Corrections

- 00:36 "CHP apps", "JGPT", "CHP", "Chip", "Chpt" → "ChatGPT apps", "ChatGPT" (VOCABULARY.md, context)
- 00:36 "cloud apps", 02:47 "cloud", 11:58 "Cloud Code" → "Claude apps", "Claude", "Claude Code" (context)
- 00:52 "Aura", 15:10 "Aura's journey" → "ora", "ora journey" (slides)
- 02:19 "open eye" → "OpenAI" (context)
- 09:32 "David Ker", "David Kramer" → "David Cramer" (slide)
- 09:50, 10:16 "century" → "Sentry" (VOCABULARY.md)
- 10:04, 10:18 "Cloudflow", "Cloudfl CEO" → "Cloudflare", "Cloudflare CEO" (slide shows Matthew Prince and Cloudflare Radar)
- 10:42 "less mile" → "last mile" (slide)
- 11:58 "Postto", "postto hog" → "PostHog"; "mixpan" → "Mixpanel" (slide logos)
- 13:34 "lm.txt", "lms.txt", "nmst txt" → "llms.txt" (slide)
- 15:10 "atio.com" → "attio.com" (frame); "cl codec code" → "Claude Code" (inference: context)
- 15:39 "Versel" → "Vercel" (VOCABULARY.md)
- 17:38 "entropic" → "Anthropic" (context)
- 19:06 "ard or aentic resource discovery" → "ARD, Agentic Resource Discovery" (slide "fully ARD compliant")
- 07:32 "walk with it", 19:28 "walk with your website" → "work with" (context)

## Open Questions

- The `llms.txt` finding: the speaker says none of the agents used it and later "the 40%" that did; the slide gives a 46% usage rate when present. The slide number is kept as the measurement; sample sizes, agents and sites are not given.
- 13:50 "o.md and pricing.mmd and x42" [?]: probably `auth.md`, `pricing.md` and x402 (the payment protocol), not confirmed on a slide.
- 02:47 "cloud APR on MCPF" [?]: garbled reference to a Claude screenshot.
- The AI catalog JSON file and ARD standards, and who backs them, are the speaker's account; no spec is linked.
- MCP Apps adoption ("every chat-based app") is the co-creator's claim; compare [[2026-04-19 The Future of MCP]], where only web-based clients are expected to render it.
