---
type: entity
created: 2026-12-29
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-14-multiplayer-software-factories-patrick-debois-tessl]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-10-06-harness-engineering-how-to-build-a-software-factory-dru-knox]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]"]
related: ["[[Patrick Debois]]", "[[Software Factory]]", "[[Concurrent Delivery]]", "[[Dark Factory]]", "[[Gardening Loops]]", "[[2026-12-14 Multiplayer Software Factories]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Dru Knox]]", "[[2026-10-06 Harness Engineering How to Build a Software Factory]]", "[[Harness Engineering]]", "[[Agent Skills]]", "[[Self-Improvement Loop]]", "[[Inner Loop and Outer Loop]]", "[[Agent Readiness]]", "[[Code Review Agents]]", "[[2026-05-03 Context Is the New Code]]", "[[Context Development Lifecycle]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]", "[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Steve Yegge]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies, security]
aliases: [Tessl Factory, tessl.io, Tessl Agent, Tessl Launch]
---

Tessl is a company that sells skill and context tooling (review, optimization, a registry, per [[2026-05-03 Context Is the New Code]]) and a software factory ("Try the Tessl Factory — tessl.io") and runs one internally; [[Patrick Debois]] works there ([[2026-12-14 Multiplayer Software Factories]]). The workbook lists Tessl as one of the relays of Dan Shapiro's five levels behind the [[Dark Factory]] term ([[2026-10-13 Modern AI Engineering Workbook]]).

## Details

- Its engineering team sits in London; Debois works from remote ([[2026-12-14 Multiplayer Software Factories]]).
- Its internal factory moved work from solo development to asking on Slack with agents in the conversation ([[2026-12-14 Multiplayer Software Factories]]).
- Lessons from turning the factory on, as Debois tells them: factory maintenance piled up ("we have five factory tickets being filed about the factory. Who owns this?"), and everybody "felt out of the loop because there's so much changing", so the factory now writes summaries per audience (engineering, sales, support) ([[2026-12-14 Multiplayer Software Factories]]).
- Current work (Nov 2026): runaway agents, with a budget per feature so a feature also has to work "within the cost constraints"; and automating maintenance of the factory itself, because context goes stale and skills and coding standards drift, partly at commit level and partly in a nightly or weekly loop ([[2026-12-14 Multiplayer Software Factories]]). See [[Gardening Loops]].
- Its blog hosts Debois's post on review and risk ("review isn't the bottleneck, risk is", per the slide URL) ([[2026-12-14 Multiplayer Software Factories]]).

### Product (May 2026, per Patrick Debois)

- `tessl skill review` validates a skill against the spec (11 checks, such as `SKILL.md` line count ≤ 500 and valid name and description fields; docs.tessl.io/evaluate/evaluating-skills) ([[2026-05-03 Context Is the New Code]]).
- `tessl skill review --optimize` rewrites a skill from eval feedback: an Arduino skill went from 33% to 96% on Tessl's "skill quality score" in 3 automated iterations ([[2026-05-03 Context Is the New Code]]). See [[Skill Evals]].
- Context packages and the Tessl Registry ("The package manager for agent skills and context"): versioned skills with dependency declarations and bundled evals, installed with `tessl install acme/skill@1.2.0`, published to tessl.io/registry ([[2026-05-03 Context Is the New Code]]). See [[Context Development Lifecycle]].
- Its own onboarding for AI agents is a skill rather than code: find the user's package manager, then the ecosystem, then run the steps with the user ([[2026-05-03 Context Is the New Code]]).
- Hosts AI DevCon (London, 1–2 June 2026; slide "AI DevCon by Tessl"), whose content Debois curates ([[2026-05-03 Context Is the New Code]]).

### Product (July 2026, per Dru Knox)

- Describes itself as "an agent enablement platform" that helps teams "go from scaling skills to building your own software factory" ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Skills registry: publish and version workflows and automations as skills, with built-in governance (security reviews, quality reviews, controls on who can publish and update what); registry entries are scanned for security, quality and how much they improve the agent's output ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Agent Skills]].
- Connectors from issue trackers to GitHub (Linear to a GitHub workflow at the time, more "coming soon") and code-review tools for agentic review standards and targeted checks ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Tessl Agent: mines PRs and issues for repeated work and turns it into skills run on GitHub Actions; ships one-click weekly maintenance scans (architecture quality, code duplication, test-suite quality, security vulnerabilities); keeps preference and goal files under `.tessl/memory/` (demo) ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). See [[Self-Improvement Loop]], [[Gardening Loops]].
- Tessl Launch (`tessl launch skill`): runs any skill as an automated workflow with a chosen agent (Tessl Agent, Codex, Claude Code or Gemini) in a sandbox with scoped permissions and GitHub tokens, "model- & agent-agnostic", with observability built in ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
- Internal workflow: all work starts as an issue, goes to a headless agent in a sandbox, which opens a PR that engineers comment on ([[2026-10-06 Harness Engineering How to Build a Software Factory]]). This matches the control plane in [[Harness Engineering#Three loops and three layers (Knox)]].
- Al Harris ([[Kiro]]) cites a Tessl-hosted conference in the same week (November 2025) and its argument that with the right grounding docs it should not matter what language or framework you build in ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

## Relationships

- [[Steve Yegge]] says he advises Tessl and that it works on agents that watch over other agents ("who's looking over your agent's shoulders") (June 2026) ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- Employer of [[Patrick Debois]] ([[2026-12-14 Multiplayer Software Factories]]) and [[Dru Knox]], head of product and design ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).

## Open Questions

- The talk does not describe what the Tessl Factory product does beyond the internal factory's lessons. Knox's earlier talk (July 2026) describes the product (registry, Tessl Agent, Tessl Launch) but not under the name "Tessl Factory"; whether that is the same product is not stated ([[2026-10-06 Harness Engineering How to Build a Software Factory]]).
