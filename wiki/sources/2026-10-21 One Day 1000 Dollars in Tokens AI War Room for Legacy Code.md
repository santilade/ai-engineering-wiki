---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]"]
related: ["[[Enterprise AI Adoption]]", "[[Inner Loop and Outer Loop]]", "[[Model Routing]]", "[[Fable]]", "[[Human-in-the-Loop]]", "[[Factory Metrics]]", "[[Frontier Development]]", "[[Software Factory]]", "[[Anthropic]]", "[[Claude Code]]"]
supersedes: []
superseded_by: []
tags: [enterprise, org-design, software-factories, legacy-code, model-routing]
aliases: [AI War Room for Legacy Code, FleetKit, GEICO War Room, One Day 1000 in Tokens]
---

An 18-minute AI Engineer New York talk (13 October 2026, leadership session, posted 21 October) by Ford Prior, senior staff engineer and tech evangelist in GEICO's claims technology group (about 300 engineers). Coding at GEICO got fast while the outer loop of decisions, sign-offs and context stayed slow, so he built a "multiplayer AI-native war room": the decision makers and experts, one driver, and fleets of Claude agents steered by FleetKit, a markdown rulebook built with Anthropic. The bet was one day and $1,000 of tokens to map a legacy claims domain end to end and ship one real change; he ran it three times, on rentals, damages and salvage ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

Video: https://www.youtube.com/watch?v=DouK81O8R3o

Results are GEICO's own (self-reported); FleetKit was co-developed with Anthropic and was not open source at the time.

## Key Points

### The outer loop

- Slide "The shape of things to come": before agents, people do every stage; today agents took the build stage and time is reclaimed; in the AI-native SDLC, agents run every stage and a person signs off after each (after Anthropic's AI-Native SDLC Workshop) (00:20–00:52) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- GEICO is "a risk management company", so risk management is in how it builds software; the inner loop (task, code, test) sped up, in Gene Kim's terms, but the outer loop (system, context, owners, dependencies, intent, review, deploy, operate) did not; slide quote "AI doesn't fix a team; it amplifies what's already there" (DORA 2025) (00:52–01:36) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]). See [[Inner Loop and Outer Loop]].
- Claims technology turns a loss into a resolution (first notice, coverage, triage, liability, damage, payment, subrogation, salvage). Six months earlier the backlog showed engineers had about 25% of their time for major work (semantic-version majors) after patches and minors; GEICO-managed agents on several harnesses and models took patch and minor work from spec to deployment, aiming to raise major work to 75% (slide; their estimate) (01:36–03:44) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- Major work is "stuck behind the speed of collaboration and intelligence": the right people in a room at the right time, and the ability to weave all variables together with fact-checking and code analysis as fast as decisions come up (03:48–04:36) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-00-46.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-00-52.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-03-44.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-04-04.jpg]]

### The war room and the bet

- The war room (slide): decision makers, a driver and subject-matter experts, on an AI-native productivity suite (comms channels, an unnamed interactive design tool, code repositories), wired to workflows, skills, MCPs (including enterprise MCPs) and agent fleets; slide quote "Every developer in this room is now an engineering manager and lead architect" (Anthropic AI-Native SDLC Workshop) (04:38–05:22) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- The bet (slide "One day to UAT"): a $1,000 budget for the day; map one domain fully with deep context (graph representations of the business topology and the legacy code, millions of lines); propose one serious change (agent-callable APIs into legacy claims systems); ship an MCP live in UAT by a 4 PM demo, with product and tech signed off; production rollout and other systems still stand (05:23–06:33) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- Three missions, using the uplift, transform, reimagine taxonomy of Anthropic's code-modernization plugin: rentals (uplift: extend an existing API; the agent connected data to give customers up-to-date rental information, saving about 8,500 calls a month); damages (transform: new agent-callable APIs to unlock a larger workflow); salvage, the most complex (reimagine: a fully vetted migration plan with API specs and design mock-ups, green-lit by product and tech at every level, and a production bug found) (06:33–08:24) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-04-36.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-06-28.jpg]]

### The magic mix: portable tools, company-specific work

- Slide "The magic mix": from the vendor, [[Fable]] (frontier intelligence), [[Claude Code]] (harness and built-in tools), FleetKit (how a mission runs: stages, gates and state any agent can resume) and the code-modernization plugin, all "portable: no protocol, method, schema or policy names GEICO"; from GEICO, a domain repo (context: knowledge base, standards and past decisions; judgment: people at every gate) and an org repo (method: skills such as legacy-code rules, verify before deciding, the outer-loop sweep; tools: MCPs, CLIs and the internal coding agent). "The tools are the portable part. The right side is the work every company does for itself" (08:24–09:42) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- Keeping context, method and judgment in repos lets agents and humans both add to and correct them (09:21–09:42) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-08-24.jpg]]

### FleetKit

- A structured collection of rules, protocols and instructions in markdown, optimized for the Claude harness running Fable and for architecture transformation, "one level above" the system prompt; he doubts models before about Opus 4.8 could follow it (09:47–10:43) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- Slide "FleetKit turns Claude from canvas to factory": the driver sets the mission in a Claude Code session running Fable; it breaks the goal down and dispatches leaders to research and choose an approach; everything goes to a human-in-the-loop queue (GitHub issues would do) where people and agents comment; once approved, builders do the work, tracked with Beads; the output is a "material change" (a change request or code change) (10:43–11:55) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]). See [[Human-in-the-Loop]].

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-09-42.jpg]]

### Inside the war room

- The mission adopts or creates a Slack (comms) channel for the war room; the agent pings roster members by role when it lacks, say, product details, and at each milestone of its nine-step process produces a worksheet (HTML via Claude Artifacts that people fill in and that autosave) or a design document (architecture visualizations that did not exist before, editable in a diagramming tool and read back by the agent) (11:55–13:24) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- The artifacts were high quality: questions that surfaced unconsidered edge cases rather than "dumb questions", and diagrams teams kept afterwards (13:24–14:02) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- Tools (slide "War Room tools"): cloud agents doing code deep-dives, mapping and graphing of legacy domain-specific languages, and local sub-agents on the driver's laptop with its MCP servers (many not yet in production); a bindings file describes the laptop's tools to FleetKit (14:02–15:06) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- "The driver's laptop was the runtime" (slide): nine `/fleetkit:` steps (boot, scope, research, target, plan, build, test, deploy, maintain), mostly forked from Anthropic's open-source code-modernization plugin, each with an artifact at the gate and Python scripts that verify prerequisites; human input is heavy early and lighter late (15:06–15:58) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-13-40.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-14-50.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-15-06.jpg]]

### Lessons and next steps

- Do not let Claude running Fable set up crons to check on work: each launches a Fable session and burns the budget; prompt caching was "way higher" than he expected; some quirky sub-agent behaviour (15:58–16:25) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).
- "Our last mile only needed Sonnet 5.5" (slide): the test wrote 5 real legacy read APIs from the spec, 3 tries each, scored by how many response fields matched the version engineers shipped; Sonnet 5.5 at max effort was cheapest at $0.06 a task and scored highest (about 87%), while every other model and effort level scored 82–87%, up to Fable 5.1 at $2.80 (16:25–16:48) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]). See [[Model Routing]].
- Next (slide): enhanced gate enforcement (his biggest expected win), harness and model updates, optimized search and ontology over context that was plain markdown, audio as a data source (he took notes by hand), and FleetKit for marketing, comms, legal and sales. "Set the example": drive it, control cost (verify admin and user-level access to up-to-date token spend, ideally budgeting), make it yours; "hill-climbing AI still needs divine intervention": humans pick the next hill while agents climb the current one (16:48–18:24) ([[raw/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p]]).

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-15-58.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-17-56.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-21-one-day-1000-in-tokens-an-ai-war-room-for-legacy-code-ford-p/00-18-04.jpg]]

## Entities

- GEICO (speaker's employer, part of Berkshire Hathaway; no page). Ford Prior (no page, first source featuring him). [[Anthropic]] (FleetKit collaboration, code-modernization plugin), [[Claude Code]], [[Fable]]. Plain mentions: Gene Kim, DORA, Beads, Slack, Figma, draw.io, Obsidian.

## Concepts

- [[Enterprise AI Adoption]] (hub: speeding up the outer loop), [[Inner Loop and Outer Loop]] (Gene Kim's sense), [[Human-in-the-Loop]] (HITL queue, worksheets, people at every gate), [[Model Routing]] (Sonnet 5.5 for the last mile), [[Factory Metrics]] (self-reported results), [[Frontier Development]] (decision speed as the bottleneck), [[Software Factory]] ("canvas to factory").

## Notable Quotes

- "We're a risk management company and risk management is baked into everything that we do." (00:52)
- "Developing software looks less like playing in a canvas and more like working in a factory." (11:12)
- "Find some group in your organization that doesn't know how to make decisions, deploy this, drive it, control the cost, make it yours." (17:56)

## Transcript Corrections

- 00:52 "Geico" → "GEICO" (slide)
- 09:47, 11:28 "Fleet Kit" → "FleetKit" (slide)
- 10:17 "Opus 48" → "Opus 4.8" (VOCABULARY.md)
- 10:43 "beads" → "Beads" (VOCABULARY.md)
- 12:24, 13:24 "Cloud Artifacts", "Cloud Code" → "Claude Artifacts", "Claude Code" (VOCABULARY.md)
- 14:50 "code monetization plugin" → "code-modernization plugin" (slide)
- 16:25 "Fable or uh Sonnet 5.5 wrote it just as good as if not better than Fable" → "Sonnet 5.5 wrote it as well as or better than Fable" (slide "Our last mile only needed Sonnet 5.5")
- 02:05 "32 pizza teams" kept as heard: probably a count of two-pizza teams (Inference; not used as a number)
- 17:14 "graphify" kept as heard [?]: an unnamed graphing tool

## Open Questions

- Output is described, not measured beyond the one model benchmark and the 8,500 calls a month: no cost breakdown of the $1,000, time to production after UAT, or defect data.
- The 25% to 75% major-work shift is a target estimate on the slide, not a result.
- The benchmark is five APIs, three tries each, on one task type; it supports routing this last mile to a cheaper model, not a general ranking (see [[Model Routing]]).
