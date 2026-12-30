---
type: entity
created: 2026-12-29
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]"]
related: ["[[Patrick Debois]]", "[[Software Factory]]", "[[Concurrent Delivery]]", "[[Dark Factory]]", "[[Gardening Loops]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Dru Knox]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[Harness Engineering]]", "[[Agent Skills]]", "[[Self-Improvement Loop]]", "[[Inner Loop and Outer Loop]]", "[[Agent Readiness]]", "[[Code Review Agents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies]
aliases: [Tessl Factory, tessl.io, Tessl Agent, Tessl Launch]
---

Tessl is a company that offers a software factory ("Try the Tessl Factory — tessl.io") and runs one internally; [[Patrick Debois]] works there ([[2026-12-14 Multiplayer Software Factories]]). The workbook lists Tessl as one of the relays of Dan Shapiro's five levels behind the [[Dark Factory]] term ([[2026-10-13 Modern AI Engineering Workbook]]).

## Details

- Its engineering team sits in London; Debois works from remote ([[2026-12-14 Multiplayer Software Factories]]).
- Its internal factory moved work from solo development to asking on Slack with agents in the conversation ([[2026-12-14 Multiplayer Software Factories]]).
- Lessons from turning the factory on, as Debois tells them: factory maintenance piled up ("we have five factory tickets being filed about the factory. Who owns this?"), and everybody "felt out of the loop because there's so much changing", so the factory now writes summaries per audience (engineering, sales, support) ([[2026-12-14 Multiplayer Software Factories]]).
- Current work (Nov 2026): runaway agents, with a budget per feature so a feature also has to work "within the cost constraints"; and automating maintenance of the factory itself, because context goes stale and skills and coding standards drift, partly at commit level and partly in a nightly or weekly loop ([[2026-12-14 Multiplayer Software Factories]]). See [[Gardening Loops]].
- Its blog hosts Debois's post on review and risk ("review isn't the bottleneck, risk is", per the slide URL) ([[2026-12-14 Multiplayer Software Factories]]).

### Product (July 2026, per Dru Knox)

- Describes itself as "an agent enablement platform" that helps teams "go from scaling skills to building your own software factory" ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Skills registry: publish and version workflows and automations as skills, with built-in governance (security reviews, quality reviews, controls on who can publish and update what); registry entries are scanned for security, quality and how much they improve the agent's output ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Agent Skills]].
- Connectors from issue trackers to GitHub (Linear to a GitHub workflow at the time, more "coming soon") and code-review tools for agentic review standards and targeted checks ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Tessl Agent: mines PRs and issues for repeated work and turns it into skills run on GitHub Actions; ships one-click weekly maintenance scans (architecture quality, code duplication, test-suite quality, security vulnerabilities); keeps preference and goal files under `.tessl/memory/` (demo) ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Self-Improvement Loop]], [[Gardening Loops]].
- Tessl Launch (`tessl launch skill`): runs any skill as an automated workflow with a chosen agent (Tessl Agent, Codex, Claude Code or Gemini) in a sandbox with scoped permissions and GitHub tokens, "model- & agent-agnostic", with observability built in ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Internal workflow: all work starts as an issue, goes to a headless agent in a sandbox, which opens a PR that engineers comment on ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). This matches the control plane in [[Harness Engineering#Three loops and three layers (Knox)]].

## Relationships

- Employer of [[Patrick Debois]] ([[2026-12-14 Multiplayer Software Factories]]) and [[Dru Knox]], head of product and design ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).

## Open Questions

- The talk does not describe what the Tessl Factory product does beyond the internal factory's lessons. Knox's earlier talk (July 2026) describes the product (registry, Tessl Agent, Tessl Launch) but not under the name "Tessl Factory"; whether that is the same product is not stated ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
