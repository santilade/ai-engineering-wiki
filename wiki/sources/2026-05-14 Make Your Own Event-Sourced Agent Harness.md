---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]"]
related: ["[[Agents as Distributed Systems]]", "[[Harness Engineering]]", "[[Durable Execution]]", "[[Pi Coding Agent]]", "[[Agent Observability]]", "[[Brain and Hands Separation]]", "[[Prompt Caching]]", "[[Claude Managed Agents]]", "[[Deterministic Agent Guardrails]]", "[[2026-11-10 Your Sub-Agents Are a Distributed System]]", "[[2026-08-22 Agent Frameworks Considered Harmful]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-harness, event-sourcing, distributed-systems]
---

A 64-minute workshop by Jonas Templestein with Misha (Iterate, "more home brew hacker club than commercial enterprise") at AI Engineer Europe 2026 (posted 14 May 2026). He proposes building agent harnesses purely event-sourced on one primitive: an append-only event stream per URL path, plus stream processors made of state, a synchronous reducer and an after-append hook for side effects. Everything (streaming chunks, tool calls, errors, pauses, schedules) is an event; processors can live anywhere and even be deployed by appending an event that carries their source code. The live coding largely failed (laptop and SDK problems), so the talk is mostly the idea plus a small curl and UI demo; Templestein calls it a proof of concept he wants judged "dumb or cool" ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]). Video: https://www.youtube.com/watch?v=vi-2nasppAg

## Key Points

### What he wants from a harness

- On-screen README: "Purely event sourced (aka 'Debuggable')", "Extensible with good composability", "On the edge / publicly routable", "Distributed". Two ingredients: a durable stream API with `append({ path, event })` and `stream({ path })`, and stream processors that implement `reduce({ event, state })` and `afterAppend({ append, event, state })` (01:33–04:20) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]). See [[Agents as Distributed Systems]].

![[raw/assets/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce/00-04-16.jpg]]

- Debuggable: existing harnesses already keep a log of events, but something always happens as a side effect you only see in OpenTelemetry traces; if everything is in the log, debugging is easy (01:59–02:24) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]). See [[Agent Observability]].
- Extensible and composable: [[Pi Coding Agent]] showed the value of an agent extensible by humans and by itself, but everything still runs in one process on one machine; he wants extensions from different authors, in different languages, on different servers, combining on one stream, because "we don't really yet know what is the best recipe" for harnesses (02:24–03:14) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).
- Publicly routable: "the moment an agent exists, it should have a URL", so Slack webhooks or a web form need no connector concept. Distributed is "a very double-edged sword": race conditions and loops between plugins, which most harnesses have anyway (03:14–05:04) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

### The events service

- events.iterate.com (built the week before, no authentication; "none of what we're doing today is safe"): streams live at file-system-like paths, created implicitly on first append; each event has a type (Iterate uses URLs that lead to the type's docs), an optional payload, the stream path, an auto-incrementing offset and a timestamp; `?live=true` keeps an SSE connection open, inspired by the Durable Streams spec (05:04–10:33) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).
- Invalid input is itself appended as an error event; idempotency keys stop duplicate webhooks; pausing and resuming are events; a built-in circuit breaker pauses a stream after about 100 events in a second because infinite loops are easy; schedules (a heartbeat every 5 seconds, or a one-off later) and push subscriptions to a URL are events too (10:48–15:14) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

![[raw/assets/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce/00-13-12.jpg]]

### Stream processors

- A processor is a reducer (synchronous, no side effects, state plus event to new state) and an after-append hook (side effects such as LLM calls or appending). The split exists so a program that wakes up after 100 new events catches up its state without firing 100 old LLM requests, then decides what to do (30:06–32:32) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]). See [[Durable Execution]].

![[raw/assets/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce/00-35-56.jpg]]

- An LLM agent's state: model, system prompt and history; events: `agent-input-added` (a string) and every OpenAI Responses API output, "even if it's just a teeny tiny fragment of a string". Changing the model is one more event type and a one-line reducer (38:26–44:07) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).
- Subagents: append to a child path (`./boris`) and subscribe to its result events; the parent wakes when the child is done (32:32–33:03) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).
- Iterate's own server is built this way: the circuit breaker is a processor (reducer keeps the last 100 timestamps, after-append throws the breaker), and the web UI is a processor that projects events into feed items. Reducers are pure, so you can import another harness's reducer (a [[Pi Coding Agent]] processor) and build on its event types (47:34–49:42) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

### Deploying by appending an event

- A `dynamic-worker/configured` event carries a processor as a JavaScript string; appending it to any stream makes that stream run it (on Cloudflare dynamic workers), e.g. answering "pong" to "ping", or a ~40-line AI agent, with the API key kept outside the stream and substituted into fetch headers. No dependencies unless bundled into the string; errors become events. An agent could change itself by appending new code (50:35–56:04) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

![[raw/assets/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce/00-50-58.jpg]]

- Third-party processors: a prompt-injection checker or a RAG processor over a Notion index could live on someone else's server and inject context, with the agent loop waiting "up to like 200 milliseconds" before each LLM request and then going ahead regardless; MCP cannot hook proactively into the loop like this (56:18–58:26) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

### Against before-hooks

- Only Iterate's built-in processors can block an event before it is appended (needed for pause). Otherwise he is "very against before hooks": he cites OpenClaw regressions where before-hooks broke context caching and hurt performance and cost; treat the system as eventually consistent instead (58:45–01:00:28) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]). See [[Prompt Caching]].
- The primitive is "a combination of a queue and a pub sub system and a streaming database that can also run code"; Durable Streams (Electric SQL) and Kafka track offsets on the client, cloud pub/sub on the server. Security would mean provenance on every event and events such as "make this stream public" (01:00:28–01:03:22) ([[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]).

## Entities

- [[Pi Coding Agent]] (the extensibility benchmark). Iterate, Jonas Templestein, Misha: no pages (single source). Durable Streams, Electric SQL, Kafka, NATS JetStream, Convex, Cloudflare dynamic workers: passing mentions.

## Concepts

- [[Agents as Distributed Systems]], [[Harness Engineering]], [[Durable Execution]], [[Agent Observability]], [[Prompt Caching]], [[Brain and Hands Separation]].

## Notable Quotes

- "The moment an agent exists, it should have a URL" (03:40).
- "I'm very against before hooks" (59:13).

## Transcript Corrections

- 01:33, 02:24 "pie", "Pi" → "Pi" (the Pi coding agent; wiki page; VOCABULARY.md)
- 01:59 "hotel traces" → "OTel traces" (context)
- 06:20 "Jonas Tempelstein" → "Jonas Templestein" (title)
- 11:27 "item potency key" → "idempotency key" (frame)
- 16:47 "cloud cloud extension" → "Claude extension" (context; Inference)
- 59:13 "open claw" → "OpenClaw" (wiki page)
- 01:01:22 "NAT like Jetstream NAT" → "NATS JetStream" (context; Inference)
- 01:01:22 "electric sequel" → "Electric SQL" (context)
- 40:10 "pipe this through said" → "sed" (context)

## Open Questions

- Before-hooks: Templestein rejects them for performance and caching reasons and prefers eventually consistent injection with a deadline; most wiki sources rely on blocking pre-tool hooks as guardrails (see [[Deterministic Agent Guardrails]]). The two serve different goals (context injection vs blocking an action), and Iterate keeps a built-in blocking layer for pause.
- The demo did not run end to end; whether the design holds up in a real coding harness is untested here (confidence low).
