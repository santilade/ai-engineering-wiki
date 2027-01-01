---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-07-02.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-09-08.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]", "[[raw/retrieval/ai-engineer/2026-09-23-building-the-document-context-layer-for-ai-agents-jerry-liu]]", "[[raw/evals/ai-engineer/2026-10-05-agentic-search-vs-vector-search-for-coding-agents-we-ran-the]]", "[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/llm-wiki-pattern-notes]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina]]", "[[raw/retrieval/ai-engineer/2026-10-11-rag-needs-a-map-using-graphrag-to-retrieve-connected-context]]", "[[raw/retrieval/ai-engineer/2026-10-11-vector-isnt-enough-hybrid-search-retrieval-jeff-vestal-james]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[Retrieval Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Document Parsing]]", "[[AI21 Labs]]", "[[LlamaIndex]]", "[[2026-09-16 Stop Chunking Like It's 2022]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[2026-10-14 Your Fridge Is a Valid Payment Device]]", "[[2026-10-11 RAG Needs a Map GraphRAG]]", "[[2026-10-11 Vector Isn't Enough Hybrid Search]]", "[[2026-06-28 Structuring the Unstructured]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[Docling]]"]
supersedes: []
superseded_by: []
tags: [retrieval, chunking, rag]
aliases: [Chunking Strategies, Document Chunking, Chunk Size, Fixed-Size Chunking, Sliding-Window Chunking, Multi-Scale Indexing, Multiscale Indexing, Contextual Retrieval]
---

Chunking splits documents into the units a retriever indexes and returns: the step between [[Document Parsing]] and embedding or keyword indexing in classic [[Retrieval-Augmented Generation]] ([[2026-09-23 Building the Document Context Layer for AI Agents]]). The line's dispute is whether the choice still matters once agents search for themselves: Jerry Liu says "chunking is dead", Yuval Belfer ([[AI21 Labs]]) measures a large recall cost from any single fixed chunk size ([[2026-09-16 Stop Chunking Like It's 2022]]).

## Explanation

### The trade-off

- Fixed chunking is "lossy compression": big chunks keep context but lose detail (and, Belfer says, get less meaningful embeddings); small chunks keep detail but lose context ([[2026-09-16 Stop Chunking Like It's 2022]]).
- The usual default: "someone picked 512" tokens with 10–20% overlap on day one and nobody revisits it; retrieval tuning (top-k, hybrid search) gets the attention because it is easy to optimize against real queries ([[2026-09-16 Stop Chunking Like It's 2022]]).
- The best size depends on the query, not only the corpus. In AI21's Seinfeld dataset, a one-line answer ranks 1st with 100-token chunks and below 50th with 500-token chunks, while an answer spread across a scene ranks 38th at 100 tokens and 1st at 500 ([[2026-09-16 Stop Chunking Like It's 2022]]).
- The information problem: at indexing you control chunk size but do not know the queries; at query time you know the query but the size is locked ([[2026-09-16 Stop Chunking Like It's 2022]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-07-02.jpg]]

### The cost of a fixed size

- AI21's oracle experiment (vendor-run): the same corpora indexed at 50 to 2,000 tokens, with a per-query oracle choosing the best size. On QMSum the oracle's recall@1 is about 77% against about 49–59% for the fixed sizes (read from the chart); fixed-size curves cross on several datasets, so no size dominates. Belfer puts the gap at "20 to 40%" ([[2026-09-16 Stop Chunking Like It's 2022]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-09-08.jpg]]

- Chunks that cut off context also hurt agents: in [[Braintrust]]'s coding eval, vector-search chunks "often miss things like imports or tool calls or the calling code above it", so the agent searched again and again and cost about 3x more than grep and whole-file reads; the chunking scheme was not stated ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]).
- Chunking is part of the retriever's configuration: for BM25, results depend on "parser / chunks / fields / k1 / b / top-k" ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]).

### Approaches

- **Fixed-size sliding window**: one size, optional overlap; the baseline every source above measures against ([[2026-09-16 Stop Chunking Like It's 2022]]).
- **Chunk enrichment**: Anthropic's Contextual Retrieval enriches every chunk; other methods improve each chunk's latent representation. Belfer notes these keep a fixed chunk size ([[2026-09-16 Stop Chunking Like It's 2022]]).
- **Multi-scale indexing** (AI21): index the same corpus at several sizes in separate indices (no learned chunking, no LLM enrichment, no retraining), query all of them, map each hit to its whole document so the rankings are comparable, and fuse them with reciprocal rank fusion. Vendor-run results: matches or beats the best fixed size on QMSum, NarrativeQA, FinanceBench and Seinfeld, by about 2–10 points of correct-document recall on the slide tables (Inference from the tables), for 2–5x the chunks to embed and store and parallel queries at retrieval ([[2026-09-16 Stop Chunking Like It's 2022]]). See [[Hybrid Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-stop-chunking-like-its-2022-yuval-belfer-ai21-labs/00-11-04.jpg]]

- **Return the whole document**: retrieve by chunk, hand over the document, which Belfer calls "pretty popular these days" as context windows grow ([[2026-09-16 Stop Chunking Like It's 2022]]). Agentic search does the same by hand: grep locates, the agent reads the whole file ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). See [[Long Context]].
- **Let the agent expand context**: Jerry Liu ([[LlamaIndex]]): "There is no point overthinking your chunk size if the agent can dynamically expand context around a file" (January 2026 post, shown on Belfer's slide) ([[2026-09-16 Stop Chunking Like It's 2022]]). His own talk describes 2023 "naive RAG" as chunk, embed, store in a vector database and retrieve top-k, with "all the steps fixed", and moves retrieval complexity into the agent ([[2026-09-23 Building the Document Context Layer for AI Agents]]).
- **Compile instead of chunk**: the [[LLM Wiki]] pattern contrasts raw-chunk RAG, which re-derives answers from chunks at every query, with pages compiled once ([[2026-11-28 LLM Wiki Pattern]]).
- **A separate representation for the embedding model** (Adit Abraham, [[Reducto]], World's Fair 2026): embedding models struggle to match a natural question ("how did revenue change over time") to a table chunk that is mostly HTML tags and numbers, so index a natural-language rendering of the table and hand the HTML to the LLM for reasoning; he calls it "very little effort" for "the best of both worlds" (vendor talk, no numbers) ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- **Reconstructable section chunks** (In The Pocket, payment rulebooks, 2026): paragraphs packed to about 2,000 characters with no overlap, tables never split, and a regex-detected section path plus `chunk_index / total_chunks` on each chunk, so a section or a whole rulebook is rebuilt exactly by concatenating its chunks in order; the agent fetches that wider context with a tool instead of relying on overlap ([[2026-10-14 Your Fridge Is a Valid Payment Device]]).
- **Platform defaults** (Elastic, 2026): `semantic_text` chunks on sentence boundaries into 250-token chunks with one sentence of overlap, configurable to word, paragraph or page; Jina models support late chunking over long context windows. Elastic sees no need for "exotic semantic chunking" beyond this plus hybrid search ([[2026-10-11 Vector Isn't Enough Hybrid Search]]).
- **No chunks at all** (Docling chunkless RAG, Red Hat, 2026): keep the parsed document tree, summarize each section once, and let an agent navigate the outline; Docling also ships a hybrid chunker for the conventional path ([[2026-06-28 Structuring the Unstructured]]).

## Related Ideas

- [[Retrieval Engineering]]: hub; chunking is part of its indexing layer.
- [[Document Parsing]]: chunks are cut from parsed output, so parse errors and lost structure carry into them.
- [[Hybrid Search]]: reciprocal rank fusion, used by multi-scale indexing to merge rankings across chunk sizes.
- [[Agentic Search]]: the "chunking is dead" argument rests on agents that read files instead of chunks.
- See also: [[Docling]].

## Open Questions

- Is chunking dead? Jerry Liu says the agent can expand context around a file, so chunk size need not be tuned ([[2026-09-16 Stop Chunking Like It's 2022]]; [[2026-09-23 Building the Document Context Layer for AI Agents]]); Belfer says agentic search is not enough with lots of data and varied queries, costs a lot at scale, and that a fixed size costs 20–40% recall ([[2026-09-16 Stop Chunking Like It's 2022]]). Belfer's numbers are one-shot retrieval recall, not agent task success, so the two claims are not yet measured on the same setup.
- LlamaIndex still chunks: George He's pipeline chunks and embeds at export, and treats page renderings as units too (a screenshot per page) ([[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]), while Jerry Liu's post called chunking dead. Inference: the chunks act as entry points that the agent expands with grep and read, which fits both claims.
- How much does multi-scale indexing gain? The speaker's 20–40% matches his oracle gap; his own result tables show about 2–10 points over the best fixed size, and a loss at Seinfeld recall@1 (Inference from the slides) ([[2026-09-16 Stop Chunking Like It's 2022]]). No independent replication is in the wiki.
- Which sizes, how many, and which fusion? AI21's choice of 50–2,000 tokens "was pretty arbitrary", and RRF was only the best of the methods they tried ([[2026-09-16 Stop Chunking Like It's 2022]]).
- Code chunking: Braintrust did not state its chunking scheme, so its result says little about whether better chunks (for example function-level ones) would have closed the gap with agentic search ([[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]). Inference.
- Semantic, structure-aware or late chunking: no source in the wiki covers them yet.
  - Partly answered (2027-01-01): late and semantic chunking are mentioned but not measured: Elastic notes that Jina models support late chunking and sees no need for "exotic semantic chunking" beyond sentence-boundary chunks plus hybrid search ([[2026-10-11 Vector Isn't Enough Hybrid Search]]). Structure-aware chunking is still uncovered.
- What goes into a chunk? Reducto embeds a prose rendering of tables rather than the parsed HTML ([[2026-09-23 From Ingestion to Agents Document Intelligence]]); no source in the wiki measures the retrieval gain. The same talk's file-based architecture drops chunk, embed and retrieve ("context lost at boundaries", "wrong chunks, missing surround") for an agent reading whole files, which sides with Liu's "chunking is dead" for agents.
- Overlap or none? The rulebook assistant drops overlap so sections rebuild exactly ([[2026-10-14 Your Fridge Is a Valid Payment Device]]); Soal Labs uses 10% overlap on 4,000-character chunks ([[2026-12-03 From Filesystems to Databases]]). Neither compares the two.
- Elastic's default keeps a one-sentence overlap ([[2026-10-11 Vector Isn't Enough Hybrid Search]]), a third data point for the overlap question above; none of the three sources measures it.
