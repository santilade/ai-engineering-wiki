---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/assets/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s/00-02-10.jpg]]"]
related: ["[[MiniMax]]", "[[Long Context]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Pretraining]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[GPU Kernels]]", "[[Multi-Agent Systems]]", "[[Fable]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[Model Routing]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, open-weight-models, long-context, attention, multimodal, llm-models]
aliases: [Why AI Agents Need Million-Token Context, Thomas Wolf Olive Song MiniMax Interview, MiniMax M3 Fireside Chat]
---

A 21-minute on-stage interview at the AI Engineer World's Fair in San Francisco (June 2026; posted 4 September 2026). Thomas Wolf (co-founder and Chief Science Officer of Hugging Face) interviews Olive Song (RL Lead at [[MiniMax]]) about MiniMax M3. M3 is an open-weight MoE of about 400B total parameters that MiniMax pitches as the first open model with a working 1M-token context. Its MiniMax Sparse Attention (MSA) has an index branch that picks the context blocks that matter and a sparse branch that attends only to those, and the model was trained multimodal (text, image, video) from the first step. Song argues agents need long context because tool responses and multi-round interaction quickly overflow short windows ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). Video: https://www.youtube.com/watch?v=5Cxe5dv2Xlw

There are no slides: every claim is spoken, and the numbers are self-reported by MiniMax. The talk argues for 1M-token context, which runs against [[Revolut]]'s "long context is a scam" view of serving ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See Open Questions.

![[raw/assets/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s/00-02-10.jpg]]

## Key Points

### The open-model race (Wolf's framing)

- Wolf ranks GLM as "current number two" on the Artificial Analysis leaderboard and MiniMax as number four. He leaves [[Fable]] out of the ranking "because nobody can use it" ([00:39](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=39s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). Inference: the leaderboard name is corrected from "artificial intelligence leaderboard".
- He calls MiniMax one of China's "AI dragons", alongside DeepSeek, Moonshot (Kimi) and Z.ai (GLM), all "fighting for the first spot". He says M3, released in June 2026, was the top open-source model at the time (01:38) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[Open-Weight Models]].
- He says M3 is "still, I think, the only top five model open-source model that is actually multimodal" (03:25) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).

### MiniMax M3 at a glance

| Property | Value (as stated) |
|---|---|
| Size | "around 400 billion total parameters and 20 billion activated" (Song, 02:34); "428 billion parameters, 23 active" (Wolf, 12:50) |
| Context | 1M tokens, "actually functional" (Wolf), via MiniMax Sparse Attention (MSA) |
| Modalities | text, image and video understanding, native from the first training step |
| Strengths claimed | coding, agentic tasks, long context, multimodal understanding; "how cheap it is" |
| Release | June 2026, open weights on Hugging Face |

Source for the table: ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). The two parameter counts disagree; see Open Questions.

- Song says the three goals (coding and agentic capability, longer context, multimodal understanding) were combined on purpose because "they will be very important in future AI applications" ([02:54](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=174s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).

### Why agents need long context

- History: MiniMax-01 and MiniMax-M1 could already do tasks over 10 million tokens of context, but they were not agentic. Song's example is dumping in a book and asking for a review ([04:12](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=252s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- The argument: once an agent interacts with "the whole environment", gets all the tool responses and runs multiple rounds, "shorter context wouldn't be enough to perform the complex task". So for M3 the team said "we have to have our longer context back" ([04:37](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=277s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[Long Context]].
- Inference: this is the same workload shape [[FriendliAI]] measured for coding agents, with prompts peaking around 50k to 100k tokens and a tail past 600k ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).

### MiniMax Sparse Attention (MSA)

- Design, "from a higher level": an **index branch** selects "what matters more in the context", and a **sparse attention branch** performs the attention calculation only on the selected blocks. The team chose it because it is "scalable and had a simple design", so they can scale the context length now and the model size later ([05:14](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=314s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- MiniMax published the technique and shared it "extensively" (Wolf, 03:46) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). The talk does not name the paper.
- Wolf's history of attention: the N² cost drew a lot of work on linear attention, but "all of these disappeared" when FlashAttention showed that what was needed was more efficient [kernels]. Now the field is back to first principles on attention ([06:03](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=363s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[GPU Kernels]].
- Scale: GPT-2 had 1,024 tokens. Wolf says Jeff Dean pitched him "a trillion token attention". Song says ultra-long context is worth exploring but needs architecture and hardware research together (06:22) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Cost: Wolf credits M3's low price partly to sparse attention and partly to its small active size. He also says OpenAI cut its inference bill "by half", which he guesses came from more efficient attention processing ("we don't know how") ([06:56](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=416s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Song sees "a lot of work" still to do in architecture and inference optimization, especially for tasks that are "very [cost] sensitive but require very strong capabilities" (07:30) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). Inference: "task sensitive" in the captions is read as "cost sensitive".
- An intern designed the MSA architecture. Song says that is unusual because in some labs interns lack access to data and work ([07:57](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=477s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).

### Native multimodality from the first step

- The usual recipe adds vision after text pretraining with adapters. MiniMax found this "would actually harm the text performance", and vision did not converge well because the model has already converged toward text understanding. It is also not scalable as the data grows ([10:28](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=628s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[Pretraining]].
- Adding vision partway through pretraining (continued pretraining) is "very recipe sensitive": it changes with architecture, data mix and learning rate, and conclusions do not transfer to a larger model (11:20) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- So MiniMax trains multimodal from the very first step. Many labs that try this see the model collapse after a few steps, on both text and vision. MiniMax says it solved this with ViT work, interleaved natural data that keeps images and videos in place instead of masking them out, careful cleaning and masking, and "very good reward modeling" ([12:08](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=728s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Use cases Song names: reading a PowerPoint or an unstructured report, or understanding a long video and then acting with tools. Wolf's example is an agent that watches a YouTube tutorial on your coding tools. Wolf calls multimodality in coding agents "underexplored" ([17:32](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=1052s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Inference: a natively multimodal open model is the opposite trade-off to Revolut's. Revolut serves text-only GLM and routes images to Gemini ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).

### Scale, research organization and products

- Larger models are coming: "definitely" past a trillion parameters, because some tasks need more parameters (13:09) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Research process: after a release anyone can play with the model, write their own evals, find weaknesses and propose a project. Others join, the work runs for weeks or months (architecture takes longest, including redoing pretraining evals), and what works ships in the next training run ([08:29](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=509s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- Origins: a model that understands all modalities was the CEO's plan "on the first day", before ChatGPT. Apps came later so people could experience the models without an API. MiniMax's apps reach "more than 300 million people around 200 countries" and "over a million companies" (self-reported) (13:55) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- MiniMax began open-sourcing on Hugging Face in January 2025, "18 month ago" (Wolf, 13:28) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).

### Open-sourcing and community feedback

- Song says the model research team "always hope[s] to open source the models", because community feedback on performance and PRs to whatever they open-source flow into later versions ([15:56](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=956s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). She answered "personally, and also for the model research team", which is not a company commitment.
- What she asks users to report: issues, especially with multimodality ("it might have some flaws right now"), and feature requests such as a thinking-effort control (16:40) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).

### Agents automating the research

- MiniMax builds its own research harnesses, and "a lot of our workflows are automated". Frontier models now take on [kernel optimization], [post-training] other models and building data, and Song says M3 is good at "longer horizons and [kernel optimizations]". Harnessing those capabilities makes iteration faster ([18:30](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=1110s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[GPU Kernels]]. Inference: the three bracketed terms are reconstructed from garbled captions.
- M3 is already helping build M3.1 (19:28) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]).
- What's next: multi-agent systems and model routing, which allow more complex tasks and also show "what the models are capable and not capable of" ([19:55](https://www.youtube.com/watch?v=5Cxe5dv2Xlw&t=1195s)) ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). See [[Multi-Agent Systems]], [[Model Routing]].

## Entities

- [[MiniMax]]: Chinese AI lab behind M3, MiniMax-M1 and MiniMax-01, and consumer apps.
- Olive Song (RL Lead at MiniMax; earlier a PhD student in Yann LeCun's lab at NYU) and Thomas Wolf (Hugging Face co-founder and CSO): the speakers. They get no pages of their own because this source is their only appearance in the wiki. Hugging Face appears on many pages but still has no page.
- Plain text (no page): DeepSeek, Moonshot (Kimi), Z.ai (GLM), Artificial Analysis, Jeff Dean, OpenAI, GPT-2, FlashAttention, JEPA, ChatGPT. Also [[Fable]], left out of Wolf's ranking.

## Concepts

- [[Long Context]] (the 1M-token argument, sparse attention), [[Context Rot]], [[Context Compaction]], [[Prompt Caching]] (KV cost)
- [[Open-Weight Models]], [[Self-Hosted Inference]], [[Pretraining]] (native multimodality), [[GPU Kernels]]
- [[Multi-Agent Systems]], [[Model Routing]]

## Notable Quotes

- "Shorter context wouldn't be enough to perform the complex task." (Song, 04:57)
- "It has an index branch that selects on a higher level what matters more in the context and then we have a sparse attention branch that performs the calculation on the selected blocks." (Song, 05:14)
- "We discovered we just needed more efficient [kernels]." (Wolf, 06:08)
- "The architecture was actually designed by an intern." (Song, 08:12)
- "What we found out was that that would actually harm the text performance." (Song, on adding vision after text pretraining, 10:54)

## Transcript Corrections

- 00:33, 20:09 "Olive", "Alif" → Olive (Song) (description)
- 00:39 "artificial intelligence leaderboard" → "Artificial Analysis leaderboard" (Inference: context; Artificial Analysis appears on [[Open-Weight Models]])
- 01:04 "Jan LeCun" → "Yann LeCun"; "J Pa" → "JEPA" (context)
- 01:38 "Deep Seek" → "DeepSeek"; "Moonshot who does Kimi Z and GLM" → "Moonshot, who does Kimi, [Z.ai] and GLM" (VOCABULARY.md: Z.ai makes GLM)
- 03:46, 07:23 "Minimax pass attention", "Min Max Fast Attention", 06:56 "this part attention", 07:57 "this part of" → "MiniMax Sparse Attention" / "sparse attention" (speaker's own term at 03:00 and 05:14)
- 04:12 "Minimax M1 and Minimax 01" → "MiniMax-M1 and MiniMax-01" (context)
- 06:08 "flash attention" → "FlashAttention"; "more efficient camera" → "more efficient [kernels]" (Inference: context)
- 06:56 "Open AI" → "OpenAI"; "processing around tensions" → "processing around [attention]" (context)
- 07:30 "very task sensitive" → "very [cost] sensitive" (Inference: context)
- 08:29 "Min Max" → "MiniMax" (context)
- 12:08 "VIT" → "ViT" (context)
- 18:30 "capability less kernel optimization" → "capabilities like kernel optimization"; 18:57 "post string other models" → "[post-train] other models"; 19:00 "coronal organizations" → "[kernel optimizations]" (Inference: context)

## Open Questions

- **Conflict on context length.** MiniMax argues agents need a working 1M-token context and built M3 around it ([[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]). Revolut, serving GLM to 2,000 engineers, calls long context "a scam": 256k "is really what you need", and 1M "costs KV cache, little gain" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Han advises compacting at "maybe maximum 600k" on 1M-context models because recall degrades ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). The two views may fit together: MiniMax argues about model capability and per-token cost under sparse attention, while Revolut argues about serving a dense-attention model where every long session holds KV cache. Neither shows a long-context eval or a KV-memory figure. Unresolved; see [[Long Context#Open Questions]].
- Does MSA cut KV-cache memory, or only attention compute? Selecting blocks for the attention calculation does not by itself mean the full KV cache is not stored. The talk gives no memory or throughput numbers.
- "Actually functional" 1M context is asserted with no benchmark. Han's MRCR-style chart shows open models degrading faster than closed ones at long context, but M3 is not on it ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Parameter count: Song says about 400B total and 20B active, Wolf says 428B and 23B active. The model card would settle it.
- Wolf's claim that OpenAI halved its inference bill, and his guess about why, has no source in the talk.
- Possible new line: MiniMax's open research culture (anyone proposes a project after a release; an intern designed the attention) belongs to research-organization practice more than to self-hosting.
