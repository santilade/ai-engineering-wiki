# Effective context engineering for AI agents

- URL: https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents
- Author / org: Anthropic Applied AI team: Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield (contributions from Rafi Ayub, Hannah Moran, Cal Rueb, Connor Jennings)
- Published: 2025-09-29
- Fetched: 2026-11-29

## Key points
- Building with LLMs is becoming less about finding the right words for prompts and more about which configuration of context is most likely to produce the desired behavior. Context is the set of tokens included when sampling from an LLM; the engineering problem is optimizing their utility against LLM constraints.
- Anthropic views context engineering as the natural progression of prompt engineering. Prompt engineering is writing and organizing LLM instructions; context engineering is curating and maintaining the optimal set of tokens during inference, including everything outside the prompts (system instructions, tools, MCP, external data, message history).
- Early LLM work was mostly one-shot classification or generation, so prompting dominated. Agents that work over many turns and long horizons need strategies for managing the entire context state.
- An agent in a loop keeps generating data that could matter for the next turn, so context must be cyclically refined. Unlike the discrete task of writing a prompt, context engineering is iterative and happens each time context is passed to the model.
- Context rot: as tokens in the window increase, the model's ability to recall information from it decreases. This appears across all models, some more gently than others.
- Context is a finite resource with diminishing marginal returns. LLMs have an "attention budget"; every new token depletes it.
- The scarcity has architectural causes: transformers create n² pairwise token relationships, which get stretched thin as context grows; training data has more short sequences than long ones; position encoding interpolation extends length with some loss in position understanding. The result is a performance gradient, not a hard cliff.
- Guiding principle: find the smallest possible set of high-signal tokens that maximize the likelihood of the desired outcome.
- System prompts should be clear, direct and at the "right altitude": between brittle hardcoded if-else logic and vague guidance that falsely assumes shared context. Organize them into sections (XML tags or Markdown headers), though exact formatting matters less as models improve.
- Aim for the minimal set of information that fully outlines expected behavior (minimal is not necessarily short). Start with a minimal prompt on the best model, then add instructions and examples based on observed failure modes.
- Tools define the contract between agents and their information/action space. They should return token-efficient information, be self-contained, robust to error, clear in purpose, with minimal overlap. Bloated tool sets with ambiguous decision points are a common failure mode.
- Few-shot examples are strongly advised, but as a curated set of diverse, canonical examples, not a laundry list of edge cases.
- Agents are defined simply as LLMs autonomously using tools in a loop; autonomy can scale as models get more capable.
- Teams are augmenting embedding-based pre-inference retrieval with "just in time" strategies: agents keep lightweight identifiers (file paths, stored queries, web links) and load data at runtime with tools. Claude Code uses this for data analysis with targeted queries and Bash head/tail.
- Reference metadata (folder hierarchy, naming, timestamps) signals purpose and relevance. Autonomous navigation enables progressive disclosure, keeping only what is needed in working memory, plus note-taking for persistence.
- Trade-off: runtime exploration is slower and needs good tools and heuristics, or the agent wastes context. Hybrid strategies retrieve some data up front and explore the rest; Claude Code drops CLAUDE.md into context up front and uses glob/grep just-in-time. Hybrid may suit less dynamic domains such as legal or finance.
- Long-horizon tasks exceeding the context window need specialized techniques; larger windows will still face context pollution. Three techniques: compaction, structured note-taking, multi-agent architectures.
- Compaction: summarize a conversation nearing the limit and restart with the summary. Claude Code keeps architectural decisions, unresolved bugs and implementation details, plus the five most recently accessed files. Tune compaction prompts for recall first, then precision. Tool result clearing is one of the safest, lightest forms.
- Structured note-taking (agentic memory): the agent regularly writes notes persisted outside the context window and pulls them back later (to-do lists, NOTES.md). Claude playing Pokémon keeps tallies, maps and strategy notes and resumes after context resets. A file-based memory tool was released in public beta on the Claude Developer Platform with Sonnet 4.5.
- Sub-agent architectures: specialized sub-agents work in clean context windows and return condensed summaries (often 1,000-2,000 tokens) to a lead agent; this showed substantial improvement over single-agent systems on complex research.
- Choice depends on task: compaction for extensive back-and-forth; note-taking for iterative development with milestones; multi-agent for complex research with parallel exploration.
- Conclusion: smarter models need less prescriptive engineering, but treating context as a precious, finite resource remains central.

## Quotes
- "what configuration of context is most likely to generate our model’s desired behavior?"
- "At Anthropic, we view context engineering as the natural progression of prompt engineering."
- "Context, therefore, must be treated as a finite resource with diminishing marginal returns."
- "Every new token introduced depletes this budget by some amount, increasing the need to carefully curate the tokens available to the LLM."
- "For an LLM, examples are the “pictures” worth a thousand words."
- "Structured note-taking, or agentic memory, is a technique where the agent regularly writes notes persisted to memory outside of the context window."
- "do the simplest thing that works"
