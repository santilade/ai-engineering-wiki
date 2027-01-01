---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]"]
related: ["[[AI Product Engineering]]", "[[Antigravity]]", "[[Gemini]]", "[[Generative UI]]", "[[Multi-Agent Systems]]", "[[Bitter Lesson]]", "[[Capability Overhang]]", "[[Agent Permissions]]", "[[Evaluation Engineering]]", "[[Software Factory]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]"]
supersedes: []
superseded_by: []
tags: [product, agent-harness, multi-agent, generative-ui, google-deepmind]
aliases: [Get Out of the Models Way, Kevin Hou Talk, Antigravity 2.0 Talk]
---

A 19-minute AI Engineer World's Fair talk (30 June 2026, posted 27 September) by Kevin Hou, who leads part of the engineering team on Google DeepMind's [[Antigravity]]. The principle is "scaling with intelligence": "as the model gets better, so should your product", or "give Messi the ball and get the heck out of the way". He traces coding-tool primitives by era (2022 autocomplete, 2024 agents, 2025 agent managers, 2026 agent teams), recalls the hard calls (giving AI a terminal, removing chat from Windsurf, splitting Antigravity's agent manager from its IDE), and presents the 2026 building blocks: dynamic subagents led by Gemini 3.5 Flash through `/teamwork`, sidecars (a plugin protocol for long-lived listeners such as webhooks and cron), and [[Generative UI]] rendered on the fly. Examples: an OS kernel that runs Doom (93 subagents, 12 hours, under $1,000) and automated side-by-side eval analysis with 100 parallel hypothesis agents ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).

Video: https://www.youtube.com/watch?v=buHC7bQE1X4

Figures are Google's own (vendor-reported).

## Key Points

### Antigravity and Antigravity 2.0

- Antigravity is Google's agent coding product for technical and non-technical users, launched November 2025, "unapologetically agent first": an IDE with an agent manager for orchestrating many agents, then a CLI extracted from the agent (01:15–01:59) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- Antigravity 2.0 (Google I/O, May 2026) decoupled the agent manager from the IDE into two applications; the manager is "mission control" with subagents, worktrees, scheduled tasks and voice mode (01:59–02:48) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).

![[raw/assets/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity/00-02-20.jpg]]

### Scaling with intelligence

- His lesson since 2022: "as the model gets better, so should your product", and the frontier of whatever model you serve should be visible in the product (02:50–03:16) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Bitter Lesson]].
- Primitives by era: 2022 autocomplete and chat sidebars (embeddings, rules files, syntax-tree parsing, all deterministic because that is what models could handle); 2024 agents (MCP, custom tools, permission systems); 2025 agent managers running many agents in parallel (skills, hooks, artifacts); 2026 agent teams (03:20–04:15) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).

### Battle scars: taking away what users love

- "It's really hard to take away something that users love": giving AI a terminal drew fears of an agent deleting the code base, but permission systems and better models made users faster and safe (04:25–05:15). Removing the chat sidebar from Windsurf in favor of an agent only drew angry users; multistep agentic research and execution became the paradigm anyway (05:17–05:48) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Agent Permissions]].
- Today's bet: "the IDE is to the agent manager what the debugger was to the IDE", useful when you need to go a layer deeper; agent orchestration ("agent teams ... swarms ... software factories") is the future (05:55–06:23) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Software Factory]].

![[raw/assets/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity/00-05-48.jpg]]

### Where new primitives come from

- Slide "2026 Primitives for Agent Teams": subagents, agent-to-agent communication, generative UI, scheduled tasks, sandboxing, triggers, sidecars (06:26) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- Does a product team force new primitives or find them by using the model? "Kind of both". Inside Google DeepMind the research-product flywheel means Antigravity 1.0's parallel agents taught Gemini to manage a team; Gemini 3.5 Flash (April 2026) is "really good at leading teams", faster and cheaper on the Pareto curve (06:42–08:15) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Gemini]].

### Agent teams with /teamwork

- `/teamwork` (public preview) unleashes a team: the user states the task (the lead agent asks for more until it is clear), and the lead manages a team of arbitrary size, dynamically generating specialized subagents (front end, back end, infrastructure, QA, design) that work independently and may use a different model chosen by the lead (08:15–09:21) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Multi-Agent Systems]].
- Status on demand as generative UI: ask for a kanban or a timeline view and Flash renders it on the fly (09:25–09:50) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- Projects built: a browser raw-photo editor and a messaging app, each with hundreds of subagents over almost half a day; the hero run built an OS kernel from scratch that runs Doom. Slide: 93 subagents, 12 hours, 15K+ model requests, 2.6B tokens, under $1K of API credits (09:50–11:10) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).

![[raw/assets/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity/00-10-48.jpg]]

### Automating side-by-side eval analysis

- Researchers compare control and experiment rollouts, find the deltas and their causes, then iterate; traditionally "a lot of Jupyter notebook elbow grease" (11:10–12:25) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- With an internal Antigravity and a skills file, researchers automated 90% of the workflow: the agent computes the delta from Google's monorepo, a research specialist proposes a hundred hypotheses for it, one subagent per hypothesis investigates in parallel, and the result is a report plus an interactive generative UI to filter and slice. Slide: manual means hand-engineering a labelling judge, typing prompts per pipeline phase and writing an async pool for 100+ judge processes, "O(hours)"; agentic means a single prompt, an agent-built subagent graph, generative UI via the sidecar plugin system, shared with the Gemini research team as a skills file, "O(minutes)" (12:25–14:15) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Evaluation Engineering]].

![[raw/assets/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity/00-13-26.jpg]]

### The three building blocks

- Dynamic subagents: "no two subagents are the same"; the main agent configures, prompts and seeds them, runs them in parallel in sandboxes or remote execution, in any specialized role; as the model gets smarter the team gets more specialized and collaborative (14:26–15:08) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- Sidecars: a new plugin protocol, long-lived utilities the model can run and edit itself that listen to the outside world and set their own triggers: SMS, webhooks, cron jobs, GitHub PRs, conversation triggers, review agents, always-on assistants. Antigravity's scheduled tasks already run on it; the spec was due "later this summer" (15:10–16:05) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]).
- Generative UI: "human written specialized UIs are kind of dead"; at almost 900 tokens a second on Antigravity (he says 10x faster than many frontier experiences), Flash renders charts, dashboards, tables and one-off widgets inline rather than from templates or HTML files, even Doom (16:05–16:53) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[Generative UI]].

![[raw/assets/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity/00-15-08.jpg]]

- "Not fixed in plastic": like Steve Jobs removing the iPhone keyboard whose buttons "are the same for every application", Antigravity skipped heavy infrastructure and mechanical UIs for sidecars and generative UI. "Shipping features is now quite easy"; the product question is which primitives will scale with the next, faster and cheaper model (16:55–18:01) ([[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]). See [[AI Product Engineering]].

## Entities

- [[Antigravity]], [[Gemini]] (3.5 Flash), Google DeepMind. Windsurf (his earlier product; plain mention). No Kevin Hou page (first source featuring him).

## Concepts

- [[AI Product Engineering]], [[Generative UI]] (created from this and the MCP Apps talks), [[Multi-Agent Systems]], [[Bitter Lesson]] (scaling with intelligence), [[Capability Overhang]], [[Agent Permissions]], [[Evaluation Engineering]], [[Software Factory]].

## Notable Quotes

- "Give Messi the ball and get the heck out of the way." (00:47)
- "As the model gets better, so should your product." (02:50)
- "The IDE is to the agent manager what the debugger was to the IDE." (05:55)
- "Human written specialized UIs are kind of dead." (16:05)

## Transcript Corrections

- 00:32 "anti-gravity" → "Antigravity" (title, slides)
- 01:24 "Kevin How" → "Kevin Hou" (title)
- 02:50 "AIG" → "AIE" (AI Engineer; context)
- 04:47 "son of Anton" kept: the Silicon Valley (TV) AI that deletes a code base (slide image)
- 07:50 "Gemini 3.5 FL" → "Gemini 3.5 Flash" (slide)
- 07:55 "paro curve" → "Pareto curve" (VOCABULARY.md)
- 08:16 "command/teamwork" → "`/teamwork`" (description)
- 08:55 "sub aents", "multi- aent" → "subagents", "multi-agent" (context)
- 09:28 "canban" → "kanban" (context)
- 10:20 "Verun" kept as heard (colleague, unverified spelling)
- 12:26 "monor repo" → "monorepo" (context)
- 13:26 "handineering" → "hand engineering" (slide "Hand engineering a labelling judge")
- 18:20 "Swix" → "swyx" (VOCABULARY.md)

## Open Questions

- Token count for the OS-kernel run: 2.6B on the slide, "two billion" in speech and "2 billion" in the description; the slide figure is used.
- The sidecar spec was promised for summer 2026; no later source in the wiki confirms its release.
