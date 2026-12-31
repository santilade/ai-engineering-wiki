---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-04-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-07-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-08-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-09-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-11-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-14-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-17-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-20-10.jpg]]"]
related: ["[[Fine-Tuning]]", "[[Post-Training]]", "[[LLM-as-Judge]]", "[[Eval Datasets]]", "[[Retrieval Engineering]]", "[[Vector Databases]]", "[[Memory Engineering]]", "[[Context Graphs]]", "[[Inference Economics]]", "[[Small Language Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, distillation, retrieval, recommendations, agent-memory]
aliases: [Distill the LLM Don't Serve It, DoorDash Search and Personalization]
---

A 22-minute World's Fair talk (LLM RecSys track, 30 June 2026; posted 25 September 2026) by Raghav Saboo, staff ML engineer and tech lead for search and personalization at DoorDash. Discovery's bottleneck is semantic understanding, not engagement; DoorDash does the expensive LLM reasoning once, offline, and distills it into four shared primitives that small, fast production models serve: graded relevance labels, semantic IDs, consumer memory and steerable generated collections. All metrics are DoorDash's own online A/B and offline results. Video: https://www.youtube.com/watch?v=ACPEpji5NV4

## Key Points

### The claim

- Marketplace discovery used to be treated as engagement optimization; as DoorDash grows into grocery, retail, pets and gifting, shoppers bring broad, multi-session missions ("I just adopted a puppy, what do I need this week?") that span several models. Four primitives map that journey: supervision, catalog semantics, semantic personalization and steerable content generation (00:47–03:14) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

### 1. LLM supervision: graded relevance

- Engagement ranks the wrong pasta: for "gluten-free pasta" popular regular spaghetti and gluten-free bread show up; the target is graded relevance (gluten-free pasta high, chickpea pasta a substitute, spaghetti fails the constraint). Human labels are expensive, slow and go stale; behavioural signals are biased by exposure, position, price, promotions and previous models. LLMs supply "a scalable reasoning signal" (03:27–04:44) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-04-44.jpg]]

- Building the labeler (slide 04:44): about 600K human-labeled query-item pairs on a 0/1/2 scale; an engagement audit re-judges "irrelevant" labels on items in the top 50% of add-to-cart or conversion rate with a larger LLM (GPT-4o, o3) and more granular prompts; query-to-taxonomy reconciliation takes the higher label when the item's category is valid for the query; then fine-tune gpt-4o-mini on the audited gold set, sampled to match production label proportions for calibration. Run offline over the full query × catalog log, it labels 100M+ pairs at 89% three-class accuracy and 98% within-one on a 105K holdout, one shared target for retrieval and ranking (04:46–06:11) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[LLM-as-Judge]], [[Eval Datasets]].

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-07-58.jpg]]

- Retrieval (slide 07:58): standard embeddings collapse exact matches, substitutes and complements together. Stage 1 (mine): a Siamese two-tower encoder with multi-level supervised contrastive loss, then ANN search plus LLM filtering mines hard negatives (label 0 ranked high) and hard positives (label 2 ranked low); stage 2 (refine): fine-tune with multi-level circle loss on the mined, relabeled curriculum. The relevance-2-vs-1 margin went from 0.10 to 0.18 ("re-labeling the mined hard cases, not just mining them, widens the gap"); offline NDCG@10 relevance +2.3%, online add-to-cart +2.5%, conversion +1.1%, gross order value +0.9% (06:22–08:00) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[Vector Databases]].

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-08-58.jpg]]

- Ranking (slide 08:58): an ordinal relevance tower trained on the LLM labels joins the CTR, add-to-cart and conversion towers on shared bottom layers, so semantic fit is learned in the same pass; a unified value function S = α·CTR + β·ATCR + γ·CVR + (1−α−β−γ)·rel tunes the engagement-relevance trade-off per surface with no online LLM call. Relevance NDCG@10 0.812 → 0.962, add-to-cart +1.16%, conversion +1.10%, gross order value +0.50% (08:00–09:00) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).
- "Distill, don't replace": the LLM does not replace retrieval and ranking; its reasoning is distilled into the production architecture, which keeps business and system objectives (09:00–09:30) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[Fine-Tuning#Distillation]].

### 2. Catalog semantics: semantic IDs

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-09-48.jpg]]

- A few billion store-level items have SKU IDs that say nothing semantically and a human taxonomy that is too coarse ("sauces > hot sauces" says nothing about how specific brands relate). Semantic IDs give each item a short hierarchical code learned from the data: prefixes capture broad neighbourhoods, later tokens finer splits (hot sauces separating into Mexican, Caribbean, Korean with zero labels), comparable by prefix and usable by every model (09:31–11:50) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-11-50.jpg]]

- What they solve (slide 11:50): cross-category links (chips, salsa and guacamole in different taxonomy branches share a prefix), cold start (a new item gets its ID on day one from title and image, added as sparse ID features with n-gram and byte-pair encoding of the tokens), tail coverage (sparse items inherit neighbours' signal) and a catalog audit (where ID and human label disagree, the label is usually wrong) (11:50–12:55) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).
- Results (online A/B): as ranker features, search MRR +4-5%, net-new item conversions +3.48%, gross order value +0.28%, add-to-carts +0.51%; for query reformulation, mapping a query to its semantic-ID neighbourhood keeps suggestions grounded in inventory ("sriracha" → "chili garlic sauce", sambal oelek, gochujang), search conversion MRR +0.6% (12:56–14:05) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

### 3. Consumer memory

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-14-18.jpg]]

- User embeddings capture behaviour but not why, and LLMs cannot read them, so DoorDash keeps an LLM-native, inspectable consumer memory at three timescales: long-term (durable preferences from orders, searches, browsing, support), real-time (cart state, active searches) and stated preferences from agentic interactions such as Ask DoorDash (14:05–15:55) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[Memory Engineering]].
- Memory blocks (dietary, dining, substitution preferences, extensible) are materialized three ways: human-readable text, embeddings for retrieval and ranking, and graph or hierarchical structures, assembled into composite memory objects for both ML models and LLMs (15:55–17:04) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-17-52.jpg]]

- Context graph (slide 17:52): consumers, brands, taxonomies, merchants and extracted keywords as typed nodes; multi-hop walks reach items never purchased, and Context GNN embeddings beat the production retriever's relative retrieval AUC by 11-13% across taxonomy levels (L3 0.725 → 0.818) and 3% at brand level, closing the sparsity gap at fine-grained levels (17:04–17:55) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[Context Graphs]].
- Memory feeds personalized collections, agentic personalization in Ask DoorDash, and features in retrieval and ranking models (17:55–18:20) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

### 4. Steerable content generation

- The same inputs (semantic IDs, memory blocks, graded relevance, prompts, constraints) feed a family of models (LLMs, small language models, traditional models) that emit different output shapes: ranked semantic-ID lists, carousel titles, sub-copy, across conversational, notification, store page, search and cart surfaces (slide 19:04) (18:22–19:05) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door/00-20-10.jpg]]

- Personalized store-page collections (slide 20:10): an offline LLM reads each consumer's memory and generates the whole collection (title, subtitle, search intents behind each row): plant-based affinity → a plant-based pantry row, a cat-only household → cat dry food, a pantry-stocking session → staples first, a sale window → deals. Being batch and offline, items are still hydrated and ranked by the existing stack. A/B in pets: about 1% pet-product order rate (19:05–20:48) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]).

### Takeaways

- Discovery is a semantic-understanding problem, not only engagement; distill LLM reasoning offline into labels, semantic IDs and memory and let smaller, faster models serve it: "the online LLM call is often not the product architecture you need"; shared representations create many use cases (20:48–21:43) ([[raw/self-hosting/ai-engineer/2026-09-25-distill-the-llm-dont-serve-it-search-personalization-at-door]]). See [[Inference Economics]].

## Entities

- DoorDash and the speaker have no pages; gpt-4o-mini, GPT-4o and o3 are the label models.

## Concepts

- [[Fine-Tuning]], [[Post-Training]], [[LLM-as-Judge]], [[Eval Datasets]], [[Retrieval Engineering]], [[Vector Databases]], [[Memory Engineering]], [[Context Graphs]], [[Inference Economics]], [[Small Language Models]].

## Notable Quotes

- "The online LLM call is often not the product architecture you need." (21:16)
- "We're not replacing the retrieval and ranking system with an LLM, but rather distilling the reasoning and understanding into [the] production ranking architecture." (09:00)

## Transcript Corrections

- 00:14 "Ragav" → "Raghav Saboo" (title)
- 00:28 "Rexus" → "RecSys" (track name on slide)
- 05:17 "GPD 40 mini" → "gpt-4o-mini" (slide 04:44)
- 10:15 "hoof or franks or tobasco" → hot sauce brands (Huy Fong, Frank's, Tabasco on slide 09:48; context)
- 11:50 "engram and bite parent coding" → "n-gram and byte-pair encoding" (context)
- 13:20 "sambell Ole" → "sambal oelek" (slide 11:50)
- 18:28 "Gord Dash", throughout "Door Dash" → "DoorDash" (title)

## Open Questions

- Active users in pets: spoken "6%", slide 20:10 "~0.6%"; the slide is taken as the claim.
- The description says semantic IDs "raised ranking MRR by 4-5%"; the slide labels it "search MRR" in an online A/B, alongside a separate +0.6% "search conversion MRR" for reformulation.
