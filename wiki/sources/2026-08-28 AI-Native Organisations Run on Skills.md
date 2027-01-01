---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]"]
related: ["[[Enterprise AI Adoption]]", "[[Agent Skills]]", "[[McKinsey]]", "[[Skill Evals]]", "[[Progressive Disclosure]]", "[[Model Gateway]]", "[[2026-11-08 What AI Coding Leaders Do Differently]]"]
supersedes: []
superseded_by: []
tags: [enterprise, agent-skills, org-design, governance]
aliases: [AI-Native Organisations Run on Skills, Skills Governance, Skills as Microservices]
---

A 20-minute AI Engineer World's Fair talk (1 July 2026, AI-Native Enterprises leadership track, posted 28 August) by Imad Touil, distinguished engineer at QuantumBlack (AI by [[McKinsey]]). He argues that an organization's know-how ends up in its skills, because hooks, MCP servers and sub-agents carry little of it; ungoverned skills become a new class of technical debt, so skills should be designed like microservices and run from a central platform with a catalog, dependencies, versions, access control, evaluation and named owners ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

Video: https://www.youtube.com/watch?v=M05vON8i0aI

The 15-team simulation in the talk is labelled "illustrative & directional" on the slide: it is a model, not measured data.

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-00-54.jpg]]

## Key Points

### The stack and where the know-how lives

- A show of hands: most of the room has built skills, fewer share them in a team, a handful govern them across the organization (00:22–00:54) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- "The agentic software stack has two loops" (slide): the inner loop is the coding-agent harness (context manager, tools and MCP, memory and state, skills loader); the outer loop is workflows (skills, sub-agents, MCP servers, hooks). Beneath them sit enablement components (sandbox, MCP gateway, [[Model Gateway]], a knowledge graph over core systems, codebase and skills registry, a workflow marketplace), and above them the context layer (CLAUDE.md or AGENTS.md, tool schemas, memory, retrieved content) (01:04–02:48) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Specify, plan, tasks, implement is one step, "building a product increment"; the real lifecycle adds product strategy, market research, discovery, data preparation and data-product delivery, platform engineering, launch, performance and incidents, and an organization runs many such lifecycles (mobile, internal, customer-facing); what he shows is "probably 10 20% of what it is" (02:48–05:39) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Of a workflow's four components, hooks only trigger on events, MCP servers are mostly vendor-provided ("who actually build a lot of MCPs?"), and sub-agents mainly protect the context window, so "all of your know-how is actually at the skills level"; without structured skills "you're not really having a deterministic workflow". Workflows are "harness blueprints" that shape the harness at run time (05:39–07:03) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Adoption timeline as he gives it: Anthropic's first skills article about eight months earlier, an open standard two months later, most agents adopting it by February 2026; skill counts in public repositories and registries are rising; he cites SkillsBench results in software engineering and cybersecurity as higher with skills than without (07:03–08:24) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-02-06.jpg]]

### Skills designed like microservices

- Slide "The unit that makes know-how executable, portable, and cheap", skills design principles: reusable, modular (one job, single responsibility), discoverable (auto-triggered by context), portable (across projects and harnesses, e.g. Claude Code to Cursor), specialized (deep domain expertise per task, not a monolith), composable (chain without duplication or conflict), consistent (same standards every time) and cost-efficient (load only when needed, via progressive disclosure) (08:27–09:48) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]). See [[Progressive Disclosure]].
- The example skill `data-retention-policy/` (slide): a SKILL.md of about 85 tokens at startup ("Enforce regulatory data retention rules (GDPR, HIPAA, SOX) across storage and pipeline configs"), `rules.yaml` (retention periods per data class), `scripts/audit-compliance.py` (scan and flag expired records) and `references/gdpr-art17.md` (right-to-erasure guidance) (09:48–10:16) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Composed regulation skills (retention policy, disclosure standards, GDPR rules, fill-in templates) are pulled at run time by a "regulatory disclosure review" workflow that yields a stored audit report and improvement items that loop back into the codebase (10:16–11:09) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-10-16.jpg]]

### Ungoverned skills as technical debt

- Duplication (teams on the same stack build the same skills); quality decay unless skills are retested against new models, not only their original task; discoverability and ownership (like Backstage as an internal developer portal answered "who owns this microservice?"); composability, which needs governance and a domain-driven catalog; security, since skills can carry prompt injection and scripts, so public skills need a checking pipeline; and permissions, since some skills hold sensitive business logic (11:09–13:00) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

### A central platform and owners

- Slide "Scaling skills through teams, governance, and a shared platform": individuals create, test, improve and use skills with one agreed tool; teams share and co-improve them; a centralized platform provides a catalog with metadata and search (an MCP server over the catalog and a CLI to pull skills into an IDE or a factory sandbox), dependencies, versioning and lifecycle (the agent notices a newer version and pulls it), access control, and evaluation and observability (13:00–14:41) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Governance "is where technology stops solving the problem": architects, engineering leads, infrastructure leads and cyber leads each own domains of the catalog and keep skills in line with policy (14:41–15:14) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-13-52.jpg]]

### The simulation (illustrative)

- 15 teams of 5 to 12 engineers (138 engineers on the slide) over six months, scored on skills per engineer, daily use, duplication, and quality and security. Ungoverned: productivity and quality "Low–Medium", token cost "Medium–High", because without a regulation skill someone is "[vibe] coding back and forth" to steer the agent. Governed: productivity and quality "Medium–High", cost "Low–Medium", and at month 5.4 "532 skills created over 6 months, 421 good, 30 weak, 81 bad/dup, 79% healthy, 15% at risk"; once one skill is published, the next engineer's harness finds and pulls it (15:14–17:58) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-16-14.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s/00-17-36.jpg]]

### Beyond skills

- Apply the same central platform to whole workflows (e.g. provisioning infrastructure), with improvements pushed back (17:58–18:40) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]).
- Next: skills registries (internal developer portal vendors are adding them), skill evaluation (his easy win: statically check skills against Anthropic's best practices, since a badly structured or badly invoked skill is likely low quality), and auto-evolving skills, which without governance would multiply the debt (18:44–20:06) ([[raw/enterprise/ai-engineer/2026-08-28-ai-native-organisations-run-on-skills-how-to-structure-and-s]]). See [[Skill Evals]].

## Entities

- QuantumBlack, AI by [[McKinsey]] (speaker's firm). Imad Touil (no page, first source featuring him). Plain mentions: Anthropic, Claude Code, Cursor, Backstage, SkillsBench.

## Concepts

- [[Enterprise AI Adoption]] (hub: skills governance), [[Agent Skills]] (skills as the unit of know-how, catalog governance), [[Skill Evals]] (static checks, retesting against new models), [[Progressive Disclosure]] (cost-efficient loading), [[Model Gateway]] (enablement layer). Compare McKinsey's three-tier catalog in [[2026-11-08 What AI Coding Leaders Do Differently]].

## Notable Quotes

- "At the end of the day you will find all of your know-how is actually at the skills level." (06:37)
- "If we don't govern skills, we will start creating a new class of technical [debt]." (11:09)
- Governance "is where technology stop[s] solving the problem." (14:41)

## Transcript Corrections

- 00:01 "Imatel" → "Imad Touil" (title)
- 00:01 "Quantum Black" → "QuantumBlack" (slide logo)
- 01:04, 05:39 "sub aents" → "sub-agents" (VOCABULARY.md)
- 02:06 "cloud code MD file", "agency file" → "CLAUDE.md", "AGENTS.md" (VOCABULARY.md)
- 05:39 "scales" → "skills" (context)
- 07:03, 19:22 "entropic" → "Anthropic" (VOCABULARY.md)
- 07:36 "skills bench" → "SkillsBench" (VOCABULARY.md)
- 07:36 "auto engineering" → "software engineering" (Inference: context, paired with cybersecurity)
- 11:43 "backstage the IDP" → "Backstage, the internal developer portal" (context, 18:44)
- 04:47 "DLC iss" → "SDLCs" (Inference: context)
- 16:14 "vip coding" → "vibe coding" (VOCABULARY.md)
- 11:09 "technical depths" → "technical debt" (description)

## Open Questions

- The simulation's outcomes follow from its assumptions; no real organization's data is shown, and the category bands (Low–Medium and so on) have no units.
- McKinsey colleagues recommend a catalogue that is "deliberately few" golden-path skills plus sandbox tiers ([[2026-11-08 What AI Coding Leaders Do Differently]]), while this talk stresses a large shared registry with versioning and discovery; the two are compatible (curation inside a registry) but differ in emphasis.
