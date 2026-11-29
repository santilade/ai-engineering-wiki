---
type: concept
created: 2026-11-28
updated: 2026-11-29
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]", "[[raw/software-factories/Software Factory.pptx]]", "[[raw/software-factories/stage-3-factory-design]]", "[[raw/software-factories/factory-repo/docs/design]]", "[[raw/software-factories/factory-repo/docs/interfaces]]", "[[raw/software-factories/factory-repo/docs/todo]]", "[[raw/software-factories/dashboard_design.html]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.20.08.png]]", "[[raw/assets/software-factories/warp/Screenshot 2026-11-12 at 23.30.07.png]]", "[[raw/software-factories/repos/mattpocock-skills/README]]", "[[raw/software-factories/repos/addyosmani-agent-skills/README]]", "[[raw/software-factories/repos/pstack/README]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-06-launch-pause-resume]]", "[[raw/software-factories/repos/humanlayer-12-factor-agents/content/factor-08-own-your-control-flow]]"]
related: ["[[AI Engineering Disciplines]]", "[[Agent Loop]]", "[[Agent Gateway]]", "[[Run Record]]", "[[Factory Benchmarks]]", "[[Software Factory]]", "[[Factory Engineering]]", "[[Context Engineering]]", "[[Hermes]]", "[[OpenCode]]", "[[Claude Code]]", "[[Warp Factories]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[pstack]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[2026-11-25 Software Factory Deck]]", "[[2026-11-14 Stage 3 Factory Design]]", "[[2026-11-22 Factory Project Docs Snapshot]]", "[[2026-11-28 Factory Dashboard Design]]", "[[2026-11-28 Warp Cloud Software Factories Talk]]", "[[2026-11-27 Matt Pocock Skills Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-26 pstack Repo]]", "[[2026-11-28 Kitchen Repo Docs Snapshot]]", "[[2026-11-20 AI Code Review Repo Docs Snapshot]]", "[[2026-11-28 Past Session Evidence]]", "[[Deterministic Agent Guardrails]]", "[[ai-code-review]]", "[[2025-09-21 12-Factor Agents Repo]]", "[[12-Factor Agents]]"]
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

## The Vault Owner's POCs

- POC lesson (kitchen, Hermes runs 2026-10-26 to 2026-10-30): skill text alone did not stop agents from reaching for secrets and raw APIs, so the fixes went into the guard, which now also judges code passed to `execute_code` and to interpreters ([[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]). See [[Deterministic Agent Guardrails]].
- POC lesson (kitchen, 2026-10-25): headless `hermes -z` likely auto-approves guard asks, so in one-shot runs every ask is a block, and in-session sub-agents reach the guard with the coordinator's role, profile and cwd ([[2026-11-28 Kitchen Repo Docs Snapshot#KITCHEN-8 Implementation Loop]]; [[2026-11-28 Kitchen Repo Docs Snapshot#Guard]]).
- Kitchen POC isolation (as of 2026-11-28): its own [[Hermes]] profile and an `opencode-kitchen` launcher with its own config folder, both set up by `kitchen setup` ([[2026-11-28 Kitchen Repo Docs Snapshot#Harnesses]]).
- ai-code-review limits (as of 2026-11-20): on `develop`, reviewers are still capped at 40 tool calls and 30 model requests, plus a 1200 s wall clock per reviewer ([[2026-11-20 AI Code Review Repo Docs Snapshot#Limits and Settings]]).
- ai-code-review runs reviewers as typed pydantic-ai agents that record each run's stop status (`ok`, `no-output`, `timeout`, `limit`, `error`), and the comment marks a cut pass as not fully reviewed (as of 2026-11-20) ([[2026-11-20 AI Code Review Repo Docs Snapshot#Reviewer Runs]]; [[2026-11-20 AI Code Review Repo Docs Snapshot#Posting and the Review Comment]]). Its runtime image has no node and no opencode ([[2026-11-20 AI Code Review Repo Docs Snapshot#CI Integration]]). See [[OpenCode]].
- ai-code-review call policy (decided 2026-11-18, on `develop` from 2026-11-20, unchanged through 2026-11-26): every model call is streamed; a call with no token for 180 s is cancelled and repeated (2 repeats); an unreachable endpoint is retried after 30 s, 2 min and 5 min; the client library's own retries are off (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Streamed Calls With Stall and Retry Policy]]).
- POC lesson (2026-11-18 to 2026-11-20): ai-code-review reviewers stay on the thinking model; a no-thinking fallback gave shallow reads and loops (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Reviewers Stay on the Thinking Model]]).
- POC lesson (2026-11-23 and 2026-11-24, one MR): a larger output cap (32k instead of 12k) halved the cut runs but doubled review time, because the cuts were loops from temperature 0.1; Qwen model-card sampling removed the token-limit cuts on the next small-diff runs (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Output Cap and Sampling Fix for Cut Runs]]).
- POC lesson (2026-10-29, restated 2026-11-25): on the self-hosted model server, decode (thinking output) is the load and input is cheap, so trimming tools does not help (from past sessions, not reviewed one by one) ([[2026-11-28 Past Session Evidence#Decode Is the Load]]). The kitchen POC runs Hermes `delegate_task` sub-agents on the no-thinking variant of the model ([[2026-11-28 Kitchen Repo Docs Snapshot#Harnesses]]).

## Related Ideas

- [[Agent Loop]]: the harness keeps the loop safe; budgets and stuck detection live in code, not in prompts.
- [[Context Engineering]]: output caps and compaction are harness choices that shape context.
- [[12-Factor Agents]]: argues for owning prompts, context and control flow (pause, resume, tracing, rate limits, durable sleep) instead of a framework's black box; going past 70-80% quality with a framework means reverse-engineering it ([[2025-09-21 12-Factor Agents Repo#The 12 factors]], [[2025-09-21 12-Factor Agents Repo#Why the guide exists]]).
