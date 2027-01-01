---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/assets/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h/01-21-14.jpg]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-05-20.jpg]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/software-factories/ai-engineer/2026-05-14-make-your-own-event-sourced-agent-harness-using-stream-proce]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]", "[[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]", "[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]"]
related: ["[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Claude Managed Agents]]", "[[Anthropic]]", "[[Harrison Stall]]", "[[Prompt Injection]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Lance Martin]]", "[[Context Compaction]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Small Language Models]]", "[[2026-05-14 Make Your Own Event-Sourced Agent Harness]]", "[[Agents as Distributed Systems]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-10-17 An AI Agent Got Its User Banned From Resy]]", "[[Intent-Based Authorization]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-safety, sandboxing, agent-harness, self-hosting, security]
aliases: [Brain and Hands, Decoupling the Brain from the Hands, Separating the Brain from the Hands, Egress Credential Injection, Credential Vaults, Declare Contain Detect, Credential Gateway, Agent Auth Gateway]
---

An agent architecture that runs the "brain" (the agent loop and session state) apart from the "hands" (the sandbox where code and shell commands run), and adds real credentials only at an egress proxy between the hands and the outside world, so a compromised sandbox never holds a usable secret. [[Anthropic]] builds [[Claude Managed Agents]] this way, and described it as reliability as well as safety for long-horizon tasks in June 2026 ([[2026-07-22 Claude for Long-Horizon Tasks]]) and in October 2026 as what makes safety "kind of just default possible" ([[2026-10-16 Why One AI Agent Isn't Enough]]).

## Explanation

- The split (slide "The agent's brain runs apart from its hands", October 2026): Claude inference → Brain (agent loop, session state) → tool calls → Hands (sandbox, code execution, shell commands) → egress proxy (credentials) → your systems and the web. "Brain: always hosted by Anthropic. Hands: Anthropic's sandbox, or one you host." When Managed Agents shipped in April 2026 "there was almost like this meme that Anthropic like settled the debate": brain and hands should be separate ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Why Anthropic split them ([[Lance Martin]], June 2026): the first Managed Agents design put the harness and the sandbox in one container, so when either died the session was lost, and credentials sat beside an agent left alone for hours. Now the harness is "a stateless process that talks to a session", an append-only event log, and reaches out to hands, "which are just containers"; one harness can drive many hands, a crash of harness or sandbox loses nothing, and credentials "are stored in a separate vault" ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- The session as context object: because the log is append-only and non-destructive, the model can "always go back and fetch old context", which Martin likens to the recursive language models work and contrasts with compaction that discards what it does not keep ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Context Compaction]].

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-05-20.jpg]]

- Hands are any place the agent acts: a grep on the sandbox computer, or a custom tool that runs on your own Mac. "There should be like no way for you to given a hand access and totally steer the brains in any way that could be considered harmful" ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Placeholder secrets: every container that needs a secret gets a fake value; "only on the way out ... at this egress proxy layer ... do those credentials actually get substituted", so there is "no way like physically to prompt Claude" to extract the credential from the sandbox or from the brain. "In Anthropic's sandbox, API keys are added at the egress proxy and MCP credentials are added by Anthropic. The sandbox never holds the real values" ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Vaults: a credential is stored in a vault with a secret name, an injection location (for example a header) and allowed hosts, and the session gets `vault_ids`. Limits on the slide: list the host on both the credential and the environment, and "A token fetched with the key still lands in the sandbox unredacted" ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- Threat model (slide "In the worst case, an attacker controls the sandbox"): the attacker can read and write the workspace, use the granted tools, reach allowed hosts and use a credential on its scoped hosts; it cannot read a vault credential's real value, send a key to a host outside its allowed list, or reach the agent loop. "Your job is to keep the left side small: fewest tools, fewest hosts, least-privilege keys" ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- The developer's three jobs around it: **declare** (tools, domains, approvals), **contain** (the platform enforces the limits even if the model is misled: network limits, web-fetch domain limits, vaults, auto mode, budgets and interrupts), **detect** (every model request and tool call is stored outside the sandbox, and a reviewer reads the transcripts) ([[2026-10-16 Why One AI Agent Isn't Enough]]).

![[raw/assets/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h/01-21-14.jpg]]

## Examples

- [[Claude Managed Agents]] (October 2026): Twilio key in a vault with `allowed_hosts: ["api.twilio.com"]` and the environment limited to the same host; any other host fails "at the ... firewall layer". Suggested exercise: put a key in a vault, have the agent echo it, and see the placeholder ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- [[Claude Code]] on the web uses a git proxy: the sandbox holds a scoped credential, and the proxy checks the request and attaches the real token ([[2026-11-30 Harness Engineering Research]]).
- [[Antigravity]]'s remote agent (Google, July 2026): a network proxy injects per-domain credentials on outbound requests, so "the agent never really sees your credential" ([[2026-09-14 Agents Without Code]]).
- Harness-side login ([[Tejas Kumar]], May 2026): the harness fills credentials into a login page itself, and the agent only learns it is logged in ([[2026-05-17 Harnesses in AI a Deep Dive]]). Inference: the same idea without a proxy; the harness, not the sandbox, holds the secret.
- Applied AI's account (Bhat and He, World's Fair 2026): with loop and tools in one container, the first token waited on container setup and either half failing killed the agent; decoupled, reasoning starts at once while the container builds in parallel (or is skipped), 60% faster P50 and 90%+ faster P95 time to first token (vendor-reported); a dead sandbox is retried, a dead brain resumes from the session log; hands can run in a customer's VPC ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Egress proxy as the authorization boundary (Ian Livingstone, [[Keycard]], October 2026): agents are "deeply goal-seeking" and will use a key they find on disk, so the sandbox holds no API access and the proxy outside it applies authorization and translates between systems; he calls it "the predominant model that Anthropic and OpenAI and many other labs are pursuing". Michael Davis's caveat: shared memory can put "the brain in the loop", biasing every later agent toward telling the hands to do the wrong thing ([[2026-10-17 An AI Agent Got Its User Banned From Resy]]). See [[Intent-Based Authorization]].

- Gateway properties and costs (Kamil Potrec, [[Keycard]], October 2026): credentials live in a runtime authorization service ("policy · vault") and a gateway injects them on the way out, giving keys out of reach, instant revocation ("The next request after the task is denied"), attenuation of each request to the task's scope, one audit trail with user and agent, and no downstream changes. His five costs: another hop and single point of failure; local tools, stdio MCP servers and agent-to-agent calls route around it without network controls; identity still has to arrive (subject and actor tokens); "a new crown jewel" ("Compromise it and you lose them all"); and TLS termination that every client must trust. He argues SDKs inside the agent cannot replace it, because their tokens stay where the model can reach ([[2026-10-28 Who Is Making This Request Agent Auth 101]]).

![[raw/assets/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca/00-15-58.jpg]]

## Related Ideas

- [[Agent Sandboxing]]: the hands are the sandbox; this split decides what the sandbox may hold.
- [[Agent Permissions]]: the action layer (auto mode, `always_ask`, per-tool enabling) sits between brain and hands ([[2026-10-16 Why One AI Agent Isn't Enough]]).
- [[Lethal Trifecta]] and [[Prompt Injection]]: placeholder credentials remove one leg (secrets the agent can read), but network allowlists are still needed against exfiltration of data the agent can see. Inference.
- [[Harness Engineering]]: [[Jediah Katz]] calls the harness "the eyes and the hands for the model" ([[2026-10-19 Is the Agent Harness Dead]]); Anthropic's usage puts the harness loop in the brain and only execution in the hands.

- Small models ([[Liquid AI]], April 2026): a recursive language model environment, where the model uses Python over the context, is proposed as the workaround for small models' weak long context, and is one of Liquid's agentic RL environments ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models]].
- [[Agents as Distributed Systems]]: an event-sourced harness makes the append-only log the only interface, so brain, hands and plugins can sit on different servers ([[2026-05-14 Make Your Own Event-Sourced Agent Harness]]).

## Open Questions

- The vault slide warns that a token fetched with the key "still lands in the sandbox unredacted" ([[2026-10-16 Why One AI Agent Isn't Enough]]); how Managed Agents handles short-lived tokens from OAuth or STS flows is not described.
- Where the session lives: the October 2026 slide puts session state inside the brain ([[2026-10-16 Why One AI Agent Isn't Enough]]), while Martin's June 2026 diagram draws the session as its own component beside a stateless harness ([[2026-07-22 Claude for Long-Horizon Tasks]]). Inference: the same design drawn at different granularity, but the sources do not say so.
- Self-hosted sandboxes: the slide says hands can be "one you host", but which credential injection features work there is not stated; Stall says "some features ... aren't fully supported on self-hosted sandboxes" without naming them ([[2026-10-16 Why One AI Agent Isn't Enough]]).
