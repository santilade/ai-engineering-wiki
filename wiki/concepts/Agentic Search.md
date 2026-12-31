---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-15-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-09-28.jpg]]", "[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]"]
related: ["[[Retrieval-Augmented Generation]]", "[[Context Engineering]]", "[[Bash Is All You Need]]", "[[Progressive Disclosure]]", "[[Claude Code]]", "[[Claude Agent SDK]]", "[[Thariq Shihipar]]", "[[Agent Instruction Files]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-30 Context Engineering Research]]", "[[Multi-Agent Systems]]", "[[Loop Engineering]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[Daksh Gupta]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Jess Wang]]", "[[Braintrust]]", "[[Cursor]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[Stephanie Jarmak]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, retrieval, evals]
aliases: [Agentic Search Interface, Agent-Driven Search, Gather Context, Grep vs Semantic Search]
---

Agentic search lets the agent find its own context with tools it already knows (grep, glob, file reads, SQL, scripts), step by step, instead of receiving retrieved chunks or a prepared context. Designing the interface it searches through is, for [[Thariq Shihipar]], one of the core and most creative problems of building an agent ([[2026-01-05 Claude Agent SDK Workshop]]).

## Explanation

- "Gather context" is the first step of the [[Claude Agent SDK]] loop, and the one people "skip ... or underthink" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Let the agent gather context "as much as possible": give it "a computer" and the problem, not a stack of papers ([[2026-01-05 Claude Agent SDK Workshop]]).
- Make the data "as in-distribution as possible": translate it into an interface the model knows well. A CSV queried through SQLite, a spreadsheet searched with range strings like `B3:B5`, XLSX searched as XML ([[2026-01-05 Claude Agent SDK Workshop]]).
- Preprocess when needed: convert formats, or have another agent annotate the data with metadata the main agent can search ([[2026-01-05 Claude Agent SDK Workshop]]).
- Iterate: "if you've only tried one iteration, it's probably not enough"; try several interfaces with a few tests and "see what the agent likes" ([[2026-01-05 Claude Agent SDK Workshop]]).
- Do not read everything: the agent should start small and navigate (Ctrl-F, check hits, keep a scratch pad), as a person does in a huge spreadsheet ([[2026-01-05 Claude Agent SDK Workshop]]).
- Search often runs in a subagent so the main context sees only the result ([[2026-01-05 Claude Agent SDK Workshop]]). See [[Multi-Agent Systems]].

### Grep vs semantic search

- Thariq: semantic search is "more brittle", needs indexing, and "the model's not trained on semantic search" the way it is on grep. For 50M-line codebases, customers rely on good CLAUDE.md files, starting in the right directory, and verification, hooks and lints, not a custom index ([[2026-01-05 Claude Agent SDK Workshop]]).
- Boris Cherny reportedly said early [[Claude Code]] used RAG with a vector index, but glob and grep worked better ("mostly vibes", via a secondary source) ([[2026-11-30 Context Engineering Research]]).
- Counterpoint: RAG supporters say grep does not scale to non-code corpora ([[2026-11-30 Context Engineering Research]]). See [[Retrieval-Augmented Generation]].
- Boris Cherny's own post, shown on a slide (2026): "Early versions of Claude Code used RAG + a local vector db, but we found pretty quickly that agentic search generally works better. It is also simpler and doesn't have the same issues around security, privacy, staleness, and reliability." Next to it, [[Cursor]] (27 Jan 2026): "Semantic search significantly improves coding agent performance" ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-09-28.jpg]]

- Counterpoint from the database side: [[Ignacio Martinez]] ([[Oracle]], 2026) says files offer only regular-expression matching, while a database gives vector and hybrid search over the same data, and he keeps tools and skills in HNSW indexes ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).
- Counterpoint from code review ([[Daksh Gupta]], [[Greptile]], October 2026): "people consider grep to effectively [have] solved all of code base context. I actually think that's not true": grep is imprecise and expensive, and most coding-agent tokens are "grep, file read, cache write". Greptile indexes the codebase into a knowledge base (each part, its flows, a diagram and every file involved) and a living wiki, so its agent "will never read a file that it didn't need to read"; a cheap model filters candidate files before the frontier model sees them ([[2026-10-26 How to Build an AI Code Review Agent]]). Greptile sells such an index.

## Examples

- Spreadsheet agent exercise: grep the headers, awk, SQLite over CSV, range-string search, XML queries ([[2026-01-05 Claude Agent SDK Workshop]]).
- Pokémon demo: Claude Code grepped a 130 KB Smogon text file for Venusaur, found teammates and counters that mention it, and wrote an analysis script ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Thariq Shihipar]]'s "evolution of agents" slide (July 2026): chat "has to be given context", where one might have expected a 100-million-token window to hold the codebase; Claude Code is "given arms to execute" and "can build and search its own context", the insight behind Claude Code ([[2026-07-06 Field Guide to Fable]]).
- [[Kiro]] (November 2025) indexes the codebase in the background but uses the index mostly for UI search; the agent reads the working tree and searches for itself ([[2026-01-09 Spec-Driven Development at FAANG Scale]]).

- A measured comparison ([[Jess Wang]], [[Braintrust]], World's Fair 2026): [[Claude Code]] fixed bugs from merged "fix" PRs of Microsoft's TypeScript Go repo, checked out at the buggy parent commit and scored by the repo's own test suite. The agentic arm used Claude Code's default tools; the vector arm had to call a `run_vector_search.sh` script, with `--disallowed-tools Grep,Glob` plus prompt instructions, then `cat` the files it found. Both scored 70% on 10 rows; vector used 2.9M tokens and $4.40 per task on average against 946k and $1.58 for agentic, about 3x (the talk says "four times") ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
  - Why, from reading the traces: vector chunks "often miss things like imports or tool calls or the calling code above it", so the vector agent kept searching (26 searches in one row without working out how three functions interacted); the agentic run grepped the function, read it whole and followed its caller into another file. "Vector search gave a lot of proximity to the correct code, but agentic search had more of the connective tissue."
  - Caveats she gives: one small dataset from one repo, a "relatively weak" vector implementation, and no repeated trials per task. Hybrid search (vector plus grep) was not tested.

![[raw/assets/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the/00-15-14.jpg]]

- Recall is not enough ([[Stephanie Jarmak]], Sourcegraph, October 2026): comparing search tools for a coding agent, she found that grep-style search by Claude pulled in "the entire kitchen sink", 295 files for 6 relevant ones. That gave recall 1.0, precision about 2% and F-beta (β = 0.5) 0.025. Whether that is good depends on whether you value recall or precision ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]). In an earlier run the agent got an empty result from a search that missed relevant evidence and "trusted the empty result" ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).

## Related Ideas

- [[Retrieval-Augmented Generation]]: the push alternative; agentic search is pull.
- [[Progressive Disclosure]]: `--help` on scripts and skills let the agent discover how to search ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Bash Is All You Need]]: bash and code generation are the usual search tools ([[2026-01-05 Claude Agent SDK Workshop]]).
- [[Context Engineering]]: agentic search is one of the techniques the research notes add to the deck's list ([[2026-11-30 Context Engineering Research]]).

## Open Questions

- No measured comparison of agentic search and semantic indexing on very large codebases is in the wiki; Thariq expects custom indexes to "go away" within months ([[2026-01-05 Claude Agent SDK Workshop]]).
- Grep or vector search for agent memory? [[Thariq Shihipar]] prefers grep because the model is trained on it ([[2026-01-05 Claude Agent SDK Workshop]]); [[Ignacio Martinez]] treats grep-only files as a limitation and puts hybrid search in the database ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Both agree files "match the model's instincts".
- Gupta's grep-is-not-enough position (Greptile, October 2026) ([[2026-10-26 How to Build an AI Code Review Agent]]) sits against Thariq's expectation that custom indexes go away ([[2026-01-05 Claude Agent SDK Workshop]]). Neither gives a measured comparison; Gupta's argument is cost and precision, Thariq's is that models are trained on grep.
- Kiro's choice (index for the UI, agent searches for itself) ([[2026-01-09 Spec-Driven Development at FAANG Scale]]) sides with Thariq against Gupta's index for review; Kiro's reason is less context for the agent, not search precision.
- Partly answered (2026-12-31): the wiki now has one measured comparison, small and vendor-run: on 10 bug-fix tasks from one repo, agentic search matched vector-only search on accuracy at about a third of the tokens and cost ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). It does not cover very large codebases, a strong index or hybrid search.
- Cost: Gupta says grep is "imprecise and expensive" and that grep and file reads dominate coding-agent tokens ([[2026-10-26 How to Build an AI Code Review Agent]]); in Wang's eval the vector arm, not the grep arm, was the expensive one ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). The two compare different things: Greptile's index holds flows and file lists for review, Wang's held raw chunks for bug fixing.
- Cursor's post that semantic search "significantly improves coding agent performance" ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]) against Wang's same-accuracy result and Cherny's "agentic search generally works better": Cursor likely adds semantic search to grep (Inference), while Wang tested replacing grep, so the claims may not conflict.
