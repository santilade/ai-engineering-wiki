---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-00-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-01-54.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-36.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-44.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-05-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-08-46.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-09-58.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-10-06.jpg]]"]
related: ["[[Suraj Gupta]]", "[[Warp]]", "[[Warp Factories]]", "[[Zach Lloyd]]", "[[Ben Holmes]]", "[[Self-Improvement Loop]]", "[[Inner Loop and Outer Loop]]", "[[Agent Skills]]", "[[Issue Triage]]", "[[Memory Engineering]]", "[[Offline Memory Consolidation]]", "[[Model Routing]]", "[[Factory Benchmarks]]", "[[Human-in-the-Loop]]", "[[Claude Code]]", "[[Codex]]", "[[Software Factory]]", "[[2026-09-27 Software Engineering Is Becoming Factory Engineering]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-11-09 How to Build a Software Factory That Improves Itself]]", "[[Open-Weight Models]]"]
supersedes: []
superseded_by: []
tags: [software-factories, talk, self-improvement, agent-memory, model-routing, cloud-agents]
aliases: [Building Self-Improving Agent Software Factories, Software Factories Improve Themselves, Suraj Gupta Warp Talk]
---

A 13-minute talk by [[Suraj Gupta]], who leads harness development at [[Warp]], on the Expo Stage of the AI Engineer World's Fair (1 July 2026; posted 27 Sep 2026). It shows three concrete ways a [[Software Factory]] improves itself, each with a demo from Warp's own factory: skills improved by an outer-loop agent through pull requests, persistent agent-scoped memory stores in Warp's cloud agent platform Oz, and model routing by rules, backed by an eval sidecar ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). Video: https://www.youtube.com/watch?v=TN3mj92oZ8I

## Key Points

### Framing

- Warp started with an agentic development environment "born out of a modern-day terminal" with about a million active users, and is now building a cloud agent platform so teams can build software factories (00:14–00:30) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Self-improvement and software factories are usually discussed separately; "less has been said about how software factories themselves can self-improve over time". He expects maintaining factories to become "an extremely important part of our jobs" as engineers move "from building products to building factories" ([01:26](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=86s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Slide "How do factory agents get better over time?": Skills, Memory, Model routing (01:54) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-01-54.jpg]]

### 1. Skills improved by an outer-loop agent

- Skills give agents procedural memory, but they "get stale over time": humans give feedback and agents learn things in their own runs, so the skill becomes dated (02:05–02:30) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Agent Skills]].
- The fix Warp uses internally: an **inner-loop agent** applies the skill (does the triage); an **outer-loop agent** observes the inner agent's runs and improves its skill by looking for mistakes and for human feedback ([02:30](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=150s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Inner Loop and Outer Loop]], [[Self-Improvement Loop]].
- Demo repo `warpdotdev-demos/issue-triage-loop` (commit by zachlloyd and oz-agent, "Add issue triage self-improvement loop: skills, workflow, seed script"). Warp says its client repository is open source and "fully run as a factory" (03:18) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Inner skill `.agents/skills/triage-issue/SKILL.md` (screen, 04:00): "Triage a newly opened GitHub issue into one of three buckets (ready-to-implement, needs-info, duplicate), apply the matching label, and post a triage comment requesting feedback"; frontmatter `version: 1`, which "is bumped automatically by the `improve-triage-skill` agent when it revises this skill"; uses the `gh` CLI. A GitHub workflow runs it on every new issue ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Issue Triage]].

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-00.jpg]]

- Outer skill `.agents/skills/improve-triage-skill/SKILL.md` (screen, 04:14–05:04): "Observe how humans responded to past automated issue triage and propose improvements to the triage-issue skill via a pull request. Use on a schedule or on demand." Its steps ([[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-14.jpg]]; [[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]):
  1. Find past triage decisions: issues updated in the last 14 days whose triage comment starts with the marker `<!-- oz-triage v:<N> -->`, where N is the skill version that produced it.
  2. Collect feedback signals: thumbs up or down on the triage comment; human replies after it (corrections such as "this isn't a duplicate", follow-ups, complaints); **bucket drift** ("A maintainer replacing the bot's bucket label is ground truth that the bot was wrong"); duplicate accuracy.
  3. Synthesize a small number of generalizable lessons that describe a category of issue and its handling, for example "Crash reports without OS/version info were marked ready-to-implement twice and corrected to needs-info — require environment details for crash reports". "Bad lessons are one-off fixes ('issue #14 was mislabeled') — never write those." Weighting: maintainer relabels and explicit corrections are strong, reactions moderate, and silence weak positive.
  4. Edit the triage skill only if at least one well-supported lesson exists: append it under `## Learned guidelines`, revise or remove a contradicted guideline instead of adding a conflicting one, keep the three buckets, bump the version.
  5. Open a pull request on a `skill-improvement/<date>` branch, never on the default branch.
- Guardrails in the outer skill: never change the marker convention, the feedback footer, the bucket names or the `## Learned guidelines` section; keep that section to at most 15 bullets, consolidating or pruning the weakest; if signals are weak or conflicting make no change, since "An empty run is a valid outcome" (05:04, screen) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-36.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-04-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-05-04.jpg]]

- Why a pull request: every skill change is tracked in Git, giving "full observability into ... how that skill [has] transformed over time", and a human reviews each update so a mistaken outer-loop agent does not make the triage agent worse ([05:04](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=304s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Human-in-the-Loop]].

### 2. Persistent memory

- Skills remember procedures, "but what about everything else?" A Sentry agent that finds and fixes an issue may or may not rediscover the same root cause next time, and even if it does it has "wasted a lot of tokens re-gathering context on an issue that you've already fixed before" (05:35–06:00) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Persistent memory is "a fact store scoped to an agent". As with skills, an outer-loop agent extracts facts, learnings and outcomes from the inner agent's runs so future runs "can lean on what's already been done" ([06:00](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=360s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Memory Engineering]].
- Demo in Oz, Warp's cloud agent platform (06:42–07:18): any cloud agent can have memory stores attached. The agent "Saleor Sentry Demo" (READ WRITE) has a store described as "known noise patterns to skip, saleor codebase architecture notes, past fix patterns that worked, previous triage decisions and their outcomes, root cause analysis, etc."; it holds 5 memories, for example a Saleor payment webhook vulnerability and its defensive pattern, an error-handling principle for React render utilities, GraphQL null-response handling, and a Sentry error-seeding classification pattern. Each memory has View Run, Versions, Edit and Delete ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Memories are versioned and editable by humans (create, update, delete), "but primarily this ... memory creation loop is driven by agents". Each memory links to the run it came from, so a human can judge whether it was important or "kind of like a local maxima that I don't want to include" (07:00–07:18; the live link failed because the staging platform is IP-gated) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-18.jpg]]

- A later run, "Investigate And Classify Sentry Issues" (07:50, screen), triaged three Sentry issues as fix-now, opened three PRs, and ended its summary with "Memories used" and "Memory candidates" lists; he says it used the store's memories to speed up the work. Run panel: harness Warp, 752.6 credits, 36.6 min ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-07-50.jpg]]

- Memory in Oz works across harnesses: Warp's own harness, [[Claude Code]] and [[Codex]]; memories are created automatically whatever runs on Oz, while humans keep control to review, version, delete or edit them, "all that being fully traceable" ([08:15](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=495s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

### 3. Model routing

- Why it matters in a factory: running every agent that does "simple things like triage or fixing simple CI failures with Opus" becomes "prohibitively expensive" ([08:46](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=526s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Model Routing]].
- Warp's out-of-the-box routers are its **auto models**; Warp keeps re-evaluating new models for Pareto efficiency, so a new user is better served than by pinning Opus or Haiku (09:14–09:40). The model picker (10:06, screen) lists auto (responsive), auto (cost-efficient), auto (genius), auto (open-weights), Pareto, a custom "Orchestrator" router and fixed models ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).
- Custom model routers are rule files: "Routes each request to a concrete model based on your routing rules, rather than using a single fixed model" (screen). The demo `~/.warp-dev/custom_model_routers/orchestrator.yaml` (`type: prompt`, default `claude-4-6-sonnet-high`) routes database migrations for an acme-payments service to `glm-5.2-fireworks`, debugging production incidents or fixing failing CI tests to `claude-4-8-opus-high`, scaffolding from internal templates to `kimi-k27-code-fireworks`, and release notes, runbooks or API docs to `qwen-3.7-plus-fireworks` (09:58–10:36) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-09-58.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-10-06.jpg]]

- Writing such rules is "more of an art than a science" today; next, Warp is building customer-facing evals where you define what you care about and which knobs to turn, to see whether Haiku, GLM or Opus is better on a specific class of issues "specific to your workflows and not just some ... generic benchmark that someone posted online" ([10:50](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=650s)) ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]). See [[Factory Benchmarks]].
- Inside Warp today (slide "Model Routing / Eval Sidecar", 11:42): an incoming request goes to a Router (Anthropic, OpenAI and Kimi logos), which picks a model and returns the response; an eval sidecar samples requests (eval sampler, outcome scorer, policy update) and feeds back into the router. It uses a best-of-k approach: for a prompt, Oz runs agents across several models. Finding: "UI tasks are really well done with GLM. ... We don't really need to run those with Opus" ([11:42](https://www.youtube.com/watch?v=TN3mj92oZ8I&t=702s)). This is internal for now and planned for the product ([[raw/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-08-46.jpg]]

## Entities

- [[Suraj Gupta]]: speaker; leads harness development at Warp (slide: "AI Engineering Lead @ Warp, Previously @ Snowflake").

![[raw/assets/software-factories/ai-engineer/2026-09-27-building-self-improving-agent-software-factories-suraj-gupta/00-00-36.jpg]]

- [[Warp]] (Oz, auto models, custom model routers), [[Warp Factories]], [[Zach Lloyd]] (co-author of the demo repo commit), [[Claude Code]], [[Codex]].
- Passing mentions: Sentry, Saleor (the codebase behind the Sentry demo), GitHub, Opus, Haiku, GLM, Kimi, Qwen, Fireworks (in model IDs), Snowflake.

## Concepts

- [[Self-Improvement Loop]], [[Inner Loop and Outer Loop]]: the outer-loop agent that edits skills and extracts memories.
- [[Agent Skills]]: skills as procedural memory, versioned in frontmatter.
- [[Issue Triage]]: the three-bucket triage skill.
- [[Memory Engineering]]: agent-scoped, versioned, traceable fact stores.
- [[Offline Memory Consolidation]]: memory extraction from past runs by a separate agent.
- [[Model Routing]], [[Factory Benchmarks]]: rule-based routers, auto models, eval sidecar.
- [[Human-in-the-Loop]]: human review of skill PRs and memory edits.

## Notable Quotes

- "Less has been said about how software factories themselves can self-improve over time, so that the factory can get better, more efficient, faster." (01:26)
- "Those skills get stale over time." (02:05)
- "All of the improvements to the inner loop skill are going to be tracked through [Git]." (05:04)
- "You can think of this as a fact store scoped to an agent." (06:00)
- "It can become prohibitively expensive to run all of your agents that are doing simple things like triage or fixing simple CI failures with Opus." (08:46)
- "At this point though, that's kind of more of an art than a science." (10:36)

## Transcript Corrections

- 00:12 "Siraj Gupta" → "Suraj Gupta" (video title, slide)
- 05:04 "tracked through get" → "tracked through Git" (context, description)
- 05:35–07:50 "century agent", "your century" → "Sentry agent" (description, browser tab "Sentry Demo")
- 07:50 "memory sort" → "memory store" (context)
- 08:15 "Warp Zone, proprietary harness" → "Warp's own proprietary harness" (Inference: context, a list of harnesses)
- 08:15 "plot code" → "Claude Code" (description, VOCABULARY.md)
- 08:15 "Kodak" → "Codex" (description, VOCABULARY.md)
- 09:14 "working on at work" → "working on at Warp" (Inference: context)
- 10:06 "model routed models" → "model routers" (screen "Custom Model Router")
- 10:06 "GLM fire" → "GLM [on] Fireworks" (screen `glm-5.2-fireworks`)
- 10:06 "Quen" → "Qwen" (screen `qwen-3.7-plus-fireworks`, VOCABULARY.md)
- 11:42 "best-at-k" → "best-of-k" (Inference: context, running several agents across models per prompt)

## Open Questions

- Visibility of memory: [[Ben Holmes]] (Warp, October 2026) prefers scoring because with memory and dreaming "it's very invisible what the agent actually decided" ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]); Gupta, from the same company three months earlier, presents Oz memories as versioned, editable and traced to their source run. Both kept on [[Memory Engineering]] and [[Offline Memory Consolidation]]. Inference: Gupta's traceability answers "where did this memory come from", not Holmes' "did it change behaviour".
- Five or two memories? Gupta says the Sentry run used "those five memories" in the store (07:50), but the run summary on screen lists two under "Memories used" and two under "Memory candidates". Possibly a different count on another screen; not resolved.
- Skill names differ between Warp's two World's Fair talks: Lloyd's slide pairs `issue-triage/SKILL.md` with `improve-issue-triage/SKILL.md` ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]), while this demo repo uses `triage-issue` and `improve-triage-skill`. Inference: the slide simplified the names; whether `issue-triage-loop` is the "Cloud Factory Demo" starter repo Lloyd shows is not stated.
- Active users: "about a million" here against Lloyd's "over 800,000" in a talk from the same event ([[2026-09-27 Software Engineering Is Becoming Factory Engineering]]). Rounding, or a different count; recorded on [[Warp]].
- The demo router sends "fixing failing CI tests" to Opus, while the talk argues against paying Opus prices for "simple CI failures". Inference: the rule separates hard incident and CI debugging from simple fixes, but the file does not say so.
- The GLM-for-UI finding comes with no numbers, task count or model versions; compare WarpBench, where glm 5.3 flash scored 0.93 against gpt-5.6-sol's 0.95 at about a third of the cost ([[2026-11-09 How to Build a Software Factory That Improves Itself]]). Both are Warp self-measurements.
- How the outer-loop memory extractor decides what is a fact, and how stale or wrong memories are retired besides manual deletion, is not shown.
- How rule-based routing relates to the self-improving "LLM routing rules" in [[Warp Factories]]' inference layer ([[2026-11-09 How to Build a Software Factory That Improves Itself]]) is not explained; Inference: the eval sidecar's "policy update" is the self-improving part.
