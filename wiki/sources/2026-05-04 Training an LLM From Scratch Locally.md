---
type: source
created: 2026-12-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-01-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-03-02.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-20-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-20-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-26-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-32-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-33-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-34-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-35-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-37-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-37-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-46-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-47-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-49-34.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-51-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-52-16.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-53-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-55-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-56-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-59-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-59-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-00-48.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-02-54.jpg]]"]
related: ["[[Angelos Perivolaropoulos]]", "[[Pretraining]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Fine-Tuning]]", "[[Local Inference]]", "[[Andrej Karpathy]]", "[[OpenAI]]", "[[2026-04-29 Training Frontier Small Models]]", "[[2026-07-13 Modern Post-Training Deep Dive]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, pretraining, training, workshop]
aliases: [Train Your Own LLM From Scratch, llm-from-scratch Workshop, Angelos Perivolaropoulos Workshop]
---

An 81-minute hands-on workshop by [[Angelos Perivolaropoulos]] (lead of the speech-to-text team at ElevenLabs) at AI Engineer Europe (8 April 2026; posted 4 May 2026). Attendees build and pretrain a ~10M-parameter GPT-2-style, character-level model on ~1M characters of Shakespeare in plain PyTorch on a laptop or a free Colab T4 GPU. The workshop covers the four building blocks (tokenizer, architecture, training loop, inference), the capacity-versus-data trade-off and overfitting, and a Q&A on reasoning models, post-training data and audio/multimodal models ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]). Video: https://www.youtube.com/watch?v=UsB70Tf5zcE. Repo: github.com/angelos-p/llm-from-scratch (README on screen).

## Key Points

### Goal and framing

- No pretrained weights and no Transformers library, only `torch`, `numpy`, `tqdm` and `tiktoken` (the last only for testing). The speaker says this is how research engineers in big labs design models, and that everything beyond it is "optimizations and making the scale ... bigger"; the exercise is "80% of the way there" to creating a model from scratch (01:22) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The project is modelled on [[Andrej Karpathy]]'s nanoGPT. The README says nanoGPT reproduces GPT-2 (124M params); this project strips it to a ~10M-param model that trains on a laptop in under an hour (README slide, 03:02) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Hardware: any laptop with 16 GB RAM (smaller is slower; bigger allows larger batches), Python 3.12+, Apple Silicon (MPS), NVIDIA (CUDA) or CPU picked automatically; MPS gives "roughly 2-3x speedup over CPU" (slide). Colab's free T4 GPU took about 15 minutes to good results (07:08, 44:20, 58:16) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-03-02.jpg]]

### Four building blocks

- Tokenizer, model architecture, training loop, inference (04:37). Architectures of the GPT-2 era were all causal decoder-only transformers with similar attention, MLP and layer norms; newer ones are built to scale to longer context and more tokens ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The training is "generally the most important part": the speaker claims GPT-4, GPT-4o and GPT-5 share very similar pretraining, and the performance gaps come from fine-tuning and post-training on the same or similar base model; he cites Gemini 3 to 3.1 doubling some benchmarks as an example (06:09, speaker's opinion) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]). See [[Post-Training]].

### Tokenizer

- In voice work the tokenizer comes first: "we're going to spend maybe 6 months thinking about the tokenizer, and then we're going to spend 2 months on the architecture" for a new TTS model (09:06) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Character-level tokenization: 65 tokens for Shakespeare, `stoi`/`itos` dictionaries built with `enumerate`. Why: tiny vocabulary (small embedding table and output layer), dense statistics (65² = 4,225 bigrams, each seen many times), no dependencies (slide, 09:41-11:56) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Measured on the slide: GPT-2's BPE tokenizer (50,257 tokens) turns Shakespeare into ~338k tokens with ~11,700 unique types; most bigrams appear once or twice, so training loss "gets stuck at ~6.3 (unigram frequency) and never improves"; character-level drops to ~1.5 ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The speaker's rule of thumb: a vocabulary of V tokens needs on the order of V² tokens of data to train from scratch well, "or at least this is the magnitude" (11:28, speaker's heuristic) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Trade-off: character-level sequences are ~3x longer than BPE and the model has to learn spelling; it "doesn't scale" and a strong model needs BPE, which merges common character patterns from the training data into tokens (slide, 12:22-13:27). A 50k vocabulary at 384 dimensions would be 19M embedding parameters, more than the whole model (14:48) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Code tokenization (Q&A, 21:11): BPE learns frequent keywords (`for`, `enumerate`); rare identifiers fall back to characters or bytes, which makes inference less efficient ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-20-18.jpg]]

### Architecture

- Config: `vocab_size=65`, `block_size=256` (context window; "16,000 is like a common middle ground", big labs go to 1M), `n_layer=6`, `n_head=6`, `n_embd=384` (24:29) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The GPT module: token embedding plus positional embedding, a stack of blocks, final LayerNorm, LM head producing logits over the vocabulary, cross-entropy loss when targets are given; weight tying shares the token embedding and output projection (slides, 30:18-33:00) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Each block has its own weights: pre-norm LayerNorm, multi-head causal self-attention, residual, LayerNorm, MLP (384 → 1536 → 384 with GELU), residual. Slide: pre-norm "stabilizes training" and "is now standard"; residuals (`x = x + sublayer(x)`) let gradients flow, without them "a 6-layer network would be much harder to train" (35:06-38:32) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Context length cannot simply be raised: going from 256 to 2M "you're just going to go out of memory instantly"; longer context needs architecture changes (windowed attention and other tricks), which is where labs innovate (27:35-30:07) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Parameter count: token embeddings 65 × 384 ≈ 25k, positional 256 × 384 ≈ 98k, per block ~590k attention plus ~1.2M MLP. The speaker says the total is "1.8 million"; the slides and README give ~10M (see Open Questions) (38:59) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-37-46.jpg]]

### Training loop

- Objective: next-token (next-character) prediction with cross-entropy; targets are the input shifted by one (42:00) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Data loading is deliberately naive: ~1M characters split into train/val, random 256-token windows, batch size 64. Real data loaders are "quite complex", especially at longer context (42:56) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Learning rate: warmup over the first ~100 steps, then cosine decay to `min_lr` at 5,000 steps; AdamW with `lr=1e-3`, `weight_decay=0.01`. The slide calls the full GPT-2 recipe (separate decay groups, `betas=(0.9, 0.95)`, `weight_decay=0.1`) "overkill" here. The speaker prefers not to decay to zero "cause then it's hard to restart the training", and notes better optimizers exist now (44:44-47:00) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Loop: gradient clipping at 1.0 ("prevents training instability"), validation loss every 100 steps, a sample generation every 100 steps, a checkpoint every 1,000 steps (slides, 47:38-49:34) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-46-34.jpg]]

### Reading the loss and overfitting

- Loss milestones (50:00): starts at ln 65 ≈ 4.17 (random); ~3.3 character frequencies; ~2.5 common bigrams like "th"; 1.5-2 real words; 1.0-1.2 decent, names appear; below 1.0 on this dataset, overfitting ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Overfitting at a 10:1 parameter-to-data ratio (10M params, ~1M characters): the slide log shows val loss 2.14 (step 500), 1.64 (1000), 1.57 (1500, best region), 1.59 (2000), 1.71 (2500), 1.98 (3000), 2.34 (3500, train loss 0.54). After the best point the model only gets better at reciting the training data; the speaker says outputs become "less creative" (slide, 51:24) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Fixes from the slide: more data (TinyStories, 476M tokens, "would keep a 10M model learning much longer"), a smaller model, dropout, early stopping on the lowest val loss ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Val loss is a cheap proxy; serious training runs benchmarks during training (51:54) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-51-54.jpg]]

- Typical training on a MacBook (M3 Pro, batch 64, 5,000 steps; slide, 52:16) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]):

| Model | Params | Time (M3 Pro) | Best val loss | Overfits at |
|---|---|---|---|---|
| 6L/6H/384D | ~10M | ~45 min | ~1.7 (step 2500) | ~step 1500 |
| 4L/4H/256D | ~4M | ~20 min | ~1.6 (step 3000) | ~step 2000 |
| 2L/2H/128D | ~0.5M | ~5 min | ~1.8 (step 5000) | barely |

- "The 6L model gets the best samples fastest but overfits soonest ... the fundamental tradeoff: model capacity vs data size"; ~1.9 it/s on an M3 Pro (slide) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/00-52-16.jpg]]

### Text generation

- Greedy decoding makes LLMs "very boring", so "you pretty much never want to use greedy decoding for LLMs"; for transcription greedy is best because there is one right answer (53:44) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Temperature scales logits before softmax; 0.7 is "the best middle ground" (the slide gives 0.7-0.8 as the sweet spot). Top-k cuts off very unlikely tokens that temperature could otherwise pick (54:10-55:18) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- A fixed seed makes sampling reproducible; use one even with greedy decoding, since some serving stacks implement "greedy" as a temperature like 0.01 (Inference: he names vLLM) (56:10, 01:10:09) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The whole project is three files, `model.py`, `train.py`, `generate.py`, "a few hundred lines"; with enough hardware and data the same architecture is what GPT-2 and GPT-3 were (56:30) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

### Experiments and diagnostics

- Size versus quality on the same data (slide, 59:04): Tiny ~0.5M (2/2/128, expected loss ~2.0), Small ~4M (4/4/256, ~1.5), Medium ~10M (6/6/384, ~1.2); "large" 12/12/768 "needs more data to justify" ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Other knobs: `block_size` 128 vs 512 (longer captures stanzas and rhyme but costs memory; cut batch size); learning rate 3e-4 conservative, 1e-3 default, 3e-3 aggressive (slide) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- What to look for (slide and 59:30): train loss not decreasing, learning rate too low or a bug; train down and val up, overfitting (more data or smaller model); loss spikes, lower the learning rate or check clipping (the speaker: a bug in data or training); plateau, the dataset is exhausted, so more data or a bigger model ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Further reading on the slide: Karpathy's microgpt (a GPT in 200 lines of Python), the build-nanogpt video lecture, nanochat (full ChatGPT-clone pipeline), Attention Is All You Need (2017), the GPT-2 paper (2019), TinyStories, Chinchilla (2022) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-00-48.jpg]]

- Ideas to push further (competition slide, 01:02:54): better data ("quality matters more than quantity. 1MB of carefully curated poetry will beat 10MB of random text with poems mixed in"), a bigger model only with more data (Larger ~25M at 8/8/512, GPT-2 Small ~85M at 12/12/768; "a bigger model on the same data just memorizes faster. Scale the model with the data"), a trained BPE tokenizer, longer context, dropout ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo/01-02-54.jpg]]

### Q&A: reasoning models and post-training data

- Reasoning is taught in post-training on a good base or instruct model, and it is "very data set driven": the hard part is high-quality chain-of-thought data, which is why labs pay PhD-level labelers; "you can't just go on like Reddit" (01:03:54) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]). See [[Post-Training]].
- Reasoning works by adding tokens to the context that later tokens attend to. Base and reasoning variants usually share the same pretrained base; fast jumps between releases come from better reasoning and post-training data that is "a little bit like benchmarking", close to current benchmarks (speaker's opinion) (01:04:21-01:06:19) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- The base architecture has not changed fundamentally; labs mostly change attention for efficiency at long sequence lengths. People have turned older small models such as a Llama 1B into reasoning models with the same architecture (01:06:48) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Post-training data comes from labeling vendors (Scale AI the biggest) and in-house contractor teams; quality is held up by a QA tier of senior labelers who check entry-level labelers' work. "If this data set has like even some small issues it can literally make or break your model"; people, not LLMs, review it (01:07:53-01:09:41) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

### Q&A: losses, audio and multimodal

- Losses differ by task: cross-entropy for pretraining, L2 over mel spectrograms is common for TTS, other losses for post-training, and KL divergence for distillation (match the student's logits to the teacher's token distribution) (01:12:58) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Audio models are "surprisingly very similar"; the hard part is the tokenizer (what is a unit of sound; speech only or music too). Audio tokenizers are trained like text ones, on patterns in mel spectrograms, and depend on the dataset; covering voice and music in one is "very hard" (01:11:31, 01:18:32) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Multimodal input: a separate encoder transformer (for example one frame per second of video) produces vectors that overwrite the embeddings of placeholder tokens in the text model's input, so the model only sees same-dimension embeddings (01:14:10) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).
- Music generation works both autoregressively and with diffusion; diffusion is "generally a bit easier to get working" for image, music and some audio (01:17:28) ([[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]).

## Entities

- [[Angelos Perivolaropoulos]]: speaker; ElevenLabs research engineer, lead of speech-to-text (Scribe v2).
- [[Andrej Karpathy]]: nanoGPT, the workshop's blueprint; microgpt, build-nanogpt and nanochat in further reading.
- [[OpenAI]]: GPT-2 as the architecture; GPT-2's withheld release as history; PhD labelers for reasoning data.
- Mentioned without pages: ElevenLabs, Scale AI, Google Colab, TinyStories.

## Concepts

- [[Pretraining]]: the whole workshop is a minimal pretraining run.
- [[Post-Training]]: reasoning, labeled data and losses in the Q&A.
- [[Small Language Models]]: the ~0.5M-10M models trained here; capacity versus data.
- [[Fine-Tuning]]: named only as what separates GPT-4, 4o and 5.
- [[Local Inference]]: the same laptop (MPS/CUDA/CPU) trains and runs the model.

## Notable Quotes

- "We're going to spend maybe 6 months thinking about the tokenizer, and then we're going to spend 2 months on the architecture." (09:06, on TTS models)
- "The best model isn't the one with the lowest train loss — it's the one with the lowest val loss." (slide, 52:16)
- "A bigger model on the same data just memorizes faster. Scale the model with the data." (slide, 01:02:54)
- "If this data set has like even some small issues it can literally make or break your model." (01:08:50)

## Transcript Corrections

- 00:42 "set of the art" → "state of the art" (context)
- 00:42 "scribe V2" → "Scribe v2" (ElevenLabs model name; context)
- 00:14, 01:01:28 "Eleven Labs", "Level Ups" → "ElevenLabs" (description)
- 03:12 "Andre Karpathy" (chapters), "nanoGPT" / "nano GPT" → "Andrej Karpathy", "nanoGPT" (README slide; VOCABULARY.md)
- 04:20 "GP2 GPT-2" → "GPT-2" (context)
- 08:46 "tick token" → "tiktoken" (context)
- 10:17 "this story library" → "this `stoi` [string-to-int] mapping" (slide code)
- 13:27, 21:46, 01:02:54 "byte push", "BP tokenizer" → "byte pair encoding", "BPE tokenizer" (slide)
- 14:48 "GP the tools vocab which is 50,000" → "GPT-2's vocab, 50,257" (slide)
- 32:34, 36:17 "linear norms" → "layer norms" (slide)
- 47:38 "take a DM" → "tqdm" (slide code)
- 59:30 "pipe plot lib" → "matplotlib" (slide)
- 01:08:21 "another good one by Meta" → "another good one, bought by Meta" (Inference: context; Meta took a large stake in Scale AI)
- 01:11:12 "VLM" → "vLLM" (Inference: context, a serving engine applying a tiny temperature; VOCABULARY.md)
- Speaker slips, not recognition errors, kept out of quotes: 45:47 "weight decay" where the slide and context mean learning-rate (cosine) decay; 46:34 "AdamW normalizer" for the AdamW optimizer.

## Open Questions

- Parameter count: the speaker says "1.8 million parameters" total (40:28), but the README, training table and size table give ~10M for 6L/6H/384D. Inference: ~1.8M is the per-block count (590k + 1.2M), and 6 blocks give ~10.7M, so the slides are right.
- The repo's numbers disagree with each other: the MacBook table gives the 6L model's best val loss as ~1.7 at step 2500 with overfitting from ~step 1500, the overfitting log gives the best at steps 1500-2000 (val ~1.57), the samples call step 2400 (val ~1.60) "peak quality", and the speaker says ~2,400 steps was optimal. Probably different runs; not resolved.
- The V² data heuristic for tokenizer vocabularies (11:28) is the speaker's rule of thumb, unsourced; Chinchilla-style token-per-parameter rules in [[Pretraining]] are framed differently.
- The claim that GPT-4, 4o and 5 share similar pretraining, with the gains coming from post-training, is the speaker's opinion, without evidence.
- 01:05:24 "the current model that was released like 1 3" [?]: which model family he meant is unclear.
- Off-line tangent with substance: audio tokenization, TTS losses and music diffusion versus autoregression (01:11:31-01:19:48) could seed a speech/audio-models line.
