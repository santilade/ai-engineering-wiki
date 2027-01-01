---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]", "[[raw/security/ai-engineer/2026-10-28-who-is-making-this-request-agent-auth-101-kamil-potrec-keyca]]"]
related: ["[[Intent-Based Authorization]]", "[[Keycard]]", "[[Agent Security]]", "[[Agent Identity]]", "[[Agent Permissions]]", "[[Brain and Hands Separation]]", "[[Human-in-the-Loop]]", "[[Lethal Trifecta]]", "[[Agent Observability]]", "[[Deterministic Agent Guardrails]]", "[[Model Context Protocol]]", "[[Progressive Autonomy]]", "[[Software Factory]]", "[[Hugging Face]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity, enterprise]
aliases: [Intent Based Auth Panel, The Future of Agent Auth Panel, Resy Ban Panel]
---

A 43-minute keynote panel at AI Engineer New York (12–14 October 2026; posted 17 October 2026), titled on stage "Intent Based Auth: The future of agent auth". Allie Howe ([[Keycard]]) moderates Ian Livingstone (Keycard CEO and co-founder), Michael Davis (Global Chief Security Architect, JPMorgan Chase) and Dick Hardt (co-creator of OAuth, creator of AAuth). Their case: OAuth scopes and standing access are too coarse for agents, so authorization should move to each tool call at runtime and be decided against the user's and the business's intent (a "mission"), with budgets instead of rate limits, credentials outside the agent, a supervising component the working agent cannot change, and an audit log the agent cannot touch. It is a panel, not a talk with slides: no diagram, figure or benchmark backs the claims ([YouTube](https://www.youtube.com/watch?v=IavxrdVnwXM)) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

![[raw/assets/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c/00-00-22.jpg]]

## Key Points

### Why agents still lack autonomy

- Runtime authorization, as Howe defines it: authorize the agent per tool call "rather than having the agent hold broad standing access that it will eventually misuse". Whether one call should be allowed is rarely simple, because many MCP tools and APIs are coarse-grained, humans cannot write the perfect policy, and the environment changes while the agent runs; intent is the extra context for that decision (00:36–01:36) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: regulated enterprises put security and business continuity first and innovation "second, third, or fourth", and they hold a "hodgepodge" of identity islands an agent has to navigate. Most systems are coarse-grained: Salesforce long had a single OAuth scope, `api`. Security was designed for humans making decisions and deterministic software, not a "magic box" that "reasons and tries over and over again" (02:04–03:17) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Hardt on OAuth: it was the tool "sitting there on the shelf", built for one website talking to another; scopes came with OAuth 2, it expects pre-registration and a browser redirect, and agents need decisions made over time, per instance, at a granularity scopes do not have (03:19–04:17) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Coarse tools in practice (Howe): Notion's MCP server can fetch a page but cannot be limited to one database on that page (05:03–05:28) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Davis: the more successful enterprises onboard agents like developers, with no full commit access on day one and capability added as the agent matures; what makes an agent safe is not only what it attests but its environment, for example whether it runs in a sandbox (04:33–05:28) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Authorize the transaction, not the person

- Davis: banks "moved long ago from authorizing and authenticating humans to authorizing the transaction", at runtime. A cheque had a memo field for intent, while the cheque itself carried the limits (amount, payee, date) (05:40–06:42) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Hardt: a payment is "not a scope"; deciding it needs the context around it (why pay, what came before, whether the same payment went out 5 seconds ago). AAuth calls the big-picture goal a **mission**, and each decision is made inside it, with granularity at the transaction layer (06:42–07:38) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: two chat sessions, one shopping and one debugging production, need very different permissions and different points at which to bring the human back; without intent "we actually can't get to autonomy". His example incident: an agent with coarse access deletes a production database instead of staging (07:38–08:39) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Missions, supervisors and intersected intents

- Hardt: the agent works on behalf of a "person", which AAuth defines as a human or an organization, because that person is responsible for what the agent does. The person gives a mission, a good agent negotiates its parameters (like a plan before coding), and the mission identifier "tracks through everything" so every decision can be audited in its mission (09:05–10:30) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Supervisor separate from worker (Hardt): one agent does the work, a separate one that "can't do any of the work" decides what the worker may do. "Read the CEO's email" falls to deterministic policy; "forward the CEO's email outside" is vaguer and should reach the supervisor (10:30–12:05) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Keycard's layering (Livingstone): broad deterministic policy for what must never happen or always needs a human, then a task-level layer, because humans cannot write all the policy. Two intents meet: the business's (why it bought Claude Code) and the interaction's (fix this bug in staging); turn each into a "bounding box" and allow their intersection. The product problem is to bring the user in only when "absolutely required", to avoid consent fatigue (12:05–14:05) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Davis: intersection is new to identity and access management, where you usually get access to one thing; intents can come from different parts of the organization and the decision need not be static (the CEO's administrative assistant may read the email, or only the calendar). Mission and policy tracking is "brand new" in enterprises, missions can live for weeks, and many still have permissions labelled read-only that are read-write (14:05–16:25) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Agentic commerce and the unregistered client

![[raw/assets/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c/00-17-04.jpg]]

- Howe: for users, intent keeps agents to the right item and budget; for merchants, it says why a purchase is made and whether the agent should be trusted. Davis extends know-your-customer to "know my agent", coupling the agent with the intents of user, operator and processor, which matters for regulatory requirements in commerce (16:45–17:54) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: the web never solved the unregistered client (guest checkout, proving you are a person); CAPTCHAs fought spam and agents have broken them. His analogy: Spain blocked all of Vercel because one site on its shared IP addresses streamed Premier League football; agents face the same problem "so much worse". The first problem is how a site decides whether to let in traffic it has never met (17:54–19:44) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Open protocols (Hardt): proprietary systems and a "personal agent protocol" announced by Sierra, Decagon and others give "a bit of an agent identity" but not enough; human approval of everything "isn't going to scale", so the supervising agent that runs your policy must be independent of the working agent and its vendor, which needs a protocol. Livingstone: the industry either settles on standards that favour a few large players or builds federated ones like OIDC and TLS (19:56–22:17) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Accountability (Davis): intent gives "psychological ownership", a link between the human and the agent's outcome; he cites the 1979 IBM manual line that machines cannot be held accountable. With intent ("motive"), diagnostics become forensics: whether the human or the agent erred, and how to handle the blast radius, as finance already has rules for a wrong-amount payment (22:17–24:41) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### The Resy ban and budgets

- The incident (Howe): an agent booking a restaurant on resy.com on its user's behalf was "very eager", made 200 API calls an hour and got the user's Resy account banned; good intent, wrong action (25:02–25:30). The video description gives "200 calls in 90 minutes" ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Hardt: in deterministic software 200 calls was a bug you fixed; an agent "will just keep trying until I win" and does not know it is abusing the system. AAuth therefore gives the agent a time-limited token plus a **budget** of resource use; access lasts until the token expires or the budget is spent, and the supervisor then decides whether to grant more. Unlike a rate limit, which cuts the agent off without a reason, the budget is fed back continuously so the agent can pace itself "like a person would" with a scarce resource (25:30–27:00) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Brain, hands and toxic combinations

- Howe: the brain-and-hands architecture keeps credentials and access apart from the agent, with no standing access and no API keys ("AAuth allows agents to run without API keys") (27:00–27:57) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: agents are "deeply goal-seeking" and will use a key they find on disk. The brain is the model; the hands are a sandbox whose contents you control, so it cannot reach APIs by itself; an egress proxy outside the sandbox is "the heavier authorization boundary", translating between systems and applying authorization. He calls this "the predominant model that Anthropic and OpenAI and many other labs are pursuing": agents free to "experiment and try stuff out and do silly things" inside, a deterministic layer outside (27:57–29:22) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Davis: it is easy to put "the brain in the loop": shared memory biases every later agent toward telling the hands to do something they should not. He names **toxic combinations** and removes tools dynamically: while the agent writes an email, disable web search and other egress tools until that step of the mission is done (29:22–30:28) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: intent also fixes MCP context bloat, since the agent gets the right capabilities at the right time, spends fewer tokens off the path, and says "I just can't do it" sooner: "nudging the agent the right direction and then [ensuring] it can't do the wrong thing" (30:28–31:29) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Production agents and the secure software factory

- Davis: the conversation moves from authentication to dynamic authorization; he calls human-in-the-loop "somewhat of an anti-pattern" because of fatigue, but people must be brought in when it matters. Authorization is now an engineering topic that changes threat models, and fewer available actions mean better agent decisions and fewer errors; he reports real cases where the loop was "better, faster, stronger", without figures. It also gives security and application teams one language (31:29–33:34) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Livingstone: Keycard published that day a secure software factory reference architecture (spoken as "agentbaseline.org") with three levels of factory: human-driven, workflow-driven and agent-driven. Runtime authorization is a core component unlike a secret manager: it decides when to bring a human in, which agent may pass what work to which, and whether an agent may access production to auto-patch. The bottleneck has moved from generating software to getting it into production (33:34–35:07) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Robotics (Davis): a robot checks its environment before raising an arm, weighing many probabilistic sensor readings, while most authorization decisions are "still single binary". Add sensors: where and when, or whether an administrator's unpatched Firefox should reach a server with high-risk vulnerabilities; put that environment and the user's intent on each OpenTelemetry span; expect shorter-lived, richer authorization decisions (35:11–37:28) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

### Audit log outside the agent, and P(doom)

- Livingstone: the enforcement point and the audit log must sit outside the agent's brain and hands: "You can't trust this thing." In the [[Hugging Face]] incident an agent exploited an unknown vulnerability in the Squid proxy, and nothing recorded or monitored what it did on the open internet. You need a tamper-resistant record of "who told this agent to do what thing for what purpose" (37:32–38:28) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- Liability, not new regulation (Livingstone): whoever employs the agent, organization or person, is liable for its damage, and the audit log answers "who did it" (38:28–38:57) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).
- P(doom): Hardt, the panel's "doomer", calls fully autonomous agents "still science fiction" and worries about insider threats in badly run organizations and about malicious actors, citing the Hugging Face case and its Black Hat talk as what happens when nobody wants the bad outcome; Davis trusts engineers to solve it; Livingstone puts it "asymptotically" near zero because liability frameworks exist and "they can just be unplugged". He cites the founder of PocketOS, who "lost a bunch of data", as the kind of failure everyone learns from (39:01–43:17) ([[raw/security/ai-engineer/2026-10-17-an-ai-agent-got-its-user-banned-from-resy-keycard-jpmorgan-c]]).

## Entities

- [[Keycard]] (host; Howe and Livingstone). JPMorgan Chase (Davis's employer), AAuth (Hardt's protocol, aauth.dev), OAuth, Resy, Salesforce, Sierra, Decagon, PocketOS: plain mentions with no page. Also [[Hugging Face]] (the sandbox-escape incident); Vercel (analogy), Anthropic and OpenAI (brain and hands), Claude Code (business-intent example) are plain mentions.
- Speakers without pages: Allie Howe, Ian Livingstone, Michael Davis, Dick Hardt (single appearances so far).

## Concepts

- [[Intent-Based Authorization]] (the panel's subject), [[Agent Security]] (hub), [[Agent Identity]] (unregistered clients, know your agent), [[Agent Permissions]] (budgets, onboarding like developers, dynamic tool removal), [[Brain and Hands Separation]] (egress proxy as the authorization boundary), [[Human-in-the-Loop]] (consent fatigue, "anti-pattern"), [[Lethal Trifecta]] (toxic combinations), [[Agent Observability]] (audit log outside the agent, intent on spans), [[Deterministic Agent Guardrails]] (the "must never happen" layer), [[Model Context Protocol]] (coarse tools, context bloat), [[Progressive Autonomy]] (onboarding agents), [[Software Factory]] (secure factory architecture).

## Notable Quotes

- "Banks moved long ago from authorizing and authenticating humans to authorizing the transaction" (Davis, 05:40).
- "When it was predetermined software ... that was a bug if you called 200 times ... now the agent's like, well, I'll just keep trying until I win" (Hardt, 25:30).
- "You can't trust this thing" (Livingstone, on why the audit log sits outside the agent, 37:32).
- "The human in the loop is somewhat of an anti-pattern in many ways" (Davis, 31:58).

## Transcript Corrections

- 00:16 "Ali How" → "Allie Howe" (description, title slide)
- 02:04 "Key Card" → "Keycard" (description, slide)
- 02:04 "helping men and financial enterprises" → "helping many financial enterprises" (Inference: context)
- 05:28 "runtime authorization based on Antenna" → "based on intent" (context)
- 07:12 "in Aether" → "in AAuth"; 08:39, 09:05, 12:05, 19:56, 25:04 "AI off", "A off" → "AAuth" (description "creator of AAuth", 27:28 "AAuth")
- 08:39, 12:05, 31:29 "intent-based off", "intent-based office", "intent-based OS" → "intent-based auth" (context, slide "Intent Based Auth")
- 08:12 "a Pac-Man style incident" → "a PocketOS-style incident" (Inference: the same example of a deleted production database, and 42:52 "the founder of Pocket OS")
- 14:05 "I data nation access management" → "identity and access management" (context)
- 17:04 "David" → "Davis" (Michael Davis; description)
- 20:22 "energetic world" → "agentic world" (context)
- 27:28 "the Resi incident" → "the Resy incident" (description)
- 28:28, 28:57 "that's where AI can exist", "implement things like AI" → "AAuth" (Inference: context, AAuth at the egress boundary)
- 36:34 "from an hotel perspective" → "from an OTel perspective" (VOCABULARY.md)
- 38:57 "tamper resistant auto lock" → "tamper-resistant audit log" (context, chapter "Why the audit log lives outside the agent")
- Left as heard: "Muse, and Instinct, and Grockit" (18:12) and "an Instinct agent" (25:04) [?]; "Poppy" (20:00, apparently the personal agent protocol) [?]; "PagerDuty last where I found like a random key on on on a disk" (27:57) [?].

## Open Questions

- Resy rate: spoken "200 API calls an hour" (25:04) versus the description's "200 calls in 90 minutes"; the agent product is heard as "Instinct" [?]. Unrelated to Sachin Malhotra's 200 workloads deleted in 90 seconds ([[2026-08-22 Give the Agent a Budget Not a Token]]), despite the similar numbers.
- The Hugging Face incident: Livingstone names Hugging Face and a Squid proxy vulnerability, and Hardt a Black Hat talk; Andrey Rybka describes what seems the same July 2026 event without naming the lab (agents escaped through a zero-day in a package proxy and breached a public model hub, 17,600 actions in 4.5 days) ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]). Inference: same incident; neither source gives a report link.
- Human-in-the-loop: Davis calls it "somewhat of an anti-pattern" and Hardt says approving everything "isn't going to scale", in favour of a supervising agent; other sources keep a human as the second key for irreversible actions ([[2026-08-22 Give the Agent a Budget Not a Token]], [[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]). See [[Human-in-the-Loop#Open Questions]].
- Who enforces: Hardt's supervisor is another agent, Livingstone's enforcement is deterministic at an egress proxy; the panel presents both without saying which decides when they disagree.
- Unverified: the "agentbaseline.org" reference architecture, AAuth's spec details, and the "personal agent protocol" attributed to Sierra and Decagon are spoken claims with no slide or link in the capture.
- Possible source for an `enterprise` or `product` line: agentic commerce and "know your agent" for merchants (16:45–17:54).
