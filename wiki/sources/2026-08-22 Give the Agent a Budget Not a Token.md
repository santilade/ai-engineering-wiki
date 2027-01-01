---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]"]
related: ["[[Agent Security]]", "[[Agent Identity]]", "[[Agent Permissions]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Prompt Injection]]", "[[Anthropic]]", "[[Claude Code]]", "[[Claude Tag]]", "[[Human-in-the-Loop]]", "[[2026-09-03 Your Company Brain Will Leak Secrets]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, permissions, infrastructure, software-factories]
aliases: [Give the Agent a Budget Not a Token, Agent Budgets Talk, Sachin Malhotra Talk]
---

A 20-minute talk at AI Engineer World's Fair (AI Architects: AI Factories track, 2 July 2026; posted 22 August 2026) by Sachin Malhotra, an engineer on Anthropic's CI team. After an agent using his token deleted about 200 workloads in 90 seconds, he argues that a token is a boolean while a budget has dimensions (how much, how fast, what can be undone, who notices), enforced through asymmetric verbs, refilling rate limits and tripwires, sized with an "undo test", and keyed to an identity that a proxy stamps rather than the agent claims ([YouTube](https://www.youtube.com/watch?v=rbjWzZK2LU0)) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

## Key Points

### The incident

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-01-32.jpg]]

- An agent cleaning up after itself listed workloads it no longer needed and piped them to a delete; one pipeline stage evaluated to empty, the filter dropped out and the selector matched everything (slide: "$PREFIX was empty"). About 200 workloads, 20 engineers affected, 90 seconds; some were long-running training jobs, possibly never checkpointed. "Nobody was being malicious" (01:32–02:22) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).
- The agent did nothing he could not have done: it used his token. "The failure wasn't the model itself"; it was unbounded power on work nobody watched. Organizations already solved this for new hires: no one watches every keystroke, there is an escalation path, and the catastrophic stuff is "structurally out of reach". Agents never tire and are sometimes "very confidently wrong", so write the onboarding checklist as policy (03:06–04:23) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

### Token vs budget

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-05-46.jpg]]

- The standard fix, narrowing the token scope, fails: you would not take the verb away from a new hire, and within a week or two a human is pressing enter by hand again. "A token is a boolean": too tight and the agent is useless, too wide and you write a postmortem. A budget has four dimensions: how much, how fast, what can be undone, and who is watching (04:23–05:47) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-02-36.jpg]]

### Three primitives and a lens

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-07-14.jpg]]

- Asymmetric verbs: think in verbs (API calls, CLI commands), not resources, and ask how each fails. Unskipping a test fails loudly (CI goes red, a human reverts cheaply), so the agent gets it; skipping a test fails silently (a real bug ships on green checks), so it is a break-glass verb that needs a human and leaves an audit trail. A proxy, not the agent, writes the audit row with the caller's identity: "the agent never holds the pen on its own provenance" (05:47–08:34) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-09-18.jpg]]

- Rate limits, "a ceiling that refills": every caller gets a small number of disruptive actions per window, with no approval or waiting; exceeding it bounces the request with a count. Every write gets one, sized by scope (higher in your own namespace, lower in shared ones). After the incident a neighbouring team built an admission webhook capping deletes per hour per resource kind per namespace, with a bypass flag that refuses inside an agent session and tells the agent to ask the human to run it: "the agent gets the rate limit and the human keeps the override" (08:34–10:16) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-11-04.jpg]]

- Tripwires over allow-lists: an allow-list is an up-front guess before any data on behaviour; a tripwire records every cheap action with an identity stamp and alerts on the aggregate. "Allow lists don't really get better over time ... trip wires do." Example: investigation threads per hour per failing test job spiked; each thread looked reasonable, but dozens of jobs shared one error signature from an infrastructure failure. The fix was a sentence in the agent's context ("when the same error fingerprint appears across many jobs, correlate: open one investigation"), "the fix is a sentence, not a deploy" (10:16–12:12) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).
- A tripwire pages after the write has happened: "the smoke detector, not the lock on the door", and useless if nobody sees it (11:04–11:30) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-13-06.jpg]]

- The undo test (a question, not code): can the agent put it back by itself, and is the blast radius acceptable if it is wrong? Both yes: log it and let it go. Either no: it needs a second key the agent does not hold, with an audit record. Asymmetric verbs ask whether you would notice a failure; the undo test asks whether you can recover (12:12–13:07) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).
- Feature flags: the agent holds the full dial on canary (staging and dogfooding traffic, 0 to 100%, toggle off on bugs) but only proposes production promotion; the second key is simply a separately scoped production key. Day to day he asks Claude Tag in Slack to own a flag rollout, with every action stamped with the agent's identity, not his (13:07–14:27) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-14-26.jpg]]

- Composition: verbs ask what the agent touches, rate limits how often, tripwires what happened, and the undo test sizes all three. Applied to the opening incident, the rate limit would have capped it at a few tens of workloads, and the undo test says a running job in someone else's namespace cannot be undeleted, so past the cap it needs a human with a second key (14:27–15:19) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

### Where the policy lives

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-16-06.jpg]]

- Text (prompts, context markdown) explains intent and is cheap to change, but must be gardened and is "just advice": the same sentence in a markdown file "works about 80% of the time". Infrastructure (the proxy) does not read the prompt; it counts, compares and returns a 403, and "a clever prompt injection cannot really talk it out of the rule". "Text shapes intent. Infrastructure bounds damage. You need both" (slide) (15:19–16:42) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-16-42.jpg]]

- Every agent session has its own proxy; all outbound calls go through it, and it stamps each with the agent's identity. The stamp follows the work: the cluster writes it onto a job as a label, child jobs inherit it, and ownership, quotas, rate limits, approvals and tripwires all key on it (16:42–17:43) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-18-00.jpg]]

- Why the proxy stamps: if the agent sets its own identity header, hitting a limit invites renaming itself for a fresh budget, and "you just have a suggestion". The proxy holds the real credentials and stamps the identity it knows, plus a per-session ID to tell sessions apart (17:49–18:49) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

![[raw/assets/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi/00-18-48.jpg]]

- Take-home: loud verbs to the agent, quiet ones to a human; a refilling ceiling on every write; watch the aggregate and fix with a sentence; size everything with the undo test; and "identity comes from the infrastructure, not the request", the one rule beneath the rest (18:49–19:53) ([[raw/security/ai-engineer/2026-08-22-give-the-agent-a-budget-not-a-token-sachin-malhotra-anthropi]]).

## Entities

- [[Anthropic]] (speaker's employer; CI team), [[Claude Code]] (agent sessions where the bypass refuses), [[Claude Tag]] (flag rollouts from Slack).

## Concepts

- [[Agent Security]] (hub), [[Agent Identity]] (proxy-stamped identity), [[Agent Permissions]] (budgets, asymmetric verbs, undo test), [[Deterministic Agent Guardrails]] (rate-limit webhook, proxy 403s), [[Agent Observability]] (tripwires on aggregates), [[Prompt Injection]] (why the rule must live in infrastructure), [[Human-in-the-Loop]] (second key).

## Notable Quotes

- "A token is a boolean" (05:00).
- "The agent gets the rate limit and the human keeps the override" (09:50).
- "Identity comes from the infrastructure, not the request" (slide, 18:48).

## Transcript Corrections

- 00:23 "Entropic" → "Anthropic" (slide)
- 00:23 "merge cues" → "merge queues" (context)
- 09:19 "cloud code session" → "Claude Code session" (VOCABULARY.md)
- 11:04 "loopin practice", "trip fire" → "loop in practice", "tripwire" (context)
- 13:37 "a new O system" → "a new auth system" (Inference: context)
- 14:02 "cla tag" → "Claude Tag" (VOCABULARY.md)
- 14:27 "the length" → "the lens" (slide "The lens")
- 17:33 "kotaas" → "quotas" (slide "quota")
- 18:01 "such in such in two" → "sachin → sachin-2" (Inference: slide shows identity "sachin"; an agent renaming itself)

## Open Questions

- The 80% compliance figure for the markdown rule is his own estimate; no measurement method was given.
- Tripwires act after the write; how large the rate-limit caps are, and whether any irreversible verb still slips through between cap and page, was not quantified.
