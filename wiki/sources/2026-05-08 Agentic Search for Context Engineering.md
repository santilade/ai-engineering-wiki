---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-02-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-03-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-10-40.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-13-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-15-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-18-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-22-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-24-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-28-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-32-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-36-34.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-40-36.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-42-24.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-43-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-47-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-47-54.jpg]]"]
related: ["[[Elastic]]", "[[Agentic Search]]", "[[Tool Engineering]]", "[[Bash Is All You Need]]", "[[Agent Skills]]", "[[Progressive Disclosure]]", "[[Context Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[LangChain]]", "[[OpenClaw]]", "[[Metadata Filtering]]", "[[Text-to-Query]]", "[[Context Rot]]", "[[Vercel]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, context-engineering, tools, workshop]
---

A one-hour workshop by Leonie Monigatti ([[Elastic]]) at AI Engineer Europe (8 April 2026; posted 8 May 2026). Her hot take: context engineering is "about 80% agentic search", because the search tools decide what moves from context sources into the window. Over one dataset (the conference's session schedule) she builds four search interfaces in [[LangChain]] and breaks each: a top-3 semantic search tool, a general-purpose ES|QL query tool, the same tool with an [[Agent Skills|agent skill]], and a shell tool over files, extended with the `jina-grep` semantic CLI. Her advice: no single tool; combine "low floor" specialized tools with "high ceiling" general ones, and if you do not know the query behaviour yet, start general, log what breaks and add purpose-built tools ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). Video: https://www.youtube.com/watch?v=ynJyIKwjonM; code: github.com/iamleonie/workshop-agentic-search.

Elastic sells Elasticsearch, but the workshop gives the file-system approach a fair run ("I work at Elastic, but I don't discriminate", 34:45). No measurements beyond single demo runs.

## Key Points

### Context engineering is mostly search

- Slide "Context engineering is 80% agentic search" (02:22): context sources (local files, plan.md, skills, databases, web, long-term memory) on one side, the context window on the other, and the "search tool" box between them, which is the part people underrate ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Context Engineering]].
- From RAG to agentic RAG (02:22): classic RAG is a fixed pipeline that uses the user message more or less verbatim as a vector query, retrieving whether or not context is needed (which can confuse the model) and only once (bad for multi-hop). Agentic RAG replaces the pipeline with a search tool the agent decides to call and can call again with a rewritten query, but still over one database (03:44) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Retrieval-Augmented Generation]].
- Each context source has native search tools: file search for local files, a skill-loading tool for skills, semantic search or a general query tool (SQL) for databases, web search, a memory tool. She does not commit to whether long-term memory belongs in files or a database, "a very big discussion" (05:29) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- The shell tool (06:30) cuts across them: LangChain's shell tool, Anthropic's bash tool and [[OpenClaw]]'s exec tool all let the agent run terminal commands, so it can `ls` and grep files, use a database CLI, write a script that queries a database, `curl` an HTTPS endpoint or do web search ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Bash Is All You Need]].
- "Doing good search is incredibly difficult", which is why there are vector and keyword search, dense, sparse and multi-vector embeddings and many index types; build your own stack of search tools for your search and latency requirements (08:04) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-02-22.jpg]]

### Three failure modes and the tool description

- From Elastic's work helping teams build agents over Elasticsearch data (09:25): the agent calls no tool (answers from parametric knowledge), calls the wrong tool (a colleague's hardest problem was stopping the agent from calling web search instead of database search), or generates wrong parameters ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- Slide "Making the agent call the right tool" (10:40): (1) prompt-engineer the tool description, (2) reinforce in the system prompt. The description anatomy: **core purpose** ("Searches the internal Knowledge Base for technical support articles"), **trigger** (when to use, "Do NOT use this for checking order status"), **action** (semantic search over `kb_articles`, returns title, snippet, URL), **limitations** ("Returns a maximum of 3 articles"), **relationships** ("If this tool returns irrelevant results, try the `support.search_tickets` tool") and **examples** (query JSON). Start with the core purpose and add the rest when the agent struggles, especially with several tools ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Tool Engineering]].

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-10-40.jpg]]

- Slide "Making the agent call the tool with the right parameters" (13:44): a scale from easy to complex, `get_customer_by_id(id)` and `semantic_search(topic)` at the easy end, `search(topic, filter, top_k)` in the middle, `execute_esql(esql_query)` at the complex end. The longer the parameter list, the harder; writing a whole query from scratch is hardest ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-13-44.jpg]]

### Demo 1: vanilla semantic search breaks

- Setup (15:26): conference sessions chunked into a local Elasticsearch index; a `text` field (title plus description) embedded with Jina embeddings v5, metadata fields (day, time, room, speaker) filterable but not embedded; GPT-5.4 nano; a LangChain `@tool` whose docstring becomes the tool description, `similarity_search` with top-k 3. A short description is fine with only one tool (19:12) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- "Which sessions discuss regulatory constraints in AI systems?" works: the agent searches, rewrites the query once, and answers. "This is where most agentic search demos fail" to go further (20:44) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- Breaking it (21:38): ask for a keyword (GEPA), a filter, or something not in the database. For "Which sessions should I visit to learn more about GEPA?" semantic search returned a Gemma talk, a harness-engineering talk and a third unrelated one; the GEPA session existed. The tool is "useful only for a very narrow scope of use cases" ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-22-34.jpg]]

### Demo 2: a general-purpose query tool, then a skill

- `execute_esql_query` (24:52) takes a whole ES|QL query (Elastic's piped query language); she switches to GPT-5.4 mini because writing queries is harder. The tool wraps the call in try/except and returns the error text to the agent so it can self-correct instead of crashing (25:59) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- The agent wrote `WHERE text LIKE "%GEPA%"`, but ES|QL's wildcard is `*`, not `%`, so it matched nothing and the agent said no session mentions GEPA (28:08). "Is returning zero search results actually a valid response or is it a failure mode?" ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-28-08.jpg]]

- Fix with an agent skill (28:37): a short custom ES|QL skill (query structure, double quotes for strings, the wildcard rule); only the frontmatter sits in the system prompt and the body loads on demand ([[Progressive Disclosure]]). The tool description gains a relationship ("always use the Elasticsearch ES|QL skill to generate the query before using this tool"), reinforced in the system prompt. With a skill-loading tool and LangChain's skill middleware, the agent loads the skill, writes a valid `LIKE "*GEPA*"` query and finds the session ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). Official Elasticsearch agent skills also exist (29:03). See [[Agent Skills]].
- Aggregations come free (32:52): "how many sessions are on April 8th?" becomes a filter plus count in ES|QL (27 sessions). Returning 27 records and letting the model count would fill the window, and "LLMs are notoriously bad at counting things", so push the calculation into the search tool ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Metadata Filtering]].
- Asked why not just patch the wildcard in code or the prompt (53:23): a one-line instruction worked in testing, but adding a band-aid per error leads to rewriting the ES|QL documentation into the system prompt; "what happens when you run into the next edge case?" ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-32-22.jpg]]

### Demo 3: the shell tool over files

- One file per session in folders by type (keynotes, workshops); back to GPT-5.4 nano, because models are "generally good at navigating file systems, writing shell commands" (35:47). LangChain's shell tool has no safeguards by default; use a sandbox (36:34) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-36-34.jpg]]

- For GEPA the agent lists the folders, greps with `head -n 50`, then greps everything, then reads the file and answers (37:55) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- "They kind of can cheat at semantic search" (38:54): for "regulatory constraints" the agent chains synonyms into grep patterns (regulat, compliance, constraint, GDPR, governance, sovereignty ...) and does find the session. "Is that the most efficient way to do this? Probably not": for "movies with animal superheroes" it would need every animal ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-40-36.jpg]]

### Demo 4: semantic grep as a CLI

- Semantic alternatives to grep (41:27): LlamaIndex's semtools, LightOn's ColGrep (multi-vector embeddings) and Jina's `jina-grep`, "our own Jina" ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- `jina-grep` (slide, 42:24): "a CLI for semantic search over files", grep-compatible flags (`-r`, `-l`, `-c`, `-n`, `-A/-B/-C`, `--include`) plus semantic ones (`--threshold`, cosine 0.5 default; `--top-k`, 10 default; `--model`, default `jina-embeddings-v5-nano`; `--task` retrieval, text-matching, clustering, classification). It also does classification and reranking ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- Integration is only a system-prompt section: what the CLI is, example calls, and when to use grep (exact matches) versus `jina-grep` (semantic or fuzzy queries). The agent then finds the regulatory-constraints session on its first `jina-grep` call (43:08) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-43-08.jpg]]

### Practical recommendations

- Slide "Combine multiple tools to curate the right set of search tools" (47:08): specialized tools are "easy to use but can't handle complex tasks" (`search_by_topic`); general-purpose tools are "good for ambiguous tasks but difficult to use" (shell tool, query execution tool). "Low floor, high ceiling", a UX idea Elastic uses: a low floor means the agent handles predictable questions efficiently with specialized tools (`get_top_product_by_category`) and few mistakes; a high ceiling means it can still handle ambiguous questions with all-purpose tools, at the cost of more iterations ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-47-08.jpg]]

- Slide "If you don't know your users' query behavior yet" (47:54): 1. start with general-purpose tools (a generic search tool or shell tool); 2. log what breaks; 3. add purpose-built interfaces. Four or five tool calls per question signals a tool too hard for the agent. Her own [[OpenClaw]] test agent, logged for three days with only the exec tool, recommended specific database search tools itself (47:54) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).

![[raw/assets/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas/00-47-54.jpg]]

### Q&A

- Model strength: in Elastic's internal testing a more powerful model cut parameter errors for general-purpose tools by "a very big amount" (no number), but a strong model does not mean no errors (49:24) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- Plain RAG or agentic? "RAG has been killed many times, but ... RAG is still very effective for many use cases"; she has no good answer for routing between a fast RAG path and an agentic one (51:28) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]).
- Combining tools (55:06): she cites a Vercel blog post, as she recalls titled "Testing if bash is all you need", that compared an agent with bash, one with file-search tools, one with database tools and one with bash plus a database tool. The database tool won on analytical queries, file search on quick lookups, and the hybrid agent scored highest, apparently by querying the database first and then verifying with the shell ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). Secondhand, no numbers.
- Score thresholds (57:42): agents now reason over whether results are relevant and weed out noise (in the `jina-grep` run only the first of ten hits mattered), but irrelevant results left in a long conversation's window can confuse the agent later ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Context Rot]].
- Sub-agents: she has not used them for search; she believes [[Claude Code]] uses a sub-agent for questions about Claude Code itself (59:20). Unloading skills: her colleague Joe (Elastic) says they keep skill names, descriptions and file-store locations in context, load bodies on demand and offload them as the conversation moves on, like compaction, and let the agent grep the file store for earlier tool results (01:01:46) ([[raw/retrieval/ai-engineer/2026-05-08-agentic-search-for-context-engineering-leonie-monigatti-elas]]). See [[Context Compaction]].

## Entities

- [[Elastic]]: the speaker's employer, company behind Elasticsearch, ES|QL and (as "our own Jina") `jina-grep` and Jina embeddings. Leonie Monigatti has no page of her own.
- [[LangChain]]: the framework for all demos (`@tool`, built-in shell tool, skill middleware).
- [[OpenClaw]]: its exec tool is one of the shell tools; her test agent ran on it.
- [[Claude Code]]: sub-agent for Claude Code questions (her recollection).
- Plain mentions: [[OpenAI]] GPT-5.4 nano and mini; LlamaIndex semtools; LightOn ColGrep; Vercel (blog post on bash vs database tools); Anthropic's bash tool.

## Concepts

- [[Agentic Search]], [[Context Engineering]], [[Retrieval-Augmented Generation]] (RAG to agentic RAG), [[Text-to-Query]] (the ES|QL query tool), [[Tool Engineering]] (description anatomy, parameter complexity, error returns, tool sets), [[Bash Is All You Need]], [[Agent Skills]], [[Progressive Disclosure]], [[Hybrid Search]] (keyword vs semantic failures), [[Metadata Filtering]] (filters and aggregations in the query tool), [[Context Rot]], [[Context Compaction]], [[Retrieval Engineering]] (hub).

## Notable Quotes

- "Context engineering is about 80% agentic search" (01:50).
- "Is returning zero search results actually a valid response or is it a failure mode?" (27:35).
- "They kind of can cheat at semantic search" (38:54), on agents chaining grep synonyms.
- "Start with general purpose tools if you don't know your users' behavior yet. Log what breaks and add purpose-built interfaces" (48:23).

## Transcript Corrections

- 00:24 "Leonei" → "Leonie" (title)
- 00:24, 14:18 and throughout "Elastic Search", "elastic search" → "Elasticsearch" (description, notebook)
- 03:44, 13:53 "aentic rag", "agentic surge", "a gentic rag" → "agentic RAG", "agentic search" (description, slide)
- 06:30 "open cloud" → "OpenClaw" (VOCABULARY.md, wiki page)
- 07:04, 37:55, 38:54 "grab", "Grap" → "grep" (context, notebook)
- 12:57, 24:30 "ESQL", "SQL class" → "ES|QL", ES|QL client method (notebook "ES|QL")
- 15:55, 30:21 "lang chain", "Langchen" → "LangChain" (wiki page)
- 17:36 "genome embeddings v5" → "Jina embeddings v5" (slide `jina-embeddings-v5-nano`)
- 21:38, 22:15, 27:04, 32:01 "GA", "GPA", "GDPA", "JPA", "GAPA" → "GEPA" (notebook output)
- 22:34 "deep minds Gemma models" → "DeepMind's Gemma models" (notebook output)
- 40:00 "soenity" → "sovereignty" (Inference: context; notebook grep pattern)
- 41:27 "sam tools" → "semtools" (Inference: LlamaIndex's semantic CLI)
- 41:27 "light on", "coal grap" → "LightOn", "ColGrep" (Inference: context, multi-vector grep CLI)
- 41:27, 42:24 "Gina Grap", "Gina Grab", "gen" → "jina-grep" (slide)
- 55:06 "Versel" → "Vercel" (context)
- 59:20 "cloud code", "sub aents" → "Claude Code", "sub-agents" (VOCABULARY.md)

## Open Questions

- The Vercel comparison (bash plus database tool beating either alone) is cited from memory, without numbers or a link; the wiki has no copy of the post. See [[Bash Is All You Need#Open Questions]].
- Start general or start specialized? Monigatti says start with general-purpose tools and specialize from logs; [[Thariq Shihipar]]'s table gives structured tools to sensitive, fixed-schema databases and full SQL to bash or code ([[Bash Is All You Need]]). Inference: both agree on logging what the agent does; they differ on the default.
- Synonym-chained grep worked on one question; no source in the wiki measures how often it fails against semantic grep on the same corpus.
- "Elastic's internal testing" on model strength and parameter errors gives no numbers.
