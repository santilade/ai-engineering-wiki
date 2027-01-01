---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-02-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-03-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-06-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-11-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-14-52.jpg]]"]
related: ["[[AI Sovereignty]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Agent Observability]]", "[[Human-in-the-Loop]]", "[[Prompt Injection]]", "[[Deterministic Agent Guardrails]]", "[[Tool Search]]", "[[Model Context Protocol]]", "[[Model Gateway]]", "[[Retrieval-Augmented Generation]]", "[[NVIDIA]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Guardrail Classifiers]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, sovereignty, compliance, agents, observability, enterprise]
aliases: [What Breaks When You Build AI Under Sovereignty Constraints]
---

A 19-minute talk at AI Engineer Europe (posted 19 May 2026) by Bilge Yücel, senior developer relations engineer at deepset, the company behind the open-source Haystack orchestration framework (customers named include Airbus, Bosch, Siemens, the European Commission and German federal ministries). She splits [[AI Sovereignty|sovereign AI]] into four pillars (data, model, infrastructure, operations), shows what breaks when an existing system is retrofitted for each, and closes with a three-question checklist. The second half is a Haystack walkthrough (vendor). Video: https://www.youtube.com/watch?v=x2bH0RKPgdc

## Key Points

### Four pillars

![[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-02-22.jpg]]

- Policy definition (slide 01:46): "Sovereign AI is the ability of an organization to design, deploy, and operate AI systems on its own terms." Technical version: explicit control over data flow, model choice, infrastructure, observability and operations (01:16) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).
- **Data**: stored and processed in trusted jurisdictions; GDPR keeps EU citizens' data in Europe, so sending it to an embedding API hosted in Virginia already loses control. Access permissions count too: users seeing data they should not is also a sovereignty breach (02:22–03:23) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).
- **Model**: freedom to choose and switch models; a system tied to one provider loses access when its API is down and pays whatever it charges. Swappability must not need architectural change, or the freedom is only theoretical. Training-data origin is unknowable in practice, but Yücel counts a European provider as an advantage (04:23–05:52) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Open-Weight Models]], [[Model Gateway]].
- **Operations**: monitor production behaviour including model inputs and outputs, human-in-the-loop for high-stakes domains such as HR and finance, and versioned, auditable updates to models and the application layer (05:52–06:19) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Agent Observability]], [[Human-in-the-Loop]].

### Infrastructure: a spectrum

![[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-03-26.jpg]]

- From max control to max convenience (slide 03:26): air-gapped (on-prem, no egress; "EU AI Act safe"), private cloud (VPC, dedicated; "GDPR safe"), sovereign cloud (EU-operated, "depends on provider"), hybrid (local plus gated APIs; "requires data gating"), SaaS (full vendor; "CLOUD Act risk", since a US-headquartered vendor can be compelled to give access even to data run in Europe) (03:25–04:23) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Self-Hosted Inference#Deployment models]].

![[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-06-30.jpg]]

- "Sovereignty is a spectrum. Not everyone needs full sovereignty in all pillars" (slide 06:30): air-gapped for finance and healthcare, then public sector, enterprise, startup; "know your level of control", that is, your level of vendor lock-in (06:30–06:58) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).

### What breaks when you retrofit

- Replace the frontier API with a self-hosted model: translate the API logic to the new model, update prompts, "evaluate the performance of the system from scratch", write a lot of code (07:10–07:37) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).
- Move private data into the required jurisdiction: you now manage several databases and instances, and search has to classify the query first or query all stores (07:56–08:24) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Retrieval-Augmented Generation]].
- Replace managed infrastructure with on-prem: "you immediately notice how much you had vendor lock-in": Kubernetes cluster management, hardware limits, and connecting a CPU application layer to GPU model serving (08:24–08:58) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).
- Add observability and tracing: the application layer turns out to be a black box that must now be logged somewhere auditable, plus version control for the whole system (08:58–09:44) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).

### Haystack's answer (vendor)

- An orchestration framework "cannot solve your GPU limitation" but helps with: a consistent interface (move from cloud to self-hosted by changing a few lines), explicit typed data flow (every component input and output declared, tool calls traceable even in agents), YAML serialization for versioning, and open source with no black box (09:44–11:32) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-11-32.jpg]]

- Sovereign agent architecture (slide 11:32): an input guardrail (prompt-injection classification and domain-specific regulatory checks; unsafe input leaves immediately), an agent (LLM, system prompt, tools: APIs, knowledge base search, other agents, MCP servers), and an output guardrail doing compliance checks so sensitive data does not leak (11:32–12:55) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Prompt Injection]], [[Deterministic Agent Guardrails]].
- Mix by task: proprietary models for public data, self-hosted models (Mistral, Google, NVIDIA, Jina are named) for guardrails, knowledge base and the main LLM; spans exported to an LLM observability tool or OpenTelemetry; storage from providers with both cloud and open-source self-hostable versions (13:23–14:21) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints/00-14-52.jpg]]

- Code (14:51–17:58): the input guardrail is `NvidiaChatGenerator` with `nvidia/llama-3.1-nemoguard-8b-content-safety` behind an `LLMMessagesRouter` that routes to "safe" or "unsafe"; tools come from a locally hosted MCP server, picking only the needed tools (knowledge-base search, PDF report), plus Python functions, other agents and pipelines wrapped as tools, all in a `SearchableToolset` that does BM25 tool search so hundreds of tool definitions do not fill the context; the agent's generator can be a custom on-prem component or any OpenAI-compatible endpoint; confirmation strategies ask for human approval before submitting a request, or once before a payment-listing tool; a tracer component goes first in the pipeline ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]). See [[Tool Search]], [[Model Context Protocol]].

### Checklist

- Can you swap models without changing application logic? Do you have reproducible run logs stored in a compliant location? Can your team respond to an incident without calling a vendor such as a hyperscaler? (17:59–18:31) ([[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]).

## Entities

- [[NVIDIA]] (NemoGuard safety model), [[Model Context Protocol]]. deepset, Haystack and Bilge Yücel are named in plain text (one source); Mistral and Jina appear as model providers.

## Concepts

- [[AI Sovereignty]], [[Self-Hosted Inference]], [[Open-Weight Models]], [[Model Gateway]], [[Agent Observability]], [[Human-in-the-Loop]], [[Prompt Injection]], [[Deterministic Agent Guardrails]], [[Tool Search]], [[Retrieval-Augmented Generation]].

## Notable Quotes

- "If you send that data ... to an embedding API hosted in Virginia in the US, then you are already losing the control of your data." (02:52)
- "You replace managed infra with on-prem and you immediately notice how much you had vendor lock-in." (08:24)

## Transcript Corrections

- 00:16 "Viguen" → "Bilge [Yücel]" (title, description)
- 00:16 "Deepset" → "deepset" (slide)
- 04:23 "modern sovereignty" → "model sovereignty" (slide)
- 03:52 "cloud act" → "CLOUD Act" (slide)
- 08:58 "GP CPU" → "CPU" (context)
- 12:24 "MCV servers" → "MCP servers" (slide)
- 13:23 "Gina" → "Jina" (Inference: context)
- 15:37 "rack pipeline" → "RAG pipeline" (context)

## Open Questions

- The slide labels (air-gapped "EU AI Act safe", private cloud "GDPR safe") are the speaker's shorthand, not legal analysis; the wiki has no legal source on them.
- Possible source for a future enterprise line: deepset's public-sector customers and the CLOUD Act argument.
