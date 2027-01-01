---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-11-22-build-the-workshop-before-the-software-factory-armin-ronache]]", "[[raw/software-factories/ai-engineer/2026-07-13-from-fork-to-fleet-designing-an-agent-sandbox-cloud-abhishek]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-11-11-225000-lines-of-tests-written-and-merged-by-agents-kush-agra]]", "[[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]", "[[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]", "[[raw/software-factories/ai-engineer/2026-05-12-give-your-agent-a-computer-nico-albanese-vercel]]", "[[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]", "[[raw/tools/ai-engineer/2026-08-02-mcp-tasks-async-why-arent-any-agents-supporting-them-corneli]]"]
related: ["[[Graph Engineering]]", "[[LangGraph]]", "[[Microsoft Agent Framework]]", "[[Claude Code]]", "[[Loop Engineering]]", "[[Long-Running Agents]]", "[[Memory Engineering]]", "[[Human-in-the-Loop]]", "[[Model Context Protocol]]", "[[LangChain]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-22 Build the Workshop Before the Software Factory]]", "[[Armin Ronacher]]", "[[Abhishek Bhardwaj]]", "[[Sandbox Persistence]]", "[[2026-07-13 From Fork to Fleet]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[Claude Managed Agents]]", "[[Harness Engineering]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]", "[[Agents as Distributed Systems]]", "[[2026-11-10 Your Sub-Agents Are a Distributed System]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-05-12 Give Your Agent a Computer]]", "[[2026-08-22 Agent Frameworks Considered Harmful]]", "[[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]", "[[MCP Tasks]]"]
supersedes: []
superseded_by: []
tags: [software-factories, graph-engineering, agent-runtime, tools]
aliases: [Checkpointing, Durable Agents]
---

Durable execution saves an agent run's state at each node or step, so a crash resumes the run instead of restarting it from zero. In 2025-2026 it became a main selling point of agent graph runtimes ([[2026-11-30 Graph Engineering Research]]).

## Explanation

- Save state at each node or superstep so a crash resumes, not restarts ([[2026-11-30 Graph Engineering Research]]).
- On Temporal, only workflow code must be deterministic; LLM calls and tool calls run as "Activities"; after a crash the event history replays, so the agent does not ask the LLM again for decisions already made ([[2026-11-30 Graph Engineering Research]]).
- Temporal writes the agent loop as a `while` loop in the workflow: each turn calls an LLM activity to choose the next action, then a tool activity. "The loop structure stays fixed while the LLM's choices vary." Multi-step plans can run each step as a child workflow ([[2026-11-30 Graph Engineering Research]]).
- The case for it: a plain loop's state is a message blob with no typed snapshot, and without checkpoints a crash restarts from zero ([[2026-11-30 Graph Engineering Research]]).
- Checkpoints and event histories are durable run state, which links this idea to [[Memory Engineering]] ([[2026-11-30 Graph Engineering Research]]).

## Examples

- [[LangGraph]] 1.0 (2025-10-22) focuses on the runtime: durable state, built-in persistence and a human-in-the-loop pause ([[2026-11-30 Graph Engineering Research]]).
- [[Microsoft Agent Framework]] 1.0 (2026-04-03) runs workflows in "supersteps" with a sync barrier and checkpoints at superstep boundaries ([[2026-11-30 Graph Engineering Research]]).
- [[Claude Code]] dynamic workflows save progress, so a stopped job resumes ([[2026-11-30 Graph Engineering Research]]).
- The [[Model Context Protocol]] Tasks feature (experimental in the 2025-11-25 spec, later an extension) supports long-running "call now, fetch later" tool calls ([[2026-11-30 Tool Engineering Research]]) ([[2026-11-30 Orchestration Engineering Research]]).
- Earendil ([[Armin Ronacher]], November 2026) argues for durable agents, and durable agents that create durable workflows when they orchestrate themselves: start, stop, suspend and bring back. Two reasons: agents running "on thousands of issues overnight" must restart themselves, where a two-minute task could be babysat; and cost, since cheaper flex-priced inference may leave minutes with no token, so the agent and its sandbox should be suspended rather than kept running ([[2026-11-22 Build the Workshop Before the Software Factory]]).
- Build versus buy ([[Tejas Kumar]], November 2026): what to buy in a harness "are all related to durability and durable execution": the loop, caching and compaction, "sessions that survive a deploy", "streams that resume", working "in case there's a network partition". He names Temporal, Inngest and Restate as companies whose "entire business is we make sure your loop always works", and [[Claude Managed Agents]] as a hosted harness; "you want someone you can sue if you lose money" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

- [[Claude Managed Agents]] Flows (October 2026): "Survives restarts. Finished steps never re-run." Customers had told Anthropic that with hand-built orchestration "Nothing survived restarts". When a budget cap is hit the run pauses, and raising the budget lets "the flow ... pick off like where it left off" with no work thrown away ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Duolingo's test-generation pipeline (Kush Agrawal, Nov 2026) runs on Temporal: agent sessions last seconds to hours and a crashed worker resumes; it uses cron-like schedules, composable child workflows (one per file) for fan-out, retries, timeouts and idempotency so a file is never run twice; workflows share state in S3. Duolingo's cloud coding agent, a layer over Claude Code and Codex, also runs on Temporal ([[2026-11-11 225000 Lines of Tests Written and Merged by Agents]]).
- Event-sourced harness (Jonas Templestein, Iterate, April 2026): a synchronous reducer rebuilds state from the event log and a separate after-append hook performs side effects, so a processor that restarts after 100 events catches up without re-sending old LLM requests ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]). See [[Agents as Distributed Systems]].
- "Restore context, not side effects" (Girish Konda, November 2026): on resume or retry, replay the handshake but never an uncertain tool call; mark unanswered calls "potentially executed" and read back by the effect's identity ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).
- Lou Bichard (Ona) names durable execution, with state machines and gates, as a building block of the missing agent coordination layer (April 2026) ([[2026-05-23 The Missing Primitive for Agent Swarms]]).
- [[Claude Managed Agents]] session states (June 2026): idle, running, rescheduling (auto-retry on transient errors) and terminated; "state lives in the session log, not in any process", so a harness or sandbox can be replaced mid-run ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Albanese's background coding agent ([[Vercel]], April 2026) maps each LLM step to a durable Vercel Workflow step that retries on failure, with resumable streams ([[2026-05-12 Give Your Agent a Computer]]).
- A kernel instead of a framework (Rémi Louf, .txt, July 2026): one append-only events table with a `caused_by` field is "the system's memory"; a queue counts agent attempts so a retry does not post the same Slack brief twice; content-addressed prompts and answers let any request be rebuilt and replayed, even against a different model ([[2026-08-22 Agent Frameworks Considered Harmful]]).
- MCP tasks on Temporal (Cornelia Davis, July 2026): the MCP spec requires tasks to be durable state machines, so her demo builds both the invoice server's business logic and the MCP client protocol handler as Temporal workflows; approval arrives as a signal, the flaky ERP is retried, and the flow survives servers that were down when the order was submitted ([[2026-08-02 MCP Tasks Why Aren't Any Agents Supporting Them]]).

## Related Ideas

- [[Graph Engineering]]: durable execution is a runtime property of graphs; a [[Human-in-the-Loop]] pause needs saved state to resume ([[2026-11-30 Graph Engineering Research]]).
- [[Sandbox Persistence]]: the same idea one level down. [[Abhishek Bhardwaj]] (OpenAI, July 2026) checkpoints the sandbox's disk (incremental block-level snapshots) so a run restores on another node after a failure or branches to explore alternatives ([[2026-07-13 From Fork to Fleet]]). Inference: run-state checkpoints do not bring back files the agent built, so long runs need both.
- [[Long-Running Agents]]: Inference: progress files, feature lists and git commits are an agent-written form of checkpointing, used when the runtime does not provide one.
- [[Loop Engineering]]: Temporal keeps the loop structure fixed in code while the model chooses each step ([[2026-11-30 Graph Engineering Research]]).

## Open Questions

- Determinism dispute: [[LangChain]] argues Temporal's determinism forces workarounds (worker versioning, patching) for non-deterministic LLM behaviour; Temporal answers that only orchestration code must be deterministic. Both are vendors; no neutral comparison is cited ([[2026-11-30 Graph Engineering Research]]).
