---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-02-48.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-03-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-05-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-06-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-08-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-09-24.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-10-38.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-12-32.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-15-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-14-12.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-16-02.jpg]]"]
related: ["[[Neo4j]]", "[[Graph RAG]]", "[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Memory Engineering]]", "[[Hybrid Search]]", "[[Long Context]]", "[[Token Efficiency]]", "[[Agent Skills]]", "[[Context Graphs]]", "[[Ontology Engineering]]", "[[OpenClaw]]", "[[Hermes Agent]]", "[[Agentic AI Foundation]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Vector Databases]]", "[[2026-07-23 Citation Needed Provenance for LLM-Built Knowledge Graphs]]", "[[Zep]]", "[[2026-07-23 AI on Your Lakehouse Context Comes in Shapes Not Queries]]", "[[goose]]"]
supersedes: []
superseded_by: []
tags: [retrieval, graph-rag, knowledge-graphs, memory, personal-agents, talk]
aliases: [CrabRAG, CrabRAG Why Automated Assistants Need Graph Memory Not More Tokens, Stephen Chin Neo4j Talk]
---

A 20-minute talk by Stephen Chin, VP of Developer Relations at [[Neo4j]], opening the Graphs track (Track 5) of AI Engineer World's Fair on 2 July 2026 (posted 22 July 2026). His claim: personal assistants such as [[OpenClaw]] keep memory as flat markdown files and re-read all of it every session, which wastes tokens and breaks at scale; vector stores help but "similarity in vector space is not the same as actual relationships"; a graph seeded by vector search and then traversed answers multi-hop questions precisely and auditably. His live A/B demo over a digital twin of his home lab has the vector agent fail and the graph agent answer two security questions ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). Video: https://www.youtube.com/watch?v=Q0VkgCyNVUg

This is a vendor talk: Neo4j sells the graph database, and the demo is the speaker's own build, with two questions shown and no metrics.

## Key Points

### Markdown memory: the files are the agent

- The agent loop is prompt, think, call a tool, observe; "the hard part is the memory", what goes in context and what is recalled (02:34) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Slide "The files are the agent" (02:48): OpenClaw's memory is `SOUL.md`, `AGENTS.md`, `USER.md`, `MEMORY.md`, `TOOLS.md` and daily files such as `memory/2026-06-22`, injected every session; "Transparent, Git-able — and entirely flat". The mascot slides add "No hidden state. An OpenClaw agent only remembers what's saved to disk" and "A log remembers that they talked. It forgets who, to whom, and why — the relationships" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Memory Engineering]].
- Markdown is easy for humans to read and compact, and kept small because the window is limited and "you need to keep the right things at the top of the context" (03:15) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-02-48.jpg]]

### The token bill

- "My average agents are loading up at least 100k in tokens for each round", because they "load up everything in the hopes that something will be useful" ([03:32](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=212s)). The slide says "5m tokens. every day.": "No structured memory means [the agent] re-reads the entire stack every session. OpenClaw is anti-RAG by design — and the token bill shows it. Don't read more. Remember better." Both numbers are about his own agents (self-reported, no workload given) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Token Efficiency]].
- It works at small scale with a high-quality model and "doesn't work at large scale" (03:55) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-03-32.jpg]]

### Skills are markdown too

- [[Hermes Agent]] has "a much better memory system": at the end of each task it reflects and adds new skills (04:18) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Three skill failures (04:56–05:23): no skill for a new case ("Skills aren't adaptive: one recipe, no fallback"); the wrong skill picked from hundreds ("Hermes' hub alone ships ~700. Choosing the right one for this moment is its own hard problem. Wrong skill — confidently executed"); and a missing next skill in a chain ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Agent Skills]].
- A Neo4j colleague's project, "a graph for skills", is "just [?] as an [arXiv] paper"; the paper is not named (05:23) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-05-22.jpg]]

### goose: memory as an MCP server

- goose, an [[Agentic AI Foundation]] project (slide: open source, runs on your machine, desktop app, CLI and API, built in Rust, any LLM, 70+ MCP extensions), treats memory as another MCP server with `remember_memory()`, `retrieve_memories()`, `remove_specific_memory()` and `remove_memory_category()`, driven by trigger words ("remember...", "forget..."); memories are plain files under `~/.config/goose/memory/`, scoped local or global, sorted into categories and tags (05:49–06:44) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- "The same catch": goose "loads all saved memories into every prompt, every session. More memory means more tokens on every call — and still no relationships" (slide, 06:44). Slide 07:18: "Flat memory grows — it never gets lighter" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- With memory as loose tool calls, "you're one step away from calling the forget command and just wiping out your own memory" (07:33) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-06-44.jpg]]

### Why vectors break

- Vector databases store embeddings and return the nearest points ("Excellent for 'what looks similar?'"); OpenClaw "comes with [pgvector] out of the box", and LanceDB is another option; he uses both in the demo (07:46–08:04) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Hybrid Search]].
- "Similarity in vector space is not the same as actual relationships", so relying solely on vector lookup gives hallucinations, and it "compounds with more complex scenarios" ([08:26](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=506s)). Slide: "Similar ≠ related. Nearest ≠ right. Embeddings know when two things look alike. They don't know that one caused, belongs to, or connects to the other" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Three failure slides ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]):
  1. False similarity (08:54): asked for an apple, similarity returns an Apple laptop: "Looks identical. Not remotely related."
  2. No multi-hop ([09:06](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=546s)): "Similarity hands you the nearest thing — never the path to it"; multi-hop chains "don't work on similarity searches" and are "very expensive on traditional relational databases".
  3. Identity is a relationship (09:24): "Ten shells, all a 99% match. But 'mine' isn't about looks — it's `(Clawd)-[:OWNS]→(shell)`. Identity, ownership, history — all relationships. Similarity can't see them."

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-08-26.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-09-24.jpg]]

### Graphs: vector seeds, then traversal

- A graph has first-class nodes, edges (the relationships) and properties; embeddings can be stored in the graph, so vectors and graphs work together. Slide 09:56: "Enter the graph. Relationships. Paths. Identity ... A graph stores all of it — natively. This is GraphRAG" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Graph RAG]].
- Demo architecture: vector search finds the seed nodes where the traversal starts; graph search pulls their nearest neighbours and ranks them by how related they are ([10:25](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=625s)) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Slide "Multi-hop answers in a single traversal" (10:38): `Clawd -[:FRIENDS_WITH]→ Best Friend -[:LIKES]→ Clams -[:FOUND_AT]→ North reef`, "Where should I take my friend to eat? — one hop chain, one answer" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Three properties (10:56): accurate (precise information), explainable ("you can look at the graph which got returned") and auditable ("this is the part of the graph which resulted in that answer"). When the answer is wrong you can introspect the graph, change extraction and reduce duplicate nodes, and "converge very quickly" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- "If you're not a graph expert ... Claude is. Claude can write Cypher better than I can", and can build entity extractors, given "the basic kind of model for what you want to accomplish" ([11:38](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=698s)) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Slide "There is no spoon. There is only the graph." (12:32): the agent writes each action into the graph as it works; a follow-up is answered by traversal, not re-reading; in a fresh session "he still remembers. The window reset; the graph didn't" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-10-38.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-12-32.jpg]]

### The demo: a home-lab digital twin, vector vs graph

- Setup (12:04–13:18): over one to two weeks he built a digital twin of his home lab (a few Proxmox servers) from OpenClaw's run on it, then two environments from "the same original markdown files": A, a vector store; B, a graph store built on Cognee ("a startup ... in the memory space" with a Neo4j backend). The demo runs on a separate VLAN cut off from the real network, so both agents answer only from memory ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- The "CrabRAG Cockpit" screen ("Vector search vs. graph memory · A/B") has five canned questions: model → GPU → host and backup gaps; HA live-migration blockers; WAN-exposed EOL software; openssl/libssl3 version drift; exposed 0.0.0.0 management ports. Panels: "Standard · vector search — black box, output only" and "Graph memory · Cognee + Neo4j — stitched from the graph", with a "graph_completion retrieval" panel (vector seeds → graph → context) and the retrieved subgraph. The seed panel reads "store: pgvector · model: text-embedding-3-large · 3072-d · ranked by vector_distance (cosine)"; the seeds are chunks of "HARVEST ... READ-ONLY structured-fact dump" documents ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Both agents use the same model: the answer cards say "Identical model · GPT-4o-mini" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- **WAN-exposed end-of-life software** ([13:46](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=826s)–15:11): the vector agent "couldn't find specific details" and said the data "may need to be sourced separately". The graph agent ran Cypher queries (28 seeds, 13 Cypher queries, a subgraph of 158 nodes and 178 relationships on screen): blue seed nodes from vector lookup and ranking, grey one-hop neighbours, green nodes that "won and got into context". It named guest tingsterland, Debian 8 "jessie", EOL since June 2020 ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
  - The prepared answer card reads "CT104 tingsterland — a public WordPress site on a triple-EOL stack: Debian 8 + PHP 5.6 + WP 5.4", WAN path pfSense → HAProxy :443; Agent A "not explicitly provided ... run the harvester", Agent B "Names CT104 + the exact EOL drivers behind the call" (14:12). The live graph answer found only the OS ("No specific web/runtime packages past end-of-life were identified"). He calls the guest his daughter's Minecraft server ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- **Exposed management ports** (15:30–16:49): the vector agent's answer was that "all listed guests have services binding to 0.0.0.0" and that the pfSense setup needs further inspection: "it told me to go do the job for it". The graph agent (14 seeds, 15 Cypher queries, 152 nodes, 185 relationships) found the pfSense router node and followed it to the services; its answer named HAProxy and OpenVPN as exposed to the WAN ([16:02](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=962s)) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
  - The answer card lists Matrix Synapse (:8008 via HAProxy 443) and HAProxy (:443/:80) as WAN-exposed and synapse-admin, the Cognee API and OpenClaw/hermes ports as LAN-only; Agent A "Vague — guessed nginx/ntpd, 'check the pfSense UI'"; Agent B "Per-service verdict" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- He patched the exposed services after the demo ([17:26](https://www.youtube.com/watch?v=Q0VkgCyNVUg&t=1046s)) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-15-28.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-14-12.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more/00-16-02.jpg]]

### Why scale needs graph memory

- Slide 17:00: "Picks the right skill — the graph says which one fits ... Multi-hop is free. Tool choice is grounded." Slide 18:02: "Not better recall — an assistant that understands a world made of relationships" ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- A three- or four-node home lab is small; a data center or financial-services customer records, "anything at large scale where it doesn't fit into the 1 million context window of the modern models", needs "a better memory system than just throwing things in markdown files" (17:26) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Long Context]].

### Resources

- *GraphRAG: The Definitive Guide* by Stephen Chin, Michael Hunger and Jesús Barrasa (O'Reilly, early release; slide: September 2026, 300 pages), covering GraphRAG, building memory, industry use cases and agents (18:10) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]).
- Neo4j GraphAcademy, free online training (dev.neo4j.com/ga-rag), with courses on agent memory and context graphs (18:54) ([[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]). See [[Context Graphs]].

## Entities

- [[Neo4j]]: the speaker's company; graph database behind the demo's Cognee store; GraphAcademy.
- [[OpenClaw]]: the markdown-memory assistant the talk starts from and the agent that mapped the home lab.
- [[Hermes Agent]]: praised for writing its own skills; ~700 skills in its hub (slide).
- [[Agentic AI Foundation]]: home of goose, whose memory is an MCP server.
- Passing mentions: Stephen Chin (speaker, VP of Developer Relations at Neo4j); Michael Hunger and Jesús Barrasa (co-authors); Andreas Kollegger (Neo4j, co-curated the Graphs track); Cognee (memory startup with a Neo4j backend); pgvector and LanceDB (vector stores); Microsoft (track sponsor on screen).

## Concepts

- [[Graph RAG]]: the talk's case for graph memory with vector seeds plus traversal.
- [[Memory Engineering]]: flat file memory vs graph memory for personal assistants.
- [[Retrieval-Augmented Generation]], [[Retrieval Engineering]]: the line's hub and the RAG page.
- [[Hybrid Search]]: vector search as the seed step, and its similarity-is-not-relationship limit.
- [[Long Context]]: memory beyond the 1M window.
- [[Token Efficiency]]: 100k tokens a round, 5M a day from re-reading memory.
- [[Agent Skills]]: skill selection as a memory problem.
- [[Context Graphs]], [[Ontology Engineering]]: other uses of graphs for agent knowledge.

## Notable Quotes

- "Similarity in vector space is not the same as actual relationships." (08:26)
- "Don't read more. Remember better." (slide, 03:32)
- "Claude can write Cypher better than I can." (11:38)
- "The window reset; the graph didn't." (slide, 12:32)

## Transcript Corrections

- 00:40, 01:04, 02:03, 02:26, 04:56, 17:00 "Crab D", "Krabdi", "crab D" → "Crabd" (slide "This is Crabd."; other slides call the mascot "Clawd").
- 00:26, 01:20, 02:49 "open claw" → "OpenClaw" (VOCABULARY.md, wiki page).
- 02:49 "solved at MD" → "SOUL.md" (slide).
- 05:23 "just Bennet as an Arvix paper" → "just [?] as an [arXiv] paper" (arXiv: VOCABULARY.md and context; "Bennet" unclear).
- 05:49 "Goose" → "goose" (wiki spelling on [[Agentic AI Foundation]]; the slide writes "Goose").
- 08:04 "PGVector" → "pgvector" (cockpit screen "store: pgvector").
- 12:32 "Cogney", 15:30 "Cogny" → "Cognee" (cockpit screen "Cognee + Neo4j").
- 13:24 "Grab Rack cockpit" → "CrabRAG Cockpit" (screen).
- 13:24 "WRN exposed end-of-life soft" → "WAN-exposed end-of-life software" (screen).
- 13:46 "Tinkster Lands", 14:41 "Tinksterlin" → "tingsterland" (screen).
- 15:30 "Matrix server" → "Matrix Synapse" server (answer card).
- 16:02 "expects pfSense rule" → "inspect pfSense rules". Inference: the vector answer on screen says further inspection of the pfSense setup is needed.
- 18:10 "Graph RAG the Definitive Guide" → "GraphRAG: The Definitive Guide" (slide).
- 18:54 "Graph Academy" → "GraphAcademy" (description).

## Open Questions

- The demo is not an eval: two questions shown out of five, one run each, the vendor's own build, and no word on how the vector agent's chunks were made beyond "structured-fact dump" documents. [[Braintrust]]'s small eval found vector-only search tied agentic search on accuracy for code ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]), and GraphRAG-Bench found GraphRAG "frequently underperforms vanilla RAG on many real-world tasks" ([[2026-11-30 Ontology Engineering Research]]). Graph vs vector stays open; see [[Graph RAG#Open Questions]].
- Graph vs more tokens: Chin says data beyond the 1M window needs graph memory; the wiki's files-are-enough evidence ([[Letta]] on LoCoMo) and Lance Martin's "let the model structure and maintain its own memory" in files point the other way ([[Memory Engineering]]). His comparison is graph against vector, not graph against an agent with grep over the same markdown files.
- Which answer was expected for exposed ports? He says at 15:30 that a Matrix server and HAProxy are exposed and the answer card shows Matrix Synapse and HAProxy, but the live graph answer named HAProxy and OpenVPN, which he called "the two we expected" (16:02).
- The EOL card expects a triple-EOL stack (Debian 8, PHP 5.6, WordPress 5.4); the live graph answer found only the OS. The graph agent's answer was more precise than the vector agent's, but not complete against its own card.
- Token numbers: 100k per round (speech) and 5M per day (slide) for his agents; no workload, model or price given.
- Which "graph for skills" arXiv paper by a Neo4j author (05:23)? Not named in the talk or description.
- How the graph was extracted (Cognee's pipeline, schema, deduplication) and what it cost to build and keep current is not shown.
