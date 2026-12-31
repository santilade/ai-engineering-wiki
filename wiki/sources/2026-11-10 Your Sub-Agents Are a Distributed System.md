---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]"]
related: ["[[Agents as Distributed Systems]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Model Context Protocol]]", "[[A2A Protocol]]", "[[Agent Verification]]", "[[Human-in-the-Loop]]", "[[Durable Execution]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]"]
supersedes: []
superseded_by: []
tags: [software-factories, distributed-systems, multi-agent, orchestration]
---

A 23-minute recorded talk by Girish Konda (principal software engineer at Microsoft, speaking for himself) for the AI Engineer Code Summit 2026 (posted 10 November 2026). An orchestrator handing work to concurrent sub-agents that share mutable state and touch real systems is a distributed system, and it inherits the classic failures: partial failure reported as success, dirty reads of guesses, unbounded fan-out and retries that repeat side effects. He maps each to its distributed-systems concept and proposes SAFE hand-offs (Sourced reads, At-most-once effects, Fan-out budgets, Explicit outcomes), enforced in code, with stated limits. Examples come from his open-source MCP Pacemaker bridge ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). Video: https://www.youtube.com/watch?v=DxP5aW4VknQ

## Key Points

### The architecture and four known failures

- Orchestrator splits a task to workers that run at once, read one shared state (conversation, scratchpad or memory file, repo working tree, issues, vector store) and make tool calls with real side effects (databases, rate-limited cloud APIs, CI, deploy pipelines); results merge into one answer. "What you get is a function that takes a string and returns a string" (00:27–01:50) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Agents as Distributed Systems]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-01-24.jpg]]

- Failures: partial failure (a sub-agent returns text that looks like success), dirty reads (workers read guesses as facts), unbounded fan-out (429s and 503s the orchestrator never sees), retries (the whole task, side effects included, runs again) (01:50–03:08) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).

### Failure models and detection

- Plan for worse than crash-stop: a half-finished sub-agent is close to a Byzantine fault, "it answers fluently". Example: three triage paths (actually compared telemetry; matched a familiar title; did nothing) all labeled an alert benign with equal confidence; "the orchestrator can read the conclusion, it cannot read how much work was behind it" (03:08–04:53) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Agent Verification]].
- "You cannot tell slow from dead" (FLP 1985; Chandra and Toueg 1996: failure detectors suspect, they do not know). In MCP Pacemaker a server that downloads itself on first run hit the 30-second timeout and looked broken (fix: initialize gets its own timeout); a crash mid-call let the timeout overwrite the exit code (fix: record timeout only while alive). "Timeout is a suspicion. Record it as unknown and keep the real cause" (04:54–06:15) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).
- Make failure a value: status (e.g. partial), done, not_done, evidence (source, version, as-of), effects. A2A task states (completed, failed, canceled, rejected, input-required, auth-required) and MCP's `isError: true` already have slots, but a sub-agent can say completed while its text says otherwise. "Checked and got no ≠ could not check" (his evaluation-state internet draft) (06:16–07:27) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[A2A Protocol]] and [[Model Context Protocol]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-07-22.jpg]]

### Isolation, quorums, consistency

- Dirty read: sub-agent A writes "error rate fell 80%" (inferred, never measured) to shared context; B and C pick it up; the merge shows three agreeing artifacts, "one unsupported sentence, read three times" (Berenson et al. 1995) (07:27–08:32) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).
- "Three agents agreeing is not a quorum": weighted voting (Gifford 1979) works because read and write quorums overlap; three sub-agents reading the same shared context are not independent copies (08:32–08:56) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-08-56.jpg]]

- Pick a consistency model on purpose: shared context has "no stated guarantee"; causal and session guarantees stay available under partition if clients stick to one place, and for sub-agents that place is the orchestrator (08:56–10:18) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).

### SAFE hand-offs

- **S, sourced reads**: every fact a worker hands on carries source, version, as-of time and revision (provenance as causal metadata, Lamport 1978); decisions read only fresh facts, checked at use: data current to 9:05, read 9:06, decision at 9:07 passes a 5-minute limit, a decision at 9:15 is rejected and needs a new read. "An observation has a source and a read time. An inference has none" (10:19, 11:35–13:08) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).
- **A, at-most-once effects**: a retry reruns the whole task and the write (e.g. a PR) happens twice (Birrell and Nelson 1984 on RPC). MCP's idempotent hint is only a hint and defaults to false, "if you need it, you build it". Give every side effect an identity, bind approval to the exact action and use it once, read back by identity: "Submitted is not confirmed. Confirmed means you observe the effect." Replay the handshake, never an uncertain tool call; on recycle, unanswered calls fail as "potentially executed" (13:09–15:33) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Durable Execution]].

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-15-02.jpg]]

- Leases and fencing tokens (Kleppmann 2016): a resumed worker can be a stale worker; treat an approval like a fencing token, "one action, one use, checked at the gate, not remembered in the prompt"; "restore context, not side effects" (15:33–16:42) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Human-in-the-Loop]].
- **F, fan-out budgets**: many sessions starting servers via npx at once corrupted one shared package cache ("the failure was the concurrency itself"); a rate limit can arrive as one sentence in a tool result that the model reads and the orchestrator code never sees. MCP Pacemaker gates cold starts two at a time, waits at most 15 s then proceeds (availability chosen on purpose and documented), caps sessions (wait up to 10 s, then refuse, counted as a failure) and reserves capacity before the async start to avoid a check-then-act race (16:43–18:39) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-18-20.jpg]]

- **E, explicit outcomes**: every hand-off ends in a named state (stale, unknown), decided by the orchestrator's code, treating agent output as untrusted input: schema, evidence, freshness, recomputed numbers; on failure, a refusal with a reason, not the text plus a warning. "If the same model can skip a check and declare it passed, you have a request, not a boundary." Example: "error rate fell" from 10/1,000 to 6/600, both 1%, refused (18:40–20:01) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]). See [[Agent Verification]].

### Limits

- SAFE does not make facts true (sourced means checkable), give exactly-once delivery, roll back (design compensations, sagas 1987) or give a global order. Costs: CAP (writes choose consistency, it refuses rather than guesses) and PACELC (every freshness check is another read; every refusal needs an owner). It is overhead for draft-only sub-agents a person reads, and assumes one orchestrator; peer agents need something else (20:01–21:54) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).

![[raw/assets/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one/00-21-22.jpg]]

- Takeaways: treat every hand-off as a network call; return a status, not just text; start from SAFE and enforce it in code. "We already know how to build distributed systems. We just have to notice that we are building one" (21:54–22:33) ([[raw/software-factories/ai-engineer/2026-11-10-your-sub-agents-are-a-distributed-system-treat-them-like-one]]).

## Entities

- [[Model Context Protocol]], [[A2A Protocol]]. Girish Konda, MCP Pacemaker: no pages (single source).

## Concepts

- [[Agents as Distributed Systems]], [[Multi-Agent Systems]], [[Orchestration Engineering]], [[Agent Verification]], [[Human-in-the-Loop]], [[Durable Execution]].

## Notable Quotes

- "Three agents agreeing is not a quorum" (slide, 08:32).
- "Submitted is not confirmed. Confirmed means you observe the effect" (15:28).
- "If the same model can skip a check and declare it passed, you have a request, not a boundary" (19:28).

## Transcript Corrections

- 00:00 "MCP Peacemaker", 11:17 "FCP pacemaker", 13:09 "NCP pacemaker" → "MCP Pacemaker" (slides)
- 01:50 "instant crashing" → probably "incident triage" (context; Inference)
- 06:21 "In A task" → "In A2A, a task" (slide "A2A task states")
- 10:19 "Yes stands for source feeds", 11:35 "source feeds" → "S stands for sourced reads" (slide)
- 13:33 "our PC paper" → "RPC paper" (slide: Birrell and Nelson 1984)
- 15:02 "potentially excluded" → "potentially executed" (slide)
- 16:43 "NPM's lock compromise error" → "Lock compromised" (slide)
- 20:28 "this August paper from 1987" → sagas (Garcia-Molina and Salem 1987, sources slide)
- 21:23 "PAC LACK" → "PACELC" (slide)

## Open Questions

- SAFE assumes a single orchestrator; peer-to-peer swarms and shared message boards (see [[Multi-Agent Systems]]) are outside it, by Konda's own account.
- The talk's examples are illustrative or from one open-source bridge; no measurement of how often these failures occur in agent systems is given.
