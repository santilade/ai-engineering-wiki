---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod/00-06-10.jpg]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]", "[[raw/self-hosting/ai-engineer/2026-09-19-whats-new-in-inference-engineering-philip-kiely-baseten]]", "[[raw/software-factories/ai-engineer/2026-04-24-full-walkthrough-workflow-for-ai-coding-matt-pocock]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/retrieval/ai-engineer/2026-09-16-the-unreasonable-effectiveness-of-bm25-for-agentic-search-jo]]", "[[raw/retrieval/ai-engineer/2026-09-16-if-we-want-them-to-do-knowledge-work-design-them-as-knowledg]]", "[[raw/retrieval/ai-engineer/2026-06-09-rag-is-dead-right-kuba-rogut-turbopuffer]]", "[[raw/retrieval/ai-engineer/2026-07-22-crabrag-why-automated-assistants-need-graph-memory-not-more]]", "[[raw/retrieval/ai-engineer/2026-10-07-grep-or-embeddings-agentic-search-over-company-documents-geo]]", "[[raw/self-hosting/ai-engineer/2026-09-08-deep-dive-on-llm-inference-at-scale-harshul-jain-audible-tan]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]", "[[raw/self-hosting/ai-engineer/2026-10-28-stop-guessing-your-vllm-config-benchmarking-llms-on-runpod-c]]", "[[raw/retrieval/ai-engineer/2026-10-18-insurance-claims-are-ais-messiest-data-problem-denys-linkov]]", "[[raw/retrieval/ai-engineer/2026-04-08-openrag-an-open-source-stack-for-rag-phil-nash]]"]
related: ["[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Quantization]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Gemma]]", "[[GPU Kernels]]", "[[Local Inference]]", "[[Small Language Models]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Revolut]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-09-19 The Frontier AI Inference Cloud for Agents]]", "[[FriendliAI]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[Philip Kiely]]", "[[2026-04-24 Full Walkthrough Workflow for AI Coding]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Long-Running Agents]]", "[[Retrieval Engineering]]", "[[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]", "[[2026-09-16 Design Agents as Knowledge Agents]]", "[[2026-06-09 RAG Is Dead Right]]", "[[2026-07-22 CrabRAG Graph Memory Not More Tokens]]", "[[Graph RAG]]", "[[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[KV Cache]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-10-28 Stop Guessing Your vLLM Config]]", "[[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]", "[[2026-04-08 OpenRAG an Open-Source Stack for RAG]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, long-context, attention, inference, kv-cache, retrieval]
aliases: [Long-Context Models, Million-Token Context, 1M Context, Context Window Length, Context Length, Sparse Attention, Long-Context Serving]
---

How long a context window a model can use, and what it costs to serve. Model makers push toward 1M tokens and beyond for agents ([[MiniMax]]). Operators and harness builders report that quality degrades and KV-cache cost grows long before the limit ([[Revolut]], [[Daniel Han]]). This page collects the arguments, the architectures and the serving costs. For quality loss as the window fills, see [[Context Rot]]. For keeping the window short, see [[Context Compaction]].

## Explanation

- **Two costs grow with length.** Attention compute grows quadratically, because each token relates to every other ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). The KV cache, which is "lossless" memory, grows linearly with input ([[2026-09-19 What's New in Inference Engineering]]). On a self-hosted deployment the KV cache is what limits concurrency: Revolut moved GLM from TP4 to TP8 because TP4 did not leave "enough KV cache" ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]).
- **Agents generate long contexts.** Tool responses and multiple rounds overflow short windows, which is MiniMax's case for a working 1M context ([[2026-09-04 Why AI Agents Need Million-Token Context]]). FriendliAI's coding-agent traffic peaks around 50k to 100k prompt tokens, with a tail past 600k ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]).
- **History.** GPT-2 had 1,024 tokens. Linear-attention research faded once FlashAttention made exact attention efficient through better kernels, and sparse attention brings the field back to first principles (Thomas Wolf) ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

## Positions

| Who | Position | Source |
|---|---|---|
| MiniMax (Olive Song) | Agents need a functional 1M context. MiniMax-01 and M1 already handled 10M-token tasks, though not agentically | [[2026-09-04 Why AI Agents Need Million-Token Context]] |
| Revolut (David Abitbol) | "Long context is a scam". Serve 256k, because 1M "costs KV cache, little gain" | [[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]] |
| Daniel Han | On 1M models, compact at "maybe maximum 600k". In his MRCR-style chart, open models degrade faster than closed ones | [[2026-07-17 Special Topics in Kernels RL and Reward Hacking]] |
| Matt Pocock (after Dex Horthy) | The 1M window "shipped a lot more dumb zone". Fine for retrieval, "less good for coding" | [[2026-04-24 Full Walkthrough Workflow for AI Coding]] |
| Ignacio Martinez | "A bigger window is not the fix". Compact ahead of the limit | [[2026-09-18 Total Recall Agent Memory and Harness Engineering]] |
| Tejas Kumar | Compact by price: at 1M, compacting near 900k means "you've already paid way too much" | [[2026-12-03 Build a Coding Agent Harness From an Empty Loop]] |
| Jo Kristian Bergum (Hornet) | About 350K tokens before quality degrades (his opinion), "one floppy disk" of context; even perfect models need retrieval to pick that slice | [[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]] |
| Benjamin Clavié (Mixedbread) | "Context is a finite resource": even a 100M-token window would be expensive and not hold half of one US state's legal code, so orchestrate search with sub-agents | [[2026-09-16 Design Agents as Knowledge Agents]] |
| Jeff Dean (Google), as relayed by Kuba Rogut (turbopuffer) | Bigger windows alone are not enough; "staged retrieval" narrows a trillion tokens to 10 million, then to the million you need: "you don't need a trillion at once, you need the right million" (secondhand, via a post on X) | [[2026-06-09 RAG Is Dead Right]] |
| Stephen Chin (Neo4j) | Not more tokens: his agents load 100k+ tokens a round by re-reading markdown memory; anything that "doesn't fit into the 1 million context window" needs graph memory (vendor talk) | [[2026-07-22 CrabRAG Graph Memory Not More Tokens]] |
| George He (LlamaIndex) | "More context, bigger bills": every token costs GPU memory and compute on every query (slide: ~40 GB for one 128K context, per NVIDIA; time to first token more than 2x slower per doubling, per Meta); retrieve the chunks that matter instead (vendor talk) | [[2026-10-07 Grep or Embeddings Agentic Search Over Company Documents]] |
| Anthropic workshop | With 1M context GA, moved its harness to one continuous session with compaction; fresh vs continuous is "up to your use case and your evals" | [[2026-05-18 Build Agents That Run for Hours]] |

Inference: the sources disagree less than the slogans suggest. MiniMax argues that a model *can* use 1M tokens cheaply with sparse attention. Revolut argues that *serving* a dense-attention model at 1M wastes KV cache for its coding workload. Han, Pocock and Martinez argue that quality drops well before the window is full.
- Claims files do not fit (Denys Linkov, Wisedocs, 2026): an 8 GB PDF or a 50,000-page record cannot be handed to a model like a 10-page PDF; Wisedocs' MLCR benchmark measures medical long-context reasoning, where completeness "is still not solved across most model providers" ([[2026-10-18 Insurance Claims Are AI's Messiest Data Problem]]).

## Architectures for long context

- **Sparse attention (MiniMax MSA)**: an index branch picks the blocks of context that matter, and a sparse attention branch computes attention only over them. MiniMax calls it scalable and simple, credits it (with the small active parameter count) for M3's low cost, and says an intern designed it ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- **Grouped-query plus sliding-window attention (Gemma 4)**: 5:1 local sliding-window to global layers, with 8 queries per KV head on global layers and 2 on local ones, to cut memory at 256K context ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].
- **Tools instead of a window (small models)**: Liquid AI proposes a recursive language model environment, where the model runs Python over the context, to make up for small models' weak long context ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models]].
- **The attention-variant spectrum** (Tanmay Sah, June 2026 workshop): MHA, MQA (one shared KV head, quality suffers), GQA ("no measurable quality loss", the baseline in Mistral, Llama, Qwen), MLA (latent K and V; about 14x less KV than MHA on the workshop's example, after a live correction from 56x) and sparse attention (DeepSeek Sparse Attention), plus linear attention, Mamba and sliding windows; quality, memory efficiency and throughput form a triangle where "no single corner beats all the others" ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[KV Cache#Shrinking the cache]].

- Hybrid linear-attention models are fragile under quantization: quantized linear-attention layers look fine on short tests but turn long-context output into gibberish ([[Daniel Han]], August 2026) ([[2026-08-07 Compression at the Edge]]). See [[Quantization#Dynamic quantization]].

## Serving long context

- Cap the served length to the workload: Revolut serves 256k on GLM and treats context length as a tuning parameter alongside TP degree and cache hit rate ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference#Tuning parameters]].
- Make the cache fit and move: tiered KV cache (GPU, host, disk), cache-aware routing and prefix caching ([[2026-09-19 The Frontier AI Inference Cloud for Agents]]), and KV-aware routing, offloading and sharing ([[2026-09-19 What's New in Inference Engineering]]). See [[Prompt Caching]].
- Compress the cache: TurboQuant's 4-bit KV cache frees memory for longer local contexts but cuts TPS by more than half at data-center scale. Learned KV compaction such as Baseten's STILL aims at near-lossless compression ([[2026-09-19 What's New in Inference Engineering]]). See [[Quantization#KV cache quantization (TurboQuant)]], [[Context Compaction]].
- KV cost per token sets the price of context: Mistral 7B needs about 131 KB per token, 0.5 GB per user at 4K and 2.1 GB at 16K, so context length and concurrent users trade one for one on a fixed GPU ([[2026-09-08 Deep Dive on LLM Inference at Scale]]). See [[KV Cache#Sizing the cache]].

- Half the design context in practice: Kimi K3 is built for 1M tokens, but one 8xB300 pod serves 524,288, which Runpod's coding-agent users find enough for long tasks; "long context is where knobs bite hardest" (slide, October 2026) ([[2026-10-28 Stop Guessing Your vLLM Config]]). Compare Revolut's 256K choice on [[Self-Hosted Inference#Tuning parameters]].

## Related Ideas

- [[Context Rot]]: quality loss as the window fills; the main argument against relying on long context.
- [[Context Compaction]]: the harness-side and KV-side alternatives to a longer window.
- [[Long-Running Agents]]: the workload that produces long contexts.
- [[Graph RAG]]: structured memory as the alternative to loading more into the window ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]).

## Open Questions

- **How big is the usable window?** Bergum puts it at about 350K tokens before quality degrades, as an opinion, and argues that retrieval decides what goes in at any size ([[2026-09-16 The Unreasonable Effectiveness of BM25 for Agentic Search]]), against MiniMax's functional 1M ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- **1M versus 256k.** MiniMax says agents need a functional 1M context ([[2026-09-04 Why AI Agents Need Million-Token Context]]). Revolut says "long context is a scam" and serves 256k ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Han's limit is about 600k ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). No source measures task success against served context length on one workload, or compares the KV cost of a sparse-attention model with a dense one.
- Does MiniMax's sparse attention reduce KV-cache memory, or only attention compute? The talk does not say ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
- "Functional" 1M context has no benchmark in the MiniMax talk, and MiniMax M3 is not on Han's long-context chart.
- **More tokens or graph memory?** Chin argues that re-reading flat memory wastes tokens and that data beyond a 1M window needs a graph ([[2026-07-22 CrabRAG Graph Memory Not More Tokens]]); MiniMax argues agents need a functional 1M window ([[2026-09-04 Why AI Agents Need Million-Token Context]]). Chin's demo compares graph with a vector store, not with a long window over the same notes.
