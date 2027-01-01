---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]"]
related: ["[[Agent Skills]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[Tool Search]]", "[[Progressive Disclosure]]", "[[Self-Improvement Loop]]", "[[Memory Engineering]]", "[[Context Engineering]]", "[[Claude Code]]", "[[2026-01-12 Your MCP Server Is Bad]]"]
supersedes: []
superseded_by: []
tags: [tools, mcp, agent-skills, context-engineering, enterprise]
aliases: [500 Skills Zero Fine-Tuning, LinkedIn CAPT, Contextual Agent Playbooks and Tools, Ajay Prakash Talk]
---

A 20-minute talk in the Context Engineering track of AI Engineer World's Fair (1 July 2026, posted 9 September 2026) by Ajay Prakash (Senior Staff Engineer, LinkedIn) on CAPT, "Contextual Agent Playbooks and Tools": one internal [[Model Context Protocol|MCP]] server, preinstalled on every LinkedIn laptop, that serves both tools and playbooks (instructions returned as tool output, the same idea as [[Agent Skills]]) to any coding agent. Agents improve stale playbooks by opening PRs, and three meta-tools (search, get_schema, execute) replace the full tool list so the server scales past the 30 to 40 tools where he says MCP degrades ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

Video: https://www.youtube.com/watch?v=9wZpvF3QleU

## Key Points

### The goal: an on-call incident handled end to end

- The opening scenario: an engineer gives an error-spike alert link to [[Claude Code]] or GitHub Copilot; the agent fetches company instructions for debugging, then instructions for the specific service, pulls logs and metrics, finds the root cause, proposes mitigation and applies it after the engineer confirms, updates the incident system and opens a PR for the root-cause fix, "in matter of few minutes" instead of hours (00:40–02:48) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### Why coding agents failed inside LinkedIn

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-05-48.jpg]]

- Models are trained on open-source repos and know nothing of LinkedIn's thousand-plus repos, internal frameworks at every layer and custom infrastructure (its own databases, experimentation and tracking platform, configuration system); new engineers need a week-long boot camp for these. Agents hallucinated or got stuck, prompting them took longer than coding by hand, and "a lot of engineers went back to manual coding" (03:23–05:49) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).
- The bar: any agent (Cursor, Claude Code, GitHub Copilot) should ship code engineers can trust, correct and as good as an engineer's (05:49–06:30) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### An internal MCP server, starting with code search

- In early 2025 the team built an internal MCP server; the first tool was LinkedIn's code search (keywords, custom filters, regex across thousands of repos), so agents could find how things are done internally. Docs, Jira, Slack, data platforms and feature flags followed, with a compounding effect: an engineer can hand the agent PRDs, design docs and Jira tasks together (06:34–08:27) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### Why tools alone were not enough

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-08-26.jpg]]

- Three context gaps (slide: "Tools alone aren't enough. Long-running tasks need the right context"): tribal knowledge scattered across docs, wikis and Slack, often outdated or duplicated, so agents "hit dead ends or hallucinate"; context overload, as more tool output fills the window, forces compaction and loses what was found; no durable memory, so "every session starts from zero" (08:30–10:34) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### Playbooks: instructions served as tools

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-12-10.jpg]]

- "Procedural memory, served via MCP" (slide). A playbook appears to the agent like any tool, with a name and description; invoking it returns its instructions and context as the tool output, and the agent then calls the relevant tools. Slide examples: `airflow_dag_authoring` ("Set up env · Author DAG · Validate") and `feature_flag_cleanup` ("Verify rollout · Remove refs · Clean helpers") beside `code_search` and `feature_flag_tool`, for a request such as "Set up an Airflow DAG to compute daily active users on feed last week" (10:38–12:10) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).
- Anyone at LinkedIn can write a playbook, check it into a repository and make it available to everyone (12:10) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).
- Two rules: a playbook is self-contained (one specific task, which helps the agent pick the right one), and a big playbook is broken into smaller ones that it references, which gives reuse and "progressive discovery of context" (12:27–13:53) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]). See [[Progressive Disclosure]].
- "Playbooks are very similar to skills but we developed this entire system around playbooks even before skills was a thing"; the difference he claims is that serving them over MCP captures organizational context "without much of a setup" (13:53–14:23) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### The loop that keeps playbooks fresh

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-14-22.jpg]]

- Flywheel slide: (1) engineer runs a playbook, (2) agent notices something outdated, (3) engineer asks the same agent to update it, (4) agent edits the playbook and opens a PR, (5) a human approves; "every new learning flows back into the playbook". Agents are encouraged to list learnings, outdated or missing information at the end of each session (14:23–15:34) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]). See [[Self-Improvement Loop]].

### Architecture: one local MCP server, local and central playbooks

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-17-14.jpg]]

- One local MCP server, preinstalled on every LinkedIn laptop and auto-updated every hour, serves tools (code search, data, logs, CI/CD, docs), central playbooks (cross-cutting workflows) and local playbooks checked into a repo under `playbooks/`, picked up only when the agent works in that repo. One server gives central authentication and telemetry used to improve the ecosystem (15:34–17:16) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### Three meta-tools to scale past the MCP limit

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-18-24.jpg]]

- MCP "cannot scale beyond 30 or 40 tools without degrading" context or performance, so the server exposes only `search` (find tools and playbooks by keywords and tags), `get_schema` (fetch the schema of the chosen tool or playbook) and `execute` (run it with the right inputs). LinkedIn controls each agent's system instructions, which teach efficient search (17:23–18:27) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]). See [[Tool Search]].
- Usage (vendor-reported): over 8,000 daily users, over 1,300 tools and over 600 playbooks, used by product managers, designers and TPMs as well as engineers (18:27–19:01) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

### Takeaways

![[raw/assets/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents/00-19-04.jpg]]

- "It's not enough to hand engineers AI coding tools and hope productivity follows": treat quality and reliability as first-class from day one ("Don't rely on vibe coding"), and build the right infrastructure for agents to navigate the company's knowledge and act securely with guard rails (19:05–20:02) ([[raw/tools/ai-engineer/2026-09-09-500-skills-zero-fine-tuning-linkedins-playbook-for-ai-agents]]).

## Entities

- LinkedIn (speaker's company; no page, one talk). [[Claude Code]], Cursor, GitHub Copilot (the agents served). [[Model Context Protocol]].

## Concepts

- [[Agent Skills]], [[Agent Tool Protocols]], [[Tool Search]], [[Progressive Disclosure]], [[Self-Improvement Loop]], [[Memory Engineering]] (procedural memory), [[Context Engineering]].

## Notable Quotes

- "Procedural memory, served via MCP." (slide, 10:38)
- "Playbooks are very similar to skills but we developed this entire system around playbooks even before skills was a thing." (13:53)
- "Every new learning flows back into the playbook." (slide, 14:22)

## Transcript Corrections

- 00:20 "AJ" → "Ajay" (slide: Ajay Prakash)
- 00:40 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 03:59 "wipe code" → "vibe code" (VOCABULARY.md, slide "Don't rely on vibe coding")
- 06:34 "MCB" → "MCP" (context)
- 07:02 "rejects" → "regex" (VOCABULARY.md)
- 07:27 "Jiraa" → "Jira" (context)
- 07:56 "PRDS" → "PRDs" (VOCABULARY.md)
- 14:49 "self-arning loop" → "self-learning loop" (context)
- 14:49 "once it gets upload" → "once it gets approved" (inference from the slide's "A human approves")
- 18:27 "TPMS" → "TPMs" (context)

## Open Questions

- The video title says "500 skills"; the talk and description say over 600 playbooks and about 1,300 tools. Probably different snapshot dates.
- "Zero fine-tuning" in the title is not discussed in the talk; the whole approach is context, not model changes.
- The 30-to-40-tool ceiling for MCP is the speaker's experience, not a measurement; compare Anthropic's rule of thumb to use tool search above about 10 tools ([[Tool Search]]).
- No numbers on quality (accepted PRs, incident time) beyond "minutes instead of hours" and usage counts.
