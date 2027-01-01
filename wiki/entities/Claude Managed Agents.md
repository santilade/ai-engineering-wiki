---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-02-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-08-18.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]", "[[raw/tools/ai-engineer/2026-04-27-gateways-are-all-you-need-karan-sampath-anthropic]]", "[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[Anthropic]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Orchestration Engineering]]", "[[Letta]]", "[[Tejas Kumar]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[CJ Avilla]]", "[[Harrison Stall]]", "[[Brain and Hands Separation]]", "[[Multi-Agent Systems]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Code Review Agents]]", "[[Offline Memory Consolidation]]", "[[Long-Running Agents]]", "[[Graph Engineering]]", "[[Tool Poisoning]]", "[[Model Routing]]", "[[Self-Improvement Loop]]", "[[Human-in-the-Loop]]", "[[Progressive Disclosure]]", "[[Prompt Injection]]", "[[2026-10-18 Stop Telling Agents How]]", "[[Automatic Prompt Optimization]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Lance Martin]]", "[[Claude Tag]]", "[[Generator-Evaluator Loop]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[Agents as Distributed Systems]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-12-13 Keep the Harness Own Your Inference]]", "[[2026-04-27 Gateways Are All You Need]]", "[[2026-07-23 Notion's Token Town]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, anthropic, products, tools]
aliases: [Managed Agents, Anthropic Managed Agents, Claude Managed Agent, Flows, Claude Managed Agents Flows, Managed Agents Flows]
---

Claude Managed Agents is [[Anthropic]]'s hosted agent API (beta in late 2026): you define an agent (model, system prompt, tools), an environment and a session, and Anthropic runs the agent loop, caching and compaction on its side. [[Tejas Kumar]] calls it "a harness as a service, harness as an API" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Details

- API shape in Kumar's `managed.ts` (November 2026, `client.beta`, "not fully production ready"): "Agent, environment, session: three API calls, made once, on the first line" (`client.beta.agents.create`, `client.beta.environments.create`, a session); the client sends `user.message` events and follows `client.beta.sessions.events.stream` until the agent goes idle ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Custom tools: a tool declared with `type: "custom"` runs on the caller's machine ("Its function never leaves this laptop"), so a local permission gate still applies; the hosted environment's sandbox can stay unused and closed to the internet ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Kumar's framing: Anthropic does "all the things we just talked about" (compaction and the rest) server side "and they say, trust me, bro, it works"; it is "exactly what we built but running on someone else's infrastructure with someone else's control" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Before Claude Code dynamic workflows, Managed Agents needed a developer-configured coordinator and subagent roster (Latent Space, via the research notes) ([[2026-11-30 Orchestration Engineering Research]]).
- On Letta's own FrontierMemory benchmark (15 tasks, late October 2026), Claude Managed Agents scored 33.3% against Letta Dream's 73.3%; one task moves a score by about 6.7 points ([[2026-11-30 Memory Engineering Research]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-53-22.jpg]]

### Positioning and design ([[Lance Martin]], June 2026)

- Slide with axes "Harness" and "Deployment": the Messages API has neither, the [[Claude Agent SDK]] and Tool Runner give a harness, Sandboxes give deployment, and Managed Agents (released "since April") packages "both the harness as well as all the managed deployment infrastructure"; the API surface shifted with longer task horizons ([[2026-07-22 Claude for Long-Horizon Tasks]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-02-06.jpg]]

- Architecture: first built with harness and sandbox in one container, then decoupled into a stateless harness, an append-only session log, containers as hands and credentials in a vault, so a crash loses no session ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Brain and Hands Separation]].
- Outcomes is the verifier primitive, the counterpart of goal in [[Claude Code]]: a measurable end state graded in an independent context, and the loop exits only when the verifier confirms it. Martin's parameter-golf run on Outcomes stopped after exactly 20 iterations that met the benchmark's criteria; Opus 4.7 reached val_bpb 1.2178 and a frontier model about 1.16 ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Generator-Evaluator Loop]].

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-08-18.jpg]]

- Dreaming: a periodic batch process over the transcripts of agents' daily sessions that updates the memory state, so "next day's agent sessions are automatically more intelligent" (slide, "Dreaming Docs") ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Offline Memory Consolidation]].

### Flows and safety controls (October 2026)

- Timeline from Anthropic's [[Harrison Stall]]: Managed Agents shipped in April 2026; "multi-agent V1" (May) needed every subagent defined and each thread listened to; **Flows** (dynamic workflows inside Managed Agents) shipped in October 2026. A lead agent writes a phased plan and "the platform runs it durably as one run. You watch it, budget it, and stop it" ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Enable it with `multiagent={"type": "multiagent_20261001", "workflows": {"type": "enabled"}}` on `agents.create` and a first `user.message` that says "Run a workflow: ..."; Claude creates subagents on the fly, or you preconfigure specialists. About 1,000 agents per flow, one level of nesting, subagents in separate session threads that share a file system but cannot message each other directly ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Versus Claude Code dynamic workflows (slide): started by a schedule, a webhook or a user in your product instead of you at a terminal; watched by "Nobody. Events, a budget and one interrupt stand in"; "Survives restarts. Finished steps never re-run." "Prototype it at your terminal. Ship it as a Flow." ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Controls: a session `budget` (list price in whole US cents; a "budget reached" event pauses the run, and raising it resumes without redoing work), a `user.interrupt` event, `permission_policy` `auto` or `always_ask` per toolset, per-tool `enabled` flags for agent and MCP toolsets, credential vaults injected at the egress proxy with `allowed_hosts`, limited networking in the environment, and a durable event log a reviewer agent can read ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Brain and Hands Separation]] and [[Agent Permissions]].
- Other parts named in the workshop: custom tools, deployments (scheduled sessions), Outcomes (a result, a rubric and a budget), Dreams (memory consolidation over past sessions), memory stores, the Files API, MCP tunnels over Cloudflare tunnels, a Terraform provider, self-hosted sandboxes (Flows supported) and templates started from Claude Code with `/claude-api managed-agents-onboard <template>` (`watchlist-scanner`, `bug-hunter`, `explainer-video-maker`) ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Internal head-to-heads against a single agent (staging, blind judge, October 7 and 8, 2026): the watchlist Flow caught 88% of the day's real events against 52% and won 17 to 1 in blind judging at $33 to $46 against $7 for 25 tickers; Bug Hunter found 29.7 against 27.0 of 30 planted bugs ([[2026-10-16 Why One AI Agent Isn't Enough]]).

![[raw/assets/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h/00-12-08.jpg]]
### Design principles and field lessons (Applied AI, June 2026)

- Gagan Bhat and Isabella Kai He ([[Anthropic]] Applied AI, World's Fair 2026): surfaces evolved from the Messages API (hand-rolled loop plus six production problems: hosting, sessions, file system, isolation, credentials, observability) to the Agent SDK (packaged harness) to Managed Agents ("you own the product, the task, your context"). Principle: "harnesses encode assumptions about what Claude cannot do on its own" and go stale; Managed Agents is built as swappable components (session, harness, sandbox, tools and MCP, orchestration) ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Session state machine: idle, running, rescheduling (transient error, auto-retry), terminated; state lives in the session log, so the harness can also read discarded context back in. Decoupling brain from hands gave 60% faster time to first token at P50 and over 90% at P95 (vendor-reported). Lessons: vault credentials outside every container, don't block reasoning on container startup, one session log for observability and dreaming, self-hosted sandboxes in the customer's VPC and MCP tunnels for private MCP servers ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Demo: an SRE investigator (`claude-opus-4-8`, bash/read/grep toolset plus an MCP toolset, environment with `allowed_hosts` limited to the MCP server, uploaded logs) traced a 10x P99 checkout spike to a deploy that removed a cache (N+1 queries) ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).

- Inference: the "managed agent capability" Notion launched on the day of Sarah Sachs's keynote (July 2026), in which a Claude agent scopes a Notion task and writes a PR, is probably Managed Agents running inside Notion; the talk does not name it ([[2026-07-23 Notion's Token Town]]).

## Relationships

- [[Lance Martin]] works on it ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- Product of [[Anthropic]]; Kumar ports his hand-built harness to it to frame build versus buy: buy the loop, caching and compaction, sessions that survive a deploy and streams that resume; build the tool registry, gates, phases and budgets ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering]] and [[Durable Execution]].
- Compared on memory with [[Letta]] and the [[OpenAI Agents SDK]] ([[2026-11-30 Memory Engineering Research]]).
- See also: [[2026-05-17 Harnesses in AI a Deep Dive]].
- Reaches enterprise MCP servers through a secured connection to an MCP gateway in the customer VPC, which Sampath says runs in production internally and with customers (April 2026) ([[2026-04-27 Gateways Are All You Need]]).
- See also: [[2026-05-14 Make Your Own Event-Sourced Agent Harness]].

## Open Questions

- Nesting: Stall says dynamic workflows allow "arbitrarily complex nested sets of agents" but also that Flows support "just one layer of nesting" today ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Agent count: Anthropic's speakers give about 1,000 agents per flow ([[2026-10-16 Why One AI Agent Isn't Enough]]), while the research notes call third-party claims of "up to 1,000 subagents" (for Claude Code dynamic workflows) unverified ([[2026-11-30 Orchestration Engineering Research]]).
- Memory: Letta's benchmark scored Managed Agents at 33.3% ([[2026-11-30 Memory Engineering Research]]); the workshop presents Dreams as the product answer for memory across sessions ([[2026-10-16 Why One AI Agent Isn't Enough]]) but gives no numbers. [[Lance Martin]]'s June 2026 evidence for dreaming is an anecdotal Pokémon example (five of five raw-memory replicates fell through a trapdoor, dreaming fixed it) plus unnamed internal evals ([[2026-07-22 Claude for Long-Horizon Tasks]]); none of it is compared with Letta's numbers.
