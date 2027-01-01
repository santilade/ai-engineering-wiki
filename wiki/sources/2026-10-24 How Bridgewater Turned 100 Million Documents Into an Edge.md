---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-02-14.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-03-26.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-06-24.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-18.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-44.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-12-40.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-28.jpg]]", "[[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-44.jpg]]"]
related: ["[[Bridgewater]]", "[[turbopuffer]]", "[[Retrieval Engineering]]", "[[Metadata Filtering]]", "[[Hybrid Search]]", "[[Agentic Search]]", "[[Retrieval-Augmented Generation]]", "[[Eval Datasets]]", "[[Context Rot]]", "[[Ontology Engineering]]", "[[Memory Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-16 Connect AI to Billions of Legal Documents]]", "[[Vector Databases]]", "[[2026-10-25 Can Your AI Analyst Keep a Secret]]", "[[Aaron Linsky]]"]
supersedes: []
superseded_by: []
tags: [retrieval, enterprise-search, vector-search, evals, case-study]
aliases: [Bridgewater Vault Talk, Vault When Fifty Years of Structured Data Isn't Enough, How Bridgewater Turned 100 Million Documents Into an Edge]
---

A 17-minute talk by Sam Green (team lead, Applied AI, AIA Labs) and Aaron Linsky (head of product engineering) of [[Bridgewater]] Associates at AI Engineer New York 2026 (posted 24 October 2026), slide title "Vault: When Fifty Years of Structured Data Isn't Enough". The Vault is Bridgewater's in-house corpus and search platform for unstructured data: over 100 million documents from 135 external sources plus internal memos and meetings, tagged to the firm's ontology and served to both investors and agents. Three lessons: humans and agents need different things from search, the biggest impact comes from one tool that serves both, and the prize is agents that bring investors what needs their attention instead of waiting for questions ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). Video: https://www.youtube.com/watch?v=CLve4Nx_RwI

This is a practitioner case, not a vendor pitch: Bridgewater builds the platform for its own use. All numbers are self-reported, and the one vendor named, [[turbopuffer]], is a supplier they chose.

## Key Points

### Why build a corpus: the same rigor as structured data

- For most of its 50 years Bridgewater built time-series models on structured data that was cleaned and "aligned to our internal ontology and world model". Language models opened up news, research, transcripts, policy documents and the firm's own memos, meeting transcripts and debates, and "all of that data needed the exact same treatment": cleaned, governed, and fit for both point-in-time research questions and systematic study over time (02:14–03:25) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- No data vendor or platform gave them "all of the control that we needed to build and maintain our data advantage", so they built their own (03:16) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- The research loop the Vault feeds: track what is going on in the world, find what the encoded understanding has not yet captured, improve and compound. It ran from a 1980 bond system of if-then rules on a yellow legal pad, through a learning process with "human at the center", to AIA's reasoning engine (AIA, the "artificial investment associate", puts a machine at the center) (01:12–02:14) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-02-14.jpg]]

### What is in the Vault

- "~100M documents, with thousands added every day" and "135 external sources from around the world", plus all internal Bridgewater data; the platform "indexes, organizes and secures" it (slide 03:26) ([03:26](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=206s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- Documents are not "just dumped on our investors' desks": each is enriched with the countries, concepts and markets it discusses and, "most importantly", the time period it discusses, all aligned to the internal ontology (03:55). The slide draws these as axes (concept, country, market) plus time ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). See [[Ontology Engineering]], [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-03-26.jpg]]

### Open web vs the Vault: same question, same LLM

- Green asked an enterprise chat client "How is AI infrastructure investment impacting the Korean won, and do market participants expect this to continue?" With web search it found 15 relevant-looking sources but built its answer on one broker note, said itself that it had not found enough to establish a market consensus, and that note was from July 2026, about three months old when he asked in early October: "not even close to good enough" (04:16–05:54) ([05:28](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=328s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- The same query with the Vault connected: the connection "helps to prompt the agent" to look for a time period, so it reasons that it needs recent data (October 1 to 8), runs three targeted Vault searches that find 17, 18 and 17 items (52 candidates), and answers from seven sources instead of one or two (slide 06:24) ([06:24](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=384s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- Lesson: "it takes great data and the right connectors to make agents impactful" (06:38). Inference: the demo changes corpus and connector together, so it does not separate how much came from the curated corpus and how much from the time-aware tool. See [[Retrieval-Augmented Generation]].

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-06-24.jpg]]

### Two very different consumers

Linsky's starting point is "search is hard", and harder with two consumers (slides 07:22–08:18) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]):

| | Humans | Agents |
|---|---|---|
| Sensitive to | Precision; need a high signal-to-noise ratio | Recall |
| Access | Small scale | Massive scale, performant data access |
| Reading speed | Slow, ~300 words per minute | Very quick, 30,000+ words per minute |

- Agents "are far less sensitive to precision. If the data is there, they'll find it. And basically, anything you hand to them will get attended to" (07:30) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). This contradicts the wiki's [[Context Rot]] sources; see Open Questions.
- Five dimensions for the platform: recall, precision, filtering, entitlements and scale. He covers precision (for people), filtering (for both) and scale (for agents); entitlements were left for another talk (08:08, 11:25) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-18.jpg]]

### Precision: "Vault search is bad", so benchmark it

- Once the Vault was filled ("a heroic effort by our data and legal teams") recall stopped being the issue; the number one complaint became "Vault search is bad". The response: collect questions and find the best documents by hand, "including ones that looked helpful but weren't" (hard negatives). About 200 examples, under a week of work, "not fun or very glamorous, but it was very helpful" (08:19–09:00) ([08:44](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=524s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). See [[Eval Datasets]].
- Key metric: precision at 10 (of the top 10 results, how many are the right documents). The baseline was about 60%, "so the people were right". Five improvements followed (on a slide the capture did not keep), and "by the time we got done with agentic search" precision at 10 was 90–95% (self-reported; he first says "recall at 10", then corrects to precision) (09:09) ([09:09](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=549s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). See [[Agentic Search]].

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-08-44.jpg]]

### Filtering: post-filter, pre-filter, native

- Production traces showed that a query "almost always" carried a condition: as of a date, from a source, about an asset. That requires advanced filtering, which was their first major performance problem (09:32) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- Two classic ways to filter a vector database (slide 10:20, "diagram is illustrative") ([10:00](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=600s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]):
  - Post-filtering: search the whole index, then filter the top n by metadata. Fast, but recall can be low because the globally nearest results may not match the filter; the slide shows "~10% recall".
  - Pre-filtering: filter first, then compute distances for every match ("every result already existed on the date"). Very good recall, but can be very slow.
- They needed something in between, tried and then switched to [[turbopuffer]], whose "native filtering" looks only in the nearest clusters that contain matches and scores just those: fast like post-filtering with close to the recall of pre-filtering (10:30) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). See [[Metadata Filtering]].

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-10-20.jpg]]

### Scale: humans vs agents

- Human scale is "pretty pedestrian": 300 users, about 100 queries an hour, minutes to read the documents. Agents are "a few orders of magnitude beyond that, easily 100 plus queries a second, and agent swarms can hit thousands", and read documents in seconds; turbopuffer "handled that easily, too" (10:53–11:25) ([11:08](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=668s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

### Adoption: same habits, new home

- Covering all five dimensions "unlocked new workflows. It didn't change how people work": researchers still did not open the Vault every morning. "No matter how amazing the tools are, we can't just drop them on our investors' desks and expect them to be used" (11:35–11:58) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- Investors lived in email: research arrived from brokers, they subscribed to lists and filtered mail into folders. The Vault ported each habit: email became searchable in the Vault, subscribed lists became saved searches, folders became saved collections. Then new habits: ask questions across all of it, follow dynamic feeds by topic, and hand collections to agents for further action. "That's when we clearly had product market fit" (slide 12:40) ([12:40](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=760s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- After that users wanted it everywhere: chat, a phone app, Slack, the IDE, and the same access for agents, "including a CLI because agents love CLIs" (12:50) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-12-40.jpg]]

### What agent access enables

- Pocket Analyst, "our first AI analyst": hours of research in minutes, "for a few dollars", using the Vault. Researcher, its next generation, runs long-horizon financial research projects over days or weeks around the whole research circle (13:02–13:32) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- Custom models trained to reason over Vault data, combined with foundation models, feed systematic decisions: a Forecaster that produces AI-generated macro-relevant predictions, and investment signals built from the Vault that turn unstructured data into "structured, tradable strategies" (13:32) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

### Reactive to proactive: the Investor Workbench

- "The real prize": agents that are not a reactive resource answering questions but "proactive participants" steering professionals to what most needs their attention. In the Investor Workbench the agent is always on, tracks what matters to each investor, and proposes topics (14:10) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- A topic card ("AI impact on currencies", research theme Korea and Taiwan) carries an agent summary with inline citations, the internal and external evidence it drew on (an AIA analysis, a Zoom meeting, a Slack thread, a JPMorgan article, each tagged supports or mixed), and a "deeper examination on demand" link to the analysis tools; the investor decides to dig in or ignore it (14:56–15:21) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).
- When the investor digs in with the agent, the results of that collaboration are captured back into the Vault automatically (15:29) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-28.jpg]]

### The Vault compounds

- "The Vault enables compounding": it puts internal and external evidence in front of investors and agents and "automatically captures the synthesis that they generate and puts it back in the corpus for the next turn". The reasoning-engine diagram has the Vault (unstructured) and market history (structured) feeding LLM-based and tabular causal understanding, diagnostics and a "compound memory", in a perception, hypothesis, investigation, synthesis, learning cycle (15:44) ([15:44](https://www.youtube.com/watch?v=CLve4Nx_RwI&t=944s)) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]). See [[Memory Engineering]].
- Closing question: "Does your AI know what's going on in the world? And does it remember what your firm has learned about it?" (16:16) ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]).

![[raw/assets/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa/00-15-44.jpg]]

## Entities

- [[Bridgewater]]: the firm; the Vault, AIA, Pocket Analyst, Researcher, Forecaster and Investor Workbench are its internal systems. Speakers Sam Green and [[Aaron Linsky]] are named there; Linsky has a page since his second talk.
- [[turbopuffer]]: the vector database they switched to for native filtering and agent-scale query load.

## Concepts

- [[Retrieval Engineering]]: hub for the line.
- [[Metadata Filtering]]: post-, pre- and native filtering; time as part of the query.
- [[Hybrid Search]]: the vector-search side and where filters apply.
- [[Agentic Search]]: credited for the last step to 90–95% precision at 10.
- [[Eval Datasets]]: a 200-example hand-labelled retrieval benchmark with hard negatives.
- [[Retrieval-Augmented Generation]]: open web vs a curated, time-aware corpus behind the same LLM.
- [[Ontology Engineering]]: documents tagged to the firm's ontology (countries, concepts, markets, time period).
- [[Memory Engineering]]: synthesis written back into the corpus as firm memory.
- [[Context Rot]]: the "agents attend to anything you hand them" claim against it.

## Notable Quotes

- "It takes great data and the right connectors to make agents impactful." (Green, 06:38)
- "Agents are a different kind of reader. They're far less sensitive to precision. If the data is there, they'll find it." (Linsky, 07:30)
- "The number one complaint was Vault search is bad. As a product owner, it's painful to hear that, but my response was let's benchmark it." (Linsky, 08:25)
- "No matter how amazing the tools are, we can't just drop them on our investors' desks and expect them to be used." (Linsky, 11:45)
- "Does your AI know what's going on in the world? And does it remember what your firm has learned about it?" (Green, 16:16)

## Transcript Corrections

- 00:14 "Erin Lensky" → "Aaron Linsky" (slide, description)
- 01:44 "Ayla, the artificial investment associate" → "AIA, the artificial investment associate" (slides "AIA's reasoning engine", "AIA Labs")
- 10:30, 11:20 "Turbo Puffer" → "turbopuffer" (VOCABULARY.md, wiki page)
- 13:24 "the researcher" → "Researcher" (slide: product name)

## Open Questions

- What were the five improvements that took precision at 10 from about 60% to 90–95%? The slide that listed them was not kept in the capture, and the talk names only agentic search as the last one; how much each step added is not reported.
- Do agents need precision? Linsky says agents are "far less sensitive to precision" and attend to anything handed to them; the wiki's [[Context Rot]] sources measure degradation as irrelevant input grows, and Stephanie Jarmak found grep-style search pulling in 295 files for 6 relevant ones ([[Agentic Search]]). Inference: his claim may hold for 10-result lists and not for the hundreds of documents an agent swarm reads.
- Ranked-list metrics: Bridgewater's key metric is precision at 10 ([[raw/retrieval/ai-engineer/2026-10-24-how-bridgewater-turned-100-million-documents-into-an-edge-sa]]), while Bergum calls nDCG@10 "kind of dead" for agents and scores trajectories by task success ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]). Bridgewater frames precision as the human consumer's need, which may reconcile the two.
- The talk does not say which retrievers sit under Vault search (BM25, vectors, both) beyond a vector database with filtering, nor how entitlements (permissions per document) are enforced; entitlements were promised for another talk. Update (2027-01-01): that talk is [[2026-10-25 Can Your AI Analyst Keep a Secret]] (Linsky with turbopuffer's CTO): per-document users and groups, filtered on every query with native filtering, 120 ms P90 (vendor-reported).
- The "~10% recall" for post-filtering is on a slide marked illustrative; no measured recall or latency for the three filtering strategies is given.
- Possible source for another line: how Bridgewater turns unstructured data into tradable signals and trains custom models over the Vault (13:32) is outside retrieval and only named.
