---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-04-32.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-16-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-19-12.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-12-sandboxes-arent-optional-4-ways-to-isolate-coding-agents-rob]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]"]
related: ["[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Michael Patterson]]", "[[Agent Sandboxing]]", "[[Lethal Trifecta]]", "[[Deterministic Agent Guardrails]]", "[[Shadow AI]]", "[[2026-10-12 Sandboxes Aren't Optional]]", "[[OpenHands]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Model Gateway]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, companies]
aliases: [Coder.com, coder.com]
---

Coder is a company that sells self-hosted remote development environments, which it now positions as isolated places for coding agents to run instead of developer laptops ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Details

- Founded 2017; 100+ employees distributed globally; $80M+ total funding raised (slide, mid-2026). Per [[Michael Patterson]], founded by three teenagers making Minecraft mods who were tired of configuring VMs ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Product: "consistent and secure remote development environments", configured with Terraform, self-hosted (bring-your-own cloud tenant or on-premises), open source, model- and cloud-agnostic ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Customers, per Patterson: six of the top ten big banks, hedge funds and "three-letter government agencies"; it fits where SaaS does not or where code cannot sit on a developer laptop ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Agent security pitch: three architectural guardrails, cloud development environments (CDEs), a model proxy and an agent firewall, mapped onto the three legs of the [[Lethal Trifecta]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). See [[Agent Sandboxing]], [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte/00-04-32.jpg]]

## Relationships

- Employer of [[Michael Patterson]] ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Inference: [[OpenHands]] makes the same off-the-laptop argument at the same event (July 2026), but its Agent Canvas spans laptop, Docker, VM and Kubernetes environments instead of self-hosted CDEs ([[2026-10-12 Sandboxes Aren't Optional]]).
- Listed with GitHub Codespaces, Gitpod and VS Code Remote Development as examples of CDEs ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).

## Open Questions

- The talk gives no measurements of how well the model proxy strips injections or how the agent firewall decides which commands are "blessed" ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- [[Uber]] runs the model-proxy idea as an internal [[Model Gateway]] for 100M+ requests a day, with PII redaction and five guard models held under 100 ms ([[2026-08-21 Building Blocks for Uber's Software Factory]]); Coder gives no latency or volume figures.
