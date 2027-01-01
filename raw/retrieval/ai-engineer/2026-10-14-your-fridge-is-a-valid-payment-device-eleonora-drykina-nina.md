---
title: "Your Fridge Is a Valid Payment Device — Eleonora Drykina & Nina Žižakić, In The Pocket"
url: https://www.youtube.com/watch?v=gonAewBZxfU
channel: "AI Engineer"
channel_url: https://www.youtube.com/channel/UCLKPca3kwwd-B59HNr-_lvA
published: 2026-10-14
captured: 2027-01-01
duration: 25:01
language: en
transcript_source: auto-captions
frames: 11
frames_dir: raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina
marks: 0
line: retrieval
generator: video2raw
---

## Description

> A question about payment rules can require one table row, an entire section or several rulebooks. Eleonora Drykina and Nina Žižakić describe a RAG assistant built for an anonymous Belgian payments client whose source material spans about 270 PDFs and 6,000 pages. Much of the answer bearing information sits in tables. Their indexing pipeline preserves section paths and chunk order so a larger passage can be reconstructed, and converts tables into CSV while retaining the relationship between headings and values. Combining dense retrieval with BM25 raises the reported retrieval hit rate from 92% to 97% on 63 questions; that measures retrieval, rather than complete answer correctness.
>
> The serving agent can widen its search through four tools, moving from search results to sections, full documents and multiple rulebooks. Limits prevent an oversized rulebook from flooding the context, and the prompt asks the agent to reconsider whether another tool call adds evidence. A median answer takes 38 seconds, which makes the interface part of the engineering problem. Streaming Markdown separately from a completed source card avoids waiting for one large structured object before showing anything. The speakers also explain traces, citation checks and Promptfoo evaluations, including cases where an automated judge's apparent regression did not survive inspection of the source. Their early internal rollout reached 34 users and roughly 900 questions; external release remained planned. The practical lessons concern reconstructable evidence, bounded retrieval, visible progress and evaluation that can be challenged against the documents.
>
>
> Speaker info:
> Eleonora Drykina:
> - https://www.linkedin.com/in/eleonora-drykina-3a1212233/
> - https://www.elu.sh/
>
> Nina Žižakić:
> - https://www.linkedin.com/in/ninazizakic/
>
> Timestamps:
> 00:00 - A payment rulebook assistant in production
> 2:42 - PDFs, tables and the source corpus
> 5:47 - Indexing and the system architecture
> 7:05 - Reconstructable sections without overlapping chunks
> 9:52 - Turning complex tables into usable evidence
> 11:42 - Dense retrieval, BM25 and reciprocal rank fusion
> 13:26 - Four tools that widen the search
> 14:22 - Context limits and tool call discipline
> 15:32 - Latency and streaming the answer
> 17:38 - Traces, citations and evaluation
> 20:37 - Early internal use and planned external release
> 22:46 - Lessons from the build

## Chapters

- 00:00 A payment rulebook assistant in production
- 02:42 PDFs, tables and the source corpus
- 05:47 Indexing and the system architecture
- 07:05 Reconstructable sections without overlapping chunks
- 09:52 Turning complex tables into usable evidence
- 11:42 Dense retrieval, BM25 and reciprocal rank fusion
- 13:26 Four tools that widen the search
- 14:22 Context limits and tool call discipline
- 15:32 Latency and streaming the answer
- 17:38 Traces, citations and evaluation
- 20:37 Early internal use and planned external release
- 22:46 Lessons from the build

> [!info] Auto-generated captions: expect mis-heard words and names. Read for meaning, quote carefully.

## Transcript

### 00:00 A payment rulebook assistant in production

**[00:00](https://www.youtube.com/watch?v=gonAewBZxfU&t=0s)** Welcome to our talk entitled "Your refrigerator is a certified payment method: RAG's unusual system in a production environment".

**[00:10](https://www.youtube.com/watch?v=gonAewBZxfU&t=10s)** Let me begin by explaining this title. This is a page from one of our clients' rulebooks. It is one of the many documents around which we have built our RAG system. You might expect dry financial documents, and that is the case for most of them. But there are also some fun and exciting details. For example, this page displays a list of devices that you can use to pay.

**[00:42](https://www.youtube.com/watch?v=gonAewBZxfU&t=42s)** There are expected things like phones and cards, but there are also innovative things like cufflinks, handbags, clothes, and even refrigerators. I found it really fascinating to find such an interesting fact in documents that I expected to be extremely boring. Let's

**[01:07](https://www.youtube.com/watch?v=gonAewBZxfU&t=67s)** introduce ourselves. This is the only picture we have of us together. We don't usually wear extended reality headsets, but that day at the office we were trying out all sorts of fun gadgets.

**[01:24](https://www.youtube.com/watch?v=gonAewBZxfU&t=84s)** I'm Nina. I am an artificial intelligence engineer. And I am Eleonora. I am a product engineer. We work at "In The Pocket", a digital product studio headquartered in Belgium. We help our clients transition towards artificial intelligence and develop customized software. Today we will talk about the RAG project that we built for one of our clients, a large Belgian financial technology company.

**[01:55](https://www.youtube.com/watch?v=gonAewBZxfU&t=115s)** The company will remain anonymous during this conversation. In essence, this is a classic RAG problem. In this discussion, we want to review the technical decisions we had to make and delve into how this system was built. This is a conversation that would have been useful to us at the beginning of this project.

**[02:25](https://www.youtube.com/watch?v=gonAewBZxfU&t=145s)** So, what is the problem we are facing? Our client operates the largest payment system in Belgium, and all the rules of this system are documented in rulebooks. These

### 02:42 PDFs, tables and the source corpus

**[02:42](https://www.youtube.com/watch?v=gonAewBZxfU&t=162s)** are PDF files, approximately 270 PDF files. That's about 6,000 pages. Much of the information is contained in tables. Approximately 3,000 tables. This is how they organize their knowledge. Much of the important knowledge is contained within the tables themselves. The grammar books also refer to each other a lot.

**[03:11](https://www.youtube.com/watch?v=gonAewBZxfU&t=191s)** One booklet leads you to another, and that one leads you to

**[03:16](https://www.youtube.com/watch?v=gonAewBZxfU&t=196s)** another, and so on. Implementing RAG for a financial institution comes with some challenges. The first challenge is citations and references. Of course, the answers must always be correct. But in the financial context specifically, this becomes increasingly important. Therefore, each answer must accurately cite the section and page of the grammar book.

**[03:45](https://www.youtube.com/watch?v=gonAewBZxfU&t=225s)** So that people can find out the source of the answer. The second thing is the knowledge base. The large language model that runs in the background is a general model, so it was trained on general knowledge. He knows a lot, including information about other payment systems and how they work or their fees. Therefore, we had to define and ensure what type of knowledge was allowed to be used.

**[04:15](https://www.youtube.com/watch?v=gonAewBZxfU&t=255s)** For example, it is acceptable to know what a bank is; this makes sense, and it is not something that will be defined in grammar books. But what other payment systems require or how they work should not appear in the answer unless it is mentioned in the grammar books. This

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-04-34.jpg]]

**[04:34](https://www.youtube.com/watch?v=gonAewBZxfU&t=274s)** is what the solution we built looks like. It's an automated chat program. It poses a question and answers based on these grammar books. If the answer is in a table, it will also display that table. Below the answer is a list of the sources I used to extract or formulate the answer, specifying the section and part of the grammar book so that the user can open it.

**[05:07](https://www.youtube.com/watch?v=gonAewBZxfU&t=307s)** In this example, I asked: " Can I pay using my refrigerator?" I got an answer, and I can then ask follow-up questions as well.

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-05-16.jpg]]

**[05:16](https://www.youtube.com/watch?v=gonAewBZxfU&t=316s)** This is what the entire system looks like. It consists of two parts. On the left is the indexing process, which is what we do offline. With each new edition of the grammar books, we convert these PDF files into fragments and store them in a vector database. On the right is the service section, which is the part connected to the internet for each question the user asks.

### 05:47 Indexing and the system architecture

**[05:46](https://www.youtube.com/watch?v=gonAewBZxfU&t=346s)** The

**[05:47](https://www.youtube.com/watch?v=gonAewBZxfU&t=347s)** agent searches this vector database, and then the answer is broadcast to the user. I will talk about indexing, and Eleonora will talk about the service part. Regarding

**[06:02](https://www.youtube.com/watch?v=gonAewBZxfU&t=362s)** indexing, the setup is very simple. We start with PDF files, divide them into parts, and add descriptive data to each part. We perform some special processing of the tables, and then we create the embeds. We create two types of embeddings: dense embedding and BM25 embedding.

**[06:28](https://www.youtube.com/watch?v=gonAewBZxfU&t=388s)** So, I will now go into detail about the first three steps, and Eleonora will talk about the implications later.

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-06-38.jpg]]

**[06:39](https://www.youtube.com/watch?v=gonAewBZxfU&t=399s)** Okay, the first step is to split the PDF files into parts. The way this works is by extracting the text from each page, splitting it into paragraphs, and combining the paragraphs into one part until it reaches about 2000 characters. We also make sure not to split any table into two parts.

### 07:05 Reconstructable sections without overlapping chunks

**[07:04](https://www.youtube.com/watch?v=gonAewBZxfU&t=424s)** We

**[07:05](https://www.youtube.com/watch?v=gonAewBZxfU&t=425s)** also discover section titles using regular expressions, such as: Chapter Three, or 4.2.1. This gives each part its own section path. For example, this part is found in Chapter Four, Section 4.2. This path is used to add a reference, but it is also used to fetch the entire section when the agent needs more context.

**[07:37](https://www.youtube.com/watch?v=gonAewBZxfU&t=457s)** And all of this works because we don't make the parts overlap. Therefore, a section is simply a collection of parts. If you rearrange them, they return to their original state. For

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-07-56.jpg]]

**[07:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=476s)** the second step, we add descriptive data for each part. So, in this example, we see the text of the section from this refrigerator rulebook. Below are some metadata fields. We need the name of the grammar book and the page number so that we can display it in the reference or in the user's source card.

**[08:25](https://www.youtube.com/watch?v=gonAewBZxfU&t=505s)** However, the user can access the link leading to the PDF file. We also use partition paths, either for reference or to enable the agent to fetch the entire partition at once. We also have a parts index that allows the agent to reassemble a section or even an entire rulebook.

**[08:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=536s)** The agent uses grammar book identifiers to be able to obtain a list of all grammar books or to know what is available. When indexing each grammar book, we use a Large Language Model (LLM) to create a summary that is attached to each part to represent its respective grammar book.

**[09:22](https://www.youtube.com/watch?v=gonAewBZxfU&t=562s)** In this way, the agent knows which document the segment comes from. As for the rest, the remaining metadata consists of business logic fields. So, which rulebook it is, which rules it applies to, and whether it contains a table— these are the things that the agent uses or gets with the search results.

### 09:52 Turning complex tables into usable evidence

**[09:52](https://www.youtube.com/watch?v=gonAewBZxfU&t=592s)** Then the third step is to process the table. This step is important because, as I said, there is a lot of knowledge within the tables. At first, we didn't quite realize that. Therefore, our initial processing was simply a direct fetch of plain text from a PDF file, and this did not format the tables well.

**[10:20](https://www.youtube.com/watch?v=gonAewBZxfU&t=620s)** But in this hypothetical example, you see that the local field extends across multiple rows, and across the boundary across two more rows, and then the recovery extends across both of them. So, if it is not clear or well worded in the text, yes, the agent can bring in incorrect information, especially in important things like fees, it is important to bring in the correct row and the correct column.

**[10:53](https://www.youtube.com/watch?v=gonAewBZxfU&t=653s)** So, what we do is convert the tables to CSV format, essentially duplicating those fields, and then we...and in this way the agent fetches them, and when it fetches them, it fetches the correct row. This is the class he needs.

**[11:21](https://www.youtube.com/watch?v=gonAewBZxfU&t=681s)** This made a real big difference in the accuracy of the answers. Okay, that was all about indexing. Now, we have about 4000 pieces of text. Now Eleonora will talk about the presentation part. Okay.

### 11:42 Dense retrieval, BM25 and reciprocal rank fusion

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-11-42.jpg]]

**[11:42](https://www.youtube.com/watch?v=gonAewBZxfU&t=702s)** Okay, the previous part built the index. Now this part will be about finding these ten correct pieces out of the 4000 pieces that have been prepared. The obvious step here is to resort to the dense implications of the question and convert each piece into a vector, then compare the distance. This is great for meaning, but the codes for business rules, message names, and precise identifiers will seem like noise to the inclusion, but to the member asking the question, this is often the essence of the question.

**[12:20](https://www.youtube.com/watch?v=gonAewBZxfU&t=740s)** With the BM25 algorithm, we have a mirrored image. The exact codes will work, but the rewording will not. Therefore, we combined them into a single invocation (Quadrant) and merged them using cross-rank merging. The top 50 and BM25 top 50 are combined to reach the top 30, then rearranged to ensure the consistency of the section, and the top 10 results feed into the dealer.

**[12:45](https://www.youtube.com/watch?v=gonAewBZxfU&t=765s)** The good thing about RRF is that we do n't need to calibrate the results between these two paths. In assessing only the retrieval of 63 questions compared to dense embeddings alone, the hybrid approach raised the hit rate from 92% to 97%, and did not miss any question that dense embeddings were already able to find.

**[13:11](https://www.youtube.com/watch?v=gonAewBZxfU&t=791s)** Okay, we now have 10 suitable parts, but not every question fits into 10 parts. Some of them are linked to each other in a chain. One clue leads to another, and the answer will only be complete if you follow that link. Some of them

### 13:26 Four tools that widen the search

**[13:26](https://www.youtube.com/watch?v=gonAewBZxfU&t=806s)** require a wider range. The fees for this type of transaction will never match the top 10 results for anything. Therefore, instead of a fixed pipeline for recovery and then generation, our agent has four tools. From narrow to wide. Researching grammar manuals always comes first. These are the ten parts that we talked about in the previous slide. If that is not enough, the booklet section retrieval tool pulls the entire section in order of section sequence.

**[13:54](https://www.youtube.com/watch?v=gonAewBZxfU&t=834s)** This is exactly the approach that Nina mentioned earlier. Storage of the section sequence. This expansion here—moving away from the details—is simply bringing up each part of this path, arranged according to the part index. Above that there is a tool to retrieve the entire rulebook, which only works with small booklets. And a brochure listing tool is available when the agent needs to know what is already there.

### 14:22 Context limits and tool call discipline

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-14-22.jpg]]

**[14:22](https://www.youtube.com/watch?v=gonAewBZxfU&t=862s)** Therefore, the protective barriers made this work in practice. First, if the booklet is too large (approximately more than 100,000 symbols), the full booklet tool refuses to empty its contents into context, and returns a list of available sections instead with a warning that the booklet is too long.

**[14:47](https://www.youtube.com/watch?v=gonAewBZxfU&t=887s)** Secondly, if the section name does not match, it returns the available sections so that the agent can try again instead of giving up or trying to invent a name. Finally, there is a tool called " Discipline Instructions" in the claim. Because most questions require two to four calls, and before the sixth call, the agent is asked to ask himself whether he is bringing something truly new or rehashing research that has already failed before.

**[15:21](https://www.youtube.com/watch?v=gonAewBZxfU&t=921s)** This idea came from our observation of the real paths when the agent tried to conduct the same search over and over again in the hope that the result would eventually

### 15:32 Latency and streaming the answer

**[15:32](https://www.youtube.com/watch?v=gonAewBZxfU&t=932s)** appear. So, the cost of all this is response time, averaging 38 seconds per response. This is not just a reply to a conversation. It's a small research assignment. We rely on live streaming to make the 38 seconds look like something is actually happening, and not just a stuck conversation. This

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-15-56.jpg]]

**[15:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=956s)** leads me to the next slide. In our first iteration, we really wanted to move away from the traditional chatbot user interface. We prepared the interface components and described them as Pydantic samples available to the agent, saying: "These are the components available to you." "Use it in your answer along with the text." For example, the source card was a component, and an event could be a component, or a collapsible checklist, and so on.

**[16:24](https://www.youtube.com/watch?v=gonAewBZxfU&t=984s)** The idea was to have an AI-generated user interface that would be more readable than plain text. The problem is that you cannot broadcast a partial Pydantic object. The JSON file only becomes valid when the last code is reached. As you can see here, for a system whose answers take 38 seconds, that meant 38 seconds of blank screen time, then everything appears all at once.

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-16-50.jpg]]

**[16:50](https://www.youtube.com/watch?v=gonAewBZxfU&t=1010s)** Therefore, the solution that saved the experiment was to divide the answer into parts. Now the agent streams Markdown scripts code by code, and the front end formats them immediately upon arrival. The source card then becomes a single part that represents a real user interface component. It does not contain any information that you might want to click on before reading the full answer. Therefore, we lose nothing by waiting until the answer broadcast is complete before adding this component.

**[17:20](https://www.youtube.com/watch?v=gonAewBZxfU&t=1040s)** This gives us a clickable card instead of a regular link within the text, which is better for the user. But once this answer appears on the screen, the next question is what the user will actually do with it.

### 17:38 Traces, citations and evaluation

**[17:38](https://www.youtube.com/watch?v=gonAewBZxfU&t=1058s)** Will he click on the source, copy the answer, continue the conversation, or leave? This is the user experience we want to track, and this leads us to registration. So, for now, we have chosen the simplest solution for recording, which is Azure table storage. We record every question, tool call, answer, and feedback, whether positive or negative, as well as events such as clicking on the source or copying the answer, with a conversation log that we deliberately keep small.

**[18:13](https://www.youtube.com/watch?v=gonAewBZxfU&t=1093s)** He only uses the last 20 messages as context. For our current stage with this product, this is sufficient. Once the product has grown, we will know what we will actually need then.

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-18-28.jpg]]

**[18:29](https://www.youtube.com/watch?v=gonAewBZxfU&t=1109s)** And how do we know that any of this actually works? Our evaluation questions come from real sources, two rounds of user testing with actual members, plus behavioral guidelines on what an AI system should and should not do. For example, do not give advice, remain neutral towards competitors, and state clearly when something is not mentioned in the rulebooks.

**[18:54](https://www.youtube.com/watch?v=gonAewBZxfU&t=1134s)** We have approximately 86 comprehensive tests run using Promptfoo, with full evaluation by the LLM agent according to specified criteria, in addition to verification of the correct source document citation, and the retrieval-only evaluation that we previously performed. There

**[19:14](https://www.youtube.com/watch?v=gonAewBZxfU&t=1154s)** are two things we learned from conducting the tests that we would like to share: First, language model evaluations contain a level of noise, and you have to restart before trusting any change. For example, when we conducted our own assessment, five out of 12 cases of change did not recur. Secondly, sometimes the standard template itself is the problem, not the model.

**[19:43](https://www.youtube.com/watch?v=gonAewBZxfU&t=1183s)** We were confronted with a fictitious history for which the resident was punished, only to later discover that this history was an actual text found in the rulebook. Okay

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-19-56.jpg]]

**[19:58](https://www.youtube.com/watch?v=gonAewBZxfU&t=1198s)** . Now, regarding usage. We launched this rulebook helper in June. Initially, it was launched only for our clients' internal users, and the goal is to launch it by the end of the year for their external members and customers.

**[20:25](https://www.youtube.com/watch?v=gonAewBZxfU&t=1225s)** So far, we have some initial usage figures. We

### 20:37 Early internal use and planned external release

**[20:37](https://www.youtube.com/watch?v=gonAewBZxfU&t=1237s)** have about 900 questions so far. It is divided into more than 100 conversations, and there are approximately 34 people who actually use it. We also collected like and dislike feedback, but most users stopped using this feature after the first month. We also have information about how many times the sources were clicked on or the answers were copied.

**[21:05](https://www.youtube.com/watch?v=gonAewBZxfU&t=1265s)** These are the numbers we have available. We also use artificial intelligence for analytics purposes. On the right side, we see how the language model interpreted that. What we noticed was that in the first month, while we were asking people, we conducted some " red team" ( penetration testing) operations.

**[21:32](https://www.youtube.com/watch?v=gonAewBZxfU&t=1292s)** People were trying to break the assistant, trying to take him off- topic or asking questions outside the scope of the discussion. But by the third month, more than 90% of the questions were real and genuine questions. Secondly, people use the tool for real-life situations. We have seen people using it by copying emails from their clients and asking for help in replying to them.

**[22:01](https://www.youtube.com/watch?v=gonAewBZxfU&t=1321s)** Or they copy a real protocol message or table, and then draft a response that they want to review. Third, given that we did not receive many likes and dislikes, we attempted to interpret the sentiment of the conversation by looking at the follow-up questions.

**[22:30](https://www.youtube.com/watch?v=gonAewBZxfU&t=1350s)** If people say "thank you" or move on to a new topic, we consider that a positive interaction. If they asked about the same thing again, the reaction was

### 22:46 Lessons from the build

**[22:46](https://www.youtube.com/watch?v=gonAewBZxfU&t=1366s)** likely negative. Accordingly, we saw that most of the talks went well.

![[raw/assets/retrieval/ai-engineer/2026-10-14-your-fridge-is-a-valid-payment-device-eleonora-drykina-nina/00-22-54.jpg]]

**[22:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=1376s)** So, in short, what are the main lessons learned from this project so far? Regarding the documents, we found it important to maintain their structure. Therefore, sections are important for retrieving answers, as well as for enabling the agent to have a comprehensive view of the knowledge.

**[23:24](https://www.youtube.com/watch?v=gonAewBZxfU&t=1404s)** We also noticed that tables require special processing and a different way of handling. From the agent's perspective, as mentioned, it was important to give it multiple magnification levels and determine the amount of context it needed. In general, it was very helpful to shift from individual invocation of the linguistic model to retrieval via the agent.

**[23:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=1436s)** We noticed that the rating figures have risen significantly. From a user experience perspective, live streaming was what made it a usable and good tool. We only add a structured component when the user experience requires it.

**[24:28](https://www.youtube.com/watch?v=gonAewBZxfU&t=1468s)** Finally, we found it important to test with real users early on, and to use those interviews to create evaluation claims that help us shape the product and make decisions about whether what we consider an improvement really is. Thank you for listening to our talk.

**[24:56](https://www.youtube.com/watch?v=gonAewBZxfU&t=1496s)** Thanks.
