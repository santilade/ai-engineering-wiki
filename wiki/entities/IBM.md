---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-49-28.jpg]]", "[[raw/retrieval/ai-engineer/2026-06-28-structuring-the-unstructured-cedric-clyburn-red-hat]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[Tejas Kumar]]", "[[Harness Engineering]]", "[[Retrieval-Augmented Generation]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Orchestration Engineering]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[LLM-as-Judge]]", "[[Document Parsing]]", "[[Ollama]]", "[[2026-06-28 Structuring the Unstructured]]", "[[Docling]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]", "[[OpenRAG]]"]
supersedes: []
superseded_by: []
tags: [software-factories, companies, evals, retrieval]
aliases: [IBM Research]
---

IBM is the employer of [[Tejas Kumar]], who describes its AI lab as one that trains frontier models (he mentions Watson models) and builds harnesses ([[2026-05-17 Harnesses in AI a Deep Dive]]).

## Details

- OpenRAG: an open-source project IBM deploys in large enterprises for RAG over internal data such as Teams calls, PDFs and invoices in data-sensitive areas. Kumar says it "has a hell of a harness that provides enterprise-level security" for questions over siloed data ([[2026-05-17 Harnesses in AI a Deep Dive]]).
- The slide describes it as "IBM's open-source RAG distribution, powered by OpenSearch, Langflow, and Docling", headed "From Documents to Agentic Search in Minutes", under the langflow-ai GitHub org ([[2026-05-17 Harnesses in AI a Deep Dive]]). See [[Retrieval-Augmented Generation]].

![[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-18-24.jpg]]
- Bob: IBM's coding agent; Granite: models IBM trains. [[Tejas Kumar]] (November 2026) runs his workshop harness offline on Granite 4 Tiny through Ollama by changing one environment variable, and says he would ship such a harness to an air-gapped enterprise customer that cannot use Claude Code or Bob ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).
- OpenRAG as a policy retriever for evals ([[Tejas Kumar]], World's Fair 2026): Kumar says OpenRAG "serves as the policy retriever for our evals" and is "purpose-built for LLM judges"; the README on screen reads "Intelligent Agent-powered document search", built on Langflow, OpenSearch and Docling, Apache-2.0. In his demo, uploading `refund-policy.pdf` (parsed by Docling, chunked and embedded into OpenSearch) let a judge deny a 20-day headphone return with nothing else changed (vendor demo) ([[2026-10-05 Evals in AI a Deep Dive]]). See [[LLM-as-Judge]].

![[raw/assets/evals/ai-engineer/2026-10-05-evals-in-ai-a-deep-dive-tejas-kumar-ibm/00-49-28.jpg]]

- Docling: an IBM research project that converts unstructured files (PDF, PPTX, DOCX, HTML, audio, video) into LLM-ready formats and pulls the right model backend for the platform (Apple Metal on a Mac, another on an Ubuntu CI box) ([[2026-10-05 Evals in AI a Deep Dive]]).
- Scale and internal use (self-reported): IBM is 115 years old with about 400,000 employees, so internal and external policy keeps changing; Kumar says an internal HR chat tool (vacation requests, no Workday) gives well-grounded answers because "it has an incredible eval pipeline ... based on real world policy" ([[2026-10-05 Evals in AI a Deep Dive]]).
- Kumar says IBM's research looks at questions such as "how do you reduce your token spend from like $2 billion a year to less than that"; whose spend is not stated ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

- OS/360 as an orchestration lesson ([[CJ Avilla]], [[Anthropic]], October 2026): IBM estimated about 5,000 man-years and put as many as 1,000 engineers on System/360 and OS/360; Fred Brooks wrote up the lessons in *The Mythical Man-Month*, including the surgical team of one lead and about ten specialists, which Avilla maps onto lead agents and subagents ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Orchestration Engineering]].
- Docling now has its own page: [[Docling]]. Red Hat's Cedric Clyburn (2026) demos it on IBM's 2025 annual report (418 sections) in a chunkless RAG loop ([[2026-06-28 Structuring the Unstructured]]).
- OpenRAG now has its own page: [[OpenRAG]]; Phil Nash (IBM developer relations, April 2026) presents it at version 0.4.0 ([[2026-04-08 OpenRAG an Open-Source Stack for RAG]]).

## Relationships

- [[Tejas Kumar]] is an AI developer advocate at IBM ([[2026-05-17 Harnesses in AI a Deep Dive]]); in his evals talk, an AI engineer on the watsonx.data team ([[2026-10-05 Evals in AI a Deep Dive]]).

## Open Questions

- The name "OpenRAG" is from the spoken transcript ("open rag"); the visible slide does not show the name. The wiki has no other source on IBM. Resolved (2026-12-31): the OpenRAG README is on screen in Kumar's evals talk, spelled "OpenRAG" ([[2026-10-05 Evals in AI a Deep Dive]]).
