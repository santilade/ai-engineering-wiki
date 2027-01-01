---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: low
status: current
sources: ["[[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]", "[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]", "[[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]"]
related: ["[[2026-10-17 An AI Agent Got Its User Banned From Resy]]", "[[Keycard]]", "[[Agent Security]]", "[[Agent Identity]]", "[[Agent Permissions]]", "[[Brain and Hands Separation]]", "[[Human-in-the-Loop]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Lethal Trifecta]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]", "[[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]", "[[Formal Verification]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity]
aliases: [Intent-Based Auth, Intent Based Auth, Runtime Authorization, Runtime Auth, Agent Mission, Mission-Based Authorization, Know Your Agent, Transaction Authorization]
---

Intent-based authorization decides each agent tool call at runtime against what the user and the business meant the agent to do (its intent or "mission"), instead of letting the agent hold broad standing access through OAuth scopes or API keys. The idea comes mainly from one panel (Keycard, JPMorgan Chase and AAuth's Dick Hardt, October 2026), with runtime-authorization mechanics from a Keycard expo talk ([[2026-10-28 Who Is Making This Request Agent Auth 101]]), so the page records positions, not settled practice ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).

## Explanation

- **Runtime, per call**: authorize the agent per tool call "rather than having the agent hold broad standing access that it will eventually misuse". It is needed because MCP tools and APIs are coarse-grained (Salesforce long had one OAuth scope, `api`; Notion's MCP server cannot be limited to one database on a page), humans cannot write the perfect policy, and the environment changes during a run (Allie Howe, Ian Livingstone) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Why not OAuth scopes**: OAuth was built for one website talking to another, with pre-registration and a browser redirect; agents need decisions over time, per instance, finer than scopes (Dick Hardt, OAuth co-creator) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Authorize the transaction**: banks moved from authenticating people to authorizing each transaction at runtime; a cheque carried intent in its memo and limits in its fields (Michael Davis, JPMorgan Chase). A payment "is not a scope": the decision needs its history, such as whether the same payment went out seconds ago (Hardt) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Mission**: in Hardt's AAuth protocol the person (a human or an organization, who stays responsible) gives the agent a mission, the agent negotiates its parameters like a plan, and a mission identifier travels with every action so decisions can be audited per mission; missions can last weeks ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Intersected intents**: [[Keycard]] layers broad deterministic policy (what must never happen, what always needs a human) under a task layer; the business's intent (why it bought Claude Code) and the interaction's intent (fix this staging bug) each become a "bounding box", and the agent may do their intersection. Davis: intents can come from different teams, and the decision need not be static (an executive assistant may read the CEO's email) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Supervisor apart from worker**: a separate component that "can't do any of the work" decides what the working agent may do; clear cases fall to deterministic policy, vague ones (forward the CEO's email outside) go to the supervisor. Hardt wants the supervisor independent of the agent's vendor, which needs an open protocol ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- **Budgets, not rate limits**: AAuth tokens are time-limited and carry a resource budget reported back to the agent, so it can pace itself and the supervisor decides on more; a rate limit just cuts it off with no reason. The motivating case: an agent made about 200 calls an hour to Resy and got its user banned ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]). See [[Agent Permissions]].
- **Sensors**: beyond intent, add context from the environment (location, time, patch state of the client, vulnerabilities on the target), as a robot weighs sensor readings; most authorization today is "still single binary" (Davis) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).

- **A runtime authorization service in practice** (Kamil Potrec, [[Keycard]], October 2026): one service "issues + exchanges every token + audit"; policy says which actions need human approval and which agents run automatically, and the audit log records who authorized each request. At a gateway it can attenuate coarse legacy scopes per request ("you can read my email, but you cannot send my email") and revoke instantly, since every request is checked ([[2026-10-28 Who Is Making This Request Agent Auth 101]]). The talk shows the plumbing (token exchange, PKCE, per-tool scopes), not how intent itself is captured.
## Examples

- Two sessions of the same assistant, one shopping and one debugging production, need different permissions and different moments to bring the human back (Livingstone) ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- Agentic commerce: intent keeps a buying agent to the item and budget, and tells merchants why it buys; Davis extends know-your-customer to "know my agent" ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- Dynamic tool removal: while the agent writes an email, web search and other egress tools are disabled until that step is done (Davis, "toxic combinations") ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]). See [[Lethal Trifecta]].
- Secure software factory: Keycard's reference architecture (spoken as "agentbaseline.org", October 2026) puts runtime authorization at the core of an agent-driven factory: when to bring a human in, which agent may hand work to which, whether an agent may touch production to auto-patch ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).

## Related Ideas

- [[Agent Identity]]: intent needs an actor; the panel adds the "unregistered client" problem, where a site must decide on agent traffic it has never met.
- [[Brain and Hands Separation]]: Livingstone places enforcement at the egress proxy outside the sandbox ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- [[Agent Permissions]]: Sachin Malhotra's budgets (how much, how fast, what can be undone, who notices) are a close cousin of AAuth budgets ([[2026-08-22 Give the Agent a Budget Not a Token]]).
- [[Human-in-the-Loop]]: the goal is to bring the user in only "when absolutely required", to avoid consent fatigue ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- [[Agent Observability]]: mission IDs and intent on spans turn diagnostics into forensics; the audit log must sit outside the agent ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]).
- [[Formal Verification#Proof-Carrying Plans]]: Erik Meijer checks the agent's whole plan once, statically, against a written policy before the first side effect, where intent-based authorization checks each call at runtime against the mission ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]). Inference: the two meet where a mission is precise enough to be a policy.

## Open Questions

- How intent is captured and turned into a bounding box is not shown: no schema, policy language or example decision appeared in the panel, and Keycard's follow-up talk shows token and gateway mechanics but no intent model ([[2026-10-28 Who Is Making This Request Agent Auth 101]]).
- Supervisor agent or deterministic proxy? Hardt's supervisor is itself an agent; Livingstone's enforcement point is deterministic. Other sources warn that model-based checks are not a security boundary ("Alignment is not a security boundary", [[2026-08-17 Security Firewall for Agents]]).
- Panel speakers are vendors (Keycard) or protocol authors (AAuth); independent evidence that intent-based decisions cut incidents or tokens is missing. Davis's "better, faster, stronger" agent loops come without figures.
