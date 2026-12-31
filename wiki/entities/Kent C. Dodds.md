---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/web/no-ai-slop-manifesto]]"]
related: ["[[2026-12-02 Closing the Agentic Loop]]", "[[2026-12-06 No AI Slop Manifesto]]", "[[Software Factory]]", "[[Progressive Autonomy]]", "[[Retrospective Loop]]", "[[Grok Bot]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, educators]
aliases: [Kent Dodds, kentcdodds, Kody]
---

Kent C. Dodds is a web development educator ("educating people how to build web applications for over a decade"; creator of the Epic Stack) who in 2026 builds Kody (kody.codes), a solo product of about 1.5 million lines run almost entirely by coding agents ([[2026-12-02 Closing the Agentic Loop]]). He is also among the people thanked for contributions to the No AI Slop manifesto ([[2026-12-06 No AI Slop Manifesto]]).

## Details

- Kody: "a separate place that all of the agents can contribute to" (credentials, memories, integrations, automations, packages) instead of one assistant's walled garden; it executes user code in a custom runtime on Cloudflare Workers, with an MCP server and a desktop app ([[2026-12-02 Closing the Agentic Loop]]).
- His factory (November 2026, self-reported): 1,306 merged PRs in 30 days, 91% from cloud agents, 40 minutes median to merge; agents merge low- and medium-risk PRs on green CI; he reads PRs as Discord summaries ([[2026-12-02 Closing the Agentic Loop]]).
- Practices: a `primitives.yaml` map, about 100 agent-written ADRs, a 21-line AGENTS.md enforced by a test, a PR template with door type and cleanup fields, a deterministic `ship-pr` tick script, friction logs, feature flags with owners and removal conditions, restore-tested backups. His audit tool is `npx kcd-skills@latest autopilot` ([[2026-12-02 Closing the Agentic Loop]]).
- Plans with [[Grok Bot]] by voice on walks ([[2026-12-02 Closing the Agentic Loop]]).

## Relationships

- His trust ladder matches [[Progressive Autonomy]]; his friction logs are a form of [[Retrospective Loop]].
- See [[Software Factory]] for his definition of the term.

## Open Questions

- All numbers about Kody are his own; no defect or incident figures are given ([[2026-12-02 Closing the Agentic Loop]]).
