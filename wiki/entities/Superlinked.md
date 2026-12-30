---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: low
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]"]
related: ["[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Filip Makraduli]]", "[[Self-Hosted Inference]]", "[[Small Language Models]]", "[[GPU Kernels]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, company, superlinked]
aliases: [SIE, Superlinked Inference Engine, superlinked/sie]
---

Company behind SIE (Superlinked Inference Engine), an Apache-2.0, open-source, self-hosted inference cluster for the many models an agent calls: embedding, reranking, OCR and document parsing, safety classifiers and small generative models. Everything here comes from one talk by an employee, so it is the vendor's own description ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

## Details

- What SIE is (slides, July 2026): "self-hosted inference for agents ... 85+ models bundled. Search, document-to-markdown, structured output, content safety, and the agent loop, served by models you run", at github.com/superlinked/sie (about 2.1k GitHub stars on the closing slide); bring any Hugging Face model or checkpoint ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- Architecture: Python and TypeScript SDKs, framework adapters and an OpenAI-compatible API → stateless gateway that accepts requests at once (202) while GPUs spin up → NATS JetStream queue with pool-separated work streams that scales worker pods from zero → worker pods (PyTorch, SGLang; TensorRT-LLM "coming soon") on L4 and A100 profiles, each with a server sidecar batcher that pulls from the shared pool ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- Claims (labelled "illustrative model shown", not measured): a shared queue packs full batches for 89% GPU efficiency against 51% for route-then-batch engines (the slide names vLLM, SGLang, TEI, llm-d and Dynamo), "1.8x the throughput per GPU at the same latency"; an LRU residency scheduler packs five models onto two GPUs with a 75% warm-start hit rate, against 21% utilization with one model per GPU ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[Small Language Models]].
- Each model ships a pre-tuned YAML config (batch tokens, memory fraction, precision, attention backend) so users skip hunting serving flags per model and GPU ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[Self-Hosted Inference#Deployment models]].
- Runs in your SaaS cloud (multi-tenant), a customer's cloud or air-gapped; Helm chart for EKS/GKE, Terraform modules for AWS/GCP/Azure, weight snapshots for air-gapped installs ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- Slogan on the slides: "Research you can pull, GPUs you can run it on" ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

## Relationships

- Employs [[Filip Makraduli]], who serves FlashNorm models on SIE ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

## Open Questions

- No independent benchmark of SIE against vLLM, SGLang or TEI is in the wiki; the efficiency numbers are illustrative.
