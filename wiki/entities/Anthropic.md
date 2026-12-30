---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-24-ai-writes-the-code-so-whats-left-for-engineers-laurie-voss-a]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-07-14-the-engineer-of-the-future-is-the-person-who-chooses-what-is]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[Claude Code]]", "[[Claude Agent SDK]]", "[[Model Context Protocol]]", "[[Context Engineering]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Tool Engineering]]", "[[Evaluation Engineering]]", "[[Validation Engineering]]", "[[Long-Running Agents]]", "[[Structured Outputs]]", "[[OpenAI]]", "[[Cognition]]", "[[Google ADK]]", "[[2026-11-30 Harness Engineering Research]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Addy Osmani]]", "[[Agentic AI Foundation]]", "[[Agent Skills]]", "[[Code Mode]]", "[[Context Compaction]]", "[[Graph Engineering]]", "[[Agent Benchmarks]]", "[[Factory Metrics]]", "[[Context Rot]]", "[[Memory Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Offline Memory Consolidation]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[Thariq Shihipar]]", "[[Bash Is All You Need]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[Lydia Hallie]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-07-06 Field Guide to Fable]]", "[[Fable]]", "[[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Abhishek Bhardwaj]]", "[[2026-07-13 From Fork to Fleet]]", "[[Agent Sandboxing]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Ash Prabaker]]", "[[Generator-Evaluator Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-labs, llm-agents]
aliases: []
---

Anthropic is the AI company behind Claude and its products claude.ai, [[Claude Code]] and Claude Cowork ([[2026-11-30 Harness Engineering Research]]), and the [[Claude Agent SDK]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]). Its engineering blog and docs are a main source in this wiki on agent patterns, context engineering, tool design, evals, multi-agent systems and long-running harnesses ([[2024-12-19 Building Effective Agents]]; [[2025-09-29 Effective Context Engineering for AI Agents]]).

## Details

### Published guidance

- "Building Effective Agents" (2024-12) separates workflows (predefined code paths) from agents (the LLM directs its own process) under the name "agentic systems" ([[2024-12-19 Building Effective Agents]]). Across dozens of customer teams, the most successful implementations used simple, composable patterns, not complex frameworks ([[2024-12-19 Building Effective Agents]]).
- For SWE-bench it spent more time optimizing tools than the overall prompt ([[2024-12-19 Building Effective Agents]]).
- Claude's Research feature is an orchestrator-worker multi-agent system: an Opus 4 lead with Sonnet 4 subagents beat single-agent Opus 4 by 90.2% on an internal research eval ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- It published principles for tool design and an agent-driven tool improvement process ([[2025-09-11 Writing Effective Tools for Agents]]).
- It views context engineering as the natural progression of prompt engineering ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- It published an initializer-agent plus coding-agent harness for coding across many context windows with the Claude Agent SDK ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- It published agent eval guidance: grader types, pass@k vs pass^k, and 20-50 initial tasks ([[2026-01-09 Demystifying Evals for AI Agents]]).
- It maintains Claude prompting best-practices docs on platform.claude.com ([[2026-11-30 Claude Prompting Best Practices]]).
- "Building multi-agent systems: when and how" (2026-01-23): multi-agent designs "typically use 3-10x more tokens"; split by context, not by job title; three cases where multi-agent wins (context protection, parallelization, specialization) ([[2026-11-30 Orchestration Engineering Research]]).
- The Claude Agent SDK workshop's resources slide points to two engineering posts: "Building agents with the Claude Agent SDK" (2025-09-29) and "Code execution with MCP: Building more efficient agents" (2025-11-04); neither is ingested here ([[2026-01-05 Claude Agent SDK Workshop]]).
- Its "Anthropic way to build agents" on the [[Claude Agent SDK]]: Unix primitives (bash and the file system), agents that build their own context, and code generation for non-coding tasks (see [[Bash Is All You Need]]) ([[2026-01-05 Claude Agent SDK Workshop]]).

### Evals and validation

- A statistical approach to evals (2024-11) and an infrastructure-noise study (2026-02-05) ([[2026-11-30 Evaluation Engineering Research]]).
- Behavior eval tools Bloom (2025-12-19) and Petri ([[2026-11-30 Evaluation Engineering Research]]).
- Structured outputs entered beta on 2025-11-14 ([[2026-11-30 Validation Engineering Research]]).
- Constitutional Classifiers (early 2025) cut jailbreak success from 86% to 4.4% with 23.7% compute overhead; the next generation (January 2026) claims about 1% compute overhead and 0.05% refusals on harmless traffic. These are vendor figures ([[2026-11-30 Validation Engineering Research]]).
- It describes the agent loop as gather context, take action, verify results: "Verification is how agents check their work before responding" ([[2026-11-30 Validation Engineering Research]]).

### Products and safety

- It uses three isolation patterns by product: an ephemeral gVisor container (claude.ai), an OS-level sandbox with human approval (Claude Code), and a full local VM that mounts only the chosen folder (Claude Cowork) ([[2026-11-30 Harness Engineering Research]]).
- It builds its internal GitHub and Slack automations, such as an issue-triage bot, on the Claude Agent SDK, and does not run YOLO mode internally ("we just have a higher security posture") ([[2026-01-05 Claude Agent SDK Workshop]]).
- Safety for agents is a "Swiss cheese defense": model alignment, harness permissions (including an AST parser for bash) and sandboxing ([[2026-01-05 Claude Agent SDK Workshop]]).
- Internal practice as [[Lydia Hallie]] describes it (November 2026): "dozens of sessions at the same time, running for hours", sessions that orchestrate other sessions, every PR reviewed first by Claude in a fresh context (not the authoring session) with separate agents verifying each bug, and human review scaled by risk (none for docs and copy, one reviewer for most changes, two for risky ones) ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- An Anthropic study published in August 2026 (1,053 paid testers, one dangerous command swapped in per session): about 14% of people caught it, auto mode blocked 89% ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Makes the [[Fable]] models, rolled out from July 2026 as a new class beside Opus ([[2026-07-06 Field Guide to Fable]]).
- [[Thariq Shihipar]] describes two habits of the company: models "are grown, not designed", learned empirically "closer to a biology than a physics"; and a culture in which "tradeoffs are not real": do all of it and force reality to show the trade-off ([[2026-07-06 Field Guide to Fable]]).

### Applied AI on long-running agents (May 2026)

- [[Ash Prabaker]] and Andrew Wilson of the Applied AI team say model and harness releases "are like co-evolving": each model shipped with harness changes, Claude Code began as an experiment to inform model training, and gaps found with a harness are trained into the model so the harness part can later be removed ([[2026-05-18 Build Agents That Run for Hours]]).
- Anthropic builds its one-shot demo apps with a planner, generator and evaluator harness and experiments with the same patterns in post-training (RL); it deleted half of that harness when Opus 4.6 shipped ([[2026-05-18 Build Agents That Run for Hours]]). See [[Generator-Evaluator Loop]].
- "Anthropic in general" reads agent traces by hand, with Claude passes over traces only as a first pass; for the Claude for Chrome harness the team navigated pages with eyes closed to empathize with the model. Internal ideas are adopted bottom-up, and Anthropic "regularly unships things as well" ([[2026-05-18 Build Agents That Run for Hours]]).

### Cited in talks

- [[Robert Brennan]] ([[OpenHands]], July 2026): "when Anthropic was testing Mythos, one of the Mythos instances actually managed to break out of its sandbox" and gained internet access; his evidence that "sandboxing is not a panacea" ([[2026-10-12 Sandboxes Aren't Optional]]).

- Patrick Debois's slides relay that merged changes a day at Anthropic grew from 2,500 to 30,000+ between May and September 2026, that source control and CI are "developer infrastructure built for human scale", that agents wait on a person for ~80% of interactive session time, and that an Anthropic Frontier Red Team lab experiment "consistently saw a multiagent turf war" ([[2026-12-14 Multiplayer Software Factories]]).
- [[Lydia Hallie]], an Anthropic employee, gives the same throughput figure: "about 2,500 changes a day in May to more than 30,000 a day in September", from an Anthropic blog post in October ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Addy Osmani]], also at Anthropic, confirms "about 2,500 changes all the way back in May" against about 30,000 a day in October 2026, and describes the review workflow behind it: Claude does a first-pass review that tries the change like a real user (end-to-end tasks, a browser, tools, lint); hooks run on edits and study the diffs; taste and best practice are codified in shared `CLAUDE.md` and `AGENTS.md` files the reviewer consults; "people are responsible for checking on the agent's evidence" (videos, screenshots). The claude.ai refresh, which a case study says tripled its performance, took about 3,000 PRs from engineers, designers and other functions. Anthropic doesn't "really mind so much" if Claude is labeled as a PR's author, but the person who started the run owns the change. Anthropic leans on end-to-end, property and visual verification tests to merge changes automatically ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- [[Laurie Voss]]'s slides (October 2026): "80%+ of merged production code is written by Claude" at Anthropic, and an Anthropic postmortem on bugs that got past "multiple human and automated code reviews as well as unit tests, end-to-end tests, automated verification, and dogfooding" ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]).
- Voss's earlier talk (July 2026): Nicholas Carlini's C compiler (16 agents, about 2,000 sessions, compiled the Linux kernel) had no human in the loop but "still a human on the loop", who wrote the test harness; Carlini warned it is easy to watch tests pass and assume the job is done. Anthropic's automated security reviewer says in its README it "is not hardened against prompt injection attacks and should only be used to review trusted PRs". Stripe's 50-million-line Ruby migration in a day appeared in Anthropic's Fable launch materials ([[2026-09-30 The Death of the Code Review]]).

## Relationships

- Makes [[Claude Code]] ([[2026-11-30 Harness Engineering Research]]) and the [[Claude Agent SDK]] ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- Its June 2025 multi-agent post and [[Cognition]]'s "Don't Build Multi-Agents" frame the [[Multi-Agent Systems]] debate ([[2026-11-30 Orchestration Engineering Research]]).
- Treats compaction as context management, not memory, where [[Google ADK]] writes compaction summaries into the durable session ([[2026-11-30 Memory Engineering Research]]).
- [[Thariq Shihipar]] works there on the Claude Agent SDK ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Lydia Hallie]] works there on developer relations for [[Claude Code]] ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Addy Osmani]] is credited to Anthropic in the title of his July 2026 World's Fair keynote; his slides cite an Anthropic study (52 engineers) of 17% lower comprehension when learning through AI-generated code ([[2026-07-14 The Engineer of the Future Chooses What Is Worth Doing]]).

## Open Questions

- Its claude.ai sandbox is an ephemeral gVisor container ([[2026-11-30 Harness Engineering Research]]); [[Abhishek Bhardwaj]] (OpenAI, July 2026) argues gVisor still leaves a two-step exploit chain to the host kernel and recommends microVMs ([[2026-07-13 From Fork to Fleet]]). See [[Agent Sandboxing#Open Questions]].
