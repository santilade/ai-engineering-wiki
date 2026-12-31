---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]"]
related: ["[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Post-Training]]", "[[Andrej Karpathy]]", "[[Small Language Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, people, elevenlabs]
aliases: [Angelos, angelos-p]
---

Research engineer at ElevenLabs who leads the speech-to-text team; his team trained the Scribe v2 transcription model, which he calls the best on popular public benchmarks (his claim). He ran the "Training an LLM from Scratch, Locally" workshop at AI Engineer Europe 2026 ([[2026-05-04 Training an LLM From Scratch Locally]]).

## Details

- Works on model training, inference and the product side; currently trains real-time transcription models for agents ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Author of github.com/angelos-p/llm-from-scratch, a ~10M-parameter character-level GPT workshop inspired by [[Andrej Karpathy]]'s nanoGPT, his "first real exposure to LLMs and transformers" ([[2026-05-04 Training an LLM From Scratch Locally]]). See [[Pretraining]].
- Views from the workshop: the tokenizer is the first and most important design decision in voice models (months on the tokenizer before the architecture); most of the gap between model generations comes from post-training; post-training data quality, held up by labeler QA tiers, "can literally make or break your model" ([[2026-05-04 Training an LLM From Scratch Locally]]). See [[Post-Training]].

## Relationships

- ElevenLabs (no page yet): employer.
- [[Andrej Karpathy]]: nanoGPT inspired his workshop.
- See also: [[Small Language Models]].
