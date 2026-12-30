---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/warp]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt]]"]
related: ["[[Software Factory]]", "[[Self-Improvement Loop]]", "[[Factory Benchmarks]]", "[[Factory Metrics]]", "[[Agent Instruction Files]]", "[[Warp Factories]]", "[[Warp]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[Zach Lloyd]]", "[[Helios vs Warp Factories]]", "[[2026-09-14 Agents Without Code]]", "[[Philipp Schmid]]", "[[Agent Skills]]", "[[Memory Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, infrastructure-as-code]
aliases: [Factories as Code, Factories-as-Code, Factory Definition]
---

Defining a software factory's agents, workflows, skills, MCP servers, runners, scorers and benchmarks in a version-controlled repository, so that factory versions can be tested and coding agents can change the factory. The idea comes from [[Warp]]'s talk on [[Warp Factories]].

## Explanation

- The definition covers workflows, skills, MCP servers and where they run; version control lets you test factory versions and lets coding agents update the factory ([[2026-11-30 Warp Factories Talk]]).
- Layer 00 of Warp's factories stack ("Factories-as-Code"): `factory.yaml`, agent definitions, automation definitions, launch config (runners), repo config ([[2026-11-30 Warp Factories Talk]]).

## Examples

- Warp's internal factory "wilson" lives in `warpdotdev/factory-dev`, folder `v1/`: `agents/` (code-review, design, foreman, implementation, spec, triage, each with an `agent.md`), `automations/`, `benchmarks/`, `runners/`, `scorers/`, `skills/`, `webhooks/` and `factory.yaml` ([[2026-11-30 Warp Factories Talk]]).
- `factory.yaml` declares `schemaVersion: v1alpha1`, `name: wilson`, GitHub factory config checks, about 11 repositories, and `benchmarkRepoSubstitutions` that map a source repo to a benchmark copy ([[2026-11-30 Warp Factories Talk]]).
- The web UI marks configuration "Managed in GitHub. Configuration is read-only here." A bot commits changes, for example "Restore Wilson's one-pass adversarial review limit" ([[2026-11-30 Warp Factories Talk]]).

- At agent scale ([[Philipp Schmid]], July 2026, slide "Agents Are Just Files"): `my-agent/` holds `agent.yaml` (environment configs), `AGENTS.md` (persona and rules), `memory/learnings.md` (patterns learnt from execution) and `skills/<name>/SKILL.md`, "simplifying deployment and lifecycle management using standard filesystems" ([[2026-09-14 Agents Without Code]]). Inference: the same idea as Warp's factory repo, one level down: the agent rather than the factory is the versioned folder.

![[raw/assets/software-factories/ai-engineer/2026-09-14-agents-without-code-skills-yaml-and-filesystems-replaced-pyt/00-17-04.jpg]]

## Related Ideas

- [[Self-Improvement Loop]]: agents propose PRs against the factory definition; this needs the factory to be code.
- [[Factory Benchmarks]]: benchmark suites and repo substitutions live in the same repo.
- [[Agent Instruction Files]]: per-agent `agent.md` prompts are instruction files at factory scale.
- Inference: Pocock's software-factory skill reaches a similar end by other means: every task slot names a product and every task answers five questions, but it does not prescribe one config file ([[2026-11-27 Matt Pocock Skills Repository]]).
