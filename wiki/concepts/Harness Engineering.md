---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.20.08.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/pstack/README]]"]
related: ["[[AI Engineering Disciplines]]", "[[Agent Loop]]", "[[Agent Gateway]]", "[[Run Record]]", "[[Factory Benchmarks]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Context Engineering]]", "[[Hermes]]", "[[OpenCode]]", "[[Claude Code]]", "[[Warp Factories]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[pstack]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, agents, infrastructure]
aliases: [Agent Harness, Harness]
---
Harness engineering is building the software shell around a model: its tools, permissions, sandbox, file access, retries, logging and cost limits. "The model is the pilot; the harness is the plane." In the vault owner's factory POC plan (deck, 2026-11-25) the harness is a swappable, versioned part of each agent, named in every run record and compared in benchmarks ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).

## Explanation

- Layer 6 of the vault owner's [[AI Engineering Disciplines]]. Question: "What can it do, and safely?" Symptom of a weak harness: the agent did something it should not be able to do ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]], [[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).
- The deck's speaker notes: the harness is infrastructure, and "most reliability gains in agents come from here, not from the prompt" ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- The term "harness engineering" is credited to Ryan Lopopolo (OpenAI), 11 Feb 2026 ([[2026-10-13 Modern AI Engineering Workbook#Vocabulary and attribution]]).
- In the Stage 3 design (2026-11-14) for the factory POC, an agent is model + harness + skills + tools; each loop picks its harness behind a common adapter contract ([[2026-11-14 Stage 3 Factory Design#Vocabulary]], [[2026-11-14 Stage 3 Factory Design#Inference (layer 03)]]).

## Examples

- Coding agent (disciplines deck): tools to read, edit, run tests and search; ask before `rm`, `git push` or network; sandbox to one repo folder; token budget, timeouts and a full action log. With a weak harness the agent deletes the wrong folder; with a strong one it cannot ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]).
- AI code review: paths jailed to the checkout, 40 tool calls, 30 model requests, a per-reviewer timeout, one CI job ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]).
- [[Factory Project]] POC (as of 2026-11-22): planned harnesses are [[OpenCode]] and Pydantic AI; only the Pydantic AI adapter is built. The harness gives every agent three read-only workspace tools with hard output caps and an optional tool budget that dedupes identical calls ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- The same POC harness has a "finishing step": on tool budget, request limit, a third identical call or 80% of the context budget, it sends the history once more with no tools and takes the structured output ([[2026-11-22 Factory Project Docs Snapshot#Harness, models and context]]).
- [[Warp Factories]]: each agent definition names its harness, model, host and runner; orchestration supports the Warp, [[Claude Code]] and Codex harnesses; Warp argues a factory must support "any harness" because the best ones keep changing ([[2026-11-28 Warp Cloud Software Factories Talk#Factory Workflow and Agents]], [[2026-11-28 Warp Cloud Software Factories Talk#The Factories Stack]], [[2026-11-28 Warp Cloud Software Factories Talk#Factory as Infrastructure]]).
- Kitchen POC (as of 2026-10-16): the plan makes the harness replaceable. Skills are plain `SKILL.md`, guards are pure functions served by one `kitchen-guard` executable to every harness, and scheduled jobs are declared once and rendered per scheduler. [[Hermes]] "is not a role; it is where roles run" ([[2026-10-16 AI Kitchen Operating Model#Chain, restaurant, chef]], [[2026-10-16 AI Kitchen Operating Model#Roles]]).
- Skill packs push some limits down to the harness: Pocock leaves subagent-recursion guards to the harness, Osmani's pack calls the Ralph restart loop "harness behavior", and pstack ships an adapter doc that maps Cursor names to Claude Code ([[2026-11-27 Matt Pocock Skills Repo#Scope and what is out of scope]], [[2026-11-23 Addy Osmani Agent Skills Repo#Lifecycle and slash commands]], [[2026-11-26 pstack Repo#Claude Code adapter]]).

## In the factory record and benchmarks

- In the deck's POC plan (2026-11-25), the [[Run Record]] logs the harness version in its Config block ([[2026-11-25 Software Factory Deck#Logging, scoring and benchmarking (slide 5)]]).
- A [[Factory Benchmarks|benchmark]] experiment may change the harness as its one variable; the dashboard prototype's sample (2026-11-28) compares two harness versions ([[2026-11-28 Factory Dashboard Design#Benchmarks]]).
- The Stage 3 design (2026-11-14) argues that because the model proxy and the [[Agent Gateway]] see nearly every action, policy and trace do not depend on which harness runs ([[2026-11-14 Stage 3 Factory Design#Architecture and layers]]).

## Related Ideas

- [[Agent Loop]]: the harness keeps the loop safe; budgets and stuck detection live in code, not in prompts.
- [[Context Engineering]]: output caps and compaction are harness choices that shape context.
