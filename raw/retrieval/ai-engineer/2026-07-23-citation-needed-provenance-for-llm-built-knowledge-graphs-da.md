---
title: "Citation Needed: Provenance for LLM-Built Knowledge Graphs — Daniel Chalef, Zep AI"
url: https://www.youtube.com/watch?v=H7puB0RwJMM
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-07-23
captured: 2026-12-30
duration: 20:54
language: en
transcript_source: auto-captions
frames: 7
frames_dir: raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da
marks: 0
line: retrieval
generator: video2raw
---

## Description

> An agent hands a doctor a clean, confident fact: the patient has a penicillin allergy. But that fact was synthesized from three sources, an EHR record, a lab report, and something the patient typed into an intake chatbot, and by the time it reaches the doctor, which one it came from is gone. You cannot just stamp a source ID on it, because the LLM merged entities and later data invalidated earlier facts, so the store keeps shifting under your pointer. Daniel Chalef's argument is that provenance for a knowledge graph an LLM builds has to be a graph itself.
>
> In Graphiti, the open source framework behind Zep, sources become episodes and every derived fact links back to them, so tracing a fact to its origin is just a graph walk. Tag a source once and the tag follows every node and edge derived from it, which lets an agent keep only facts from verified clinical sources. Deletion is the same walk in reverse: a GDPR erasure removes a source, and a fact survives only if another source still supports it. Compliance gets an audit trail, and engineers get agents they can debug instead of black boxes.
>
> Speaker info:
> - https://x.com/danielchalef
> - https://www.linkedin.com/in/danielchalef/
> - https://github.com/getzep/graphiti
>
> Timestamps:
> 0:00 - Why LLM synthesis destroys the paper trail
> 1:10 - Graphiti, Zep, and the provenance problem
> 1:47 - The failure mode: a penicillin allergy from three sources
> 2:53 - Why a source ID does not survive an LLM pipeline
> 4:20 - Provenance as a graph: tracing a fact is a walk
> 5:09 - Keeping lineage correct through merges and invalidation
> 6:06 - Metadata projection: tag a source once
> 7:25 - Mixed trust parents: allergy flags versus consent
> 8:57 - Deletion: GDPR erasure through the same edges
> 10:26 - Benefits: compliance, veracity, and debuggability
> 11:31 - Q&A: cost, dedup, and why not just markdown
>
> ---
>
> Watch along with the corrected transcript, summary, timestamps and resources on this talk's official AIE page:
> https://ai.engineer/talks/H7puB0RwJMM-citation-needed-provenance-for-llm-built-knowledge-graphs
>
> Join our upcoming AI Engineer conferences (see https://ai.engineer landing page):
>
> - AIEi Shanghai, November 5–6 — the first for meeting top Chinese labs and engineers
> - AIE CODE in SF, November 10–12 — the top AI Coding conference returns
> - AIEi Sydney, December 7–8 — the first AIEi run alongside NeurIPS 2026 in Sydney
>
> ---

## Chapters

- 00:00 Why LLM synthesis destroys the paper trail
- 01:10 Graphiti, Zep, and the provenance problem
- 01:47 The failure mode: a penicillin allergy from three sources
- 02:53 Why a source ID does not survive an LLM pipeline
- 04:20 Provenance as a graph: tracing a fact is a walk
- 05:09 Keeping lineage correct through merges and invalidation
- 06:06 Metadata projection: tag a source once
- 07:25 Mixed trust parents: allergy flags versus consent
- 08:57 Deletion: GDPR erasure through the same edges
- 10:26 Benefits: compliance, veracity, and debuggability
- 11:31 Q&A: cost, dedup, and why not just markdown

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 Why LLM synthesis destroys the paper trail

**[00:01](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1s)** [music] So, LLMs are

**[00:14](https://www.youtube.com/watch?v=H7puB0RwJMM&t=14s)** really great at pulling together data from many sources. Uh, but they do so non

**[00:20](https://www.youtube.com/watch?v=H7puB0RwJMM&t=20s)** sorry, they do so non-deterministically. They interpret and synthesize data generating a summary, an extracted fact, uh a structured record. And this output artifact may not appear verbatim in the source inputs. Synthesis often destroys the paper trail of how these outputs were originated. And I'm going to be talking today about provenence, which is tracing how an artifact was built and why.

**[00:51](https://www.youtube.com/watch?v=H7puB0RwJMM&t=51s)** Legal compliance often demands provenence, but it's also useful for debugging. Deciding which sources you trust and which artifacts to delete. And solving this at scale presents a real engineering challenge.

### 01:10 Graphiti, Zep, and the provenance problem

**[01:10](https://www.youtube.com/watch?v=H7puB0RwJMM&t=70s)** If I can get my next

**[01:12](https://www.youtube.com/watch?v=H7puB0RwJMM&t=72s)** slide going here. So my team and I built Graffiti uh the open-source temporal graph framework and Zep, our enterprise agent memory infrastructure is built on graffiti. Our customers derive context or agent memory for many user touch points. Those could be chat, but not only chat. Often it's voice transcripts, email, business data.

**[01:39](https://www.youtube.com/watch?v=H7puB0RwJMM&t=99s)** And our customers have struggled with provenence. Where did this fact come from? What is the veracity of this fact?

### 01:47 The failure mode: a penicillin allergy from three sources

**[01:47](https://www.youtube.com/watch?v=H7puB0RwJMM&t=107s)** And over the next few slides, I'll share how we engineered solutions to this problem.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-01-54.jpg]]

**[01:55](https://www.youtube.com/watch?v=H7puB0RwJMM&t=115s)** So here's an stylized failure mode. An agent retrieves context about a patient. So this is a healthcare scenario. And what comes back is a clean confident fact. Patient has a penicellin allergy. And the context was synthesized from three sources. A lengthy EHR record, electronic health record, a PDF lab report, and something a patient typed into an AI intake chat.

**[02:30](https://www.youtube.com/watch?v=H7puB0RwJMM&t=150s)** If the agent presents the fact to a doctor in treat in a treatment scenario without clearly indicating the source was from the patient themselves, it may mislead the doctor. When an agent retrieves context, can we point to the exact source and its veracity? For complex agent applications,

### 02:53 Why a source ID does not survive an LLM pipeline

**[02:53](https://www.youtube.com/watch?v=H7puB0RwJMM&t=173s)** the answer is often no.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-02-56.jpg]]

**[02:58](https://www.youtube.com/watch?v=H7puB0RwJMM&t=178s)** So, I can imagine you're probably thinking, um, but can't we just store like a source ID on the fact? This can work well in structured data warehouses or data lakes. A pipeline outputs one value copied or mutated deterministically, and the sources are known and easily marked. But with context pipelines run by LLMs, this breaks in several ways.

**[03:26](https://www.youtube.com/watch?v=H7puB0RwJMM&t=206s)** You prompt an LLM with several sources. Many facts are each synthesized from one or more of the sources. Somebody like J. Smith and John Smith are merged into a single entity, one identity. And John's facts are derived from many different places. So new data might invalidate old facts. The store keeps changing underneath your pointer and an appendon log which often might you know might come to mind here gets very hard to manage at scale as there's so many changes occurring.

**[04:05](https://www.youtube.com/watch?v=H7puB0RwJMM&t=245s)** So lineage needs to be an evolving set and survive mutation.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-04-12.jpg]]

**[04:13](https://www.youtube.com/watch?v=H7puB0RwJMM&t=253s)** So sets of links between facts and their sources can be modeled on a graph as relationships.

### 04:20 Provenance as a graph: tracing a fact is a walk

**[04:20](https://www.youtube.com/watch?v=H7puB0RwJMM&t=260s)** So provenence in a context store containing facts is a knowledge graph. We have three in this example we have three source data in graffiti that turned episodes. We have two entities extracted from the episodes patient and penicellin and an edge between them. This graph triple the two entities and the edge can be hydrated as a fact.

**[04:50](https://www.youtube.com/watch?v=H7puB0RwJMM&t=290s)** Patient has a penicellin allergy. Tracing a fact to its source is just a graph walk.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-05-00.jpg]]

**[05:01](https://www.youtube.com/watch?v=H7puB0RwJMM&t=301s)** So it's pretty simple and easy to map source to fact on the first right

### 05:09 Keeping lineage correct through merges and invalidation

**[05:09](https://www.youtube.com/watch?v=H7puB0RwJMM&t=309s)** but keeping it correct while the graph changes can be really hard when new data uh so for example when two entities merge the merged entity needs to keep all source links from both otherwise we silently drop a source and we lose lineage. And when new data contradicts existing data, mutating it, we need to capture this lineage too.

**[05:41](https://www.youtube.com/watch?v=H7puB0RwJMM&t=341s)** In the rightmost card, a fact is rendered invalid by new data. And in graffiti, an invalid date is added to the mutated edge. And the source episodes that resulted in the edge mutating are noted against the fact.

### 06:06 Metadata projection: tag a source once

**[06:06](https://www.youtube.com/watch?v=H7puB0RwJMM&t=366s)** So gaining graffiti, the relationship between source data and derived artifacts such as facts is easily modeled on the graph. With metadata projection, we can also model classifications that span many different episodes. and facts derived from them. And so I'll give you an example here. In in the prior healthc care scenario, episodes may originate from an EHR record and have an EHR tag associate associated with them, but not all records are.

**[06:43](https://www.youtube.com/watch?v=H7puB0RwJMM&t=403s)** And so on ingestion, we tag the episodes with the EHR tag. All subsequent entities and facts derived from the episode inherit the tag. And so if the agent wants to retrieve only facts from verified clinical sources, it's very simple to filter for the appropriate tag as we walk the graph.

**[07:11](https://www.youtube.com/watch?v=H7puB0RwJMM&t=431s)** So one tagging action at ingestion supports evaluating the veracity of a fact.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-07-20.jpg]]

**[07:22](https://www.youtube.com/watch?v=H7puB0RwJMM&t=442s)** But what if the fact is three parents

### 07:25 Mixed trust parents: allergy flags versus consent

**[07:25](https://www.youtube.com/watch?v=H7puB0RwJMM&t=445s)** or more? Here we have a verified flag as our metadata and in this case one parent is not verified. So is the fact verified for the allergy flag which could be a life and death situation. the agent missing it, missing that particular flag could be a deadly mistake. So not retrieving the fact and any source of the three should block that prescription being issued.

**[07:58](https://www.youtube.com/watch?v=H7puB0RwJMM&t=478s)** But for something like a consent on file for procedure fact, the mistake is operating on unverified consent. So the patient hasn't actually given their consent and every parent needs to be verified. So every single episode should have that tag. So the facts are very similar shapes. They have three three parent episodes but opposite policies.

**[08:26](https://www.youtube.com/watch?v=H7puB0RwJMM&t=506s)** And here graffiti or the underlying store exposes that choice. It exposes which of the episodes have the gra the particular tag, but your agent needs to execute or apply your business rules. So that's not necessarily something that we bake into the graph. [snorts] It's situational.

**[08:52](https://www.youtube.com/watch?v=H7puB0RwJMM&t=532s)** Another situation where lineage is really

### 08:57 Deletion: GDPR erasure through the same edges

**[08:57](https://www.youtube.com/watch?v=H7puB0RwJMM&t=537s)** important, we may have to delete source data due to retention policies or right to be forgotten requests. So privacy compliance and this is really tricky because if we have context derived from multiple sources, how do we do so? Mapping lineage here is really useful. We know which facts are derived from the source data we intend on deleting.

**[09:25](https://www.youtube.com/watch?v=H7puB0RwJMM&t=565s)** But what if only some of the source data needs to be deleted but not all? So in this example, we need to delete the intake chart data. So what the patient filled in, which is only one of three source data. In graffiti's model, the allergy fact survives the deletion and that's because there are two parents parent episode still supporting the fact.

**[09:56](https://www.youtube.com/watch?v=H7puB0RwJMM&t=596s)** However, the contact preference fact is deleted as it was derived solely from the deleted source data. So, the rule is pretty simple here and it's easier to apply because the link exists. A fact is only deleted if no remaining episodes support it.

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-10-18.jpg]]

**[10:19](https://www.youtube.com/watch?v=H7puB0RwJMM&t=619s)** So to sum it all up, deriving context is lossy and generative.

### 10:26 Benefits: compliance, veracity, and debuggability

**[10:26](https://www.youtube.com/watch?v=H7puB0RwJMM&t=626s)** Lineage needs to be built in to the data structure, engineered into the data structure, which is a graph, not logged afterwards. And in graffiti we keep the sources verbatim and we link everything back everything derived from those sources back to the source. And provenence offers many benefits to users of graffiti.

**[10:53](https://www.youtube.com/watch?v=H7puB0RwJMM&t=653s)** You have compliance built in which makes your chief compliance officer very happy. You can verify a fact based on its sources so you understand veracity. Should I trust this fact? It's easy to debug where something came from. So, why do I have this fact? How was it generated? And also determining what to delete.

**[11:18](https://www.youtube.com/watch?v=H7puB0RwJMM&t=678s)** And most of what I've covered today is in the graffiti framework. So, you can go to uh the graffiti repo on GitHub and I have a little uh QR code QR code

### 11:31 Q&A: cost, dedup, and why not just markdown

**[11:31](https://www.youtube.com/watch?v=H7puB0RwJMM&t=691s)** later that you can zap um and try it out. So, by the way, as an aside, lineage and provenence is expensive. Graph construction is really expensive uh in the way that graffiti does it. And so we've put significant effort into reducing cost and latency of generating graph artifacts.

**[11:57](https://www.youtube.com/watch?v=H7puB0RwJMM&t=717s)** And I'd be happy to speak to how we've done that uh in in the

![[raw/assets/retrieval/ai-engineer/2026-07-23-citation-needed-provenance-for-llm-built-knowledge-graphs-da/00-12-00.jpg]]

**[12:00](https://www.youtube.com/watch?v=H7puB0RwJMM&t=720s)** Q&A. So thanks for attending. Um if you'd like to learn a little bit more about Zep or Graffiti, you can zap the QR codes. Uh Zep is on the left and graffiti on the right. And I don't know if we're doing Q&A here or outside. Okay, happy to do Q&A. >> Just repeat the question. >> Yeah, >> we have time.

**[12:25](https://www.youtube.com/watch?v=H7puB0RwJMM&t=745s)** >> Anybody have a question? >> Yeah, one right from the front. >> How do we mutate the graph at the edge? >> Oh, to account for weight changes in relevancy. Um that is some structure that we've actually built into Zap not into graffiti and um what we do is we do have for that a some tracing that we do which is kind of x of the graph.

**[13:02](https://www.youtube.com/watch?v=H7puB0RwJMM&t=782s)** So not all of the um provenence is in the graph. Sorry, you >> if you have 50 edges, >> uh, sorry, is was that a question? If you have 50. Oh, there you go. >> I said I I use 50. >> You use 50. >> Yeah, >> 50 edges. Um, so so you know, Zep is able to uh look at provenence across those but using a separate data structure from the graph.

**[13:36](https://www.youtube.com/watch?v=H7puB0RwJMM&t=816s)** >> Okay. Thank you. Thank you >> for that particular problem. >> So uh does the agent also create the edges edge types and the entities itself or how does it resolve those edges types? >> So in graffiti you can search across the entire graph. Uh it has um vector similarity search against various textual artifacts um full text search as well as graph relational operations things like BFS um it depends on the underlying uh graph database that's used and so your agent can walk the graph it can search semantically etc.

**[14:19](https://www.youtube.com/watch?v=H7puB0RwJMM&t=859s)** And obviously from anywhere you hit in the graph you're then able to understand the provenence of a particular artifact that you've hit. Uh I find it very uh fascinating this temporal support out right out of the gravity database. Can you uh tell just a little more um under the hood what are those really the the episodes are nodes in the graph just like the other nodes and how do you extract so I saw the API that let's say I give some uh ad ed episode how do we extract information from the ad episode call under the hood like large language models and and edges >> yeah yeah so uh yes episodes are an entity on the graph uh or a node on the graph.

**[15:13](https://www.youtube.com/watch?v=H7puB0RwJMM&t=913s)** Um it makes sense to model them that way. Um in Zep and graffiti we have various derived artifacts that are um nodes on the graph as well because they too need to have lineage and we need to understand how they were derived. Um, and in terms of how the ad episode method works, there's a pretty complicated uh, pipeline that gets run on um, uh, episode ingestion and I'll just give it the very high level uh, uh, outline for you.

**[15:53](https://www.youtube.com/watch?v=H7puB0RwJMM&t=953s)** So there's a structured extraction extracting entities and the relationships between them and candidate facts and those are the materialized or hydrated fact triples. So two entities and a fact. Um and it's structured as uh a fact is structured as um um uh subject well subject uh verb object.

**[16:21](https://www.youtube.com/watch?v=H7puB0RwJMM&t=981s)** Um and after that there is a uh deconliction process that runs dduplication and deconliction process. We dduplicate entities and we deconlict facts because there might be existing facts in the graph that are going to be mutated by a new learned fact. So Daniel loves Adidas shoes. Three months later, Daniel's shoes fell apart.

**[16:47](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1007s)** He sends it back to those the shoes back to the return application and he sends a nasty gram along with it. We now Daniel returned shoes as a fact and Daniel was unhappy about Adidas. We need to invalidate the Daniel loves Adidas shoes fact and so that is part of that pipeline as well. A lot of what we do uses LLMs but we try very hard not to use LLMs in this process as well.

**[17:14](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1034s)** So where we're able to deploy more traditional information retrieval techniques, more traditional NLP techniques, uh looking at things like entropy and a bunch of other, you know, using um sim hash and a bunch of other approaches to ddupe, uh we do so uh far cheaper, far faster, deter more more far more deterministic. So hopefully that answer your questions.

**[17:41](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1061s)** >> Yep. Uh thank you for the great talk. Um just wanted to ask a question. So it seems like a common theme these days in uh memory systems is more filebased memory and wikis and knowledge bases and uh I'm just wondering have is Zep working on something like that and also uh could some of the ideas here be represented in that paradigm? >> Yeah.

**[18:07](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1087s)** uh markdown suffers from provenence. File-based um file-based uh memory starts to break down with provenence. It's very difficult when you m mutate lines in a file to understand the lineage or the provenence of why those changes occurred. Um, not only that, but in multi- aent, multi-user, and multi-source scenarios, it can be very challenging to manage markdown files at scale.

**[18:42](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1122s)** I think they work really well um for desktop usage. Uh, they sometimes work well in uh agentic use cases that are server based, not necessarily desktop or single user, single agent scenarios. Um but what we found is that it's um they just break down with the types of enterprise problems that we solving in particularly in particular provenence as an example.

**[19:10](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1150s)** Does that answer your question? Oh more I don't know how much time we have left but maybe one more >> uh Daniel thank you. Um question on the right bag. How do you do that explicitly or implicitly? Um, how do you create the facts? Do you ask the LLM to summarize the conversation or at every turn you do that? And and which component does it, Zep or?

**[19:37](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1177s)** >> Uh, >> yeah. So, so we do um as part we actually as part of the extraction, we've managed to get um a singleshot extraction working that extracts entities and the relationships between them and facts. and we're able to do so really cheaply as a consequence. Um, and so yes, we're using an LLM for that.

**[20:04](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1204s)** Uh, we do have a reflection step or some reflection built in to ensure that the things that we've retrieved um are actually accurate um as well as to do some other stuff around uh uh more more richness to lineage. So why did something change? Not just this was related but also why did it change.

**[20:30](https://www.youtube.com/watch?v=H7puB0RwJMM&t=1230s)** Uh that's uh partly in graffiti partly in zap. Yeah. All right. Well, thank you everybody.
