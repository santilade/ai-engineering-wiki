---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-05-10.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-06-40.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-08-04.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/security/ai-engineer/2026-09-03-tethered-our-agents-are-us-shu-fang-two-sigma]]"]
related: ["[[Simon Willison]]", "[[Agents Rule of Two]]", "[[Prompt Injection]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[Model Context Protocol]]", "[[Tool Poisoning]]", "[[Context Engineering]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[Context Failure Modes]]", "[[Tool Engineering]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Michael Patterson]]", "[[Coder]]", "[[Shadow AI]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[Model Gateway]]", "[[2026-04-17 State of the Claw]]", "[[OpenClaw]]", "[[Peter Steinberger]]", "[[Agent Security]]", "[[2026-09-03 Tethered Our Agents Are Us]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, harness-engineering, security]
aliases: []
---

The lethal trifecta is [[Simon Willison]]'s rule (2025-06-16) that an agent with private data, untrusted content and a way to communicate externally can be made to send that data to an attacker. The only reliable defense is to remove one of the three legs, not to write a better prompt ([[2026-11-30 Prompt Engineering Research]], [[2026-11-30 Harness Engineering Research]]).

## Explanation

- The three legs: access to private data, exposure to untrusted content, and the ability to communicate externally ([[2026-11-30 Prompt Engineering Research]]).
- [[Prompt Injection]] mixes trusted and untrusted text in one context, so the prompt is not a security boundary; the defense is architectural ([[2026-11-30 Prompt Engineering Research]]).
- The easiest leg to remove is usually the exfiltration path ([[2026-11-30 Harness Engineering Research]]).
- Willison on filter products: catching "95% of attacks" is "very much a failing grade" in security terms ([[2026-11-30 Harness Engineering Research]]).

## Examples

- [[Model Context Protocol]] "encourages users to mix and match tools from different sources" (Willison), which can put all three legs in one agent ([[2026-11-30 Tool Engineering Research]]).
- [[Context Engineering]] decides exposure: untrusted content placed in the same context window as private data is one of the context failure modes ([[2026-11-30 Context Engineering Research]]).
- Meta's browsing-assistant configuration removes the private-data leg with a sandbox that holds no session data (see [[Agents Rule of Two]]) ([[2026-11-30 Harness Engineering Research]]).
- [[Thariq Shihipar]] ([[Anthropic]]) paraphrases it (admitting he gets it "a little bit wrong") as: an attacker who takes over an agent still has to get the information back out, so sandboxing the network is a good defense ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Michael Patterson]] ([[Coder]], World's Fair, July 2026): a coding agent on a developer laptop (Claude Code, Codex, OpenClaw) has all three legs by default: the laptop's files, credentials, company IP and databases; untrusted content from the web, error messages, tickets and CI/CD logs; and free upload and download. His slide definitions: private data "where agents can see personal information, credentials, company IP"; untrusted content "allows external actors to provide unwanted contamination to models via prompt injection"; external communication is "the vector in which agents can use to exfiltrate data, or harm systems" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Patterson's risk scale (slide): 1 of 3 "does not introduce serious danger"; 2 of 3 "is not acceptable in the enterprise (but manageable in less secure contexts)"; all 3 "is never acceptable", and then "it's not if, it's when" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Coder's mirror image, the "Trifecta of Agent Security": separate the user's machine (agents in virtual environments), intercept external communication (model and tool calls through a secure network proxy), and secure the agent's environment (network and filesystem restrictions, scoped credentials). Its three products for this are cloud development environments, a model proxy and an agent firewall; see [[Agent Sandboxing]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- [[OpenHands#Robert Brennan|Robert Brennan]] ([[OpenHands]], July 2026) lists the same laptop exposure without the trifecta name: with `--dangerously-skip-permissions` the agent reaches all local files, secrets in environment variables and the home directory, and connected production databases and Kubernetes clusters; limiting what it can reach limits "the blast radius of a prompt injection attack" ([[2026-10-12 Sandboxes Aren't Optional]]).

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-06-40.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-08-04.jpg]]

- [[Peter Steinberger]] ([[OpenClaw]], April 2026), showing Willison's post on a slide: "the big risk is ... the lethal trifecta ... That's not anything special to OpenClaw. It's like any ... power[ful] agent system has [this] problem. The more powerful you make it, the more it can do for you, but the more you also have to understand what it does." His mitigation is the trust model: a personal agent only you can talk to; in a group chat, turn on sandboxing, and a team agent "should only know what the team can know" ([[2026-04-17 State of the Claw]]).
- Removing the external leg without losing search (Two Sigma, 2026): web search and fetch go to a cached Google index inside the VPC perimeter, so untrusted content is curated and no traffic leaves the network; the price is results up to about 24 hours old ([[2026-09-03 Tethered Our Agents Are Us]]).

## Related Ideas

- [[Agents Rule of Two]]: Meta's generalization (2025-10-31). The trifecta names three data-flow legs for exfiltration; the Rule of Two widens the third leg to "change state or communicate externally" and turns the rule into allowed session configurations ([[2026-11-30 Harness Engineering Research]]).
- [[Agent Sandboxing]] and egress proxies are the usual way to cut the exfiltration leg ([[2026-11-30 Harness Engineering Research]]).
- [[Tool Poisoning]] is one route for untrusted content to enter through tool descriptions and outputs ([[2026-11-30 Tool Engineering Research]]).
- [[Shadow AI]]: agents on personal subscriptions put the full trifecta on unmanaged laptops ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Open Questions

- How many legs are acceptable? Willison's rule needs all three for exfiltration, and Meta's [[Agents Rule of Two]] allows any two per session ([[2026-11-30 Harness Engineering Research]]). [[Michael Patterson]] says two of three is "not acceptable in the enterprise" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). Inference: Patterson may be counting harms beyond exfiltration (deleted databases, destructive commands), which the Rule of Two covers by widening the third leg to "change state".
