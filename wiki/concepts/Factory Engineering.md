---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.15.46.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.19.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.00.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.21.28.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.02.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.22.34.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/README]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/AGENTS]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Software Factory]]", "[[Retrospective Loop]]", "[[Agent Loop]]", "[[Loop Contracts]]", "[[Harness Engineering]]", "[[Agent Skills]]", "[[Factory Benchmarks]]", "[[Warp]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-10-16 AI Kitchen Operating Model]]"]
supersedes: []
superseded_by: []
tags: [software-factories, platform-engineering, configuration-as-code]
aliases: [Factories as Code, Factory Definition, Factory Engineer]
---
Factory engineering is the work of improving the software factory itself (its loops, skills, context, models and gates) instead of the product. Its main tool is "factories as code": the whole factory defined in a version-controlled repository, changed only by reviewed PRs, often proposed by agents ([[2026-11-28 Warp Cloud Software Factories Talk#Two Kinds of Engineering]], [[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]).

## Explanation

### Two kinds of engineering

- [[Warp]] ([[Zach Lloyd]]) splits engineering in two: product engineers still build features and fix bugs, but by putting work into the factory; factory engineers (a platform team or general engineers) improve the factory's skills, context and model mix. This "system that actually builds the software" becomes more important ([[2026-11-28 Warp Cloud Software Factories Talk#Two Kinds of Engineering]]).
- Factory engineers and managers get dashboards on automation, cycle time and spend ([[2026-11-28 Warp Cloud Software Factories Talk#Demo of Wilson, Warp's Internal Factory]]).
- The vault owner's deck (2026-11-25) proposes the split as an ownership rule for the factory POC: the factory engineer owns the loops (workflow, prompts, limits, gates, metrics); the product engineer owns intent, plans, the codebase with its lint rules and tests, and the final merge. A failing loop is the factory engineer's fix; a codebase that lets an agent make a mistake gets a new check from the product engineer ([[2026-11-25 Software Factory Deck#Three layers: build from the inside out (slide 4)]]).
- In the Stage 3 design (2026-11-14) the factory engineer sees all teams, loops and benchmarks, and a loop owner is the factory engineer who approves MRs to that loop ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]).

### Factories as code

- Warp: a strict, version-controlled definition of workflows, skills, MCPs and where agents run lets you test factory versions and lets coding agents update the factory. It is layer 00 of Warp's stack ([[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]], [[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]]).
- Warp's repository holds agent definitions, automations, benchmarks, runners, scorers, skills, webhooks and `factory.yaml` (schemaVersion v1alpha1, with target repositories and benchmark repo substitutions). The UI shows agent configuration as read-only, "Managed in GitHub" ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]).
- Each Warp agent is an `agent.md` with frontmatter (description, agent type, model, runner, MCP servers) and a prompt body ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]]).
- A bot commits to the factory repo, for example "Restore Wilson's one-pass adversarial review limit": agents change the factory definition ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Definition in a Repo]]).
- The factory POC (Stage 3 design 2026-11-14, built as of 2026-11-22) puts the whole factory in one monorepo (`factory.yaml`, `contracts/`, `lib/`, `loops/<loop>/`, `platform/`, `dashboard/`, `chat/`, `cli/`, `templates/`), with one-way imports and no loop importing another loop. Platform and loops deploy separately because loop changes are small and frequent ([[2026-11-14 Stage 3 Factory Design#Factory as code (layer 00)]], [[2026-11-22 Factory Project Docs Snapshot#Architecture]]).
- In the dashboard prototype (2026-11-28), the dashboard never changes the factory definition: every change is an MR to the definition repository, reviewed by the loop owner, and versions deploy to test, staging and prod with a canary; a work item keeps its version for all its runs ([[2026-11-28 Factory Dashboard Design#Factory definition]]).
- The factory POC repo (as of 2026-11-22) follows its own rules: it has its own project config, strict checks, and the author never verifies its own part ([[2026-11-22 Factory Project Docs Snapshot#Engineering rules]]).
- At Stage 2 the kitchen POC (as of 2026-10-16) tried the same idea as its "chain" tier: a versioned `kitchen` repository the team edits by MR ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]]).

## Examples

- Warp's self-improvement inbox proposes PRs to the factory definition, for example telling the implementation step to read repository skills whose descriptions match the code ([[2026-11-28 Warp Cloud Software Factories Talk#Self-Improvement Loop]]). See [[Retrospective Loop]].
- The Stage 3 design (2026-11-14) proposes that the factory POC's retrospective requires a benchmark result before a factory change merges ([[2026-11-14 Stage 3 Factory Design#Improvement (layer 04)]]). See [[Factory Benchmarks]].
- Loop owners (Stage 3 design, 2026-11-14): each loop has one owner, a factory engineer who approves MRs to that loop; another factory engineer can change it, but the owner approves ([[2026-11-14 Stage 3 Factory Design#People and access (layer 06)]]). The vault owner's team idea of 2026-11-19 (session only) adds cross-cutting areas such as chat, benchmarks, retros and infra.

## Related Ideas

- [[Loop Contracts]]: what each loop definition declares.
- [[Harness Engineering]]: the per-agent shell a factory definition selects.
- [[Agent Skills]]: one of the parts the definition versions.
