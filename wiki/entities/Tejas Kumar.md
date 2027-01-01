---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/evals/ai-engineer/2026-04-10-judge-the-judge-building-llm-evaluators-that-actually-work-w]]"]
related: ["[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[IBM]]", "[[Harness Engineering]]", "[[Deterministic Agent Guardrails]]", "[[Agent Verification]]", "[[Claude Code]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Claude Managed Agents]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Multi-Agent Systems]]", "[[Tool Engineering]]", "[[Durable Execution]]", "[[Anthropic]]", "[[2026-10-09 Building on the Codex Harness]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Retrieval-Augmented Generation]]", "[[Codex]]", "[[Pi Coding Agent]]", "[[poteto]]", "[[Agent Permissions]]", "[[Bash Is All You Need]]", "[[Computer Use]]", "[[Context Rot]]", "[[Loop Engineering]]", "[[Model Routing]]", "[[Phase Boundaries]]", "[[Skill Evals]]", "[[Software Factory]]", "[[Token Efficiency]]", "[[Ollama]]", "[[OpenRAG]]", "[[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]"]
supersedes: []
superseded_by: []
tags: [software-factories, people, agent-harness, evals]
aliases: [Tejas, "@TejasKumar_", tejasq]
---

Tejas Kumar is an AI developer advocate at [[IBM]], where, in his words, the lab trains frontier models and builds harnesses ([[2026-05-17 Harnesses in AI a Deep Dive]]). In November 2026 he describes his role as AI research and development at IBM, which builds the Bob coding agent and trains the Granite models ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). At World's Fair 2026 he called himself an AI engineer on IBM's watsonx.data team and gave an evals deep dive ([[2026-10-05 Evals in AI a Deep Dive]]).

## Details

- Talk "Harnesses in AI: A Deep Dive" at AI Engineer Europe 2026 (published 17 May 2026): defines the agent harness as "everything around the model that gives it grounding in reality" and builds one live around a GPT-3.5 Turbo browser agent, adding guardrails, context trimming, an outer retry loop, a deterministic verify step and a harness-side login handler without changing the prompt ([[2026-05-17 Harnesses in AI a Deep Dive]]). See [[Harness Engineering]].
- Holds that agent reliability comes from the harness rather than from prompting harder, and that a great harness lets cheap models (Qwen, GPT-OSS) go far ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Predicts 2027 as "the year of dynamic on-the-fly generated harnesses", where an agent writes its own harness before doing a task ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Online: https://x.com/TejasKumar_, https://www.linkedin.com/in/tejasq/, https://tej.as ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Workshop "Build a Coding Agent Harness From an Empty Loop" at the AI Engineer Code Summit (10 November 2026, published 3 December 2026), the one-hour version of the Europe talk, which he dates to March: from a ten-line chat loop around Claude Haiku 5.5 he adds a tool loop, a tool registry, step and token budgets with an ask-first gate, prompt caching, server-side compaction, result truncation and "phases", then swaps in a local Granite model and browser tools and ports it to [[Claude Managed Agents]] ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering]].
- His harness now has three parts rather than six: tools, context primitives and guardrails; "the model answers just a request ... The harness does literally everything else" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Build versus buy: build the tool registry, gates, phases, checkpoints and budgets; buy the loop, caching and compaction, sessions that survive a deploy and streams that resume, because "you want someone you can sue if you lose money" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Durable Execution]].
- Reports from a side product a 120-step task succeeding 29% of the time in one loop and 85% split into phases of fresh-context sub-agents, as "my own research" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Multi-Agent Systems]].
- Predicts a "super-harness" that picks or creates sub-harnesses (ChatGPT and Codex merged under one), "the path to AGI" ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Gave an evals workshop at AI Engineer World's Fair; says Code Summit was his third AI Engineer event ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Talk-workshop "Evals in AI: A Deep Dive" at AI Engineer World's Fair in San Francisco (posted 5 October 2026), where he introduces himself as an AI engineer at IBM on the watsonx.data team: evals are "fuzzy unit tests" for ahead-of-time reliability, the harness's counterpart ("two pedals on a bicycle"); four components (test cases, expected behavior, judge, aggregation); four judge biases (position, sycophancy, self-preference, verbosity); calibrate the judge to 80-85% agreement with human verdicts and gate CI on it ([[2026-10-05 Evals in AI a Deep Dive]]). See [[Evaluation Engineering]] and [[LLM-as-Judge]].
- In that talk he live-codes the path in Vitest: a `toContain('cannot')` check passes nonsense, a GPT-3.5 Turbo pairwise judge picks its own text, and a pointwise judge on 30 labeled support scenarios reaches 80% (24/30) only after the return policy is added and the model is bumped to GPT-4o mini ([[2026-10-05 Evals in AI a Deep Dive]]).
- His cost rule for evals: deterministic tests, then pattern matching, then trace checks, and only then a judge, starting with the cheapest model ([[2026-10-05 Evals in AI a Deep Dive]]).
- He does not write evals for his coding-agent skills: the harness vendor should, and skills "are deterministic because I write them" ([[2026-10-05 Evals in AI a Deep Dive]]). See [[Skill Evals#Open Questions]].
- Contrast: Kumar fixes judges by adding policy to the prompt; Mahmoud Mabrouk found a GEPA seed with the agent's full policy pasted in did worse than a policy-free seed (April 2026) ([[2026-04-10 Judge the Judge Building LLM Evaluators with GEPA]]).

## Relationships

- Works at [[IBM]] and presents its OpenRAG project as an example of an enterprise harness ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Presents OpenRAG as the policy retriever for LLM judges, so the judge and the production agent share one living policy ([[2026-10-05 Evals in AI a Deep Dive]]). See [[Retrieval-Augmented Generation]].
- Uses [[Claude Code]] as his example of "a harnessed coding agent" ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- Uses [[Anthropic]]'s SDK and APIs and calls [[Claude Code]] "the greatest harness of all time for now", crediting its caching ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- Ports his workshop harness to [[Claude Managed Agents]] to show the buy option ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- See also: [[Codex]], [[Pi Coding Agent]], [[poteto]], [[Agent Permissions]], [[Bash Is All You Need]], [[Computer Use]], [[Context Rot]], [[Loop Engineering]], [[Model Routing]], [[Phase Boundaries]], [[Software Factory]], [[Token Efficiency]].

## Open Questions

- His harness definition moved: in May the model was a listed component ([[2026-05-17 Harnesses in AI a Deep Dive]]); in November the model only "answers a request" and the harness is everything else ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]). See [[Harness Engineering#Open Questions]].
- His 29% versus 85% phases figures read like a calculation from 99% per-step success rather than measured runs; see [[2026-12-03 Build a Coding Agent Harness From an Empty Loop#Open Questions]].
- His job title differs across talks: AI developer advocate ([[2026-05-17 Harnesses in AI a Deep Dive]]), AI engineer on the watsonx.data team ([[2026-10-05 Evals in AI a Deep Dive]]), AI research and development ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- His judge advice (different model family, 80-85% agreement on about 30 labels, 100% as a red flag) differs from other judge guidance in the wiki; see [[LLM-as-Judge#Open Questions]].
