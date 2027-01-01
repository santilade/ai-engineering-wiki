---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]"]
related: ["[[MCP Apps]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Engineering]]", "[[Structured Outputs]]", "[[OpenAI]]", "[[2026-04-19 The Future of MCP]]", "[[2026-06-15 Why MCP and ChatGPT Apps Use Double Iframes]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, generative-ui, tool-engineering]
aliases: [Give the Model Data Give the User a UI, MCP Apps at Indeed, Dustin Mihalik Talk]
---

A 15-minute talk in the Context Engineering track of AI Engineer World's Fair (1 July 2026, posted 9 September 2026) by Dustin Mihalik, a tech fellow at Indeed working on AI platform, guardrails and gateways, on lessons from building [[MCP Apps]] for Claude, ChatGPT and Indeed's own job-seeker agent, Career Scout. A UI gives branding, an apply button and in-chat details, but the naive version is a black box to the model and even made the product worse: with a results widget the model searched once and stopped exploring. His three rules: show the model everything you show the user, tell the tool description a UI exists, and (superseding both) separate data processing from UI rendering, with a plain search tool plus a render tool that takes IDs ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

Video: https://www.youtube.com/watch?v=lbaXnx0KLA8

## Key Points

### Why a UI: text results and the linking problem

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-01-18.jpg]]

- A text answer to "barista in Austin" works but carries no Indeed branding, and getting Claude or ChatGPT to link out is hard "cuz they don't want you to leave their environment": "it took us a ridiculous number of hours and evals to make sure that Claude would consistently link to things" (01:22–02:34) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-02-34.jpg]]

- With MCP Apps and OpenAI's Apps SDK, Indeed controls the card: an apply button, what to highlight, and a "view details" modal with the full job so the user never leaves the chat, "a win-win" for both companies (02:34–03:13) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

### Rule 1: anything shown to the user goes to the model as data

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-04-20.jpg]]

- If the widget loads its data by calling existing APIs, the model has "no idea what data is being displayed", so follow-ups such as "tell me about the first result" or "rank this list of companies" fail. Some MCP apps just inject HTML and call APIs, "a big black box for the model" (03:13–04:32) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-04-32.jpg]]

- In the MCP Apps spec a tool returns both `structuredContent` (the data, as a text-based MCP tool would) and `_meta.ui.resourceUri`, the path to the HTML; keep them in sync as the API changes (04:32–05:00) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]). See [[Structured Outputs]].

### Rule 2: tell the description a UI exists

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-05-00.jpg]]

- Otherwise the model narrates the same results in text under the widget. A line at the top of the tool description, "Results are automatically displayed to the user as UI components", covers most cases, and the model then writes a short summary ("the results are shown above with apply links"); a "battle" between UI and model text remains, steered by descriptions (05:06–06:16) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-06-22.jpg]]

### Interactions the model cannot see

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-07-20.jpg]]

- Clicks (apply, view details) are invisible too: after opening one job's modal, "write a cover letter for this job" fails because the model does not know which job. The fix is `app.updateModelContext()`, which passes a string (in MCP Apps a single string, so multiple events must be appended); the docs' example writes a shopping cart's items and total as markdown (06:16–08:13) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

### Rule 3: separate data processing from UI rendering

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-09-12.jpg]]

- Hard requests (one title across many relocation cities, highest pay, excluded industries) are where text MCP shines: Claude runs 10 or 15 searches, filters, and builds a table. With the results widget, Claude called it once, saw results already displayed, and did not dig deeper, nor would it show ten carousels (08:19–09:40) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-10-18.jpg]]

- "This supersedes all the other rules"; the wording is from [[OpenAI]]'s Apps SDK documentation (slide: data tools return `structuredContent` for model reasoning; render tools take the prepared data and attach the component template) (09:40–10:47) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

![[raw/assets/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal/00-11-02.jpg]]

- Indeed's split: `search_jobs` returns no UI and can be called any number of times; a `render_jobs_widget` takes a list of IDs (or the data itself), so Claude can search a hundred jobs, filter to five and show those. Render-tool descriptions say where the data comes from and in what format ("always call one of these three tools first") (10:50–11:56) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).
- The same split fits e-commerce (explore products, render a few) and maps (find five addresses, render them) (11:56–12:39) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).
- Let the render tool carry the model's reasoning: take an ID plus a reason the job fits, or a highlighted passage of the description, so the model adds "extra character" to the UI (12:39–13:34) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

### Takeaways

- Data first: decide what data the model gets and can work with, and let rendering be "a result of the model exploring the data", the opposite of thinking of MCP Apps as "how I put UI into ChatGPT". And small composable tools: several simple search tools and one or two render tools (a list, one highlighted job), with simple descriptions so the model is not overloaded (13:34–15:08) ([[raw/tools/ai-engineer/2026-09-09-mcp-apps-give-the-model-data-give-the-user-a-ui-dustin-mihal]]).

## Entities

- Indeed (speaker's company; Career Scout, its job-seeker agent; no page). [[OpenAI]] (Apps SDK documentation). Claude, ChatGPT (hosts).

## Concepts

- [[MCP Apps]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Tool Engineering]], [[Structured Outputs]].

## Notable Quotes

- "Anything shown to the user should be provided as data to the model." (slide, 04:20)
- "Separate data processing from UI rendering." (slide, 10:18)

## Transcript Corrections

- 00:13 "Dustin Macholic" → "Dustin Mihalik" (title slide, video title)
- 00:52 "chat chat GPT" → "ChatGPT" (context)
- 02:34 "apps SDK" → "Apps SDK" (OpenAI documentation slide)
- 07:20 "MCP abstract" → "MCP Apps" (inference, context)
- 07:20 "update model context" → "`updateModelContext`" (slide)
- 08:51 "Sonic 5" → "Sonnet 5" (VOCABULARY.md)

## Open Questions

- The "the widget made the model stop exploring" finding is one team's observation on Claude in mid-2026, without numbers; whether other hosts behave the same is not shown.
- How Indeed evaluates link consistency ("a ridiculous number of hours and evals") is not described.
