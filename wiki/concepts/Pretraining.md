---
type: concept
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-20-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-46-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-51-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-52-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-00-48.jpg]]", "[[raw/self-hosting/ai-engineer/2026-04-29-everything-i-learned-training-frontier-small-models-maxime-l]]", "[[raw/self-hosting/ai-engineer/2026-04-27-gemma-4-deep-dive-cassidy-hardin-researcher-google-deepmind]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]"]
related: ["[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Angelos Perivolaropoulos]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Fine-Tuning]]", "[[Local Inference]]", "[[Andrej Karpathy]]", "[[2026-04-29 Training Frontier Small Models]]", "[[Open-Weight Models]]", "[[Gemma]]", "[[2026-04-27 Gemma 4 Deep Dive]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, pretraining, training]
aliases: [Pre-Training, Pre-training, Training From Scratch, LLM Pretraining, Base Model Training, Next-Token Prediction]
---

Training a language model from random weights on raw text with a next-token prediction objective, producing the base model that [[Post-Training]] and [[Fine-Tuning]] then adapt. In the wiki so far it appears at two ends of the scale: a ~10M-parameter character-level GPT pretrained on a laptop in under an hour ([[2026-05-04 Training an LLM From Scratch Locally]]), and Liquid AI overtraining a 350M model on 28T tokens ([[2026-04-29 Training Frontier Small Models]]).

## Explanation

- Four building blocks: tokenizer, architecture, training loop, inference. A minimal GPT-2-style pipeline is three files (`model.py`, `train.py`, `generate.py`) and a few hundred lines of PyTorch; with enough hardware and data, the same architecture is what GPT-2 and GPT-3 were ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Objective: cross-entropy on the next token, with targets equal to the input shifted by one position ([[2026-05-04 Training an LLM From Scratch Locally]]).
- The architecture is largely commoditized (causal decoder-only transformer, pre-norm, residuals, attention plus MLP); labs mainly innovate on scaling it to longer context and more tokens, for example windowed or hybrid attention ([[2026-05-04 Training an LLM From Scratch Locally]]). Small-model hybrids (short convolution, Gated DeltaNet, SWA) are on [[Small Language Models#Architecture]] ([[2026-04-29 Training Frontier Small Models]]).

## Tokenizer choice

- Tokenizer and data size go together. On ~1M characters of Shakespeare, GPT-2's 50,257-token BPE leaves most bigrams seen once or twice, and loss sticks at ~6.3; a 65-token character vocabulary trains to ~1.5 (repo slide) ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Speaker's heuristic: a V-token vocabulary needs on the order of V² tokens of data to train well ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Big vocabularies also cost parameters: 50k × 384 embeddings would be 19M parameters, more than the 10M model ([[2026-05-04 Training an LLM From Scratch Locally]]). Small models distilled from big-vocabulary teachers pay the same "embedding tax" (63% of Gemma 3 270M) ([[2026-04-29 Training Frontier Small Models]]). Google goes the other way in Gemma 4 E2B/E4B: a 262,144-token vocabulary plus a 256-dim embedding table per layer, kept in flash so only 2.3B of E2B's 5.1B parameters are "effective" ([[2026-04-27 Gemma 4 Deep Dive]]). See [[Gemma]].

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-20-18.jpg]]

## Training recipe (small scale)

- AdamW (`lr=1e-3`, `weight_decay=0.01`), ~100 warmup steps, cosine decay to a floor at 5,000 steps, gradient clipping at 1.0, batch 64 × 256 tokens; validation loss and a text sample every 100 steps, checkpoint every 1,000 ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Practitioner tip: do not decay the learning rate to zero, because that makes it hard to resume training ([[2026-05-04 Training an LLM From Scratch Locally]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-46-34.jpg]]

## Model size versus data

- Capacity versus data is "the fundamental tradeoff". On ~1M characters, a 10M model (10:1 parameters to data) reaches the best samples fastest but overfits by step ~1,500-2,500; a 0.5M model barely overfits but writes worse ([[2026-05-04 Training an LLM From Scratch Locally]]).

| Model | Params | Time (M3 Pro, 5,000 steps) | Best val loss | Overfits at |
|---|---|---|---|---|
| 6L/6H/384D | ~10M | ~45 min | ~1.7 | ~step 1500 |
| 4L/4H/256D | ~4M | ~20 min | ~1.6 | ~step 2000 |
| 2L/2H/128D | ~0.5M | ~5 min | ~1.8 | barely |

Source: repo slide in [[2026-05-04 Training an LLM From Scratch Locally]].

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-52-16.jpg]]

- "Scale the model with the data": a bigger model on the same data "just memorizes faster"; TinyStories (476M tokens) would keep a 10M model learning much longer ([[2026-05-04 Training an LLM From Scratch Locally]]).
- The opposite end: Liquid AI trained LFM2.5-350M on 28T tokens, far past Chinchilla-optimal, and it kept improving; small models make heavy overtraining affordable ([[2026-04-29 Training Frontier Small Models]]). See [[Small Language Models#Pretraining and scaling laws]].
- Data quality over quantity: "1MB of carefully curated poetry will beat 10MB of random text with poems mixed in" (repo slide) ([[2026-05-04 Training an LLM From Scratch Locally]]).

## Monitoring and diagnostics

- Loss milestones for a 65-token character model: ln 65 ≈ 4.17 at random, ~3.3 character frequencies, ~2.5 bigrams, 1.5-2 words, 1.0-1.2 decent text, below 1.0 overfitting ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Pick the checkpoint with the lowest validation loss, not the lowest training loss ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Symptoms and causes: flat training loss means the learning rate is too low or there is a bug; training loss down with validation loss up means overfitting; spikes call for a lower learning rate or a clipping check, or point to a bug in the data; a plateau means the data is exhausted ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Validation loss is the cheap proxy; serious runs track benchmarks during training ([[2026-05-04 Training an LLM From Scratch Locally]]). See [[Evaluation Engineering]].

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-51-54.jpg]]

## Where pretraining ends

- Liquid AI's pipeline puts pre- and mid-training before SFT, preference alignment and RL ([[2026-04-29 Training Frontier Small Models]]). See [[Post-Training#Pipeline stages]].
- [[Angelos Perivolaropoulos]] claims the GPT-4, GPT-4o and GPT-5 generations had very similar pretraining, and that most of the difference comes from post-training; reasoning variants usually share the base model (speaker's opinion) ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Pretraining uses cross-entropy; distillation into a smaller model uses a KL-divergence loss against the teacher's token distribution ([[2026-05-04 Training an LLM From Scratch Locally]]).

- Mid-training sits between the stages; Prime Intellect's hosted full fine-tuning is aimed at "large-scale SFT or mid-training", where a LoRA adapter is not enough ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Fine-Tuning]].

## Native multimodal pretraining

[[MiniMax]] (June 2026) trains M3 on text, images and video from the first pretraining step instead of adding vision later ([[2026-09-04 Why AI Agents Need Million-Token Context]]):

| Recipe | MiniMax's finding |
|---|---|
| Vision adapters after text pretraining (common) | hurts text performance; vision does not converge well because the model has already converged on text; does not scale with data |
| Vision from partway through pretraining (continued pretraining) | "very recipe sensitive" (architecture, data mix, learning rate); conclusions do not transfer to a larger model |
| Multimodal from step one | many labs see the model collapse after a few steps; MiniMax says it solved this |

- How: work on the ViT, interleaved natural data that keeps images and videos in place instead of masking them out, cleaning and masking of the data, and "very good reward modeling" (self-reported, no details) ([[2026-09-04 Why AI Agents Need Million-Token Context]]).

## Examples

- llm-from-scratch (github.com/angelos-p/llm-from-scratch): a ~10M character-level Shakespeare GPT, modelled on [[Andrej Karpathy]]'s nanoGPT ([[2026-05-04 Training an LLM From Scratch Locally]]).
- Further reading listed there: microgpt, the build-nanogpt lecture, nanochat, Attention Is All You Need, the GPT-2 paper, TinyStories, Chinchilla ([[2026-05-04 Training an LLM From Scratch Locally]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-00-48.jpg]]

- Frontier scale on a deadline: [[Arcee AI]] reoriented the company to pretrain a 400-billion-parameter model in six months with partners [[NVIDIA]] and [[Prime Intellect]], which "a lot of people said ... was impossible" (self-reported; no compute, token or cost figures given) ([[2026-08-07 Local Models Trust Control Optimization]]).

## Related Ideas

- [[Post-Training]], [[Fine-Tuning]]: what is done to the base model afterwards.
- [[Small Language Models]]: where pretraining from scratch is within reach of a small team. Inference: for a team that self-hosts, from-scratch pretraining is mainly a learning tool or a niche option (narrow domains, tiny models); adapting [[Open-Weight Models]] is the usual route. No source in the wiki argues this directly.
- [[Local Inference]]: the same laptop backends (MPS, CUDA, CPU) serve training at this scale.

## Open Questions

- The wiki has two data points (a 10M toy and a vendor's 350M model) and nothing yet on mid-size pretraining costs, data mixtures or compute budgets.
- Data rules differ: the speaker's V² vocabulary heuristic ([[2026-05-04 Training an LLM From Scratch Locally]]) versus Chinchilla-style token-per-parameter scaling and Liquid AI's overtraining past it ([[2026-04-29 Training Frontier Small Models]]). They measure different things and neither source compares them.
- Whether pretraining across GPT-4, 4o and 5 really was "very similar" is the speaker's claim only.
- MiniMax's native-multimodality recipe is described only at a high level: no ablation, collapse curve or data mix is given ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
