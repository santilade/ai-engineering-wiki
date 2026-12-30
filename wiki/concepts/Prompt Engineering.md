---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/web/anthropic-prompting-best-practices]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/anthropic-multi-agent-research-system]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-06-29-building-great-agent-skills-the-missing-manual]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-43-50.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-06-cooking-with-codex-charlie-guo-gabriel-chua-openai]]"]
related: ["[[AI Engineering Disciplines]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Automatic Prompt Optimization]]", "[[Agent Skills]]", "[[Agent Instruction Files]]", "[[Prompt Caching]]", "[[Prompt Injection]]", "[[Evaluation Engineering]]", "[[Context Failure Modes]]", "[[Andrej Karpathy]]", "[[Ralph Loop]]", "[[Geoffrey Huntley]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Claude Prompting Best Practices]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[2026-03-25 SlopCodeBench Paper]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-07-06 Field Guide to Fable]]", "[[Thariq Shihipar]]", "[[Capability Overhang]]", "[[2026-06-29 Building Great Agent Skills The Missing Manual]]", "[[Leading Words]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[2026-10-06 Cooking with Codex]]", "[[Gabriel Chua]]"]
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
- [[Jediah Katz]]: prompt engineer was "the hottest title" in early 2023, then gave way to context engineer (mid-2025) and harness engineer (2026). Coding-specific instructions such as how to explore a codebase and check work were removed from Cursor's harness as models absorbed them ([[2026-10-19 Is the Agent Harness Dead]]).

### Anthropic's guidance for Claude

- Before prompting, define success criteria and empirical tests; not every failing eval is a prompting problem ([[2026-11-30 Claude Prompting Best Practices]]).
- Treat Claude as a brilliant new employee who lacks context; if a colleague would be confused by the prompt, so will the model ([[2026-11-30 Claude Prompting Best Practices]]).
- Explain why an instruction matters; give 3-5 diverse examples in `<example>` tags; structure with XML tags; put the role in the system prompt ([[2026-11-30 Claude Prompting Best Practices]]).
- Put long documents (20k+ tokens) at the top and the query at the end: up to 30% better in Anthropic's tests ([[2026-11-30 Claude Prompting Best Practices]]).
- System prompts should sit at the "right altitude": minimal but complete, between brittle if-else logic and vague guidance; start minimal on the best model and add instructions for observed failure modes. Few-shot examples should be canonical, not a list of edge cases ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Lydia Hallie]] (Claude Code team, November 2026): emphatic lines from early-2026 practice ("IMPORTANT", "never do this!") are not needed with Claude 5.5-generation models "and it can actually make the model go off track", giving more tool calls and a worse result; Opus 5.5 also needs much less steering mid-session. Instructions should be re-audited for each model (`/doctor prompt-audit`), and "prompting is not a guarantee that a model will do it", so checks that must run go into hooks ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- [[Thariq Shihipar]] (Claude Code team, July 2026): system prompt design changed with each model class, from a small prompt with few tools and many examples (Sonnet 3.5 new), to a large prompt with many examples and tools, to "smaller system prompt, tool search, no examples" for the newest class, because examples "tend to constrain it cuz it's actually more imaginative than the examples we give it". The team gives context, not just constraints, and avoids "Do not do this"; Claude Code removed 80% of its system prompt ([[2026-07-06 Field Guide to Fable]]).

## Examples

- Deck before/after: "Write a summary of this report." gives four paragraphs, wrong focus, too long for Slack. "Write a summary of this report for a CFO. Use 3 bullets. Each bullet has a maximum of 20 words. Put the numbers first. Add one risk at the end." gives usable output with the same model and report ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Techniques from vendor guides: remove contradictions (GPT-5 spends reasoning tokens reconciling them); calibrate agentic eagerness with a tool budget or a persistence instruction; tool preambles; explicit autonomy boundaries; grounding rules that label inferences; metaprompting for "minimal edits/additions"; stable prefix first and dynamic content last for [[Prompt Caching]] ([[2026-11-30 Prompt Engineering Research]]).
- Claude Code docs: keep each CLAUDE.md under 200 lines because "longer files consume more context and reduce adherence"; move narrow rules to path-scoped rule files ([[2026-11-30 Prompt Engineering Research]]).
- Cursor removed a "maximize" thoroughness instruction because it caused too many tool calls ([[2026-11-30 Prompt Engineering Research]]).
- Prompt engineering was the main lever for fixing early failures in Anthropic's multi-agent research system ([[2025-06-13 How We Built Our Multi-Agent Research System]]).
- [[Geoffrey Huntley]] tunes the [[Ralph Loop]] prompt "like a guitar"; there is no perfect prompt ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Single words carry compressed intent ("TDD", "tautological", "grill", "verification", "gardening") and change agent behaviour more than a paragraph ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Matt Pocock calls these leading words, and notes that negation makes the banned behaviour more available, so prompt the positive ([[2026-11-27 Matt Pocock Skills Repository]]). In his June 2026 talk the agent repeats a leading word in its reasoning tokens, which changes its behavior; "vertical slice" replaces "don't code layer by layer" ([[2026-06-29 Building Great Agent Skills The Missing Manual]]). See [[Leading Words]].
- [[Tejas Kumar]] argues against "prompt it harder" as the default fix: his demo never changes the prompt, and a failing GPT-3.5 Turbo agent succeeds after harness changes alone ("I did not touch the prompt once ... the outcome radically changed") ([[2026-05-17 Harnesses in AI a Deep Dive]]). See [[Harness Engineering]].
- Let the model write the prompt ([[Jason Liu]], July 2026): his Chief of Staff text "is not the prompt for the chief of staff thread. This is the prompt so the model can make the [chief of staff] thread", because the model chooses verbosity, cadence and connectors better; he dictates long, messy voice memos (slide: 153 WPM speaking vs 52 WPM typing) and keeps his own judgment for the form of the output ([[2026-07-24 Setting Yourself Up for Success]]).

![[raw/assets/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open/00-43-50.jpg]]

- [[Gabriel Chua]] ([[OpenAI]], June 2026): "In so far as the instructions are clear, it still matters. ... I can't read your mind. Codex can't read your mind", but prompt engineering as "I got to use this magic phrase" is over: "reasoning models are really intelligent ... the real thing is about context". He dictated his long `/goal` prompt and had Codex polish it ([[2026-10-06 Cooking with Codex]]).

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
- Persistence instructions: OpenAI's guidance calibrates agentic eagerness with a persistence instruction ([[2026-11-30 Prompt Engineering Research]]), while Hallie strikes "Think hard and be thorough." and "Keep going until it's done." from CLAUDE.md for Opus 5.5 ([[2026-11-12 Rethinking Claude Code Best Practices]]). Inference: both fit "tune per model generation", but they give opposite advice for these lines.
- Examples or none? Anthropic's prompting guidance recommends 3-5 diverse examples in `<example>` tags ([[2026-11-30 Claude Prompting Best Practices]]) and canonical few-shot examples ([[2025-09-29 Effective Context Engineering for AI Agents]]); [[Thariq Shihipar]] says the newest model class wants "no examples" in Claude Code's system prompt because they constrain it ([[2026-07-06 Field Guide to Fable]]). Both kept; the guidance may target general API prompts rather than an agent's system prompt (Inference).
- Magic words: Chua (June 2026) says the "magic phrase" kind of prompting no longer matters ([[2026-10-06 Cooking with Codex]]); [[Matt Pocock]]'s [[Leading Words]] hold that one well-chosen word changes behavior more than a paragraph ([[2026-10-13 Michelin Kitchen Not Software Factory]]). Inference: Chua may mean incantations ("think step by step"), Pocock domain vocabulary; neither tests the other.
