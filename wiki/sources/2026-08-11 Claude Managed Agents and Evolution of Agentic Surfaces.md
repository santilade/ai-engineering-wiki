---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]"]
related: ["[[Claude Managed Agents]]", "[[Anthropic]]", "[[Claude Agent SDK]]", "[[Brain and Hands Separation]]", "[[Harness Engineering]]", "[[Bitter Lesson]]", "[[Context Failure Modes]]", "[[Context Compaction]]", "[[Durable Execution]]", "[[Agent Observability]]", "[[Offline Memory Consolidation]]", "[[Generator-Evaluator Loop]]", "[[Agent Sandboxing]]", "[[Long-Running Agents]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Claude Tag]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, claude-managed-agents, anthropic, vendor]
---

A 31-minute talk by Gagan Bhat and Isabella Kai He ([[Anthropic]] Applied AI) at AI Engineer World's Fair 2026 (posted 11 August 2026). Agent surfaces went from the Messages API (tokens in, tokens out) to the [[Claude Agent SDK]] (a packaged harness) to [[Claude Managed Agents]] (harness plus production infrastructure). The design principle: "harnesses encode assumptions about what Claude cannot do on its own" and those assumptions go stale, as context resets for Sonnet 4.5's context anxiety did with Opus 4.5. Decoupling brain from hands gives reliability, a durable session log and 60% faster P50 time to first token. Then an SRE-agent demo, four lessons and two frontier features, dreaming and outcomes. Vendor talk ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). Video: https://www.youtube.com/watch?v=K0X9QDRkIdg

## Key Points

### Surfaces

- Tasks grew from answering a question to completing a task to owning an outcome. Messages API (with Claude 3): every customer hand-rolled the agentic loop, then faced six production problems: hosting and scaling, session management, file system, execution isolation, credentials, observability (01:52–05:20) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-05-12.jpg]]

- The Agent SDK packaged Claude Code's harness (loop, file-system tools, sandboxing) but left credentials and hosting to you. Managed Agents: "you own the product, you own the task, you own your context"; Anthropic runs the brain (agentic loop with caching and compaction, plus Claude) and the hands (a sandbox spun up on demand), plus credentials, sessions, observability and hosting (03:42–06:54) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Claude Managed Agents]].

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-06-26.jpg]]

### Harnesses go stale

- "Harnesses encode assumptions about what Claude cannot do on its own" (context resets, compaction management). Slide: "Sonnet 4.5 required harness edits to work around context anxiety": the agent rushed to finish as it sensed the limit, skipping steps with headroom left; Anthropic added context resets. Opus 4.5 no longer showed it, so the fix became "dead weight", adding latency and sometimes discarding cache wrongly. "When the model moves and the harness doesn't, it degrades the agent" (07:02–09:26) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Context Failure Modes]] and [[Bitter Lesson]].

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-08-26.jpg]]

- Some customer harnesses are rigid, built around older models, and take "weeks or even months" to migrate; design for tomorrow's model capabilities and keep the harness agile. Managed Agents is "a harness built to evolve": independent components (session, harness, sandbox, tools and MCP, orchestration) that can be swapped while the architecture stays stable (09:26–10:25) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Harness Engineering]].
- Long-running asynchronous agents (Claude Code, [[Claude Tag]] internally) need context engineering, a secure sandbox, reliability over hours or days, and parallel workflows (10:25–11:16) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Long-Running Agents]].

### Brain, hands, session

- First version: agent loop and tool execution in one container per session, so the first token waited on container setup and either half failing killed the agent. Now the brain is "a single service running thousands of sessions that survives crashes" and the hands are provisioned on demand; a dead sandbox is replaced and retried, a dead brain resumes from the session log (11:16–12:55) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Brain and Hands Separation]].

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-12-18.jpg]]

- Three primitives: agent (model, prompt, tools, MCP servers, skills, guardrails), environment (cloud or self-hosted sandbox; many sessions can share a definition, each with its own container) and session (a durable, resumable record of every interaction) (12:59–13:51) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).
- Four session states: idle (waiting for input), running, rescheduling (transient error, auto-retry) and terminated (unrecoverable). "State lives in the session log, not in any process, so a harness or sandbox can be replaced mid-run and pick up from the last event" (13:51–14:46) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Durable Execution]].

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-14-44.jpg]]

- In most harnesses the context window and the session are the same thing, so context Claude discards is gone; with a separate session log the harness can read slices back in after Claude edits or discards them (14:46–15:50) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Context Compaction]].
- The developer keeps context management and domain expertise (system prompts, skills, tools): what separates a coding agent from a legal or go-to-market agent (15:50–16:59) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

### Demo: an SRE agent

- An "SRE Investigator" for a checkout P99 latency spike at 10x baseline on a dashboard called Atlas: agent (`claude-opus-4-8`, system prompt, agent toolset with bash, read and grep, an MCP toolset for the dashboard), environment (cloud, limited networking, `allowed_hosts` only the MCP server), uploaded application logs mounted into the sandbox, and a session. Claude greps the logs, pulls metrics and recent deploys via MCP, reads the diff and names the root cause (a deploy that removed a cache so inventory lookups ran one DB query per cart item); the console shows the full event trace (17:14–21:26) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-19-50.jpg]]

### Lessons from the field

- (1) Keep credentials away from the agent: vaults outside every container, decrypted and fetched per call at tool execution, so "the model never sees your security tokens" (22:00–22:50) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Agent Sandboxing]].
- (2) Don't block reasoning on container startup: decoupled, reasoning starts at once and the container builds in parallel, or is skipped if no tools are needed; measured 60% faster time to first token at P50 and over 90% at P95 (vendor-reported) (22:50–24:17) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-23-58.jpg]]

- (3) The session log feeds observability and self-improvement: the same play-by-play events serve a trace UI, memory, and dreaming (24:17–25:24) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Agent Observability]].
- (4) Security for tool execution: because hands are separate, they can run in the customer's VPC (self-hosted sandboxes with the customer's own control plane and policies); MCP tunnels keep MCP servers on a private network with only outbound calls to the agent loop (25:24–26:45) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

### Frontier features

- Dreaming: a periodic batch over the day's session transcripts and the current memory state extracts insights and reorganizes memory so "the next day's agent sessions are automatically more intelligent"; with memory, part of a planned "unified memory system", including organization-scale memory of team runbooks (27:28–28:55) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Offline Memory Consolidation]].
- Outcomes: the user defines success criteria and failure cases as a rubric; a separate grader agent scores the output and the agent retries until it passes (28:55–30:07) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]). See [[Generator-Evaluator Loop]].

![[raw/assets/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga/00-28-54.jpg]]

- Close: "harnesses have become the limiting factor to what models can achieve"; Managed Agents aims to close the gap between products on static harnesses and what models can do (30:07–31:04) ([[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]).

## Entities

- [[Claude Managed Agents]], [[Anthropic]], [[Claude Agent SDK]], [[Claude Tag]]. Gagan Bhat and Isabella Kai He: no pages (single source).

## Concepts

- [[Brain and Hands Separation]], [[Harness Engineering]], [[Bitter Lesson]], [[Context Failure Modes]], [[Context Compaction]], [[Durable Execution]], [[Long-Running Agents]], [[Agent Observability]], [[Agent Sandboxing]], [[Offline Memory Consolidation]], [[Generator-Evaluator Loop]].

## Notable Quotes

- "Harnesses encode assumptions about what Claude cannot do on its own" (07:31).
- "When the model moves and the harness doesn't, it degrades the agent" (slide, 08:58).

## Transcript Corrections

- 00:01 "Gagen", "Gogen", "GoGan", "Goan", "Goagan" → "Gagan" (description, title slide)
- 00:01, 00:22 "Enthropic", "entropic" → "Anthropic" (VOCABULARY.md)
- 00:48 and throughout "cloud managed agents", "claw manage agents" → "Claude Managed Agents" (slides; VOCABULARY.md)
- 02:08 "claw 3" → "Claude 3" (context)
- 18:19 "S sur investigator", "cloud opus 48" → "SRE Investigator", `claude-opus-4-8` (code on screen)
- 18:34 "bash gp and blob" → "bash, grep and glob" (context; code shows bash, read, grep)
- 19:02 "allow us hosts" → `allowed_hosts` (code on screen)
- 29:08 "greater agent" → "grader agent" (slide "Grader")

## Open Questions

- Which model had context anxiety? This talk's slide pins it on Sonnet 4.5 and says Opus 4.5 no longer showed it. In [[2026-05-18 Build Agents That Run for Hours]] a slide says it was "largely gone" with Opus 4.5, while Ash Prabaker says Opus 4.5 "exhibited really bad context anxiety" and Opus 4.6 does not. Two slides now agree on Sonnet 4.5 → Opus 4.5; Prabaker's remark looks like the slip (Inference).
- The 60%/90% time-to-first-token gains are Anthropic's measurement without a stated workload.
