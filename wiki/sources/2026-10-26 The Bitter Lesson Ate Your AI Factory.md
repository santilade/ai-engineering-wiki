---
type: source
created: 2026-12-04
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]"]
related: ["[[Stanislav Zmiev]]", "[[Bitter Lesson]]", "[[Software Factory]]", "[[Dark Factory]]", "[[Harness Engineering]]", "[[Spec-Driven Development]]", "[[Loop Engineering]]", "[[Ralph Loop]]", "[[Prompt Engineering]]", "[[Test-Driven Development]]", "[[Agent Skills]]", "[[Grilling]]", "[[Matt Pocock Skills]]", "[[Claude Code]]", "[[Codex]]", "[[Model Context Protocol]]", "[[StrongDM]]", "[[Kiro]]", "[[Geoffrey Huntley]]", "[[Graph Engineering]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Data Flywheel]]", "[[2026-09-27 Orchestras Not Factories]]", "[[2026-10-18 Stop Telling Agents How]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[DeepSWE]]"]
supersedes: []
superseded_by: []
tags: [software-factories, bitter-lesson, opinion, agents]
---

Opinion post by Stanislav Zmiev (2026-10-26) arguing that every AI workflow (prompt engineering, spec-driven development, Ralph loops, harness engineering, software and dark factories) is made useless by the next frontier model, per Sutton's bitter lesson, and that people keep using these workflows after they stop helping ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).

## Key Points

- Thesis: "For every AI workflow we define, the next model makes it useless", and most people cling to outdated workflows for months after ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- The [[Bitter Lesson]]: any domain knowledge, harness or workflow built above a model is outshone by a larger, smarter model; the 1997 chess program that beat Kasparov won with deep search, not encoded human chess knowledge ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- The author names as "dead": AI code completion, [[Prompt Engineering]], [[Harness Engineering]], [[Spec-Driven Development]], [[Loop Engineering]], [[Software Factory]] and [[Dark Factory]] ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Claim: modern models perform worse with factories and constraining skills ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]). Evidence cited (linked, not ingested):
  - Dan Luu ran 26 testing instructions and some popular testing skills on agents implementing Zstd; "no additional instructions" did well above average and the popular skills underperformed.
  - Kun Chen measured that asking agents to do [[Test-Driven Development|TDD]] makes them worse.
  - On DeepSWE, near-bare mini-swe-agent did as well as or better than [[Claude Code]] and [[Codex]] CLI.

### Which model killed which workflow (author's timeline)
- OpenAI o1 (reasoning) made few-shot and chain-of-thought prompting irrelevant ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Sonnet 3.5 gave rise to vibe coding; Sonnet 3.7 made crafted prompts irrelevant and moved people from tab-complete to generating whole functions and modules ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Opus 4 with Claude Code made agentic coding viable for weekend projects; Opus 4.5 for work. People in the author's circle wrote 70-80% of code with it, which ended AI tab-complete and repo-packing ("compact-your-codebase-into-one-prompt") tools ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- GPT-5.4 tracked a long task list without plan mode, spec-driven development or a [[Ralph Loop]], making all three unnecessary. The only useful part of SDD left is getting requirements from the user, better done with Pocock's `/grill-with-docs` skill ([[Grilling]], [[Matt Pocock Skills]]) ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Fable 5 kept track of work and made good decisions alone, lowering the need for guardrails and checks; its cost made "reviewer" workflows popular (cheap model works, asks Fable for decisions) ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- GPT-5.6 Sol with strong computer and browser use made [[Model Context Protocol|MCP]] servers optional for most websites and apps ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Opus 5.5 fixed Claude's prose issue and decides like Fable at a fraction of the cost, removing the need for reviewer workflows and for factories on frontier models ("arguably" factories were already unnecessary at GPT-5.6 Sol) ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).

### The graph
- "Every workflow dies to the next model" plots each workflow's span of use, its start, the model that killed it, and Google search share ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]], ![[raw/assets/software-factories/zmievsa-bitter-lesson/bitter-lesson-graph.png]]):
  - Few-shot and chain-of-thought: CoT paper to o1-preview.
  - Prompt engineering: ChatGPT launch to Claude 3.7 Sonnet.
  - Tab-complete: Supermaven to Claude 3.7 Sonnet.
  - Repo packing (Repomix, gitingest): code2prompt to Claude Opus 4.
  - Plan mode: Claude Code plan mode to GPT-5.4.
  - Spec-driven development: [[Kiro]] launch to GPT-5.4.
  - Ralph loop and loop engineering: [[Geoffrey Huntley|Huntley]]'s Ralph post to GPT-5.4.
  - Software and dark factories: [[StrongDM]]'s factory to Claude Opus 5.5.
  - Harness engineering: Anthropic's harness guide to Claude Opus 5.5.
- Search interest for each workflow rose or stayed high after it became mostly useless on frontier models, and the time from a workflow's introduction to its death keeps shrinking ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).

### Advice and limits
- A naive, concise prompt into Claude Code with Opus 5.5 beats every AI factory, because factories needlessly constrain the model and written rules cannot foresee every situation; the post links Shuhari (going beyond the rules) and an Anthropic article on folding subagents into the main agent loop ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- AI courses and books are outdated on release; read the short articles labs publish with each model instead ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Many skills and guardrails stay relevant; you still want some customization, but each model needs less ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- Scope: the argument covers frontier models only. Many of these workflows remain valid for local models such as Qwen, especially at 27B size ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).
- The post carries a self-correction: its dismissal of Gemini "got old faster than I expected" ([[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]).

## Entities

- [[Stanislav Zmiev]] (author), [[Claude Code]], [[Codex]], [[Model Context Protocol]], [[StrongDM]], [[Kiro]], [[Geoffrey Huntley]], [[Matt Pocock Skills]].
- Passing mentions: Richard Sutton, Dan Luu, Kun Chen, DeepSWE, mini-swe-agent, Supermaven, Repomix, gitingest, code2prompt, Gemini, Qwen, OpenAI, Anthropic.

## Concepts

- [[Bitter Lesson]], [[Software Factory]], [[Dark Factory]], [[Harness Engineering]], [[Spec-Driven Development]], [[Loop Engineering]], [[Ralph Loop]], [[Prompt Engineering]], [[Test-Driven Development]], [[Agent Skills]], [[Grilling]].

## Notable Quotes

- "For every AI workflow we define, the next model makes it useless."
- "whenever somebody tries to build yet another factory or a really constraining skill, I roll my eyes since modern models perform **worse** with these tools."
- "your workflow is likely already outdated."

## Open Questions

- The post is opinion; its evidence (Dan Luu, Kun Chen, DeepSWE) is linked but not ingested, so the benchmark claims are unverified in this wiki.
- "Killed by a model" dates are the author's judgment; the graph's search-share curves are the only data series.
- It contradicts most software-factories sources, which treat harness engineering, SDD, loops and factories as current practice. See Open Questions on [[Software Factory]], [[Harness Engineering]] and the other concept pages.
- Inference: the post's own exceptions (requirements gathering via grilling, "many skills and guardrails are still relevant", local models) leave open how much harness remains useful on frontier models.
- [[Jediah Katz]]'s talk partly agrees: harness choice barely moved coding scores in two studies, which supports this post's DeepSWE point, but he argues the harness still matters for new task domains, infrastructure, trust and cost per task ([[2026-10-19 Is the Agent Harness Dead]]). Both positions are kept on [[Harness Engineering]].
