---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]"]
related: ["[[Tool Engineering]]", "[[Token Efficiency]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Agent Skills]]", "[[Lethal Trifecta]]", "[[Agent Permissions]]", "[[Computer Use]]", "[[Phase Boundaries]]", "[[Gemini]]", "[[Simon Willison]]", "[[Claude Code]]", "[[Code Mode]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, tool-engineering, security, evals]
aliases: [Building Agent Interfaces, Chrome DevTools for Agents, Chrome DevTools MCP, Michael Hablich Talk]
---

A 22-minute talk at AI Engineer Europe 2026 (posted 5 June 2026) by Michael Hablich, product manager for Chrome DevTools at Google, on four lessons from building Chrome DevTools for agents (the Chrome DevTools MCP server, also offered as a CLI): measure the interface's fuel efficiency as tokens per successful outcome, turn errors into recovery paths, write tool descriptions for discovery, and keep friction where trust boundaries need it. The team built it wrong three times: raw 50,000-line trace files, one monolithic `debug_webpage` tool, then 25 tools the agent could not choose between ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).

Video: https://www.youtube.com/watch?v=_B4Pv9ttFgY

All captured frames were dropped because each slide frame showed the presenter's private Google Slides edit URL; slide content is kept as text below.

## Key Points

### Chrome DevTools for agents

- A purpose-built DevTools for agents. Demo: Gemini CLI, with the MCP server configured, opens Chrome, records a performance trace, reads the insights, speeds up the page and validates the gain. It works in any MCP-capable harness (Gemini CLI, [[Claude Code]], Codex, OpenClaw) (01:14–02:18) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Why it exists: about 18 months earlier coding agents "were flying blind", good at generating code but unable to validate it in the browser (03:31) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).

### "We built it wrong": semantic summaries over raw data

- First version threw the raw trace at the agent: multiple megabytes, about 50,000 lines of JSON, which blew the context window and pushed the agent into the "[dumb] zone" (see [[Phase Boundaries]]). Now the performance tools return markdown semantic summaries (LCP, INP and other metrics, insights with example questions), with the raw trace still available for post-processing: "we didn't force the agent to read the entire book ... we just pointed it at the right sentence" (03:54–05:19) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Agents are a different user class: they share the human's intent (identify and fix errors on the page) but have different cognitive bottlenecks; humans need visual layout and color (a GUI), agents need a schema and drown in volume (slide: "Concern 1: Tokens are cognitive load") (05:19–07:56) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).

### Lesson 1: tokens per successful outcome

- TPSO (slide pyramid): effectiveness (functional intent fulfilled, does the agent complete the whole user journey) under efficiency (token cost, tool calls, duration). "Tokens per successful outcome tell you [the] fuel efficiency of your interface", but "fuel efficiency is worthless if you can't reach your destination", hence per successful outcome, not per outcome (08:09–09:18) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]). See [[Token Efficiency]].
- Do not compare it globally, only within a user journey or task class: web scraping is cheap, debugging a responsive layout is intricate and legitimately costs more (09:18–10:02) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Internal dashboard slide (test run of 30 March 2026, agent `gemini_cli`, model `gemini-pro-latest`, serving mode "Skills (CLI)"): average uplift +37% (47% → 84%), assertions passed 161 → 283 of 341, activation 100% (26/26 tasks), guidance consumed 96% (25/26 tasks), with per-use-case bars; short bars show where to work next. "Even an imperfect measurement is better than simply doing gut-driven decisions" (vendor-internal numbers, 10:02–10:57) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Three levers on token burn (slide "Optimizing the interface surface") (10:57–13:17) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]):
  - Tool categorization: "do not show everything to everyone"; specialist tools such as Chrome extension debugging sit behind command-line flags.
  - Slim mode: only about three tools (select page, navigate page, evaluate script); "high risk / high reward with regards to TPSO", because fewer tools can mean extra turns or a missing capability (network requests cannot be read through evaluate script).
  - A CLI with nearly the same functions, so the agent can chain commands: grep the accessibility tree and pipe the control's ID into a click command, keeping post-processing on the machine instead of in the model ("more efficient if the path is clear"). See [[Code Mode]].

### Lesson 2: errors as recovery playbooks

- Every error costs tokens in retries, so error recovery is a spectrum (slide "Beyond simple failure messages") (13:18–15:30) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]):
  - Explain the reason: "Unable to navigate back in the selected page" gained a last sentence, "History entry to navigate to not found", which let the agent self-heal without a human. (The description gives the rewritten form as "Cannot navigate back, no previous page in history".)
  - Pro-active detours to counteract training data: the Lighthouse audit tool's description says it "excludes performance. For performance audits, run `start_performance_trace`".
  - Diagnostic playbooks: a troubleshooting skill that triggers when `list_pages`, `new_page` or `navigate_page` fail or the server will not start, and walks human and agent through setup.

### Lesson 3: descriptions for discovery

- The initial design was one monolithic `debug_webpage` tool that took a prompt, "neat from an engineering perspective" but agents could not compose behaviors; splitting it into 25 tools traded that for choosing among 25 (15:30–16:10) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- "97% of tools have 'quality smells'" (slide, arXiv 2602.14878): "the schema is the UI for the agent". Longer descriptions cost context, and small models get biased toward tools they should not use, so it is a trade-off; the uncontroversial part is to state the tool's core function and clear activation criteria (16:10–17:22) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]). See [[Tool Engineering]].
- Example: the performance start-trace tool's description names "core web vitals, LCP, INP, CLS", so an agent asked to improve page load connects it to the tool; "an endless quest for minimum viable description" as models and harnesses change (17:22–18:00) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Skills help for intricate workflows but "are not free lunch": pile in too many and agents call them when they should not and the context grows; "the trade-off is shifting, it's not disappearing" (18:03–18:41) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]). See [[Agent Skills]].

### Lesson 4: never trade trust for convenience

- Autoconnect lets a developer share their live Chrome session with a coding agent such as Claude Code. Users asked to stop the "allow" prompt each time, a clear win in traditional UX, but the team kept the friction by design after reasoning about [[Simon Willison]]'s [[Lethal Trifecta]] (18:43–19:42) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).
- Tiered trust for browsing agents (slide) (19:42–21:32) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]):
  - Tier 1, local dev environment: human in the loop, access to local data, the human's own Chrome profile, granted time-bound. All three trifecta legs meet here, so the human must consent every time.
  - Tier 2, CI: data separation (containers, a dedicated Chrome profile), connected through the remote debugging port.
  - Tier 3, full internet access ("YOLO mode"): as tier 2 plus domain allowlists and prompt-injection mitigations, since any web page can inject the agent.
  - A local tier-1 agent and a tier-3 research fleet may share a tool like Chrome DevTools for agents but "shouldn't share [anything] else" of the security model. See [[Agent Permissions]].

### Takeaways

- "Agent experience is now part of your user experience": an agent is another user segment with non-functional requirements (efficiency, discoverability, security, stability). Four takeaways: measure fuel efficiency with TPSO, turn errors into recovery playbooks, audit descriptions for intent, never compromise trust for convenience. "Agents are our next users. Let's help them help us" (21:32–22:24) ([[raw/tools/ai-engineer/2026-06-05-building-agent-interfaces-lessons-from-chrome-devtools-mcp-f]]).

## Entities

- Google Chrome DevTools team (speaker's team; no page, one talk). [[Gemini]] (Gemini CLI demo), [[Claude Code]], [[Simon Willison]] (lethal trifecta post). Codex, OpenClaw, Lighthouse (plain mentions).

## Concepts

- [[Tool Engineering]], [[Token Efficiency]], [[Agent Tool Protocols]], [[Model Context Protocol]], [[Agent Skills]], [[Code Mode]], [[Lethal Trifecta]], [[Agent Permissions]], [[Computer Use]], [[Phase Boundaries]].

## Notable Quotes

- "Fuel efficiency is relatively worthless if you can't reach your destination." (08:49)
- "The schema is the UI for the agent." (16:10)
- "The trade-off is shifting, it's not disappearing." (18:28)

## Transcript Corrections

- 02:09 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 02:09 "Open Claw" → "OpenClaw" (VOCABULARY.md)
- 04:25 "the dump zone" → "the dumb zone" (VOCABULARY.md)
- 04:50 "IMP" → "INP" (slide: "LCP, INP, CLS")
- 15:30 "debug webpage" → "`debug_webpage`" (description)
- 19:42 "the lethal tri factor" → "the lethal trifecta" (VOCABULARY.md)
- 20:40 "prompt check chain text" → "prompt injection" (context; slide "prompt injection risk")
- 20:40 "don't prompt injection mitigations" → "do prompt injection mitigations" (context)
- 20:40 "the leaf trajectory factor" → "the lethal trifecta" (context)
- 12:24 "a code model" → "code mode" (inference, context)

## Open Questions

- The transcript has no speech between 05:54 and 08:09; that part is reconstructed from slides only.
- The +37% uplift dashboard is an internal test of one configuration (Gemini CLI with skills over the CLI); what changed between the two runs is not stated.
- The 97% "quality smells" figure comes from a paper cited by arXiv number only (2602.14878); the wiki has not ingested it.
