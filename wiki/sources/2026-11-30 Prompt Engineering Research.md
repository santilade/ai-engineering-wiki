---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]"]
related: ["[[Prompt Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Agentic AI Foundation]]", "[[Automatic Prompt Optimization]]", "[[Prompt Injection]]", "[[Lethal Trifecta]]", "[[Prompt Caching]]", "[[Progressive Disclosure]]", "[[Claude Code]]", "[[Cursor]]", "[[Simon Willison]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Model Context Protocol]]", "[[Codex]]", "[[Context Failure Modes]]", "[[Agent Permissions]]", "[[2026-11-30 Tool Engineering Research]]", "[[Responses API]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[Lakshya Agrawal]]", "[[Agent Security]]"]
supersedes: []
superseded_by: []
tags: [software-factories, prompt-engineering, ai-engineering-disciplines, research-notes]
---

Research notes on the state of [[Prompt Engineering]] in 2025-2026, compiled by Claude from web sources on 2026-11-30 as background for the [[AI Engineering Disciplines]] deck. Main message: reasoning models made old prompt tricks weaker, vendors now ask for short outcome-first prompts per model generation, and prompts grew into shared instruction files and skills ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Summary

- Secondary source: every claim in the raw notes links to a web page; the original URLs are kept below where a claim depends on one ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Definition: prompt engineering is writing the instructions sent to the model: task, output format, audience, role, examples, limits and tone. The deck calls it the smallest unit, because it changes one message and not the system around it ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- The scope grew in 2025-2026 to persistent instruction files ([[Agent Instruction Files|AGENTS.md]], CLAUDE.md) and packaged instructions ([[Agent Skills]]) that load in every session or on demand ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Security is now in scope: OWASP Top 10 for LLMs 2025 lists prompt injection as LLM01 and system prompt leakage as LLM07 ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Key Points

### Catalog and research results

- The Prompt Report (Schulhoff et al., 2024, revised February 2025, [arXiv 2406.06608](https://arxiv.org/abs/2406.06608v6)) counted 33 vocabulary terms, 58 text-only prompting techniques and 40 techniques for other modalities. It is the most complete catalog but predates the reasoning-model shift ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Wharton Prompting Science Report 2 (June 2025, [GAIL](https://gail.wharton.upenn.edu/research-and-insights/tech-report-chain-of-thought/)): asking for chain of thought gives small or no gains on reasoning models and adds 20-80% more time. Non-reasoning models get a modest average gain but answers become more variable ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Wharton Prompting Science Report 3 (August 2025, [arXiv 2508.00614](https://arxiv.org/abs/2508.00614v1)): tipping or threatening the model had no significant overall effect on GPQA Diamond (198 questions) and MMLU-Pro across five models, but single questions changed a lot in both directions (10 significant per-model differences) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- The Wharton reports are short technical reports, not peer-reviewed papers ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Vendor guidance per model generation

- OpenAI published a prompting guide for each model generation: GPT-5 (August 2025), GPT-5.1 (November 2025), GPT-5.5 (April 2026), GPT-5.6 and GPT-6.2 ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- OpenAI told developers to treat GPT-5.5 as "a new model family to tune for, not a drop-in replacement" and to begin migration "with a fresh baseline" ([Simon Willison on the GPT-5.5 guide](https://simonwillison.net/2026/Apr/25/gpt-5-5-prompting-guide/)) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- GPT-5.6 guidance ([OpenAI](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6)): describe the destination, success criteria and stop conditions; keep "must" for true invariants; remove repeated rules, unhelpful examples and unrelated tools one group at a time and rerun evals. Leaner prompts scored better in OpenAI's internal coding-agent runs ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- GPT-6.2 guidance ([OpenAI](https://developers.openai.com/api/docs/guides/prompt-guidance.md)): do not stop while "an authorized next step you can take" remains; ask the user only for scope changes, real blocks, user-only decisions or destructive actions; "make reasonable, reversible assumptions" and state them ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- GPT-5.6 is "more concise by default than GPT-5.5", so old "be concise" rules make answers too short; use the `text.verbosity` parameter and task-specific lengths ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Sampling knobs are going away: Google told developers to keep Gemini 3 temperature at 1.0 (lower values can cause looping); the Gemini 3.6 page says `temperature`, `top_p` and `top_k` are "deprecated and ignored" and will return HTTP 400 in future models; OpenAI's GPT-6.2 guidance says to remove `temperature`, `top_p` and logprobs ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Inference (by the notes' author): control moved from sampling parameters to reasoning effort, verbosity and the prompt text ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Prompts became shared standards

- Anthropic introduced [[Agent Skills]] in October 2025, published it as an open standard on 18 December 2025, says more than 70 agent platforms integrated it (ChatGPT, [[Cursor]], GitHub Copilot, VS Code and others), and donated it to the [[Agentic AI Foundation]] (AAIF) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- OpenAI donated [[Agent Instruction Files|AGENTS.md]] to the same foundation and says more than 60,000 open-source projects use it ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Claude Code]] reads AGENTS.md when no CLAUDE.md exists ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Automatic prompt optimization

- GEPA (July 2025, ICLR 2026 oral, [arXiv 2507.19457](https://arxiv.org/abs/2507.19457v2)) reflects in natural language on agent traces and rewrites prompts. Across six tasks it beat GRPO reinforcement learning by 6% on average (up to 20%) with up to 35x fewer rollouts, and beat the MIPROv2 optimizer by over 10% (for example +12% on AIME-2025). Version 1 of the paper said +10% on four tasks. See [[Automatic Prompt Optimization]] ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- OpenAI offers a Prompt Optimizer in the Playground; Codex can rewrite a project's prompts for a new model with `$openai-docs migrate this project to gpt-5.5` ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Core techniques

- Outcome, success criteria, stop condition: say what "done" means and when to stop, not a long list of steps ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Remove contradictions: GPT-5 spends reasoning tokens to reconcile conflicting rules; in OpenAI's healthcare example, removing a contradiction "drastically" streamlined performance ([GPT-5 guide](https://developers.openai.com/cookbook/examples/gpt-5/gpt-5_prompting_guide)) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Calibrate agentic eagerness: for a less eager agent lower reasoning effort, give explicit search criteria and a tool budget ("an absolute maximum of 2 tool calls"); for a more eager agent raise reasoning effort and add a persistence instruction ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Tool preambles: before a long run the model sends "a short user-visible update that acknowledges the request and states the first step" ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Autonomy boundaries: authorize safe local work explicitly; require confirmation only for external writes, destructive actions, purchases or major scope changes. Repeated "ask first" rules cause too many approval requests ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Grounding rules: define what needs support and what counts as enough evidence; missing evidence is not a factual "no"; label inferences apart from sourced facts ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Metaprompting: ask the model which "minimal edits/additions" to the prompt would fix a bad behavior, then test ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Stable prefix first, dynamic content last: OpenAI moves stable instructions into a `developer` message at the start, partly for caching (see [[Prompt Caching]]) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Re-inject format rules in long chats: Markdown adherence stayed consistent when the instruction was re-added every 3-5 user messages ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Tool examples are prompt content: Anthropic's tool use examples raised accuracy on complex parameters from 72% to 90% in internal tests ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Keep instruction files short: Claude Code docs target under 200 lines per CLAUDE.md, because "longer files consume more context and reduce adherence"; narrow rules go into path-scoped rule files ([Claude Code memory docs](https://code.claude.com/docs/en/memory)) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Progressive Disclosure]] with skills: only a skill's name and description sit in context; the body and scripts load when needed ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Prompts as code: store prompts in Git or a registry, version every change (instructions, examples, model settings, tools), gate releases on a fixed eval set in CI. Prompt-management platforms are a crowded vendor market; most comparisons come from vendors ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Numbers

- Responses API with `previous_response_id` (reasoning carried between tool calls): Tau-Bench Retail rose from 73.9% to 78.2% ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Adoption (vendor-reported): AGENTS.md in more than 60,000 projects; Agent Skills in more than 70 platforms ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Failure modes

- Carrying old prompt stacks to new models: rules that fixed an older model's habits over-correct a newer one ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Rewriting everything at once: OpenAI says "Do not rewrite a working prompt stack all at once"; change one thing and rerun evals ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Over-pushing thoroughness: Cursor removed a "maximize" thoroughness instruction because it caused too many tool calls on small tasks ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Bloated instruction files reduce adherence ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Secrets in system prompts can be extracted (OWASP LLM07) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- The prompt is not a security boundary: [[Prompt Injection]] mixes trusted and untrusted text; [[Simon Willison]]'s [[Lethal Trifecta]] says the only reliable defense is to remove one of the three legs ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Versioning without evaluation: teams found much of prompt engineering is really evaluation engineering ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

### Relation to the other disciplines

- [[Context Engineering]]: the prompt is one part of the context window; prompt layout decides cache hits ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Tool Engineering]]: tool descriptions and examples are prompts ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Memory Engineering]]: CLAUDE.md, AGENTS.md and MEMORY.md are prompts that persist across sessions ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Loop Engineering]]: stop conditions and "don't stop while a next step remains" are written in the prompt ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- [[Harness Engineering]]: prompt rules cannot replace permissions; prompt injection is a harness problem ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Evaluation: every prompt change needs an eval rerun; optimizers like GEPA need a metric ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Entities

- [[Agent Skills]], [[Agent Instruction Files|AGENTS.md]], [[Agentic AI Foundation]], [[Claude Code]], [[Cursor]], [[Simon Willison]] ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Passing mentions: OpenAI, Google Gemini, Wharton Generative AI Labs, GEPA authors, PromptLayer, OWASP ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Concepts

- [[Prompt Engineering]], [[Automatic Prompt Optimization]], [[Progressive Disclosure]], [[Prompt Caching]], [[Prompt Injection]], [[Lethal Trifecta]], [[AI Engineering Disciplines]] ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Notable Quotes

- "a new model family to tune for, not a drop-in replacement" (OpenAI on GPT-5.5) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- "Do not rewrite a working prompt stack all at once." (OpenAI GPT-5.6 guidance) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- "longer files consume more context and reduce adherence" (Claude Code docs) ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).

## Open Questions

- Is prompt engineering still a discipline? Context engineering and "write less" guides suggest the craft is shrinking to outcome, constraints and examples; but each vendor still ships a guide per model and small wording changes still move single answers. Inference (by the notes' author): the discipline moved from tricks to specification and testing ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Hand-written vs optimized prompts: GEPA results come from benchmark tasks with clear metrics; optimizers need an eval set ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Model-specific vs portable prompts: vendors say each model family needs its own tuning; AGENTS.md and Skills push one file for all agents. Not resolved ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- How much autonomy to prompt for is a product decision, not a settled rule ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
- Deck vs notes: the deck limits prompt engineering to one message, while these notes count persistent instruction files and skills as prompts. The deck's "after" example adds tight format limits (3 bullets, 20 words each); OpenAI's newest guidance warns that broad brevity rules over-correct newer models and favors outcome and success criteria. Inference: task-specific length limits like the deck's are what the guidance recommends, so this is a difference of emphasis, not a direct conflict ([[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]).
