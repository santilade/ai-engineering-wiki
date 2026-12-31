---
title: "Grep or Embeddings? Agentic Search Over Company Documents — George He, LlamaIndex"
url: https://www.youtube.com/watch?v=X4w2Pkz5tDY
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-07
captured: 2026-12-30
duration: 23:21
language: en
transcript_source: auto-captions
frames: 19
frames_dir: raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo
marks: 0
line: retrieval
generator: video2raw
---

## Description

> Grep works great on a codebase. Try it on millions of PDFs, slides and scanned schematics.
>
> George He, head of engineering at LlamaIndex, explains when agents need pre-indexed search and when plain file traversal is enough. Claude Code skipped embeddings because code is small, text-based, local and full of breadcrumbs. Company data is huge, messy, multimodal and permissioned. He shows how to give an agent a harness of tools so it can choose: hybrid retrieval as a compass, then listing, metadata filtering, grep and reading to dig in, plus parsed text and page screenshots for complex documents. He covers parsing with LlamaParse and the open-source LiteParse, permissions and freshness in production, and the ingest-parse-index pipeline. Then he demos an agent building a cash-flow table from 135 Alphabet financial filings, grounded in the source files.
>
> In this talk:
> • Why Claude Code's grep approach works for code but breaks on company documents
> • Hybrid search as a compass, then grep and read to ground the answer
> • Parsing complex PDFs, tables and schematics, with page screenshots
> • Production concerns: multi-tenancy, permissions and data freshness
>
> SPEAKER
> George He, Head of Engineering, LlamaIndex
> LinkedIn: https://www.linkedin.com/in/georgehe4/
> GitHub: https://github.com/georgehe4
>
> LINKS
> LiteParse (GitHub): https://github.com/run-llama/liteparse
> LlamaParse docs: https://developers.llamaindex.ai/llamaparse/
> LlamaIndex: https://www.llamaindex.ai
> LlamaIndex on X: https://x.com/llama_index
>
> CHAPTERS
> 0:00 Intro
> 1:12 When do agents need vector search?
> 2:17 Why Claude Code skipped embeddings
> 3:27 What makes code easy
> 3:57 Company documents are different
> 5:17 It depends on scale
> 6:32 Bigger context isn't free
> 7:12 Sub-agents get expensive
> 8:22 Let the agent choose
> 8:57 Five tools for document search
> 10:52 Tool 1: hybrid search
> 11:57 Tools 2–4: list, filter, grep
> 12:42 Tool 5: reading complex documents
> 13:27 LlamaParse and LiteParse
> 14:22 Measuring parse quality
> 15:17 Permissions and freshness
> 15:57 Ingest, parse, index
> 16:42 Storage and metadata filtering
> 17:47 Demo: Alphabet financial filings
> 20:07 Demo: grep and read remote files
> 20:47 Demo: building a cash-flow table
> 22:52 Takeaway
>
> Recorded at the AI Engineer World's Fair 2026 in San Francisco.
> Subscribe for more talks from the engineers building with AI.
>
> AI Engineer: https://ai.engineer
> YouTube: https://www.youtube.com/@aiDotEngineer
> X: https://x.com/aiDotEngineer
> LinkedIn: https://www.linkedin.com/company/aidotengineer/
>
> #RAG #DocumentAI #AIEngineer
>
> ---
>
> Join us at AI Engineer Europe, February 17–19, 2027 at ExCeL London.
> Get tickets → https://ai.engineer/europe/2027
>
> Read the transcript on the official AI Engineer talk page:
> https://ai.engineer/talks/X4w2Pkz5tDY-grep-embeddings-agentic-search-over-company
>
> ---

## Chapters

- 00:00 Intro
- 01:12 When do agents need vector search?
- 02:17 Why Claude Code skipped embeddings
- 03:27 What makes code easy
- 03:57 Company documents are different
- 05:17 It depends on scale
- 06:32 Bigger context isn't free
- 07:12 Sub-agents get expensive
- 08:22 Let the agent choose
- 08:57 Five tools for document search
- 10:52 Tool 1: hybrid search
- 11:57 Tools 2–4: list, filter, grep
- 12:42 Tool 5: reading complex documents
- 13:27 LlamaParse and LiteParse
- 14:22 Measuring parse quality
- 15:17 Permissions and freshness
- 15:57 Ingest, parse, index
- 16:42 Storage and metadata filtering
- 17:47 Demo: Alphabet financial filings
- 20:07 Demo: grep and read remote files
- 20:47 Demo: building a cash-flow table
- 22:52 Takeaway

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Intro

**[00:01](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1s)** [music] We're going to get going. Nice to meet you everyone.

**[00:14](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=14s)** Uh my name is George. Uh today uh we'll be going over a talk on search document search and uh how we get better results here at Llama Index.

**[00:24](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=24s)** Um my name is George. I'm the head of engineering here at Llama Index. We are a series A startup. We focus quite a bit on document parsing, orchestration and uh knowledge management. Um today the topic of the talk will center around how we've helped enterprise customers scale up search GP and generally manage context using aentic orchestration and just general infrastructure tooling.

**[00:51](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=51s)** Uh the plan today is going to be going through a discussion or a debate around uh how to best orchestrate and perform document search uh how to get the best results and we'll iterate through their uh technical challenges that we've seen all the way to a live demo at the end if we do have time.

### 01:12 When do agents need vector search?

**[01:11](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=71s)** All

**[01:12](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=72s)** right. So to get started um the question that I like to pose to everyone is when and why specifically do agents need vector context in some discussions or just context period. Um and the major takeaway here is over the last few years models have gotten much better at orchestration and instruction following. They're able to traverse local file systems. They're able to work with skills MCPS in order to retrieve information in ways that are better than before.

**[01:41](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=101s)** But you still have your local search and your local context problems, right? Um in order to manage large corpuses, in order to manage complex documents, easiest way is still to manage it locally. Um and so there are kind of two evolving approaches to orchestration uh between GP or what I like to call kind of local file search and file execution or embeddings or pre-indexing pre- retrieval.

**[02:06](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=126s)** Um we'll kind of talk through what the different approaches offer and when you might prefer one over the other or when it's appropriate to do a hybrid of both.

**[02:15](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=135s)** Uh to get started

### 02:17 Why Claude Code skipped embeddings

**[02:17](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=137s)** in understanding where this problem kind of popped up in industry u when cloud code launched uh you know there was a lot of discussion around the internal mechanics of how cloud code works. It's actually a really interesting problem to think about how you're going to traverse and manage your local file system if you're going to go through coding right as a solution or a problem. Um, and Anthropic's taken the approach of using your local file system prep read using glob management basically to manage your local file system and it's perfect for your local execution needs because code is easy to manage locally.

**[02:52](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=172s)** It's concise and it's already in text format. But you'll also notice that um this tweet by Boris uh cloud code creator kind of highlights that uh cloud code experimented with a vector database didn't end up choosing it and the reasons aren't just for performance reasons but because of practical scaling and maintenance reasons. It's hard to keep a pre-indexed vectorized index in sync especially as code keeps on updating.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-03-20.jpg]]

**[03:20](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=200s)** And so specifically the solution that cloud code took which was no pre-indexing, no rag, no vector search,

### 03:27 What makes code easy

**[03:27](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=207s)** uh works really well but only because of a few characteristics of code. Um they did not care about pre-indexing information because the code in your repo is usually small. It's usually semistructured. Usually your code leaves breadcrumbs for what else is being imported, what else is being tested. Um and it leaves a natural hierarchy for how an agent might move about your file system. Um and the largest part there is code is already on disk and local uh especially if your agent has context.

**[03:54](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=234s)** So why complicate it with a pre pre- retrieval system?

### 03:57 Company documents are different

**[03:59](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=239s)** And the reality is when you switch over to larger company data sets uh where you have images, you have PDFs, you have powerpoints mixed in uh it's harder because there's not really a folder to grip. Uh you can't really grip the folders across a company data set because it's not organized like code, right? You have to think about how much effort has been put into curating the code that you write, right? It must be syntactically sound. It must have proper references.

**[04:25](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=265s)** And then you see your company database or you know whatever is in your data lake. Um and you realize it's really hard to keep things in sync, right? The scale is at a completely different level. Uh you care quite a bit more about security. Uh who can access what information. Uh the format is not standardized. you might have really complex PDFs, schematics, manufacturing diagrams mixed in and the scale just makes it so that you can't run this locally anymore. So, how do how do you keep a system in sync?

**[04:52](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=292s)** Right? The industry has gone through many different solutions.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-04-54.jpg]]

**[04:54](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=294s)** Um, you can use MCP server, you can try to manage this using Anthropics CloudMD. So, you in addition to having just this blob of a data source available somewhere, you keep track and let your agent know, hey, you can traverse the data this way, right? So MCP skills, claude, claude, uh agent files, instruction files, these are all options for keeping track

### 05:17 It depends on scale

**[05:17](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=317s)** of some type of hierarchy. But the major takeaway here is

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-05-20.jpg]]

**[05:20](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=320s)** actually it really comes down to the scale of the data that you have and how much curation effort you're going to put in in order to maintain that retrieval system or that data management system. That makes sense, right? People are talking about context engineering, about harness, you know, making a harness, but at the end of the day, it's all about keeping the right primitives in place. Um but in order to do that you have to understand what's the scale that you're dealing with right so if you have 100 to you know 100 or you know 100 to a thousand files uh it may be appropriate to just keep down to local file search because your agent can manage this in context.

**[05:54](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=354s)** It won't burn too many tokens just iterating through files or managing the literal file names as it traverses. Um but as you scale out right to thousands or millions of files that's not possible. You don't want to burn those tokens. uh you don't want to read the files every single time. You want to have some needle in the haststack sense of roughly where you're looking for at least if it's not the needle in the haststack. It's a rough compass on the direction you should be going, right? Um and so we'll talk a bit about kind of what the right approach is uh between hybrid based search, semantic based search as well as uh your old school file traversal here.

**[06:29](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=389s)** Uh the other reason for why you might care about this

### 06:32 Bigger context isn't free

**[06:32](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=392s)** is obviously as each model increases in its memory capabilities, right? We got 1 million token context length now. Uh before it used to be 200k, before that 100k and even smaller before that. Um the important thing to think about here is actually as the model capabilities increase what you're willing to pay as you're going through this process, right? Do you want to shove those tokens through the model's ingestion pipeline? Do you want to uh send binary data over to your model for it to try to render in maybe its own engine and then extract data out of uh for your search?

**[07:04](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=424s)** um it just becomes extremely

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-06.jpg]]

**[07:06](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=426s)** expensive, right? In order to use your model context for ingestion and search. Um and you know there have been solutions

### 07:12 Sub-agents get expensive

**[07:12](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=432s)** around how you can use sub agents right have one larger agent issue subcomands so that a smaller agent can deal with the memory context the memory bloat and just give a response back. Um but the issue there is because each sub aent needs full context because sub aents uh even though they might use cheaper or simpler models uh if you've noticed in cloud code sometimes your you know main session may issue commands to weaker model uh sub sessions in order to execute the jobs.

**[07:40](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=460s)** um the environments are actually rather tokenheavy and latencyheavy, right? So in order to speed up your process and make sure that you're not burning tokens unnecessarily reprocessing documents each time, uh you may actually think about building out a pre-indexing system. Um and so we'll kind of

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-07-58.jpg]]

**[07:58](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=478s)** talk about that here. Um in kind of building out a harness and letting it agent choose what's going on, right? So uh specifically we don't really want our system or any system that can scale out to be manually deciding uh should I use a hybrid rag approach or should I just individually search through files and the cleanest

### 08:22 Let the agent choose

**[08:22](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=502s)** way that we found that in this era of engineering is uh managing that with a harness. So give your agent the tools needed to either search through specific files using your old school GP, your old school cat, file name filtering or metadata filtering in addition to semantic filtering. Um, and that way you can get kind of the best of both worlds going through traversal. uh so you can get the rough direction of which files you want to search and use semantic search to down scope your files and then using your agent's built-in file traversal capabilities to dig into the meat of the details so that you can actually ground your answers

### 08:57 Five tools for document search

**[08:57](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=537s)** instead of hallucinating them.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-09-00.jpg]]

**[09:01](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=541s)** So the five tools that we'll talk through today um in enabling kind of document search or uh complex document search uh as you might see in like insurance, finance, healthcare industries, right? Where you just have a ton of unatategorized or semilablled data is what are the tools that we're going to use? Right? So the question first is where am I even going to look? What's the compass direction we're going to go? Um and then you have three tools that are going to be there and you know you have a lot more of these in your local file system to figure out what actually is in this subset or this subcorpus of documents that we've identified with our compass direction.

**[09:37](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=577s)** Right? So listing files, traversing files by metadata, uh gpping specific files to see if there are multiple keywords available that make a specific document more desirable. These are all things that you could run in a pre-indexing pipeline or a live pipeline. Um, and the last one is kind of, you know, what does the document actually say? And specifically for multimmodal documents, you need a way to pre-render the documents. And this is one kind of unique approach uh to multi-page or long schematics, which is in your pre-indexing process, one of the most important parts is to chunk or break your document down into digestible portions, right?

**[10:13](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=613s)** But that applies to not just the textual side, but also the rendering side. uh because one of the hardest parts of free form document rendering is you actually have to rasterize or render the document into a human compatible view. Uh these use cases are usually where you have an actual person that would have done this uh instead of AI, right? So these schematics, these PDFs, these PowerPoints, they're not really built for pure machine consumption. Um so giving the agent a pre-built screenshot index to search through is also very useful as you're performing rag.

**[10:46](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=646s)** All right. So, we'll take

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-10-48.jpg]]

**[10:48](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=648s)** a look at some of the details of the tool itself. Um,

### 10:52 Tool 1: hybrid search

**[10:52](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=652s)** so in terms of retrieval itself, right, which is the compass direction. There are tons of approaches you can take here. There's graph rag, there's traditional rag, there's kind of your old school keyword- based BM25 search. Um, we we usually recommend a hybrid for enterprise use cases. And that's just mostly because uh keyword-based search has its place for developers. Keyword based search also has its place for AI agents that are looking for specific pre-indexed words in a corpus, right?

**[11:17](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=677s)** Um at the same time, semantic meaning and similarity is really important. Uh combining the two through a hybrid based search usually gives to much gives you much better results. Um you can see in various benchmarking data sets that you know just raw keyword or vector will get you to a baseline. But when you put in a fusion, you know, you combine and weight uh keyword as well as vector search, you get better results uh because you aren't blinded by, you know, specifics of your search uh method.

**[11:43](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=703s)** And re-ranking the final results, you know, you might take the top 100, re-rank them using an LLM or some other deeper process uh ultimately gets you much better retrieval results. U but that's just one part of the pipeline, right? That's the document search. Uh we care about results.

### 11:57 Tools 2–4: list, filter, grep

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-11-58.jpg]]

**[11:58](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=718s)** Um and so tools two through four we'll talk through and kind of show later which is um once you have the compass direction of what are the what is the general group of files that might matter right what's the metadata that might associate most closely with your query uh because your agent at the start might not know all the metadata or the extracted content of your system um it can then traverse through the file hierarchy uh search for similar files inside of your corpus that weren't even returned in that initial search in order to expand out and then further narrow down its results.

**[12:28](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=748s)** Um, so giving your agent the primitives of listing out the files GP and read that you have locally is really important in a shared and distributed file system, especially if it's one that you don't want to download onto your agents context every single time, which can get

### 12:42 Tool 5: reading complex documents

**[12:42](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=762s)** expensive.

**[12:45](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=765s)** And um, diving a bit deeper into the content itself, right? Um this is where uh complex documents like you know stuff with charts, stuff that's scanned in, stuff that has uh you know schematics for example kind of breaks apart for your traditional document indexing and chunking workflow because it is not a human read line of text right it's a separate representation. Um and so thinking about how you do your pre-indexing flow and parsing flow uh so that you don't have to reread the documents every single time using your agent is also important.

**[13:17](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=797s)** you don't want to burn those uh you know binary encoded tokens every single time you want to read a new document. So we usually recommend pre-indexing uh or pre-parssing your

### 13:27 LlamaParse and LiteParse

**[13:27](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=807s)** documents using uh structured parsing flow. Um we have a product called Llama parse. We've also open sourced a tool called light parse which handles structural content extraction. So this is like if you have tables, charts or segmented uh information, you want to encode that as either markdown or just something that your agent really can understand the spatial reasoning of. uh because when you have multimmodal data uh spatial reasoning is important. Last one there is of course uh in your pre-parssing flow you usually want to generate those screenshots as you actually render the page right.

**[13:57](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=837s)** So whatever you're doing for pre-parssing you probably also want to store and persist screenshots as they're being generated from document rendering. Uh it's not always clear if something is text or is you know got metadata associated with it. You probably want to combine the two together.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-14-12.jpg]]

**[14:13](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=853s)** Um and so parsing is an important part but it's not the only part of a pipeline. Uh we usually you know advocate for people to think about how you can distribute parsing

### 14:22 Measuring parse quality

**[14:22](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=862s)** um and think about scaling out to improve your parsing pipeline right um there are some metrics that I would advocate for people to think about you know if they're relevant to your pipeline and uh kind of how you can optimize or uh improve your pipeline for each of those dimensions. So if you dump your data into a traditional OCR pipeline like Textract uh or you use a OCR engine like Tesseract um does it actually capture the tables the table representation?

**[14:49](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=889s)** How faithful is it to act the actual content layout? Right? Because if you get those wrong your LLM on its semantic reading side later down the line is going to pay for it. Uh it might be fine at the start but if your LM doesn't understand the location and spatial reasoning it falls apart um at some point.

**[15:08](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=908s)** All right, so before we get to the demo, uh there are just a few caveats to think about with building out an actual production pipeline, right? Which is when you have actual customers that care about using it and

### 15:17 Permissions and freshness

**[15:17](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=917s)** scaling it out. There are a few things that will always be brought up. Um there's like multi-tenency, you know, can one person see another person's data? How does permissioning metadata get pulled in? Right? if I'm using Google Drive or if I'm using SharePoint, how do I pull in and yank that permission metadata without causing the whole system to grind to a halt or without reindexing and repparssing the pipelines each time? Um, and that's related to the last one which is freshness, right? This is kind of why Anthropic, a lot of other companies have kind of given up on trying to pre-index data uh because data freshness is really hard to achieve if your datas are complex, your data is complex, and you also have metadata that needs to be up to date.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-15-56.jpg]]

**[15:56](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=956s)** All right. So, uh

### 15:57 Ingest, parse, index

**[15:57](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=957s)** in order to break it down more easily, um we like to think about the synchronization process as three steps, right? One is pure ingestion. You know, can we get all your documents into a synchronized system? Uh the second step is going to be parsing, which is how do we actually convert your document to a standardized format. Uh for our use cases today, we'll talk through converting all documents into a markdown or a text format. But there are also other formats you can use if you only care about multimodal representations. Um and last stage is obviously uh rebungging that data and then exporting it into a pre-index state um in order to make it available for all of the tools and steps that we talked about before.

**[16:39](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=999s)** All right. So uh I'm going to skip through this

### 16:42 Storage and metadata filtering

**[16:42](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1002s)** uh for the sake of time.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-16-44.jpg]]

**[16:44](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1004s)** Um, one major thing that we want to highlight here is, you know, storing your data is actually quite important. Um, in order to distribute your data out, you usually want some type of layered storage system. Um, a lot of vector storage, uh, services store everything on memory. Um, usually you're playing with some trade-off of do I want it on disk and then loaded into a faster memory store or do I want everything just in the memory store. Um, for us, you know, we've dealt with this problem at the multi-tenant level to, you know, millions, tens of millions of documents.

**[17:12](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1032s)** Our recommendation here is to try to persist your data onto disk and then have a shielded memory layer in order to retrieve the data more efficiently. Uh for our use cases today, we'll be looking at turbopuffer.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-24.jpg]]

**[17:24](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1044s)** Um and turbopuffer as well as most vector stores will also handle uh permissioning, right? So what's the metadata that you have? How do you pull the data in? Uh is actually quite an important part of your system success because when you have too many documents, you need to filter by metadata. Um, so we push that into the vector storage layer. You know, as the data is being ingested, let's just make sure we tag that into the vector stores.

### 17:47 Demo: Alphabet financial filings

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-17-48.jpg]]

**[17:47](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1067s)** All right.

**[17:48](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1068s)** So, uh, we're going to jump through a demo. Um, and for the demo today, the the process to think about is, you know, how

**[17:56](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1076s)** is the agent going to use the subcomponents in order to actually give you a response that's grounded that actually can traverse multiple documents and actually gets you gets you a result that you're pretty happy with. Um, all right. So, we'll go through there here. Uh, let's see.

**[18:21](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1101s)** All right. So, in this demo, um, we will have a pre-index set of documents um that is available from a data source that we've defined ahead of time. This is going to be 135 files uh that are derived from Alphabet's financial reports, right? So, we have all these

**[18:40](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1120s)** uh htm files, they're mixed in with raw PDF files and if you actually look at them, uh we've pulled in

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-18-48.jpg]]

**[18:48](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1128s)** the metadata for where this information can be found. So if you have file metadata available along with uh you know later

**[18:56](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1136s)** on you can tag this with uh the year that it came from or the specific company it came from that gives your agents the capabilities to filter down uh the data. Um and what we'll see here is

**[19:06](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1146s)** uh in your hybrid retrieval flow right uh you'll have the option of if you want to be more keyword based or more semantic based

**[19:14](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1154s)** in your retrieval flow. Um let's just do a even balance for now and we're going to search for uh just any cash flow statements and we'll talk through kind of the tools that your agent would want to use along this process. Right? So um what you've

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-19-28.jpg]]

**[19:28](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1168s)** seen here on the right is the set of chunks that are returned from our query as well as page screenshots that correspond to uh what is essentially

**[19:38](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1178s)** uh the page that it came from. Right? So these two together gives your agents the capability to uh filter down to a specific chunk and request context around that specific chunk in a much cleaner way than before. Um you then might want to think about how you would GP for a specific uh piece of text in the file, right? So what happens if you have a reax pattern that you're looking for uh you know now you're looking specifically for cash flow um and you can find that easily.

### 20:07 Demo: grep and read remote files

**[20:07](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1207s)** uh in order to find that in a specific file, all you need to do is issue a GP command and then read from that specific command kind of what that offset is and then uh kind of what the max length is that you want. So, uh this is a different file. So, I'll just give an example. You know, if we offset 500 characters and pull in the next thousand, we'll end up with this text being

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-20-26.jpg]]

**[20:26](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1226s)** available, right? So, with these two tools, this suite of tools together, your agent doesn't really need the files on a local file state anymore. um you can interact with what is effectively a remote file storage without needing to spin up or download all the data that would need to be streamed to your system. Um and that uh gives the agent

**[20:44](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1244s)** a much more capable uh set of capabilities

### 20:47 Demo: building a cash-flow table

**[20:47](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1247s)** without actually downloading all the information and burning the tokens. So we will uh go to a chat example and I'm going to pull it up here. So uh give me the cash flow from as a table from 2021 to 2025 income as a table.

**[21:14](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1274s)** All right. So give me a second here. Run this again. Give it a few seconds. Uh, while that's running, I'm going to show you guys the end results. Uh, let's go to the chat. So, this is going to be in the chat flow timeline. Um, let's see. Still thinking there. So, as the as an agent is running over the over the process of, you know, retrieving your answers from the corpus, it's going to look through uh your corpus by issuing search commands, right?

**[21:50](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1310s)** And as it's issuing the search commands, you want your agent to be able to review

**[21:54](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1314s)** the screenshots, review the context, and then determine what is actually relevant for its search in a much more holistic way, right? So you get to think through the process, you get to read specific files, you get to search through files again and rescope your queries.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-22-10.jpg]]

**[22:10](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1330s)** And in the end, that gives you a much cleaner result, right? So uh in this agent response uh you can see the cash flow summary uh by you know and you can see that it's been pulled in from multiple files as part of its thinking process. So when we do go into the traversal flow um you can usually find and ground your answers in uh in a specific file and that gives you much more confidence that your agents found the right component or the right chunk.

**[22:38](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1358s)** Um, you know, that's what we're looking for at the end of the day for agent-based retrieval.

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-22-44.jpg]]

**[22:44](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1364s)** All right, so we're going to jump back here. We'll take a look at uh that session once it finishes streaming. Uh, but you know, the

![[raw/assets/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo/00-22-50.jpg]]

**[22:50](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1370s)** idea here and the takeaway is that,

### 22:52 Takeaway

**[22:52](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1372s)** you know, search helps you find information and the harness gives you the results that you can trust. So, okay, if you're interested, um, feel free to, uh, visit the QR code here. Thank you.

**[23:19](https://www.youtube.com/watch?v=X4w2Pkz5tDY&t=1399s)** >> [music]
