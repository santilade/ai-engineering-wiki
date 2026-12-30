---
type: source
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-prompting-best-practices]]"]
related: ["[[Anthropic]]", "[[Prompt Engineering]]", "[[Long-Running Agents]]", "[[Context Compaction]]", "[[Memory Engineering]]", "[[Agent Verification]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-05-18 Build Agents That Run for Hours]]"]
supersedes: []
superseded_by: []
tags: [software-factories, prompt-engineering, long-running-agents]
---

Anthropic Claude Platform documentation page (no named author, no publication date; living page fetched 2026-11-29) on prompting Claude: clarity, context, examples, XML structure, roles, long-context ordering, and state management for long-horizon agentic work ([[raw/software-factories/web/anthropic-prompting-best-practices]]). The clipping covers the overview, general principles and agentic state sections only ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

## Key Points

### Before prompting
- Have clear success criteria, a way to test against them empirically, and a first-draft prompt; not every failing eval is best fixed by prompting, since latency and cost may be easier to fix by choosing another model ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- The best-practices page is the "living reference" for all techniques (clarity, examples, XML, roles, thinking, prompt chaining); model-specific pages exist, and a technique measured on one model should be re-checked with your own evals before use on another ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

### General principles ([[Prompt Engineering]])
- Be clear and direct: explicit instructions, specific output format and constraints, ask explicitly for more than the minimum, numbered steps when order or completeness matters ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Treat Claude as a brilliant but new employee who lacks context on your norms; if a colleague with minimal context would be confused by the prompt, Claude will be too ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Explain why an instruction matters (for example, output read by text-to-speech, so no ellipses); Claude generalizes from the explanation ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Few-shot examples are one of the most reliable ways to steer format, tone and structure: relevant, diverse, wrapped in `<example>`/`<examples>` tags, 3-5 recommended ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Structure prompts with consistent, descriptive, nested XML tags separating instructions, context, examples and inputs ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Give Claude a role in the system prompt; even one sentence helps ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Long context (20k+ tokens): put documents at the top, above query and instructions; queries at the end improved quality by up to 30% in tests; wrap documents in `<document>` tags with `<document_content>` and `<source>` ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

### Long-horizon agentic work ([[Long-Running Agents]])
- Recent models track state well through incremental progress and can save state and continue in a fresh context window ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- If the harness compacts context ([[Context Compaction]]) or allows saving to external files, say so in the prompt; otherwise the model may wrap up early near the context limit; the memory tool pairs well with context awareness ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- Multi-window workflows: a different prompt for the first window (set up tests and scripts), tests tracked in a structured file (`tests.json`), setup scripts (`init.sh`), consider starting fresh over compaction because models rediscover state from the filesystem (`progress.txt`, `tests.json`, git logs), and provide verification tools ([[Agent Verification]]) ([[raw/software-factories/web/anthropic-prompting-best-practices]]).
- State management ([[Memory Engineering|Agent Memory]]): JSON for structured state, free text for progress notes, git as log and checkpoint across sessions, explicit focus on incremental progress ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

## Entities

- [[Anthropic]] ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

## Concepts

- [[Prompt Engineering]], [[Long-Running Agents]], [[Context Compaction]], [[Memory Engineering|Agent Memory]], [[Agent Verification]] ([[raw/software-factories/web/anthropic-prompting-best-practices]]).

## Notable Quotes

- "Think of Claude as a brilliant but new employee who lacks context on your norms and workflows." ([[raw/software-factories/web/anthropic-prompting-best-practices]])
- "Examples are one of the most reliable ways to steer Claude’s output format, tone, and structure." ([[raw/software-factories/web/anthropic-prompting-best-practices]])
- "Git provides a log of what’s been done and checkpoints that can be restored." ([[raw/software-factories/web/anthropic-prompting-best-practices]])

## Open Questions

- A later Anthropic talk, [[2026-11-12 Rethinking Claude Code Best Practices]], says the early-2026 Claude Code practices (emphatic "IMPORTANT" lines, steering mid-session, "Think hard and be thorough.", "Keep going until it's done.") hold Claude 5.5-generation models back. It does not contradict this page's general principles (be clear, explain why, give examples), and this page itself says to re-check techniques per model. The clipping is undated, so which model generation it targets is unclear.
