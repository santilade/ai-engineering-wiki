---
type: entity
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]"]
related: ["[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Superlinked]]", "[[GPU Kernels]]", "[[Self-Hosted Inference]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, gpu-kernels, person, superlinked]
aliases: [Makraduli, f_makraduli]
---

Researcher and engineer at [[Superlinked]], co-author with Nils Graef of FlashNorm (arXiv:2407.09577), a set of exact rewrites of RMSNorm that make transformer normalization cheaper at inference ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

## Details

- Spoke in the Inference track of the AI Engineer World's Fair (2 July 2026) on FlashNorm's three propositions (weight folding, deferred normalization, cancellation of pre-normalization) and on a CUDA stream race in his deferred-normalization prototype that made a model emit every token one step late ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[GPU Kernels#FlashNorm and RMSNorm]].
- His position: research on kernels and weights needs an inference stack you own, "it's much more difficult to do this at a rented endpoint where you don't own the inference"; he deploys FlashNorm models and other small models on Superlinked's open-source SIE ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]). See [[Self-Hosted Inference#Why self-host]].
- Says some of the work is in PRs to vLLM and Hugging Face ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- Links (video description): x.com/f_makraduli, linkedin.com/in/filipmakraduli, filipmakraduli.substack.com ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).

## Relationships

- Works at [[Superlinked]].
- Co-author with Nils Graef, whom he calls the creator of FlashNorm ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
