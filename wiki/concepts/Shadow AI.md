---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-12-04.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]", "[[raw/enterprise/ai-engineer/2026-11-20-how-to-build-an-agent-that-builds-the-culture-zach-bruggeman]]"]
related: ["[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Michael Patterson]]", "[[Coder]]", "[[Lethal Trifecta]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Model Gateway]]", "[[Agent Security]]", "[[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Enterprise AI Adoption]]", "[[2026-11-20 How to Build an Agent That Builds the Culture]]", "[[Ramp Inspect]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, enterprise-adoption, security, enterprise]
aliases: [Shadow AI Usage, Unauthorized AI]
---

Shadow AI is unauthorized, decentralized use of AI tools at work: developers whose company has not approved agents put personal subscriptions on their laptops anyway, so the enterprise neither sees nor controls what the agents do ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Explanation

- Named by analogy with shadow IT (bringing your own VMs or technology to get work done). People do it "because they do get tangible benefits from using AI" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Why it is dangerous: once an agent runs on a laptop under a personal subscription, "the enterprise doesn't know what's happening", and agents can do a lot of damage fast; a laptop agent also has all three legs of the [[Lethal Trifecta]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- [[Michael Patterson]] ([[Coder]]) heard a newer term, "ninja AI" [?], for shadow AI at scale: many agents across an organization doing many things nobody knows about until much is broken ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- His remedy is to remove the reasons for it: agents "cannot get in the door without" CISO and security-architect approval, platform and DevOps buy-in, and real developer use cases; without those, "AI will still get used by developers - they will just resort to shadow AI" (slide). Sanctioned, isolated environments then give the company visibility ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). See [[Agent Sandboxing]].

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-12-04.jpg]]

- A sanctioned version of the same problem ([[Addy Osmani]], October 2026): companies that allowed teams to "go off and play around with agents" ended up with "hundreds, thousands of agents in some cases, and they just didn't know what they were doing"; enterprises now look at agent identity and telemetry to track what is happening ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).
- "Zero visibility" (Aiden Sochowski, Runlayer, October 2026): local MCP clients, agent products signed up for on the internet and authentication "all over the place" mean most companies cannot account for their agents; at Runlayer agents outnumber people five to one ([[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]).

- [[Steve Yegge]] (June 2026) warns that without an in-house design for supervising agents, "your non-engineers are going to spin up a bunch of agents with way too many permissions" ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).

- The other side (Ramp, November 2026): a shared internal agent that is "always available as a very solid baseline" meant Ramp "never needed to mandate usage", and people rarely reached for their own setups; personal tuning stays allowed (self-reported) ([[2026-11-20 How to Build an Agent That Builds the Culture]]). Inference: a good sanctioned default is the counterpart to blocking rollouts that push people to shadow tools.
## Related Ideas

- [[Lethal Trifecta]]: the risk shadow AI puts on unmanaged laptops ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- [[Agent Permissions]]: scoped credentials and observability are what sanctioned setups add ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Open Questions

- "ninja AI" may be misheard; no slide shows the term ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
