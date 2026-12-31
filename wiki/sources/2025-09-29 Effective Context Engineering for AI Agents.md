---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-effective-context-engineering]]"]
related: ["[[Anthropic]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Memory Engineering]]", "[[Progressive Disclosure]]", "[[Multi-Agent Systems]]", "[[Tool Engineering]]", "[[Loop Engineering]]", "[[Claude Code]]", "[[Agent Instruction Files]]", "[[Retrieval-Augmented Generation]]", "[[Long-Running Agents]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, agents, memory]
---

Anthropic Applied AI post (Prithvi Rajasekaran, Ethan Dixon, Carly Ryan, Jeremy Hadfield, 2025-09-29) that frames context engineering as the successor to prompt engineering, explains context rot and the attention budget, and gives three techniques for long-horizon agents: compaction, structured note-taking and sub-agents ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

## Key Points

### Definition
- Building with LLMs is shifting from finding the right words to asking which configuration of context most likely produces the desired behavior; context is the set of tokens included when sampling ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- [[Anthropic]] views [[Context Engineering]] as the natural progression of [[Prompt Engineering]]: prompt engineering writes and organizes instructions; context engineering curates and maintains the optimal token set during inference, including system instructions, tools, MCP, external data and message history ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- An agent in a loop keeps generating data that may matter next turn, so context is refined cyclically, each time it is passed to the model, not once ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

### Context as a finite resource
- [[Context Rot]]: as tokens increase, the model's ability to recall information from the window decreases; this appears across all models ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- LLMs have an "attention budget" that every new token depletes; context has diminishing marginal returns ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Architectural causes: n² pairwise token relationships in transformers get stretched thin; training data has more short sequences than long; position-encoding interpolation loses some position understanding. The result is a performance gradient, not a hard cliff ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Guiding principle: the smallest possible set of high-signal tokens that maximizes the likelihood of the desired outcome ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

### Components
- System prompts: clear, direct, at the "right altitude" between brittle if-else logic and vague guidance; organized in sections (XML tags or Markdown headers); minimal (not necessarily short); start minimal on the best model and add instructions for observed failure modes ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Tools ([[Tool Engineering|Agent Tool Design]]): the contract between agents and their information/action space; token-efficient, self-contained, robust to error, clear in purpose, minimal overlap; bloated tool sets with ambiguous decision points are a common failure mode ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Few-shot examples: a curated set of diverse, canonical examples, not a laundry list of edge cases ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Agents are defined simply as LLMs autonomously using tools in a loop ([[Loop Engineering|Agent Loop]]) ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

### Just-in-time retrieval
- Teams augment embedding-based pre-inference retrieval ([[Retrieval-Augmented Generation]]) with "just in time" strategies: agents keep lightweight identifiers (file paths, stored queries, links) and load data at runtime with tools; [[Claude Code]] does data analysis with targeted queries and Bash head/tail ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Metadata (folder hierarchy, naming, timestamps) signals relevance; autonomous navigation enables [[Progressive Disclosure]], keeping only what is needed in working memory ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Trade-off: runtime exploration is slower and needs good tools; hybrid strategies retrieve some data up front; Claude Code drops CLAUDE.md ([[Agent Instruction Files]]) into context up front and uses glob/grep just in time ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

### Long-horizon techniques
- Larger windows still face context pollution; three techniques: compaction, structured note-taking, multi-agent architectures ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- [[Context Compaction]]: summarize a conversation near the limit and restart with the summary; Claude Code keeps architectural decisions, unresolved bugs, implementation details and the five most recently accessed files; tune prompts for recall first, then precision; tool-result clearing is one of the safest, lightest forms ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Structured note-taking ([[Memory Engineering|Agent Memory]]): the agent writes notes outside the window (to-do lists, NOTES.md) and pulls them back later; Claude playing Pokémon keeps tallies, maps and strategy notes across context resets; a file-based memory tool shipped in public beta on the Claude Developer Platform with Sonnet 4.5 ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Sub-agents ([[Multi-Agent Systems]]): specialized sub-agents work in clean windows and return condensed summaries (often 1,000-2,000 tokens) to a lead agent; this improved substantially over single agents on complex research ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Choice by task: compaction for long back-and-forth; note-taking for iterative development with milestones; multi-agent for complex research with parallel exploration ([[raw/software-factories/web/anthropic-effective-context-engineering]]).
- Smarter models need less prescriptive engineering, but context stays a precious, finite resource ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

## Entities

- [[Anthropic]], [[Claude Code]] ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

## Concepts

- [[Context Engineering]], [[Prompt Engineering]], [[Context Rot]], [[Context Compaction]], [[Memory Engineering|Agent Memory]], [[Progressive Disclosure]], [[Multi-Agent Systems]], [[Tool Engineering|Agent Tool Design]], [[Loop Engineering|Agent Loop]], [[Agent Instruction Files]], [[Retrieval-Augmented Generation]] ([[raw/software-factories/web/anthropic-effective-context-engineering]]).

## Notable Quotes

- "At Anthropic, we view context engineering as the natural progression of prompt engineering." ([[raw/software-factories/web/anthropic-effective-context-engineering]])
- "Context, therefore, must be treated as a finite resource with diminishing marginal returns." ([[raw/software-factories/web/anthropic-effective-context-engineering]])
- "For an LLM, examples are the “pictures” worth a thousand words." ([[raw/software-factories/web/anthropic-effective-context-engineering]])
