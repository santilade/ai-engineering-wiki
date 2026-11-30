# Prompting best practices

- URL: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices (related overview: https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview; docs.claude.com redirects to platform.claude.com)
- Author / org: Anthropic (Claude Platform Docs); no individual author stated
- Published: not stated (living documentation page; covers current Claude models as of fetch)
- Fetched: 2026-11-29
- Note: clipping covers the overview page, the general principles and the agentic long-horizon/state sections only; the page has many more sections (output formatting, tool use, thinking, subagents, frontend, migration).

## Key points
- Overview page: before prompt engineering, have clear success criteria, a way to test against them empirically, and a first-draft prompt. Not every failing eval is best fixed by prompting; latency and cost may be easier to fix by choosing a different model.
- Overview page: all prompting techniques (clarity, examples, XML structuring, role prompting, thinking, prompt chaining) live in the best-practices page, the "living reference".
- Model-specific prompting pages exist per model; read the one for your model first. A technique measured on a named model should be re-checked against your own evals before applying it to another.
- Be clear and direct: give explicit instructions, be specific about output format and constraints; ask explicitly for more than the minimum rather than hoping the model infers it. Use numbered steps when order or completeness matters.
- Treat Claude as a brilliant but new employee who lacks context on your norms. Key test: if a colleague with minimal context would be confused by the prompt, Claude will be too.
- Add context/motivation: explaining why an instruction matters (e.g. output read by text-to-speech, so no ellipses) gives more targeted results, and Claude can generalize from the explanation.
- Use examples: few-shot/multishot prompting is one of the most reliable ways to steer format, tone and structure. Make examples relevant, diverse and structured in <example>/<examples> tags; 3-5 examples recommended.
- Structure prompts with XML tags to separate instructions, context, examples and inputs; use consistent, descriptive, nested tags.
- Give Claude a role in the system prompt; even one sentence makes a difference.
- Long context (20k+ tokens): put long documents at the top, above query and instructions; queries at the end can improve quality by up to 30% in tests. Wrap documents in <document> tags with <document_content> and <source> metadata.
- Agentic long-horizon work: latest models track state well by making incremental progress, and can save state and continue in a fresh context window.
- If the harness compacts context or allows saving to external files, say so in the prompt; otherwise the model may try to wrap up near the context limit. The memory tool pairs well with context awareness.
- Multi-window workflows: use a different prompt for the first window (set up tests, scripts), track tests in a structured file (e.g. tests.json), create setup scripts (e.g. init.sh), consider starting fresh over compaction because models discover state well from the filesystem (progress.txt, tests.json, git logs), and provide verification tools.
- State management: structured formats (JSON) for structured state, unstructured text for progress notes, git as a log and checkpoint across sessions, and explicit focus on incremental progress.

## Quotes
- "Not every success criterion or failing eval is best solved by prompt engineering."
- "Think of Claude as a brilliant but new employee who lacks context on your norms and workflows."
- "Show your prompt to a colleague with minimal context on the task and ask them to follow it. If they’d be confused, Claude will be too."
- "Examples are one of the most reliable ways to steer Claude’s output format, tone, and structure."
- "Queries at the end can improve response quality by up to 30 percent in tests, especially with complex, multidocument inputs."
- "Git provides a log of what’s been done and checkpoints that can be restored."
