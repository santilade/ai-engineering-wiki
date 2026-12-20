---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]"]
related: ["[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Automatic Prompt Optimization]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Prompt Caching]]", "[[Prompt Injection]]", "[[Evaluation Engineering]]", "[[Context Failure Modes]]", "[[Andrej Karpathy]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[2026-03-25 SlopCodeBench Paper]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Prompting]
---

Writing the instructions sent to a model: task, output format, audience, and optionally a role, examples, limits and tone. It is discipline 01 of the [[AI Engineering Disciplines]] map ([[2026-11-03 AI Engineering Disciplines Deck]]). Since 2025 its scope has grown to persistent instruction files and packaged skills, and vendor guidance has moved from tricks to outcome-first specification tested by evals ([[2026-11-30 Prompt Engineering Research]]).

## Explanation

### The deck's definition

- Definition: the words that you send to the model. One message tells the model the task, the output format and the audience; it can include a role, examples, limits and a tone ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "How do I ask the model?" Analogy: a clear work order for a contractor that you cannot speak to ([[2026-11-03 AI Engineering Disciplines Deck]]).
- It is the smallest unit: it changes only one message, not the system around it ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- Scope grew to persistent instruction files ([[Agent Instruction Files]] such as AGENTS.md and CLAUDE.md) and packaged instructions ([[Agent Skills]]) that load every session or on demand ([[2026-11-30 Prompt Engineering Research]]).
- Security is in scope: the OWASP Top 10 for LLMs 2025 has [[Prompt Injection]] at LLM01 and system prompt leakage at LLM07 ([[2026-11-30 Prompt Engineering Research]]).
- Vendor guidance is outcome-first: state the destination, success criteria and stop conditions; keep "must" for true invariants; remove repeated rules, unhelpful examples and unrelated tools one group at a time and rerun evals. Leaner prompts scored better in OpenAI's internal coding-agent runs ([[2026-11-30 Prompt Engineering Research]]).
- OpenAI publishes a prompting guide per model generation and told developers to treat GPT-5.5 as "a new model family to tune for, not a drop-in replacement" ([[2026-11-30 Prompt Engineering Research]]).
- Old "be concise" lines backfire on newer models that are concise by default; use verbosity settings and task-specific lengths ([[2026-11-30 Prompt Engineering Research]]).
- Sampling knobs are going away: Gemini 3.6 calls temperature, top_p and top_k "deprecated and ignored", and OpenAI's GPT-6.2 guidance says to remove them. The notes infer that control moved to reasoning effort, verbosity and prompt text ([[2026-11-30 Prompt Engineering Research]]).
- Research findings: The Prompt Report (Schulhoff et al.) catalogs 58 text-only techniques but predates reasoning models; Wharton reports found chain-of-thought requests give small or no gains on reasoning models while adding 20-80% time, and tipping or threatening the model had no significant overall effect (not peer-reviewed) ([[2026-11-30 Prompt Engineering Research]]).
- Prompts as code: store in Git or a registry, version every change, and gate releases on a fixed eval set in CI. Practitioners found that much of prompt engineering is really [[Evaluation Engineering]] ([[2026-11-30 Prompt Engineering Research]]).

### Anthropic's guidance for Claude

- Before prompting, define success criteria and empirical tests; not every failing eval is a prompting problem ([[2026-11-30 Claude Prompting Best Practices]]).
- Treat Claude as a brilliant new employee who lacks context; if a colleague would be confused by the prompt, so will the model ([[2026-11-30 Claude Prompting Best Practices]]).
- Explain why an instruction matters; give 3-5 diverse examples in `<example>` tags; structure with XML tags; put the role in the system prompt ([[2026-11-30 Claude Prompting Best Practices]]).
- Put long documents (20k+ tokens) at the top and the query at the end: up to 30% better in Anthropic's tests ([[2026-11-30 Claude Prompting Best Practices]]).
- System prompts should sit at the "right altitude": minimal but complete, between brittle if-else logic and vague guidance; start minimal on the best model and add instructions for observed failure modes. Few-shot examples should be canonical, not a list of edge cases ([[2025-09-29 Effective Context Engineering for AI Agents]]).

## Examples

- Deck before/after: "Write a summary of this report." gives four paragraphs, wrong focus, too long for Slack. "Write a summary of this report for a CFO. Use 3 bullets. Each bullet has a maximum of 20 words. Put the numbers first. Add one risk at the end." gives usable output with the same model and report ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Techniques from vendor guides: remove contradictions (GPT-5 spends reasoning tokens reconciling them); calibrate agentic eagerness with a tool budget or a persistence instruction; tool preambles; explicit autonomy boundaries; grounding rules that label inferences; metaprompting for "minimal edits/additions"; stable prefix first and dynamic content last for [[Prompt Caching]] ([[2026-11-30 Prompt Engineering Research]]).
- Claude Code docs: keep each CLAUDE.md under 200 lines because "longer files consume more context and reduce adherence"; move narrow rules to path-scoped rule files ([[2026-11-30 Prompt Engineering Research]]).
- Cursor removed a "maximize" thoroughness instruction because it caused too many tool calls ([[2026-11-30 Prompt Engineering Research]]).
- Prompt engineering was the main lever for fixing early failures in Anthropic's multi-agent research system ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- [[Geoffrey Huntley]] tunes the [[Ralph Loop]] prompt "like a guitar"; there is no perfect prompt ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Single words carry compressed intent ("TDD", "tautological", "grill", "verification", "gardening") and change agent behaviour more than a paragraph ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Matt Pocock calls these leading words, and notes that negation makes the banned behaviour more available, so prompt the positive ([[2026-11-27 Matt Pocock Skills Repository]]).

## Related Ideas

- [[Context Engineering]] is framed as its successor: [[Andrej Karpathy]] prefers "context engineering" because people associate prompts with short task descriptions ([[2025-06-25 Karpathy Context Engineering Post]]); Cognition calls context engineering "the next level" of prompt engineering ([[2025-06-12 Don't Build Multi-Agents]]); Anthropic calls it a natural progression ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Tool Engineering]]: each tool description is a small prompt for one decision ([[2026-11-03 AI Engineering Disciplines Deck]]).
- [[Automatic Prompt Optimization]] searches for prompts against a metric instead of writing them by hand ([[2026-11-30 Prompt Engineering Research]]).
- [[Context Failure Modes]]: contradictory rules are a form of context clash ([[2026-11-30 Prompt Engineering Research]]).

## Open Questions

- Deck vs research notes: the deck limits prompt engineering to one message; the notes include persistent instruction files and skills ([[2026-11-30 Prompt Engineering Research]]).
- Deck vs research notes: the deck's "after" example uses tight length and format rules; OpenAI's newest guidance warns that broad brevity rules over-correct newer models. Task-specific lengths are still fine, so the conflict is mild ([[2026-11-30 Prompt Engineering Research]]).
- Is prompt engineering still a discipline? The notes infer it moved from tricks to specification and testing ([[2026-11-30 Prompt Engineering Research]]).
- Model-specific tuning (vendor advice) vs portable files (AGENTS.md, Skills) is unresolved ([[2026-11-30 Prompt Engineering Research]]).
- [[Stanislav Zmiev]] says OpenAI o1 made few-shot and chain-of-thought prompting irrelevant and Claude 3.7 Sonnet made crafted prompts irrelevant ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). The other sources here still give prompting guidance for current models.
