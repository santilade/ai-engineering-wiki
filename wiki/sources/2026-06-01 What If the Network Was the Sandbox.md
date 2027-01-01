---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]"]
related: ["[[Tailscale]]", "[[Agent Security]]", "[[Agent Sandboxing]]", "[[Agent Identity]]", "[[Model Gateway]]", "[[Deterministic Agent Guardrails]]", "[[Agent Observability]]", "[[Agent Permissions]]", "[[Claude Code]]", "[[Model Context Protocol]]", "[[2026-08-17 Security Firewall for Agents]]", "[[2026-10-28 Who Is Making This Request Agent Auth 101]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, identity, enterprise]
aliases: [What If the Network Was the Sandbox, Remy Guercio Talk, Tailscale Aperture Talk]
---

A 24-minute vendor talk at AI Engineer Europe 2026 (posted 1 June 2026) by Remy Guercio (Strategic Projects, [[Tailscale]]). He splits a sandbox into a boundary and a set of permissions, and argues that today both ways of granting permissions (an API key or an OAuth/OIDC login) put the credential inside the sandbox with the agent. Tailscale's answer is to move authentication and authorization to the network: every WireGuard connection on a tailnet carries a verified identity (user, SCIM groups, or tags for agents), and Aperture, Tailscale's LLM gateway, holds the one real provider key, so the sandbox holds only a placeholder and every model call, tool call and bash command shows up at the gateway ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

Video: https://www.youtube.com/watch?v=BM2JX9hqsVQ

## Key Points

### A sandbox is a boundary plus permissions

![[raw/assets/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale/00-01-30.jpg]]

- The components of a sandbox, at the most basic level: "a boundary" (something is in, something is out) and "a set of permissions" (slide). Without permissions or identity it is "a sandbox without any toys" (01:15–01:52) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- The description states the thesis: sandboxing conflates execution isolation with access control, so a fully isolated runtime can still hold credentials the agent can abuse ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Both usual permission models put the key in the box

![[raw/assets/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale/00-02-48.jpg]]

- Permissions are handled today by API keys or by OAuth (OIDC) (slide). API keys are what the model labs prefer ("you pay the full price") and do not separate authN from authZ: a key simply grants access to some or all models. Even a synthetic key is a risk, because "the models are very clever at doing things with keys that they maybe shouldn't", especially in a long-running loop (01:52–02:48) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- OAuth/OIDC is the more cost-effective route, but both happen inside the sandbox: the key goes in, or an account is logged in there ("your [OpenClaw]'s running over there with your account just kind of hanging out"). The agent "is in a box, but it actually has access to the thing to give it permissions" (02:48–03:18) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Identity at the network layer

- Tailscale is built on WireGuard, which gives keys to every node on a network; Tailscale adds identity on top. The question of the talk: what if authN and authZ lived at the network level (03:18–03:58) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- On a tailnet every connection is a direct WireGuard connection (container, GPU server, laptop, phone) and carries who and what is connecting: the logged-in user, their groups synced by SCIM (for example the engineering org), or for an agent such as a PR review bot in a GitHub Action, a tag or set of tags (03:58–04:54) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- The identity both governs access ("you can't even talk to something if you don't have a certain set of permissions") and reaches the service on the other side, replacing the usual IP address plus API key (04:54–05:28) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Aperture: a gateway that holds the only key

- Aperture is an LLM gateway like others: one key per provider (Anthropic, OpenAI, Gemini, Vertex, Bedrock) is stored on it. Because it is a node on the tailnet, it sees the identity of everything that talks to it (05:42–06:34) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Example sandbox: a GitHub Actions runner joins the tailnet through GitHub's federated OIDC when it spins up and gets a tag; the tag decides what it may do through Aperture, where the rules are written. On the runner side "there's actually no key", so nothing can be exfiltrated or used beyond its bounds (06:34–07:28) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- The marketing slide's tagline: "A centralized gateway for your AI tools and infrastructure to control, monitor, and enforce access policies–without managing API keys or requiring additional logins" (05:42) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Agent setup (demo, Settings, Agent Setup tab): for [[Claude Code]] the `settings.json` sets `apiKeyHelper` to echo a dash, "so you don't complain that there is no API key", and `ANTHROPIC_BASE_URL` to the Aperture node; tabs cover Claude Code with Bedrock or Vertex, a shell variant and Codex, and Guercio adds Gemini CLI (11:46–12:12) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### What the gateway sees

- The demo dashboard (Dashboard, Logs, Tool Use, Adoption, Models, Integrations, Settings, API) shows, per identity, tokens, models, spend per model and every request with headers and full request and response bodies, including everything Claude Code sends at the start of a session. A "say hello" in Claude Code cost about 20 cents because of the initial context; the next request was cheaper (07:28–09:47) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Tailscale's PR review bot runs on every PR update under a dogfood tag; its 30 days of requests can be opened one by one, for example a 4-cent request that ran three bash commands at once (09:47–10:32) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- The Tool Use view extracts tool calls from the model traffic: Bash, Read, Grep, Edit, Glob, MCP, Agent, TaskCreate, TaskUpdate, Write, per user or tag. Guercio claims "a sort of a guarantee" of having seen every tool call, because the extraction does not happen in the container or harness: "if it had to make a tool call, it had to go through Aperture" (10:39–11:09) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Revocation at the network: when access is cut, the agent cannot reason "the key no longer works, let me go to this other endpoint", because it never had a key, only a dash (11:09–11:46) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Debugging: the same logs show why a pipeline broke, for example a "10-word story" that came back with nine words from Opus 4.6 with 1M context; a PR review bot that depends on a fixed output shape can fail the same way and is otherwise hard to inspect (12:12–13:59) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Budgets, quotas and hooks

- Costs and budgets work across providers: one pool ("here's just a thousand dollars and you can decide to use it how you wish") rather than a budget per provider; quotas such as "$5 a day" (13:59–15:26) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Webhooks send each tool call, with all its information, to a third party; because all traffic must pass the gateway, these hooks are "basically guaranteed" to run (14:28–14:57) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Aperture is on Tailscale's free plan (15:35) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Build your own with tsnet

- Aperture uses only public Tailscale identity primitives, available in the open-source Go library tsnet: a program joins the tailnet and reads the same identity. An internal MCP server or API can then ask "who made this request?" without OAuth and without opening itself to everyone. Inference: "a whole [charter]" (heard "charge") was that Aperture had to be built on Tailscale without private APIs, so "in theory, you could go build [it] yourself" (15:35–17:03) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

### Q&A

- Permissions are configured in two places: grants in Aperture (who it applies to; model access and quotas, MCP access through an MCP proxy, hooks, roles; groups "soon"), or as an application capability in Tailscale's main policy (ACL) file, which sends arbitrary metadata with the identity, "guaranteed by the Tailscale control plane". Everything has a visual editor and JSON, and an API for GitOps workflows (17:03–18:46) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Transparent interception instead of a base URL: possible, and debated internally, but rejected as not "the Tailscale way", because hidden redirection makes things "break and shift" and move "out from under you". The aim is easy LLM access for developers and easy controls and tool-call visibility for security and IT (18:46–20:25) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Per-user tool permissions: not yet; today grants are by model and provider, plus quotas, keyed on SCIM-defined groups. Budgets can stack (a big team budget, a smaller per-person one, combined as a union) or differ by endpoint (unlimited internal GPU endpoints, a cap on Opus 4.6) (20:25–21:28) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Agents that write and run code instead of calling tools: harder, but "the whole reason" Tailscale put the gateway at the LLM layer rather than only the MCP layer, because even with skills or code the agent is "still running something" that appears in the model traffic. He concedes an agent could write obfuscated code and run it step by step (21:28–22:56) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).
- Customers first want to know what agents do at all ("forget about blocking it for a second"); on Tailscale's internal instance "bash dominates" everything else (vendor-reported; the on-screen view was the demo instance). Guardrails on commands, such as refusing `rm -rf /`, are planned, not shipped (22:56–23:42) ([[raw/security/ai-engineer/2026-06-01-what-if-the-network-was-the-sandbox-remy-guercio-tailscale]]).

## Entities

- [[Tailscale]] (speaker's company; Aperture, tsnet, grants). [[Claude Code]] (demo agent). OpenClaw, Codex, Gemini CLI, GitHub Actions, WireGuard (plain mentions).

## Concepts

- [[Agent Sandboxing]], [[Agent Identity]], [[Model Gateway]], [[Deterministic Agent Guardrails]], [[Agent Observability]], [[Agent Permissions]], [[Model Context Protocol]], [[Agent Security]].

## Notable Quotes

- "It's a sandbox without any toys." (01:30)
- "It's in a box, but it actually has access to the thing to give it permissions." (03:14)
- "If it had to make a tool call, it had to go through [Aperture]." (10:44)
- "Internally, if you were to look at our actual instance, bash dominates everything else." (23:04)

## Transcript Corrections

- 02:48 "open claws" → "OpenClaw's" (VOCABULARY.md)
- 04:27 "skim syncing groups", 20:32 "skim provider" → "SCIM" (context)
- 10:44 "aperture" → "Aperture" (description, slide)
- 15:35 "TS net" → "tsnet" (context; Tailscale's Go library)
- 16:30 "a whole charge here" → "a whole charter" (Inference: context)
- 17:59 "application This right here is called like an application capability" → "application capability" (context)

## Open Questions

- Does the gateway really see everything? Guercio claims a guarantee of seeing every tool call at the LLM layer; Ryan Dahl (Deno) argues LLM gateways cover only traffic to the model provider, not the agent's own calls to databases and infrastructure ([[2026-08-17 Security Firewall for Agents]]), and Guercio concedes obfuscated code run step by step. Inference: Aperture sees what the model asked for, not what the sandbox executed; an egress proxy on other traffic is still needed. See [[Model Gateway#Open Questions]].
- The demo and the numbers (20-cent hello, bash dominance) come from Tailscale's own demo and internal instances; no independent measurement.
- How tags compare with per-run identity: a tag identifies a class of agent (this project's PR bot), while Kamil Potrec asks for an identity "often per run or session" ([[2026-10-28 Who Is Making This Request Agent Auth 101]]).
