---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-04-42.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-12-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-16-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-21-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-30-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-32-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-34-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-35-16.jpg]]"]
related: ["[[Baseten]]", "[[Responses API]]", "[[Inference Engines]]", "[[Prefill-Decode Disaggregation]]", "[[KV Cache]]", "[[Prompt Caching]]", "[[Context Compaction]]", "[[Self-Hosted Inference]]", "[[Harness Engineering]]", "[[Multi-Agent Systems]]", "[[Retrieval-Augmented Generation]]", "[[Memory Engineering]]", "[[Codex]]", "[[Claude Code]]", "[[OpenAI]]", "[[Anthropic]]", "[[NVIDIA]]", "[[Philip Kiely]]", "[[Peter Steinberger]]", "[[OpenClaw]]", "[[Claude Managed Agents]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-08-10 How Codex Works]]", "[[Inference Control Plane]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-engines, agent-harness, responses-api, kv-cache, software-factories]
aliases: [Keep the Harness Own Your Inference, Keep the Harness, Own Your Inference, vLLM Agentic API talk]
---

A 40-minute talk at the AI Engineer Code Summit (Workshop Room 4, 10 November 2026; posted 13 December 2026) by Francisco Javier Arceo, forward deployed engineer at [[Baseten]] and lead maintainer of the open-source vLLM Agentic API ([vLLM Agentic API docs](https://vllm-project.github.io/agentic-api/)). His claim: you can keep a frontier coding harness ([[Codex]], [[Claude Code]]) and still own inference, because most of what makes those harnesses work now happens on an opaque agentic server behind the API (state, compaction, server-side tools, retrieval, containers), and that layer can be rebuilt in the open in front of vLLM, SGLang, llm-d or Dynamo. Video: https://www.youtube.com/watch?v=8qaJcrhTraA

The speaker builds the project he presents, and his employer sells inference: the retrieval-parity claim is self-reported, and the demos ran on his own DGX Spark. Slides carry their own caveats ("illustrative", "not a measured speedup", "not blanket API parity"), and the page keeps them.

## Key Points

### Two runtimes in one agent loop

- A Codex bug fix looks like three steps (prompt, work, patch), but it is a loop across two runtimes: the client harness executes local tools (read a file, edit lines, run tests) and the server runs a second agent loop with its own tools, then hands tool calls back to the client (01:55–03:32) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Harness Engineering]].
- The [[Responses API]] is stateful: Codex opens a WebSocket session and sends only the marginal turn, not the full history, which saves network and gives the server hints for KV and prompt caching. Arceo says [[Anthropic]] adopted the same pattern with conversation threads on the Messages API "last week" (03:32–04:30) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- The slide splits two kinds of reuse that are easy to confuse: "Retained conversation history ≠ cached inference computation". History lets the task continue; the cache reuses prompt processing; "the next output is generated anew" (04:42) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-04-42.jpg]]). See [[Prompt Caching]], [[KV Cache]].

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-04-42.jpg]]

- Why open machinery: "that middle layer of the server is very opaque today", servers are "becoming increasingly agentic", and open research needs tracing, observability, guardrails and sandboxing for it; he names NVIDIA's OpenShell among the emerging sandbox projects (04:42–05:44) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Agent Observability]], [[Agent Sandboxing]].
- Managed agents are servers: [[OpenAI]] and Anthropic managed agents deploy the harness itself as a server, so a fleet of them "starts to sound like a complete distributed system" ("I hear Kubernetes whispering") (09:07–09:36) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Claude Managed Agents]], [[Agents as Distributed Systems]].

### What sits behind the endpoint

- His map of the "conceptual API surface" (from a June 2026 paper of his on server-side agentic behavior): the Responses API orchestrates item history and calls inference; around it sit Conversations (state across turns, branching and chaining, as in ChatGPT's sidebar), Compaction (context under a budget), Files and File processing (parse, chunk, ingest), Vector stores, Search, the Skills API, the Containers API and Tool execution (shell, functions, MCP) (10:26–14:09) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-12-20.jpg]]). The slide says "Conceptual API map, not implementation parity."

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-12-20.jpg]]

- "The API is becoming the runtime" (15:36): more of the work between model calls moves behind the API, in three groups: execute (web and file search, tools inside the request), manage context (history, compaction, preparing the next round) and build knowledge (parse, chunk, embed, index). OpenAI's Responses covers web and file search, compaction and vector stores; Anthropic's Messages covers server web search, compaction and conversation threads ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-16-46.jpg]]).
- Context management moves server-side because the models are trained on it: "It used to be that Codex and Claude Code would do compaction and state management client side, but increasingly that's moving to the server because the models can RL on them and they can do better than we can with our hard-coded approach" (15:36). He credits [[Philip Kiely]]'s talk the same day for "compaction is RL'd" (11:28) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Context Compaction]].
- Compaction API: it increments the response ID, writes a one-off summary of the past and continues from it; the compacted item gets its own ID (`cmp_01` in the example) (11:52, 17:16) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- Because the server handles these details, they can be trained: Hugging Face "recently announced" LoRA adapters that fit open-weight models to specific harnesses (17:16) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Fine-Tuning]].
- Memory: ChatGPT's memory is "basically a file search over your previous conversations that's run at the startup", in his reading; memory "is now becoming a core system, not just a single feature", needing search, conversation management, a persistence database and compaction (16:07, 21:34) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Memory Engineering]].
- Skills plus containers move us toward cloud agents: a skill (a markdown file) is uploaded to a managed container with a runtime and executed there, which is what Codex's cloud environments do (14:09–15:02) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Agent Skills]].

### vLLM Agentic API

- One agentic server for two API contracts: OpenAI-compatible `POST /v1/responses` and Anthropic-compatible `POST /v1/messages`, with protocol adaptation, conversation state and tool orchestration in between, in front of vLLM, SGLang, llm-d or Dynamo ("Contracts and supported features differ; this is not blanket API parity") (20:30) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-21-34.jpg]]). See [[Inference Engines]].

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-21-34.jpg]]

- State rehydration on SQLite (local) or PostgreSQL (distributed, shardable), with multi-tenancy; it works with Claude Code, the Codex CLI and the Codex desktop app; Ollama support is planned (06:10–06:37, 20:30–21:30) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- The team works with the vLLM core community on a Rust front end that speaks the Responses primitives, so a request takes one gateway hop instead of an extra network hop (25:44–26:10) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- Token and function-call parsing is "super super difficult", and he credits the vLLM community for maintaining it (27:26) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).

### Demos

- Server-side web search with Claude Code on an open model, on a DGX Spark with 128 GB unified memory using You.com search: asked about GPT-5.6, which postdates its training, the model first says it has no information, then the agentic server runs the search, parses the HTML and returns a cited answer to the harness (07:07–08:52) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- Server-side RAG with the file search tool: create a vector store (Milvus in the example), upload a file, and the server partitions, chunks, embeds and runs hybrid search, then returns annotations (file citations); "where's the chunking? where's the embedding? ... You don't have to." On Tibshirani and Hastie's Elastic Net and glmnet papers it returned the exact snippet with file IDs (22:26–25:00) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Retrieval-Augmented Generation]].
- Retrieval parity (self-reported): default settings are "on par with OpenAI" on NFCorpus, SciFact and ArguAna; no figures were captured in the frames (24:12, 25:01) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- Codex fixing a planted bug through Agentic API and vLLM: run the unit test, inspect `penalty.py`, fix without changing the test. The model found the L1 and L2 terms of the Elastic Net penalty swapped (25:24–28:08) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Codex]].
- What must survive auto-compaction (28:52): task constraints, unfinished work, retrieved source documents and tool calls; superfluous log output can be compressed. In two captured local runs (Agentic API + vLLM / Nemotron, 5 November 2026) the continuation kept the Jira ticket, "no new dependencies" and "do not edit tests", and the full-history run kept the retry cap and the next action; the server keeps the full execution history for audit and traceability (29:32–30:02) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-30-04.jpg]]). See [[Context Compaction]].

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-30-04.jpg]]

### From one machine to a Kubernetes fleet

- With llm-d (a Kubernetes-native project started by Google, IBM and Red Hat, his former employer), the same stack runs as a pod fleet. He ran one prefill and one decode vLLM worker on his DGX Spark: Agentic API rehydrates state from the marginal turn, the llm-d proxy and endpoint picker route prefill to the right pod to use its KV cache, KV moves to decode, and tool rounds loop back through prefill (30:05–32:06) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Prefill-Decode Disaggregation]].
- The point for agents: the agentic server is CPU-bound (state hydration, tool calling), so it should not sit on GPUs; disaggregation lets each role scale on its own. The slide: "Tune two different workloads. Isolate long prefills from decoding. Scale the GPU roles independently. KV transfer has a cost. Measure the tradeoff." and "Simplified llm-d + vLLM dataflow, not a recording or a measured speedup" (31:28–32:06) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-32-06.jpg]]).

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-32-06.jpg]]

### Swarms

- "The harness is solved. We know how to do harnesses. Cool. What's next? Swarms." His evidence: OpenAI's Navier-Stokes candidate solution (September 2026 research report), which "allegedly" cost about $10 million of compute with thousands of server-side agents, and [[Peter Steinberger]] running thousands of Cloudflare workers (32:26–33:45) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]). See [[Multi-Agent Systems]].
- Equipping 10,000 agents (proposed open-stack design): a local harness steers by `response_id` or `conversation_id`; Agentic API hydrates and spawns, tracks and budgets, and manages agents; each cloud agent gets a container workspace, files and dependencies, mounted skills, and a shell that returns a patch plus test evidence (34:22) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-34-22.jpg]]).

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-34-22.jpg]]

- "Branch the work. Reuse the prefix." A thousand agents forked from one checkpoint pay the shared-prefix prefill once instead of N times ("every time you're starting from a cold start ... you're wasting a lot of compute"); "sync the swarm" by carrying failed attempts and test evidence forward. The slide's caveat: illustrative accounting; it needs an identical cached prefix, compatible inference settings and routing to the KV blocks, and "retained history alone does not guarantee a cache hit" (34:44–35:16) ([[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-35-16.jpg]]). See [[Prompt Caching]], [[KV Cache]].

![[raw/assets/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b/00-35-16.jpg]]

- Close: "Own the inference. Build the swarm": fork from retained work, give each branch a workspace and budget, promote evidence and prune dead ends, make the machinery open and measurable. He expects agents to configure their own branching, as Codex already spawns sub-agents ("AI is too important to be opaque") (35:16–36:40) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).
- The live demo (Codex on his home DGX Spark, a model he called NVIDIA's) is slower than OpenAI because it runs on 128 GB instead of a GPU cluster (38:52) ([[raw/self-hosting/ai-engineer/2026-12-13-keep-the-harness-own-your-inference-francisco-javier-arceo-b]]).

## Entities

- Francisco Javier Arceo: FDE at [[Baseten]], maintainer of vLLM Agentic API, formerly at Red Hat. No page: this is his only talk in the wiki (he is also listed as a contributor to the [[2026-12-06 No AI Slop Manifesto]]).
- [[Baseten]], [[OpenAI]], [[Anthropic]], [[NVIDIA]] (DGX Spark, Dynamo, OpenShell), [[Codex]], [[Claude Code]], [[Responses API]], [[Claude Managed Agents]], [[Philip Kiely]], [[Peter Steinberger]], [[OpenClaw]].
- Plain mentions: vLLM, SGLang, llm-d, Dynamo (see [[Inference Engines]]); Milvus; You.com; Hugging Face; Ollama.

## Concepts

- [[Responses API]], [[Inference Engines]], [[Prefill-Decode Disaggregation]], [[KV Cache]], [[Prompt Caching]], [[Context Compaction]], [[Self-Hosted Inference]], [[Harness Engineering]], [[Multi-Agent Systems]], [[Retrieval-Augmented Generation]], [[Memory Engineering]], [[Agents as Distributed Systems]], [[Agent Observability]], [[Agent Sandboxing]], [[Agent Skills]], [[Fine-Tuning]].

## Notable Quotes

- "That middle layer of the server is very opaque today." (04:42)
- "Increasingly that's moving to the server because the models can RL on them and they can do better than we can with our hard-coded approach." (15:36)
- "Retained conversation history ≠ cached inference computation." (slide, 04:42)
- "The harness is solved. We know how to do harnesses. Cool. What's next? Swarms." (32:26)
- "AI is too important to be opaque." (36:40)

## Transcript Corrections

- 00:20 "Base Ten" → "Baseten" (VOCABULARY.md, wiki page)
- 00:20, 02:00, 26:34 "clanker", "clinker" → "clanker" (slang for a coding agent; context)
- 04:00, 20:09 "the churn", "marginal turn" → "the turn" (context: the marginal payload per conversation turn). Inference.
- 05:13 "NVIDIA's Open Shell" → "NVIDIA OpenShell" (context). Inference.
- 05:54, 06:37, 25:44 "VLM" → "vLLM" (slide, VOCABULARY.md)
- 06:37, 21:30 "SG Lang" → "SGLang" (slide, VOCABULARY.md)
- 07:12 "u.com" → "You.com" (context: a web search API giving credits). Inference.
- 07:12, 26:34, 37:24, 39:04 "Spark DGX", "Spark TGX", "Spark teacher" → "DGX Spark" (VOCABULARY.md, context)
- 08:17, 08:52, 15:36 "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 17:16 "Laura modifiers" → "LoRA adapters" (VOCABULARY.md, context)
- 19:43 "codec sessions" → "Codex sessions" (VOCABULARY.md)
- 21:00, 30:05, 31:01, 32:06 "LMD", "LLM's endpoint picker", "LMD router" → "llm-d", "llm-d's endpoint picker", "llm-d router" (slide "llm-d proxy + EPP")
- 24:12 "Robert Tipsarani and Trevor Hastie" → "Robert Tibshirani and Trevor Hastie" (context: Elastic Net authors)
- 24:42 "GlimNet" → "glmnet" (context: Elastic Net package)
- 25:01 "NF Corpus", "ArgueAna" → "NFCorpus", "ArguAna" (context: BEIR retrieval datasets)
- 33:20 "Open Claw" → "OpenClaw" (VOCABULARY.md, wiki page)
- 34:44 "an interest pathway" → "an inference pathway" (context). Inference.

## Open Questions

- "The harness is solved" conflicts with the wiki's harness pages, where the harness still decides accuracy and rankings ([[Harness Engineering#The harness decides accuracy (Han, July 2026)]], [[Harness Engineering#The harness flips the ranking (Jarmak, October 2026)]]) and with imec's finding that the harness barely moves resolve rate but can double GPU cost ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). Inference: Arceo means the client harness is a commodity that can be kept, not that harness choice is irrelevant.
- No numbers back the retrieval-parity claim on the captured frames, and the slide "Two API contracts" disclaims blanket parity; which Responses and Messages features Agentic API supports is not listed in the talk.
- The model in the live demo: captions say "the NVIDIA uh cuen [?] model"; the compaction slide names vLLM / Nemotron, but the live demo may differ.
- Whether open models can learn server-side compaction as well as frontier models that are "RL'd" on it: no source measures open-model compaction quality.
- Possible source for another line: the agent-swarm and Navier-Stokes material is about orchestration at scale ([[Multi-Agent Systems]]), not self-hosting.
