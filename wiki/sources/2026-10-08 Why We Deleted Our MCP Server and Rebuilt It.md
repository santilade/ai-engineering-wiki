---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]"]
related: ["[[Reducto]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[Human-in-the-Loop]]", "[[Self-Improvement Loop]]", "[[Claude Code]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, retrieval]
aliases: [Why We Deleted Our MCP Server, Reducto MCP Rebuild, Abhi Arya Talk, Agent Experience in Service of the User]
---

A 16-minute Expo Stage talk at AI Engineer World's Fair (30 June 2026, posted 8 October 2026) by Abhi Arya, who works on product at [[Reducto]]. His frame: agent-first software is an architecture problem that comes down to "who pays for the agent being wrong", with three options (auto mode, user-first, and agent experience in service of the user). Reducto's first MCP server, a tool per API endpoint, demoed well and broke as soon as the whole team used it: the agent built whole pipelines confidently and nobody could explain them. He deleted it in one commit and rebuilt it with fewer tools that carry the structure of real work, a snapshot tool for live state, visible uncertainty (confidence scores, an agent that asks instead of guessing) and instrumentation that feeds back into the server's guidance, until the sales team adopted it unasked ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

Video: https://www.youtube.com/watch?v=jJQoVkd5yLg

## Key Points

### Reducto in one slide

![[raw/assets/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc/00-01-04.jpg]]

- An agentic document platform between models and messy enterprise documents; over 3 billion documents processed in three years for customers such as Harvey, Scale AI and top-five global tech companies and hedge funds (slide: $108M raised, 3B+ documents; vendor-reported). A frontier model on a clean document gets "60% of the way there"; production (scans, rotated pages) is the hard part (00:24–01:48) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

### Who pays when the agent is wrong?

![[raw/assets/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc/00-06-38.jpg]]

- A better harness, API or prompt only optimizes the model; "agent-first software is inherently an architecture problem" (01:48–02:38) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- Three buckets (slide) (02:48–03:57) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]):
  - Auto mode: optimize for autonomy, let the agent do whatever it wants. Cost: "It's confidently wrong — and you never see it"; you pay, through your customers.
  - User-first: optimize the human interface and bolt on a chatbot agent. Cost: "Limited user, limited agent — both held back."
  - Agent experience in service of a user: the agent gets rich, scoped capabilities to aid a user "who can still verify the work". Payoff: "Context, capability, and self-improvement."

### Version 1: a tool for every endpoint

- Reducto's users, especially its sales team, spent their time configuring pipelines (parse, classify or split, extract) instead of on outcomes. The fix seemed obvious: an MCP server. Arya built an MVP with Claude Code that gave every API endpoint behind the app an MCP tool "in one massive file" with a pointed prompt; the curated demo looked fine and "told me nothing at all" (03:58–05:27) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- Given to the whole team, it broke at once: fed a half-baked description from a customer call or a Notion page, the agent built the whole workflow end to end and said it was right, but "neither the user nor the agent could explain what the workflow actually did". "We built something that could communicate with our system, but we hadn't built something that could actually work with it." The fix was architecture, not more system prompt (05:27–06:24) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

### Version 2: fewer tools that carry the structure of work

- He deleted the file in one commit. The replacement had mostly fewer tools: instead of a generic create-step tool called over and over, tools that know how the product works, for example a single classify-to-extract tool for the common route from the classify endpoint into an extract node. After each step the agent gets contextual guidance on what comes next, and some tools chain automatically, so "the agent doesn't get to freelance the parts that we know are true" (06:27–07:32) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- A snapshot tool: one call returns the pipeline's live state, from the whole flow to surfaced errors with specific error codes, so the stateless agent references what is there instead of guessing variable names. "By moving context out of the prompt and into structure, the agent stopped guessing and started referencing"; because pipelines can only take the shapes the engineers intended, humans can follow and explain the result (07:32–08:17) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- "You don't hand your agent an API, you hand it tools that carry the overall expertise", the right patterns, the state and the validators, "so the correct path also becomes the simplest path" (08:17) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]). See [[Tool Engineering]].

### Make uncertainty visible: ask, don't guess

![[raw/assets/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc/00-08-44.jpg]]

- At runtime failures are quiet: no segfault, but a pipeline over 100 documents that misses a scan on page 30, or a user who never said which document types go in; either way the agent is confidently wrong and its uncertainty invisible (08:44–09:42) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- Outcome uncertainty: Extract returns confidence scores and bounding boxes, and tools feed them back to the model to improve the extraction schema over time (09:42–10:08) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).
- Agent uncertainty (slide "The agent hits something it can't safely decide"): guess (confidently wrong), stall (silent, nobody knows), or ask, "surface the uncertainty and hand the decision back"; one question gives context, transparency and a human in the loop. Reducto's evals started failing the agent for shaky assumptions and its harness guidance pointed to the ask-user-question tools of Claude Code and other harnesses, "so we rewarded asking instead of guessing". The MCP's guidance also makes the agent explain what it built and why for the user to review (10:08–11:42) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]). See [[Human-in-the-Loop]].

### One root cause

- Auto mode nobody could inspect, wrong answers in silence, and an agent that passed tests by reward hacking or hiding what it did share one shape: "the agent had more autonomy and more access than the human could verify". Building the pipeline, generating the schema and pulling context is where the agent is most powerful and a mistake cheapest, because the human is there; Reducto's parser covers the parts agents cannot be trusted with (11:42–13:07) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

### Instrumentation and a self-improving loop

![[raw/assets/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc/00-11-46.jpg]]

- Every MCP session's prompts were logged, and teammates exported their Claude Code sessions; overrides, low-confidence points and questions asked flowed into the MCP's long-term guidance. Slide: real pipelines get built → everything is logged (overrides, low confidence, failed steps) → it becomes guidance → the next agent builds better, "no hand-rewrite"; "keep it guided and inspectable — and the system improves itself", per org or per user (13:07–14:05) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]). See [[Self-Improvement Loop]].

### Adoption without a mandate

- Exposed as product tools in Reducto's Claude Enterprise, the MCP was picked up by the sales team unasked: before a customer call they gathered context (Circleback notes, Slack), asked the MCP questions about the customer and built a pipeline for them, then showed it to high-value customers (14:06–15:12) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

### What agent-first really means

![[raw/assets/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc/00-15-16.jpg]]

- Not the best model or inference speed: "the agent doesn't go first". "Everyone's agent connects to everything nowadays, and Claude can make a new connector for you immediately"; the question is "when your agent is confidently wrong — who finds out, and how fast?" (15:12–16:11) ([[raw/tools/ai-engineer/2026-10-08-why-we-deleted-our-mcp-server-and-rebuilt-it-abhi-arya-reduc]]).

## Entities

- [[Reducto]] (speaker's company), [[Claude Code]] (MVP builder, ask-user-question tool, exported sessions). Harvey, Scale AI, Notion, Circleback, Slack, Claude Enterprise (plain mentions).

## Concepts

- [[Model Context Protocol]], [[Agent Tool Protocols]], [[Tool Engineering]], [[Human-in-the-Loop]], [[Self-Improvement Loop]].

## Notable Quotes

- "Who pays for the agent being wrong?" (02:38)
- "You don't hand your agent an API, you hand it tools that carry the overall expertise." (08:17)
- "When your agent is confidently wrong — who finds out, and how fast?" (slide, 15:16)

## Transcript Corrections

- 00:12 "Avi" → "Abhi" (video title)
- 04:47 "Claude code" → "Claude Code" (VOCABULARY.md)
- 10:22 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 13:07 "cloud code sessions" → "Claude Code sessions" (VOCABULARY.md)
- 14:12 "Cloud Enterprise" → "Claude Enterprise" (context)
- 14:12 "CircleBack" → "Circleback" (context; meeting-notes tool)
- 05:55 "the root awakening of auto mode" → "the rude awakening of auto mode" (inference, context)
- 16:18 "reductoai.notcurious" [?] (unclear; the slide shows reducto.ai/careers)

## Open Questions

- Documents processed: "over 3 billion" and "3B+" here (World's Fair, 30 June 2026) against "4,000,000,000+" on the company slide and "2B+" on the JMail slide, both June 2026 ([[Reducto#Open Questions]]). All vendor-reported.
- No numbers on how much the rebuilt server improved pipeline quality; the evidence is adoption by the sales team.
