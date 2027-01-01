---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]", "[[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]", "[[raw/software-factories/ai-engineer/2026-05-23-the-missing-primitive-for-agent-swarms-lou-bichard-ona]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-09-19-operating-distributed-inference-systems-at-scale-nishant-gup]]", "[[raw/software-factories/ai-engineer/2026-08-22-agent-frameworks-considered-harmful-rémi-louf-txt]]", "[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]", "[[raw/enterprise/ai-engineer/2026-08-19-why-your-enterprise-tech-stack-isnt-ready-for-ai-agents-chri]]"]
related: ["[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Agent Observability]]", "[[Brain and Hands Separation]]", "[[Claude Managed Agents]]", "[[2026-11-10 Your Sub-Agents Are a Distributed System]]", "[[A2A Protocol]]", "[[Model Context Protocol]]", "[[Agent Verification]]", "[[2026-05-23 The Missing Primitive for Agent Swarms]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[Inference Control Plane]]", "[[2026-08-22 Agent Frameworks Considered Harmful]]", "[[2026-09-03 Tethered Our Agents Are Us]]", "[[2026-08-19 Why Your Enterprise Tech Stack Isn't Ready for AI Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, distributed-systems, agent-harness, multi-agent, security, enterprise]
aliases: [Event-Sourced Agent Harness, Event Sourcing for Agents, Stream Processors, Event-Sourced Harness, SAFE Hand-offs, Sub-Agent Consistency Model]
---

Treating an agent harness, or a set of agents, with the tools of distributed systems: an append-only event log as the single source of truth, processors that derive state and trigger side effects, and explicit handling of loops, retries, ordering and partial failure ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).

## Explanation

- Event-sourced harness (Jonas Templestein, Iterate, April 2026): one primitive, an append-only stream per URL path; a stream processor is state, a synchronous side-effect-free reducer and an after-append hook for side effects. Every streaming chunk, tool call, error, pause and schedule is an event, so the log is the whole debugging story ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- The reducer/side-effect split solves catch-up: after 100 events arrive while a processor sleeps, it rebuilds state without replaying 100 LLM calls ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]). See [[Durable Execution]].
- Distribution brings loops and races between processors; Iterate's stream circuit-breaks above about 100 events a second and supports idempotency keys ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- Composition across servers: third-party processors (safety checkers, retrieval) inject context within a deadline (about 200 ms) and the agent proceeds without them if late: eventual consistency instead of blocking before-hooks ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- Sub-agents inherit classic failures (Girish Konda, Microsoft, November 2026): partial failure that reads as success (close to a Byzantine fault), dirty reads of other workers' guesses, unbounded fan-out the orchestrator cannot see, and retries that repeat side effects. "Three agents agreeing is not a quorum" when they read the same shared context ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).
- SAFE hand-offs, his consistency model for sub-agents that touch real systems: **S**ourced reads (facts carry source, version, as-of time; freshness checked at use), **A**t-most-once effects (each side effect has an identity, approval binds one exact action like a fencing token, outcome read back, never replayed), **F**an-out budgets (gates, bounded waits, refusals counted as failures), **E**xplicit outcomes (named states such as partial, stale, unknown, decided by orchestrator code). Limits: no truth, no exactly-once, no rollback, no global order; assumes one orchestrator ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).

## Examples

- Subagents as child streams: append to `./child`, subscribe to its result events, wake the parent on completion ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- Deployment as data: a `dynamic-worker/configured` event carrying processor source turns any stream into an agent ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).
- MCP Pacemaker (Konda's open-source bridge): a slow first-run server looked dead under a 30 s timeout; a crash mid-call was hidden by the timeout; parallel npx cold starts corrupted a shared cache until starts were gated two at a time ([[2026-11-10 Your Sub-Agents Are a Distributed System]]).
- Coordination as the missing primitive (Lou Bichard, Ona, April 2026): model agent work as explicit states with transitions and ownership ("not labels on a PR"), run it as durable workflows with retry, timeout and checkpointing, and gate each SDLC micro-step; GitHub and Linear are human tools and too noisy to coordinate agents ([[2026-05-23 The Missing Primitive for Agent Swarms]]).
- Event sourcing outside agents: [[EXO Labs]] keeps its local inference cluster's state as merged append-only logs per node, so a joining node replays history and requests survive devices coming and going ([[2026-05-26 Run Frontier AI at Home]]).

- Serving-layer counterpart: Meta's speakers treat each inference request as a distributed transaction whose hops can retry, time out or fail, and put reliability in an [[Inference Control Plane]] (July 2026) ([[2026-09-19 Operating Distributed Inference Systems at Scale]]).
- Background agents as events (Rémi Louf, .txt, World's Fair July 2026): markdown agents declare what events they accept and return and subscribe to them, so there is no graph and fan-in and fan-out are free. Each week-one failure forced one distributed-systems piece: a lost voice note forced an immutable, causally linked event log; a brief posted twice forced a real queue that counts attempts; an unrecoverable prompt edit forced content-addressed artifacts. "If there are distributed or ex-distributed engineers in the room, you probably know this shopping list already" ([[2026-08-22 Agent Frameworks Considered Harmful]]).
- Trace-ID discipline for agents (Two Sigma, 2026): an agent header propagated through RPC entry points and spans like a trace ID gives attribution and replayable provenance across multi-agent chains ([[2026-09-03 Tethered Our Agents Are Us]]).
- Regulated healthcare (Lovejoy and Howard): an immutable, append-only, comprehensive and unified ledger of agent actions as the data store makes a SOC 2, HITRUST or HIPAA audit trail "fall out of your data storage paradigm"; reads get harder, but every view is a projection that can be recomputed when later events change the reading; sensitive data sits in schema-driven object storage and the log holds only pointers ([[2026-08-19 Why Your Enterprise Tech Stack Isn't Ready for AI Agents]]).

## Related Ideas

- [[Brain and Hands Separation]]: [[Claude Managed Agents]] also keeps an append-only session log separate from a stateless harness. Inference: the same event-log idea, applied by a vendor to crash recovery rather than composition.
- [[Multi-Agent Systems]], [[Orchestration Engineering]].
