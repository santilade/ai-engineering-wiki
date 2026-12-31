---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-03-52.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-07-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-08-00.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-09-22.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-12-42.jpg]]"]
related: ["[[Mixedbread]]", "[[Retrieval Engineering]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Multi-Agent Systems]]", "[[Agent Benchmarks]]", "[[Document Parsing]]", "[[Tool Engineering]]", "[[Long Context]]", "[[Retrieval-Augmented Generation]]", "[[Gemini]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Where RL Will Take Search]]", "[[Hornet]]", "[[LlamaIndex]]", "[[2026-11-03 Better Search Took This AI Agent From 36 to 98 Percent Accuracy]]"]
supersedes: []
superseded_by: []
tags: [retrieval, agentic-search, multi-agent, benchmarks, talk]
aliases: [If We Want Them to Do Knowledge Work Design Them as Knowledge Agents, Knowledge Agents Talk, Benjamin Clavie Mixedbread Talk]
---

An 18-minute talk by Benjamin Clavié (MTS at [[Mixedbread]]) at the AI Engineer World's Fair (Track 3 "Search & Retrieval", 30 June 2026; posted 16 September 2026). His claim: coding agents are the easy special case of knowledge work, because code has durable, greppable cues and tasks arrive pre-cut, and the industry generalized from it; agents for legal, medical or financial work should be designed like human knowledge organizations, with better search tools and an orchestrator that hands research to searcher agents returning memos ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). Video: https://www.youtube.com/watch?v=O84lhGc1OOI

This is a vendor talk: both benchmark tables put Mixedbread's own search tool and searcher agent on top. The BrowseComp-Plus table is the speaker's own run ("GPT-5 on BrowseComp-Plus, with 100 Random Queries, Avg. of 3 runs", slide); the MadQA table is cited "From the Official MadQA Leaderboard".

## Key Points

### Knowledge work and why code is the easy case

- Three stages of agents (00:38): early 2022-era "agents" were RAG behind an if statement ("talk to your PDF"), then programming agents ([[Claude Code]], [[Codex]]), and now agents that become knowledge workers. Knowledge work is a superset: legal, medical and finance agents are all knowledge agents, and coding and the original RAG are small parts of it (slide, 02:18) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- Two definitions (02:18): knowledge work takes information (ambiguous, diffuse, intangible) as its main input and produces something actionable (a judgment, a decision, a lawyer's findings); and, "topologically", "if you need search it's a knowledge problem and if it's a knowledge problem you need search" ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- Slide "Code is Knowledge, but Knowledge isn't Code" (03:52) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]):
  - Code has unique features: (1) **durable clues** (identifiers, APIs, methods, file paths that rarely change); (2) a **narrow, greppable surface** where "exact match works"; (3) **tasks are already pre-cut** (a ticket "Fix crash on login #1234"). "Code has logical, stable identifiers."
  - Knowledge work is broader: (1) **meaning is implicit**; (2) **the same clue can mean different things**: "30 days" may be a deadline, a grace period, a notice window or a retention rule, or a medication schedule when you meant a contract; (3) **search starts from intent** ("the part where... duty to prevent theft"), and conditions such as which international norms apply are not in the task. "Non-code knowledge is often contextual and meaning-driven."
- Why coding agents seem so capable (03:53): users give them narrow tasks ("a feature", "a given ticket"), never "discover a new programming paradigm and then implement it"; in knowledge work that open-endedness is the normal case ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-03-52.jpg]]

### The tool loop and the organization loop

- Slide "Knowledge Work Is Two Self-Optimising Loops" (07:14) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]):
  1. **Tool loop**: more knowledge → harder to find and use → better tools → more people can produce and use knowledge → more knowledge. Oral and early written cultures, Alexandria's Pinakes catalogues, monasteries, early-modern indexes and bibliographies, Dewey and universal bibliography (late 19th century), Memex (1945), search engines and AI systems. "Each new tool makes some kind of knowledge work cheaper."
  2. **Organization loop**: more knowledge work → one expert cannot do everything → tasks are decomposed → specialist roles appear → experts supervise higher-leverage work. Lone expert, scribes and clerks, monastic scriptoria, universities and guilds, bureaucracies, professional services firms (partner → associate → analyst → assistant), paralegals and assistants ("judgment vs research"). "Organisation changes who does what in knowledge work." His spoken example is a hospital: doctor, senior doctor, nurse practitioner, nurses, healthcare assistants.
- The two are one loop (08:00): new knowledge → need for better tools → new tools, workflows and roles → retraining and reorganized knowledge work → more knowledge. "To deal with the specificities of knowledge, we've developed both organisation and tooling" ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-07-14.jpg]]

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-08-00.jpg]]

### Tooling is never a neutral add-on

- A tool decides not whether a task is possible but whether it is scalable and cheap (08:06): finding a manuscript in Alexandria before the catalogue took weeks, after it ten minutes; a multimodal search platform makes millions of archived PDFs worth searching ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).

### BrowseComp-Plus: two BM25s, and cost after the plateau

- Slide "In Practice: A DeepResearch Example" ([09:22](https://www.youtube.com/watch?v=O84lhGc1OOI&t=562s)), GPT-5 on BrowseComp-Plus, 100 random queries, average of 3 runs, "subsequently sanity checked against the PiSerini paper" ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]):

| Retrieval tool | Accuracy | Avg # searches |
|---|---|---|
| Lexical (Pyserini BM25) | 73.2 | 13.4 |
| Lexical (unoptimised BM25) | 59.8 | 25.1 |
| Semantic: Qwen3-Embed-8B | 72.0 | 19.7 |
| Semantic: Mixedbread Search | 89.8 | 10.2 |
| Hybrid: Lexical + Mixedbread Search | 90.2 | 8.6 |
| Hybrid: Lexical + Qwen3-Embed-8B | 85.7 | 12.5 |

- "There's not one BM25. There's hundreds of them": people say BM25 is weak because they compare against an unoptimized one; "you should always optimize your baselines". A badly optimized tool "is useless" at about 60% accuracy: "You're not going to trust someone that's right 60% of the time" (09:47) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Hybrid Search]].
- Quality plateaus, cost keeps falling ([10:40](https://www.youtube.com/watch?v=O84lhGc1OOI&t=640s)): 89.8 vs 90.2 is within run variance, but the hybrid reaches it with about 20% fewer tool calls (10.2 → 8.6 searches on the slide), which means fewer tokens, "basically 20% free cash". Against the unoptimized baseline the agent needs about a third of the searches (8.6 vs 25.1, from the table). "Nobody would keep using that tool if it takes 25 calls, but if it takes eight calls ... that's a workflow I can introduce" ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- He calls BrowseComp-Plus "easy" next to real work: about 100,000 documents, text only, one convoluted but not open-ended question (11:14) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Agent Benchmarks]].

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-09-22.jpg]]

### How a law firm breaks down a case

- A client brings a problem to the partner, who does not do all the research: the partner works out the facts and which laws and aspects matter, then paralegals and assistants research with the tools they were trained on, write memos and hand them back; the partner may check one clarification point but mostly relies on what they found (11:14) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- In coding, the user does that breakdown before the agent starts ("you've got a Linear ticket"); in knowledge work the agent must break down an open-ended problem itself and use sub-agents to do the research ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Multi-Agent Systems]].

### MadQA: tool ceilings, multimodal search and searcher agents

- Slide "Better Tools and Organisation are about breaking ceilings" ([12:42](https://www.youtube.com/watch?v=O84lhGc1OOI&t=762s)). MadQA is "a PDF-based enterprise task QA benchmark" with PDFs and OCR versions of them, which he says Hugging Face and Snowflake released jointly. Table "From the Official MadQA Leaderboard" ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]):

| Setup | Accuracy |
|---|---|
| Human + oracle (perfect) documents | 99.4 |
| Gemini 3.5 Flash + Mixedbread Searcher Agent | 93.4 |
| Gemini 3.5 Flash + Mixedbread Search Tool | 88.9 |
| Gemini 3 Pro + BM25 | 82.2 |
| Human + BM25 | 82.2 |

- **Tool ceiling**: BM25, "however optimized", leaves a human and Gemini 3 Pro at the same 82.2. That does not make the model as good as a human; even a human with unlimited BM25 searches cannot find the right information, so better tools are needed (12:42) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- **Better tool**: models can read PDFs with vision, so search need not rely on OCR text. Mixedbread's search tool is "fully multimodal" ("it can read the PDF, you get the tables") and lifts Gemini 3.5 Flash to 88.9 (13:31). Yet a fully agentic system with about 10 turns still trails the human with perfect documents by about 10 points ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Document Parsing]].
- **Better organization**: the Mixedbread Searcher Agent tells the main agent not to search thousands of PDFs itself but to break down the problem and write queries for the aspects it thinks matter; searcher agents "go off on their own", find results and bring back "a little memo", and the main agent answers from the memos (14:04) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- **Oracle gap**: "the difference between perfect documents and your search system". It falls from about 10 points to about 6 with the searcher agents, "about a 40% reduction in mistakes"; the slide says the decoupled-assistants paradigm "narrows the gap between agents and humans by over a third" ([14:29](https://www.youtube.com/watch?v=O84lhGc1OOI&t=869s)). From the table: 99.4 − 88.9 = 10.5 and 99.4 − 93.4 = 6.0, a 43% reduction and a gain of 4.5 points (he says 3.5) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).

![[raw/assets/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg/00-12-42.jpg]]

### Takeaways: design for knowledge work, not for programming

- Humans have designed knowledge work for centuries (empires' librarians, paralegals, legal and medical industries) "and none of it looks like programming"; agent design should learn from that world (15:13) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- Do not overfit on tools: "tools exist as a way to overcome ceilings"; build a better tool when you see performance hitting one (15:42) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]).
- Co-design tools with agents ([16:10](https://www.youtube.com/watch?v=O84lhGc1OOI&t=970s)): agents write grep-style queries because grep and BM25 are everywhere in the training data, but "you can't grep a PDF"; sometimes the agent needs semantic search and a different kind of query. Grep, BM25 and semantic search are each a primitive, and harnesses, and the models themselves, must know all of them and that they have more than one ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Tool Engineering]].
- Orchestration of search matters because "context is a finite resource": a 100-million-token context would be expensive and still not hold half of one US state's legal code, let alone federal, international law and specialist courts. Break the task down with an orchestrator, main agents and agents that organize the knowledge for them (16:36) ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]). See [[Long Context]].

## Entities

- [[Mixedbread]]: the speaker's company ("where we do retrieval"); Mixedbread Search (multimodal search tool) and the Mixedbread Searcher Agent appear in both tables. Benjamin Clavié is MTS at Mixedbread and lives in Tokyo (no page of his own).
- [[Gemini]]: Gemini 3.5 Flash and Gemini 3 Pro on the MadQA leaderboard.
- [[Claude Code]], [[Codex]]: named as the coding agents everyone in the room uses.
- Plain mentions: GPT-5 (the agent in his BrowseComp-Plus run), Qwen3-Embed-8B (embedding baseline), Pyserini (the BM25 configuration), Hugging Face and Snowflake (MadQA, per the speaker), Jo Kristian Bergum (Inference: the earlier speaker who presented BrowseComp-Plus that morning; see [[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]), Linear.

## Concepts

- [[Retrieval Engineering]] (hub), [[Hybrid Search]] (BM25, semantic, hybrid harnesses), [[Agentic Search]] (code vs knowledge cues), [[Multi-Agent Systems]] (searcher agents and memos), [[Agent Benchmarks]] (BrowseComp-Plus, MadQA), [[Document Parsing]] (multimodal search over PDFs instead of OCR text), [[Tool Engineering]] (tool ceilings, primitives, co-design), [[Long Context]], [[Retrieval-Augmented Generation]].

## Notable Quotes

- "Code is knowledge, but not all knowledge is code" (03:53).
- "If you need search it's a knowledge problem and if it's a knowledge problem you need search" (02:46).
- "There's not one BM25. There's hundreds of them" (09:47).
- "Tools exist as a way to overcome ceilings" (15:42).
- "You can't [grep] a PDF" (16:10).

## Transcript Corrections

- 00:01 "Ben Clavier" → "Benjamin Clavié" (title, description)
- 00:01, 13:31, 14:04 "Mix Bread", "mixbride", "mixbr" → "Mixedbread" (title, slides)
- 01:02 "would use code, codeex" → "Claude Code, Codex" (Inference: context; VOCABULARY.md)
- 01:32 "All of that is coding agents for getting an agent" → "all of that is knowledge agents" (Inference: context; the next sentence restates it)
- 03:53 "grapable", "grab" → "greppable", "grep" (slide "greppable surface")
- 03:53 "extremely in our task" → "extremely narrow tasks" (Inference: slide "Narrow", "Tasks are already pre-cut")
- 05:05 "double cues" → "durable cues" (slide "Durable clues")
- 06:00, 08:06 "the pin case", "the pakis" → "the Pinakes" (slide "Alexandria: Pinakes / catalogues")
- 09:06 "multimodel" → "multimodal" (context)
- 09:22, 11:09 "browse comp plus", "Bruscom plus" → "BrowseComp-Plus" (slide, VOCABULARY.md)
- 09:22 "very bonded" → "very bounded" (Inference: context)
- 09:22 "Bio talked about this this morning" → "Jo talked about this this morning" (Inference: Jo Kristian Bergum presented BrowseComp-Plus in the same track that day)
- 10:12 "gets to 98", "889.8" → 90.2 and 89.8 (slide table)
- 11:44, 15:13 "party goals", "We have parallel" → "paralegals" (slide "Paralegals / assistants"; Inference for 15:13)
- 11:44 "the sales of tools" → "the set of tools" (Inference: context)
- 11:44 "cloud code" → "Claude Code" (VOCABULARY.md); "a linear artic" → "a Linear ticket" (Inference: context)
- 12:42 "MQA", "QA" → "MadQA" (slide)
- 12:42, 16:36 "PM25" → "BM25" (slide)
- 13:23 "the tool setting" → "the tool ceiling" (slide "breaking ceilings")
- 13:31 "PDS" → "PDFs" (context)
- 13:31 "Gina and the mixbride search tool" → "Gemini [3.5 Flash] and the Mixedbread search tool" (Inference: slide row "Gemini 3.5 Flash + Mixedbread Search Tool")
- 14:04 "the mixbr agent" → "the Mixedbread Searcher Agent" (slide)
- 15:42 "knowledge wall" → "knowledge world" (Inference: context); "overfeit" → "overfit" (context)
- 16:10 "overcome that savings" → "overcome those ceilings" (Inference: context, slide title)
- 16:10, 16:36 "grape queries", "grapes everywhere", "grab a PDF", "grabs a primitive" → "grep queries", "grep's everywhere", "grep a PDF", "grep's a primitive" (context, VOCABULARY.md)
- 16:36 "specialist course" → "specialist courts" (Inference: context)

## Open Questions

- Mixedbread Search (89.8) beats tuned BM25 (73.2) by about 17 points on his BrowseComp-Plus run, and BM25 caps humans and Gemini 3 Pro at 82.2 on MadQA; Bergum ([[Hornet]]) argues that tuned BM25 plus grep "is all you need" and reports 82.0% for tuned BM25 with gpt-5.4 on another 100-query subset ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). Both are vendor numbers from different models, query samples and BM25 settings; both agree that untuned BM25 baselines mislead. See [[Hybrid Search#Open Questions]].
- Grep in training data: he says agents over-use grep-style queries because grep is everywhere in the training data and must be taught semantic search ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]); [[Thariq Shihipar]] prefers grep for exactly that reason ([[2026-01-05 Claude Agent SDK Workshop]]). Whether the coding-agent preference carries over to PDFs and contracts is the open question of [[Agentic Search]].
- Multimodal search over page images vs parse-then-index: he says vision models remove the need to rely on OCR text ([[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]); [[2026-09-23 Building the Document Context Layer for AI Agents|Jerry Liu]] builds on parsing documents into markdown and metadata first. No comparison of the two on the same corpus is in the wiki.
- Number discrepancies to check at the source: he says the searcher agent adds 3.5 points (table: 4.5); "you're spending like 5% of what you were spending" against the unoptimized baseline is unclear [?] (the table gives 8.6 vs 25.1 searches, about 34%); he gives BrowseComp-Plus as 200,000 documents at 09:22 and 100,000 at 11:14 (Bergum's slide: 100,195 web pages).
- "Why is ge good enough for programming" (03:53) [?]: possibly "why is grep good enough"; the sentence is garbled.
- MadQA's origin (Hugging Face and Snowflake, per the speaker), size and leaderboard are not shown beyond the table; no link was captured.
- The searcher-agent result is one vendor configuration on one benchmark; its token cost against the single agent is not given, which matters given Anthropic's "3-10x more tokens" for multi-agent designs ([[Multi-Agent Systems]]).
