---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/anthropic-effective-harnesses-long-running-agents]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]"]
related: ["[[AI Engineering Disciplines]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Guides and Sensors]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Prompt Injection]]", "[[Loop Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Context Engineering]]", "[[Validation Engineering]]", "[[Evaluation Engineering]]", "[[Agent Verification]]", "[[Agent Instruction Files]]", "[[Long-Running Agents]]", "[[Gardening Loops]]", "[[LangChain Deep Agents]]", "[[Birgitta Böckeler]]", "[[Mitchell Hashimoto]]", "[[Philipp Schmid]]", "[[Simon Willison]]", "[[OpenAI]]", "[[Codex]]", "[[Claude Code]]", "[[Cursor]]", "[[Manus]]", "[[Orca]]", "[[OpenSpec]]", "[[Software Factory]]", "[[Sampled Review]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2025-11-26 Effective Harnesses for Long-Running Agents]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 Orca Repo]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[METR]]", "[[Claude Agent SDK]]", "[[Decision Log]]", "[[Doom Loop]]", "[[Agent Benchmarks]]", "[[METR Time Horizon]]", "[[Factory Metrics]]", "[[Tool Poisoning]]", "[[Feedback Loops]]", "[[Ratchet]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[12-Factor Factories]]", "[[2026-12-06 Why Software Factories Fail]]", "[[2026-12-06 Faros AI Engineering Report 2026]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, harness-engineering, agent-security, llm-agents]
aliases: [Agent Harness, Harness, Agent Legibility, Safety Harness]
---

Harness engineering is the design of everything around a model that is not the model: tools, permissions, sandbox, hooks, checks, docs and feedback loops. The AI Engineering Disciplines deck uses it for the safety layer ("What can the model do safely?"); most 2026 writing also uses it for the steering layer that makes a coding agent produce good work ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).

## Explanation

### The deck's definition

- Discipline 06 of the [[AI Engineering Disciplines]] map: "the limits and permissions that keep the agent safe" ([[2026-11-03 AI Engineering Disciplines Deck]]).
- The harness is the software the model operates in. It controls tools, permissions, the sandbox, file access, retries, logs and cost limits. "The model is the pilot. The harness is the aircraft." ([[2026-11-03 AI Engineering Disciplines Deck]])
- Question: "What can the model do safely?" Analogy: the laptop, badge and access rights that you prepare before a new employee starts ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Example, a coding agent's harness: tools (read, edit, run tests, search); permissions (ask before `rm`, `git push` and network access); sandbox (one repo folder, not the full disk); guardrails (token budget, timeouts, full action log). With a weak harness the model can delete the wrong folder; with a strong one it cannot ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Speaker note: the harness is infrastructure; "Most reliability improvements in agents come from the harness, not from the prompt." ([[2026-11-03 AI Engineering Disciplines Deck]])

### Current state (2026)

- Broad definition: "Agent = Model + Harness"; the harness is everything in an agent except the model (martinfowler.com) ([[2026-11-30 Harness Engineering Research]]).
- [[Philipp Schmid]]'s analogy: the model is the CPU, the context window is RAM, the harness is the operating system and the agent is the application. A harness is "more than a framework, it comes with batteries included": prompt presets, tool-call handling, lifecycle hooks, planning, filesystem access, sub-agents ([[2026-11-30 Harness Engineering Research]]).
- [[Birgitta Böckeler]] separates the agent's built-in harness from the outer harness that users build around it for their own codebase ([[2026-11-30 Harness Engineering Research]]).
- Two meanings are in use. The safety harness: sandbox, permissions, egress control, credentials, budgets (the deck's focus). The steering harness: guides and sensors that make the agent produce good work (conventions, tests, linters, reviewers). The research notes infer that most 2026 writing means the second meaning, or both ([[2026-11-30 Harness Engineering Research]]).
- Timeline: OpenAI's post (February 2026) started the wave; Böckeler wrote a memo in February and an article on 2026-04-02; a Thoughtworks podcast (May 2026) called it one of the most significant terms of 2026; a Gartner abstract (June 2026) says the main advances in agentic AI lie in harnesses, not the LLM ([[2026-11-30 Harness Engineering Research]]).
- Safety moved from permission prompts to sandboxes and classifiers: users approved about 93% of [[Claude Code]] permission prompts, so prompts gave approval fatigue more than safety (see [[Agent Permissions]] and [[Agent Sandboxing]]) ([[2026-11-30 Harness Engineering Research]]).
- Security frameworks name the core risk: the [[Lethal Trifecta]], the [[Agents Rule of Two]] and OWASP's Top 10 for Agentic Applications with its "least agency" principle ([[2026-11-30 Harness Engineering Research]]).
- Harness-only gain: [[LangChain Deep Agents]] rose from 52.8% to 66.5% on Terminal Bench 2.0 (89 tasks) by changing only the harness (model fixed at gpt-5.2-codex), from outside the top 30 to the top 5 ([[2026-11-30 Harness Engineering Research]]).
- "Build to delete": keep the harness light so logic can go when a new model makes it unnecessary; Vercel removed 80% of its agent's tools; [[Manus]] rebuilt its harness five times in six months (Schmid). [[Cursor]] found that removing complexity helped more than adding it ([[2026-11-30 Harness Engineering Research]]).

### The coding-agent practitioner view

- [[Mitchell Hashimoto]] used the name on 2026-02-05: whenever an agent makes a mistake, engineer a solution so it never makes that mistake again. Two forms: better implicit prompting (AGENTS.md lines) and programmed tools (scripts for screenshots, filtered tests). Hashimoto was unsure the term was industry-accepted ([[2026-02-05 My AI Adoption Journey]]).
- Hashimoto: agents are more efficient when right the first time; the surest way is fast, high-quality tools that tell the agent automatically when it is wrong ([[2026-02-05 My AI Adoption Journey]]).
- [[OpenAI]] (Ryan Lopopolo, 2026-02-11): engineers design environments, specify intent and build feedback loops while [[Codex]] writes the code. On failure the question is "what capability is missing, and how do we make it legible and enforceable for the agent?" ([[2026-02-11 OpenAI Harness Engineering]]).
- OpenAI: "the discipline shows up more in the scaffolding rather than the code"; agent struggle signals missing tools, guardrails or docs ([[2026-02-11 OpenAI Harness Engineering]]).
- OpenAI's experiment: about 1,500 merged PRs and about a million lines in five months, 3.5 PRs per engineer per day, three engineers growing to seven, zero hand-written lines ([[2026-02-11 OpenAI Harness Engineering]]). The workbook records a Hacker News reply that one bad change can be catastrophic and that LOC and PR counts measure activity, not value ([[2026-10-13 Modern AI Engineering Workbook]]).
- OpenAI techniques: custom linters with remediation text, a fixed layer order, golden principles, Chrome DevTools Protocol and per-worktree observability; encoded principles plus background refactor PRs replaced a weekly manual slop cleanup of about 20% of the week ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-02-11 OpenAI Harness Engineering]]).
- Evaluating "an agent" evaluates the harness plus the model; Anthropic calls the agent harness a scaffold ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Anthropic's harness for [[Long-Running Agents]]: an initializer agent and a coding agent, a feature-list JSON file, a progress file, `init.sh` and git ([[2025-11-26 Effective Harnesses for Long-Running Agents]]).
- In the safety sense, the workbook's practical steps: pick a permission mode, add deny rules and a sandbox, move must-hold rules into hooks ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- Orca's AGENTS.md defines one gate command (`pnpm check:changed`: format, lint, typecheck, affected tests, [[Ratchet|ratchets]]; prints only failures), run once at the end; a pass is cached; `--no-verify` is forbidden ([[2026-11-30 Orca Repo]]).
- Orca's AGENTS.md routes to one reference doc per topic instead of one long file; agents run Electron apps in the background, never steal focus, and check UI with CDP screenshots or headless component fixtures ([[2026-11-30 Orca Repo]]).
- OpenSpec's agent contract: one JSON document per CLI call, prose on stderr, a diagnostic envelope with a `fix` field and stable exit codes, so skills can drive the CLI reliably ([[2026-11-29 OpenSpec Repo]]).
- LangChain's harness changes: a self-verification loop, a pre-completion checklist, loop detection, time-budget warnings and trace analysis that turns failures into harness fixes ([[2026-11-30 Harness Engineering Research]]).
- Inference: poteto's "the environment is the new job" (codebase constraints, lint, a verification CLI) in [[2026-10-13 Michelin Kitchen Not Software Factory]] is close to the steering meaning, though that report does not use the word "harness".

## Related Ideas

- [[Agent Sandboxing]] (environment layer) and [[Agent Permissions]] (action layer) are the two parts of the safety harness ([[2026-11-30 Harness Engineering Research]]).
- [[Guides and Sensors]]: Böckeler's model of the steering harness; sensors are validation checks wired into the harness ([[2026-11-30 Harness Engineering Research]]). See [[Validation Engineering]] and [[Agent Verification]].
- [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]] are the main steering techniques in coding-agent sources ([[2026-02-11 OpenAI Harness Engineering]], [[2026-02-05 My AI Adoption Journey]]).
- [[Loop Engineering]]: caps, Stop hooks, time warnings and denial escalation are harness features that end loops; LangChain counts its loop middleware as harness engineering ([[2026-11-30 Loop Engineering Research]]).
- [[Memory Engineering]]: memory writes are a security boundary (poisoning, path traversal, sensitive data); the FrontierMemory study suggests the harness matters about as much as the model for memory ([[2026-11-30 Memory Engineering Research]]).
- [[Graph Engineering]]: the graph limits what an injected prompt can trigger, so it is also a safety boundary ([[2026-11-30 Graph Engineering Research]]).
- [[Orchestration Engineering]]: Codex subagents inherit the parent sandbox; Claude Code teammates start in the lead's permission mode; relayed approvals are untrusted ([[2026-11-30 Orchestration Engineering Research]]).
- [[Evaluation Engineering]]: harness and infrastructure differences can move eval scores more than the model, so evals must fix the harness or report it ([[2026-11-30 Evaluation Engineering Research]], [[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Safety only, or steering too? The deck defines the harness as limits and permissions ("What can the model do safely?"). The research notes say most 2026 writing (OpenAI, Hashimoto, Böckeler) uses the name for the steering harness as well ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).
- Ask before risky actions? The deck's example asks before `rm`, `git push` and network access. The research notes report that per-action prompts cause approval fatigue (93% approved) and that practice moved to sandboxes and classifiers ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).
- Harness vs prompt vs model: the deck says most reliability gains come from the harness, and LangChain's fixed-model result supports it. Cursor says "The harness and models matter, but the prompts matter more"; a 2026 survey (arXiv 2606.20683) says Terminal Bench "does not support a harness-only interpretation". The notes' author infers that the answer depends on what counts as harness ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).
- Order of the disciplines: the deck puts Loop (05) before Harness (06); the Feng et al. survey sequence is prompt, context, harness, loop, graph ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Graph Engineering Research]]).
- Who coined the term? The workbook says Ryan Lopopolo of OpenAI coined it on 2026-02-11, and the research notes say OpenAI's post started the wave. Hashimoto's post of 2026-02-05 already uses "harness engineering" ([[2026-10-13 Modern AI Engineering Workbook]], [[2026-11-30 Harness Engineering Research]], [[2026-02-05 My AI Adoption Journey]]).
- Each box its own harness? The deck says each agent box in an orchestration has its own harness; the research notes say Codex subagents inherit the parent sandbox and Claude Code teammates start in the lead's permission mode ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Orchestration Engineering Research]]).
- Sensors that never fire are ambiguous (good code or weak detection); there is no "harness coverage" metric yet ([[2026-11-30 Harness Engineering Research]]).
- Schmid argues "the harness is the dataset": captured trajectories are the competitive edge ([[2026-11-30 Harness Engineering Research]]).
- Does the harness lose value as models improve? [[Stanislav Zmiev]] lists harness engineering as killed by Claude Opus 5.5 under the [[Bitter Lesson]], yet says many skills and guardrails stay relevant and each model needs less customization ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). The deck and research notes treat it as a current discipline.
