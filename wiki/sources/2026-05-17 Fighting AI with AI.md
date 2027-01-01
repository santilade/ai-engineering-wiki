---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]"]
related: ["[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Test-Driven Development]]", "[[Agent Observability]]", "[[Error Analysis]]", "[[Bash Is All You Need]]", "[[Claude Code]]", "[[Prompt Engineering]]", "[[Multi-Agent Systems]]"]
supersedes: []
superseded_by: []
tags: [evals, ai-sre, debugging, coding-agents, software-factories]
aliases: [Fighting AI with AI, incident.io AI SRE Debugging]
---

A 17-minute talk at AI Engineer Europe (posted 17 May 2026) by Lawrence Jones, founding engineer at incident.io, on using coding agents to debug an AI SRE whose investigations run hundreds of prompts over logs, metrics, traces and code. Three internal tools: a CLI that lets agents read and edit huge eval YAML files, used in a red-green prompt runbook; every debugging UI downloadable as a file system for a sandboxed [[Claude Code]] session; and an analysis pipeline where about 25 parallel sub-agents each analyse one backtested investigation before a clustering stage. Video: https://www.youtube.com/watch?v=L2r6vLlLgs8

## Key Points

### Why humans can't debug it alone

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-01-50.jpg]]

- incident.io's goal is to fully automate production investigations. At the start of an incident the AI SRE runs hundreds of telemetry queries over logs, metrics, traces and past incidents, cross-references the codebase and posts a root-cause report. Judging whether one report is right takes a human about an hour of reading the incident and postmortem, and behind it are "hundreds, if not thousands, of prompts", across customer accounts that all differ (01:02–03:02) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-03-30.jpg]]

- The constructs assumed (from his LDX3 2025 talk): prompts and evals in development, traces, scorecards and Pulse in production, datasets, leaderboards and backtests for evolving the system (03:02–03:40) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Evaluation Engineering]].

### 1. Evals agents can work with

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-05-00.jpg]]

- "Evals for me are AI unit tests": each takes a prompt, input data and grading criteria. They live in YAML next to the Go prompts (incident.io writes everything in Go) and prove a prompt change works before merge. A contrived pirate-speak prompt shows matchers (looks like pirate speak; meaning preserved), cases and a results table (04:01–05:29) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-05-58.jpg]]

- Problems: production data is hard to use verbatim (only a whole incident reproduces the bad behaviour); a "steal an eval" button imports a production case into the repo, but the YAML files grow to megabytes, too big for engineers or agents, whose context fills on a read; and there was no workflow from "this broke" to "here's a proven fix" (05:36–06:32) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Eval Datasets]].
- The fix is a small CLI, "eval tool", that lists the test cases in a suite file and gets, edits, replaces or adds one, so agents can work with eval suites without loading them (06:59–07:28) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-08-14.jpg]]

- Red-green prompt development, a runbook (or skill) for a coding agent: red, start with a failing eval that captures the broken behaviour; modify the prompt, tools or agent configuration; green, run the evals to confirm the fix without breaking other scenarios; then a final pass consolidates the prompt, because repeated fixes make prompts "massive and really really difficult to maintain" (07:28–08:14) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Test-Driven Development]], [[Prompt Engineering]].

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-08-42.jpg]]

- Demo on a real prompt that turns questions into Loki log queries: the agent lists 23 existing cases by section, spots a gap (trace-ID lookups need a minimal stream selector), adds a case with placeholder values, runs with `--print-all-actuals`, fixes the expected values, reruns with `--repeat 3` and accepts 2 of 3 on the semantic query check (67%, inside the runbook's stated 60–80% typical range) while deterministic checks pass 100% (08:14–08:39) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

### 2. Debugging UIs as downloadable file systems

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-09-46.jpg]]

- Red-green only helps if you know which prompt to change. The incident chatbot's agent architecture: 9 agents, about 50 tools, 25+ prompts, 3 levels deep; each investigation step unpacks into possibly hundreds of prompts and tool calls, so a small early error can end in a wrong root cause analysis that nobody can trace back. The UIs built for humans work, but humans lack the time and agents cannot use them (08:42–10:52) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Multi-Agent Systems]], [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-11-34.jpg]]

- Following Claude Code's lesson that agents are "fantastic at using file systems", every AI system's debug view downloads as a self-documenting file tree (a chatbot thread: `conversation.md`, `thread.md`, `scorecard.md`, a README with IDs, statistics and usage, and per-interaction `request.md`, `response.md`, `actions.yaml` and `trace/` with spans and full span inputs). Traces render to ASCII much as in the UI (11:03–11:52) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Bash Is All You Need]].

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-11-52.jpg]]

- The loop: scoring or a customer reports a bad experience; download it into a sandboxed Claude Code with the codebase; "Read this trace, tell me what happened, what went wrong?"; "I want it to do X instead, what change should I make?"; the agent walks the prompt and tool hierarchy to the place to change; fix the bug or use the red-green runbook (11:52–12:47) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Claude Code]].
- "File systems are exceptionally good agent context": an MCP server or a computer-use agent over the UI "wouldn't have been half as effective" as bulk download plus grep (16:04–16:30) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

### 3. Analysis pipelines over backtests

- A daily backtest runs a batch of investigations on incident.io's own account and many customer accounts and rolls up one number (for example 86% accurate RCA on their account), which says neither why it went up nor down (12:47–13:17) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-13-40.jpg]]

- About 25 full investigations are about 25 hours of human analysis; with downloads, that expertise goes into runbooks (13:17–13:40) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-13-46.jpg]]

- A "scrapbook" repo holds a markdown playbook run by Claude Code: stage 0 preflight (sequential, interactive: verify directory, backtest, baseline and codebase; write `scope.md`), stage 1 per-investigation analysis (parallel, one sub-agent per investigation: diagnosis, evidence assessment, capability gaps, question analysis, comparison with baseline, telemetry classification), stage 2 cohort clustering (one agent: performance, failure-mode, incident-type, evidence-flow, capability-gap, telemetry-effectiveness and system-evolution clusters), stage 3 synthesis (opportunities, telemetry aggregation, change impact), stage 4 finalization (notable changes, executive summary); reference files include a failure taxonomy, metrics glossary and statistical-validation notes (13:40–14:22) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]). See [[Error Analysis]].

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-14-22.jpg]]

- An example report (12 March 2026, 25 investigations, about 30 code changes over 16 hours): signal 79.0%, accuracy 79.6%, findings F1 78.3%, all above target; +4.6pp overall against baseline, but telemetry attribution −12pp. The key finding: the net gain hid a bimodal split, 6 investigations up about 48pp and 6 down about 29pp, almost all from one config change (low reasoning effort on the telemetry agent) that takes 5 minutes to revert and would lift accuracy to about 85–87% (14:22) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-15-20.jpg]]

- Principles: sub-agents for per-entity analysis; every agent's output in incremental files so runs can resume; analysis in stages; combine with the code so findings point to changes; make the code change from the loaded session and confirm with red-green (14:38–15:47) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

![[raw/assets/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident/00-16-30.jpg]]

- "These patterns generalise": AI systems quickly outrun human analysis; prioritise debugging through AI tools; file systems are exceptionally good agent context; turn complex analysis into AI runbooks (15:50–16:30) ([[raw/evals/ai-engineer/2026-05-17-fighting-ai-with-ai-lawrence-jones-incident]]).

## Entities

- [[Claude Code]] (sandboxed debugging sessions, playbook runner; Codex also mentioned). incident.io, Loki and LDX3 are plain mentions; Lawrence Jones has no page.

## Concepts

- [[Evaluation Engineering]], [[Eval Datasets]], [[Test-Driven Development]], [[Prompt Engineering]], [[Agent Observability]], [[Error Analysis]], [[Bash Is All You Need]], [[Multi-Agent Systems]].

## Notable Quotes

- "Evals for me are AI unit tests." (04:01)
- "File systems are exceptionally good agent context." (16:04)

## Transcript Corrections

- 00:15 "Laurence" → Lawrence (title, slide)
- 03:02 "LDX" → LDX3 (slide "LDX3 London 2025")
- 03:58 "Cloud Code", 08:14 "core code", 11:52 "called code", 12:19 "Cloud Cove" → Claude Code (slide, VOCABULARY.md)
- 03:58, 15:20 "Code X" → Codex (VOCABULARY.md)
- 04:23 "go prompts", "go incident.io" → Go prompts, Go at incident.io (context)
- 08:14 "low-key" → Loki (slide "prompt_log_query_loki.yaml")
- 10:11 "RC" → RCA (context)
- 12:19 "Eva runbook" → eval runbook (context)
- 16:04 "human use uh agents" → computer-use agents (context; Inference)

## Open Questions

- The 86% and 79.6% accuracy numbers are incident.io's own backtest metrics on its own and customers' accounts; how accuracy is scored is not explained.
- Accepting 2 of 3 passes on a semantic check as "within the expected range" makes the eval a soft signal; the runbook's 60–80% band is not justified in the talk.
- "Steal an eval" imports whole production incidents into the repo; how customer data in them is handled is not covered. Frames showing a private app URL, a private repository page and a service-account address were dropped.
