---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/assets/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai/00-06-36.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-10-09-building-on-the-codex-harness-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]"]
related: ["[[Tool Engineering]]", "[[Progressive Disclosure]]", "[[Model Context Protocol]]", "[[Retrieval-Augmented Generation]]", "[[Code Mode]]", "[[Context Engineering]]", "[[Agent Skills]]", "[[Cursor]]", "[[LangGraph]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-07-06 Field Guide to Fable]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Responses API]]", "[[Codex]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Ignacio Martinez]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-10-09 Building on the Codex Harness]]", "[[Codex App Server]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Retrieval Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[Hybrid Search]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]"]
supersedes: []
superseded_by: []
tags: [software-factories, tool-engineering, context-engineering, mcp, retrieval]
aliases: [Tool Search Tool, Deferred Tool Loading, defer_loading, Toolbox Pattern]
---

Tool search keeps most tool definitions out of the context window and lets the model search for and load a tool only when it needs it. It is the main 2025-2026 answer to large tool sets, especially from several [[Model Context Protocol]] servers ([[2026-11-30 Tool Engineering Research]]).

## Explanation

- Anthropic shipped the Tool Search Tool on 2025-11-24: tools marked `defer_loading: true` stay out of context until the model searches for them; regex and BM25 variants exist ([[2026-11-30 Tool Engineering Research]]).
- OpenAI function calling offers tool search and namespaces with `defer_loading` for "rarely used tools"; it needs `gpt-5.4` or later ([[2026-11-30 Tool Engineering Research]]).
- Anthropic's rule of thumb: use tool search when definitions exceed about 10K tokens, with 10+ tools, or with several MCP servers; not below 10 tools ([[2026-11-30 Tool Engineering Research]]).
- Keep the 3-5 most used tools always loaded; tool search with `defer_loading` is [[Progressive Disclosure]] applied to tools ([[2026-11-30 Context Engineering Research]]).
- RAG-MCP (May 2025) is the academic version: retrieving tools per query cut prompt tokens by over 50% and raised tool selection accuracy from 13.62% to 43.13% on an MCP stress test ([[2026-11-30 Tool Engineering Research]]).
- Earlier, LangChain described RAG over tool descriptions (papers reported a 3-fold gain in tool selection accuracy) and shipped Bigtool for semantic tool search in [[LangGraph]] ([[2025-07-02 LangChain Context Engineering for Agents]]).

## Examples

- Anthropic's own test: tool context fell from about 77K to about 8.7K tokens (85% less); MCP eval accuracy rose from 49% to 74% (Opus 4) and from 79.5% to 88.1% (Opus 4.5). These are vendor numbers on the vendor's feature ([[2026-11-30 Tool Engineering Research]]).
- Anthropic saw tool definitions use 134K tokens before optimization ([[2026-11-30 Context Engineering Research]]).
- [[Cursor]] syncs MCP tool descriptions to a folder so only names load up front; on-demand MCP tool loading cut total agent tokens by 46.9% in runs that called an MCP tool (A/B test, high variance) ([[2026-11-30 Context Engineering Research]]).
- [[Codex]] marks some tools as deferred so they never enter the context window and surface through tool search; in the [[Responses API]] since GPT-5.4 any tool can be marked `defer_loading`, grouped into namespaces, and found with the built-in `tool_search` tool or your own ([[Dominik Kundel]], July 2026) ([[2026-08-10 How Codex Works]]).

- Client-defined tools: [[Codex App Server]] clients can register their own dynamic tools on `thread/start` with `"deferLoading": true`, so Codex reaches them through tool search; Kundel's tip is to expose new functions this way "rather than polluting the overall context window" ([[2026-10-09 Building on the Codex Harness]]).

![[raw/assets/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai/00-06-36.jpg]]

- Claude Code's system prompt for the newest model class is "smaller system prompt, tool search, no examples" (slide), against "few tools" and then "many tools" for earlier models ([[2026-07-06 Field Guide to Fable]]).
- Factory's deferred context engine, average tool-context reduction for MCP-triggered sessions over five days by hidden tool count: 1–5 −2.1%, 5–20 15.4%, 20–50 21.0%, 50–100 30.5%, 100+ 50.8%. A typical enterprise stack has about 330 tools and 47,000 tokens of them; 5.4% of sessions ever call an MCP tool. Vendor numbers ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Anthropic Applied AI lists tool search with programmatic tool calling, structured outputs and client-side compaction as the harness releases that came with Opus 4.5 (Nov 2025) ([[2026-05-18 Build Agents That Run for Hours]]).

- Toolbox pattern ([[Ignacio Martinez]], [[Oracle]], 2026; he says he introduced it in a DeepLearning.AI course with Andrew Ng): tools live in a vector store with an HNSW index and are retrieved per turn, so querying 10,000 tools is as cheap as 1,000; at each loop iteration the harness checks whether loaded tools still fit and removes them if not. When tools of different business units have similar descriptions, generate LLM-enhanced descriptions to increase separability in vector search. He adds that distinct tools in practice "typically don't exceed 100 or 1,000" ([51:58](https://www.youtube.com/watch?v=xs-ob87TTzg&t=3118s)) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). The same pattern for skills is the skillbox (see [[Agent Skills]]).

- [[Uber]]'s Omni MCP (early 2026): one installed MCP server that can discover and invoke any of 1,000+ tools behind the MCP gateway, so tool schemas no longer sit in the context; Uber later moved further, to a CLI and a code mode skill ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- The manual version (Brendan O'Leary, [[Kilo Code]], April 2026): disable MCP servers you are not using for the current task, since each adds its tool details to every request ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]). Inference: tool search automates this choice per request.

- Haystack's `SearchableToolset` (May 2026): tools from a local MCP server, Python functions, other agents and pipelines go into one toolset searched with BM25, so hundreds of tool definitions do not fill the context; pick only the MCP tools an agent needs ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).

## Related Ideas

- [[Code Mode]] is the other 2025 fix for tool-heavy agents: instead of hiding definitions, it moves tool calls and their data into code ([[2026-11-30 Tool Engineering Research]]).
- [[Agent Skills]] use the same loading pattern for instructions: only name and description load at start ([[2026-11-30 Context Engineering Research]]).
- [[Retrieval-Augmented Generation]]: tool search is retrieval over tool definitions instead of documents ([[2026-11-30 Tool Engineering Research]]).
- [[Hybrid Search]]: BM25, the scoring behind one of the Tool Search Tool variants, and its case for agents ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).

## Open Questions

- The token figures from Anthropic's "advanced tool use" material differ by framing (134K before optimization; 58 tools at about 55K; 77K to 8.7K). They are different examples, not one measurement ([[2026-11-30 Tool Engineering Research]]) ([[2026-11-30 Context Engineering Research]]).
- Almost all savings figures are vendor self-measurements; the notes' author treats them as upper bounds ([[2026-11-30 Tool Engineering Research]]).
- Martinez says HNSW tool indexes can be built "only in the data, not in files" ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]); Anthropic's tool search ships regex and BM25 variants that need no vector database ([[2026-11-30 Tool Engineering Research]]).
