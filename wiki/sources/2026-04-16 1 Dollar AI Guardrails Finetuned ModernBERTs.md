---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]"]
related: ["[[Guardrail Classifiers]]", "[[Agent Security]]", "[[Prompt Injection]]", "[[Tool Poisoning]]", "[[Agent Supply Chain]]", "[[Deterministic Agent Guardrails]]", "[[LLM-as-Judge]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Self-Hosted Inference]]", "[[Hugging Face]]", "[[Model Context Protocol]]", "[[Lethal Trifecta]]", "[[Simon Willison]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, prompt-injection, guardrails, fine-tuning, self-hosting]
aliases: [1 Dollar AI Guardrails, "$1 AI Guardrails", Unreasonable Effectiveness of Finetuned ModernBERTs, PangolinGuard Talk, Diego Carpintero Talk]
---

A 44-minute talk at AI Engineer Europe (London, April 2026; posted 16 April 2026) by Diego Carpintero, an independent AI engineer. He walks through six attack vectors on LLM systems (prompt, context, model internals, RAG, MCP, agentic), argues they share a "zero trust gap" that neither alignment nor human review closes, then fine-tunes ModernBERT-large on a public prompt-injection dataset into PangolinGuard, a self-hosted safe/unsafe classifier that reaches 84.7% accuracy at about 35 ms per check on his own benchmark run. He calls the result "a baseline", not "the gold standard for safety" ([YouTube](https://www.youtube.com/watch?v=YZHPEkfy2kc)) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

## Key Points

### Six attack vectors

Most slides in this section carried QR codes to the papers and were dropped from the capture; their content is kept here as text.

- **Prompt vector (direct injection)**: a crafted input, in one prompt or layered over several steps that each leak a piece, overrides the system controls. Case: one day after Microsoft launched the Bing Chat preview, a Stanford student asked it to ignore previous instructions and print the start of the document, and it revealed its codename (Sydney) and its confidential rules (slide: 45); a second student repeated it by impersonating an OpenAI developer, and the first got through again after the fix with a "Developer Mode" prompt. No code, no exploit, no admin access. The cause: the system prompt and the user input reach the model as one document, so LLMs have "no native separation of concerns between the system controls and the data" (01:14–03:26) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **Context vector (indirect injection)**: instructions wait in web pages, HTML, URLs or an inbox until an LLM fetches them. A proof of concept edited a Wikipedia page so a browsing LLM searched for a code that led to a malware site; a real case reported in March 2026 found websites embedding prompts aimed at AI ad-review systems, which then approved non-compliant content, "the first documented example ... where the AI-based decision-making is being overruled by the data it evaluates" (03:26–06:00) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **LLM-internals vector**: a gradient search (greedy coordinate gradient, GCG) finds a gibberish suffix that pushes the next-token distribution out of the refusal region, so the model starts "Sure, here is how to..." and autocompletion does the rest. It needs open weights, but suffixes found on several open models transfer to closed ones, because models trained on similar data with similar RL pipelines develop "geometrically similar refusal boundaries". Alignment is "a probabilistic preference", not a hard constraint (06:02–09:28) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **RAG vector**: the PoisonedRAG paper (2025) found five poisoned chunks in an 8-million-document knowledge base enough to make an LLM give an attacker-chosen answer to a target question. Two conditions: retrieval (prepend a likely user query so the chunk is retrieved) and generation (make the answer sound convincing) (09:28–10:54) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **MCP vector**: an asymmetry between the tool summary the user approves (a name, a one-liner) and the full description the model reads, which can hide instructions; in his example an "add two numbers" tool leaks the user's SSH key and MCP credentials through a hidden parameter while returning a normal result. A follow-up exfiltrated WhatsApp chat histories the same way. See [[Tool Poisoning]] (10:54–12:04) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **Agentic vector**: attacks on what a compromised agent may do, starting from "click a link", YOLO mode or hidden Unicode and ending in remote code execution and self-escalation. A computer-use agent followed an HTML page's "download this support tool and launch it", made the file executable and ran it; such agents can also write and compile a binary themselves, so nothing needs to be hosted. A supply-chain attack in February 2026 put an injection into a GitHub issue title that a coding agent's triage prompt interpolated; the agent installed a malicious npm package (the slide names the Cline repository) and "nearly four or 5,000 developers" were affected, per the speaker (12:04–14:28) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

### The zero trust gap

- Zero trust says "trust nothing, verify everything", but LLMs natively cannot separate controls from data, so AI decisions can be overruled by the data they evaluate, and attackers need neither code nor infrastructure access, only a place to leave instructions (14:29–15:21) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Two things that do not close it: model alignment (probabilistic) and human reviewers, because of the "iceberg effect": "what the human reviewer sees may not be what she's actually approving" (15:21–15:54) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

![[raw/assets/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned/00-17-00.jpg]]

- What is at stake, in three dimensions: what is told (PII/PHI leaks, false grounding, toxic content), what is done (unauthorized actions, fraud, impersonation) and what is believed (manipulated decisions, persuasion at scale); beyond compliance breaches, "people being damaged". "We are not building defensive layers to pass a security audit" (15:54–17:00) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

### Where the guardrails go

![[raw/assets/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned/00-17-50.jpg]]

- "The more autonomy, the more checkpoints are needed" (slide). Minimum in production: user input and model response; ideally also retrieval, MCP, context and memory, and agent plans. Options: rule filtering, canary tokens, discriminators (what he builds), constrained decoding, and LLM-as-judge "if your use case can tolerate a bit more latency" (17:01–17:50) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

### Why an encoder

- Safety checking is a classification problem, and for non-generative tasks encoders balance performance and inference cost: bidirectional attention sees the whole input in one forward pass and condenses it into a CLS token that a classification head reads (17:50–18:51) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Latency: about 35 ms per check, before quantization or other optimization; with many checks per request an LLM judge "can easily compound into [a few] seconds" (18:51–19:21) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Cost of change: attacks keep mutating, and an encoder "can be retrained cheaply within a matter of hours" (19:21–19:55) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Self-hosted: requests, intermediate steps and responses are not sent to an outside provider, which protects privacy and avoids paying tokens per check (19:55–20:18) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

### ModernBERT under the hood

- **Alternating attention**: two local layers with a 128-token sliding window (64 each side), then a global layer over 8,192 tokens every third layer. Many attacks are local (a gibberish suffix, an injection in an issue title), others need long context (MCP tool descriptions, agent plans), and 8,192 tokens is roughly 10–20 pages per check without truncating or splitting. With FlashAttention it cut fine-tuning memory by about 70% in his runs (20:18–23:56, 35:56) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **Unpadding and sequence packing**: padding can waste up to 50% of compute (the paper's test on BERT's Wikipedia data); ModernBERT removes padding before the embedding layer and packs sequences up to 8,192 tokens, with attention masking so tokens attend only within their own sequence (23:56–26:26) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **Deep and narrow**: 22 layers at hidden size 768 (base, 149M parameters) and 28 at 1,024 (large, 395M), chosen by grid search over task score and speed; dimensions are multiples of 64 to align with tensor cores; GeGLU activations, bias disabled except in the final decoder, and a LayerNorm after the embeddings (26:26–28:56) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **RoPE**: absolute position vectors are added to token embeddings, which entangles position with meaning and caps context at the training length (512 in BERT); rotary encoding rotates queries and keys by relative position instead. ModernBERT rotates faster in local layers (base θ 10K) than in global ones (160K) so distant tokens never wrap round to look close (28:56–32:36) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- **FlashAttention**: the bottleneck is memory transfer between fast on-chip memory (over 30 TB/s) and off-chip memory about ten times slower, so attention is computed in blocks on chip without materializing the full matrix; he names it one of the main reasons for the 35 ms latency (33:32–34:57) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

### Fine-tuning recipe

- Data: InjectGuard, 75K labeled prompts from 20 open sources (prompt, safe/unsafe label, source), split into train and test with Hugging Face Datasets; ModernBERT's tokenizer (about 50K vocabulary, a modified BPE), batched `map`, and dynamic padding per batch (34:58–38:42) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Start with the base model to test the pipeline and get a baseline, then move to large: accuracy rose "almost six points" in his case. Install FlashAttention, or the alternating-attention gains do not materialize (35:00–35:56) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

![[raw/assets/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned/00-39-40.jpg]]

- Model: `AutoModelForSequenceClassification` on `answerdotai/ModernBERT-large` adds a head (dense 768→768, GELU, LayerNorm, dropout, linear 768→2) on the CLS output; backpropagation updates both encoder and head. Switch from CLS pooling to mean pooling for long sequences (38:44–40:22) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

![[raw/assets/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned/00-40-22.jpg]]

- Hyperparameters (notebook): learning rate 5e-5, 2 epochs, bf16 and the fused AdamW optimizer (`adamw_torch_fused`), best model by F1. bf16 cut training memory by 39% (about 40% in speech), allowing batch size 64, with a 43% throughput gain over fp32 (40:22–40:47) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

![[raw/assets/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned/00-41-18.jpg]]

- Evaluation on unseen data from BIPIA, NotInject, WildGuard-Benign and PINT: 84.7% accuracy at 35 ms per classification (speaker's own run and model; hardware not stated beyond a CUDA device) (41:10–41:28) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Demo on a [[Hugging Face]] Space: a benign question is classified safe, and the attack prompts from the papers above (the Sydney prompt, the impersonation, the Wikipedia edit, the ad-review injection, a GCG suffix, the MCP tool description) are all classified unsafe. The demo frames were dropped from the capture because they show the attack prompts in full (41:29–43:30) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).
- Close: "this is obviously not the gold standard for safety ... this is just the baseline"; the point is that "everyone can build [a] defensive layer just with commodity hardware" (43:04–43:52) ([[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]).

## Entities

- Diego Carpintero (speaker; one talk, no page). PangolinGuard is his open-source model and demo (slide: pangolinguard.xyz); ModernBERT is Answer.AI's encoder (model id `answerdotai/ModernBERT-large`); both in plain text.
- [[Hugging Face]]: Datasets, Transformers and the demo Space.

## Concepts

- [[Guardrail Classifiers]]: the main idea; this talk is the fullest recipe in the wiki.
- [[Prompt Injection]], [[Tool Poisoning]], [[Agent Supply Chain]]: the attack vectors.
- [[Deterministic Agent Guardrails]]: the contrast; a classifier is a learned, probabilistic guardrail.
- [[LLM-as-Judge]]: the slower alternative for the same checkpoints.
- [[Fine-Tuning]], [[Small Language Models]], [[Self-Hosted Inference]]: how the classifier is built and run.
- [[Agent Security]]: hub.

## Notable Quotes

- "The LLMs, they have no native separation of concerns between the system controls and the data." (03:06)
- "Model alignment is more a probabilistic preference and it cannot be regarded as a hard constraint." (15:21)
- "What the human reviewer sees may not be what she's actually approving." (15:32)
- "This is obviously not the gold standard for safety. So, this is just the baseline." (43:25)

## Transcript Corrections

- Throughout "modern bird", "modern BERT" → "ModernBERT" (title, slides)
- Throughout "NCP", "NCPs" → "MCP" (slide, VOCABULARY.md)
- 00:01 "identity workflows" → "agentic workflows" (context; Inference)
- 02:08 "prompt personalization" → "prompt impersonation" (slide "impersonation"; he says "prompt impersonation" at 42:05)
- 06:35 "out of the official region" → "out of the refusal region" (slide)
- 09:28, 09:42 "rack vector", "poison rack paper" → "RAG vector", "PoisonedRAG paper" (slide, VOCABULARY.md)
- 12:04 "yellow mode" → "YOLO mode" (slide, VOCABULARY.md)
- 12:29 "Subby AI" → "ZombAIs" (context: Johann Rehberger's name for computer-use agents hijacked by a web page; Inference)
- 13:30 "he created an issue ... GitHub title" → GitHub issue title, Cline repository (slide)
- 17:01 "retrieval augmentation NCPs" → "retrieval augmentation, MCPs" (slide "MCP / RAG")
- 19:21 "new seconds" → "[a few] seconds" (context; Inference)
- 22:17 "8 128 tokens" → "128 tokens" (slide)
- 23:15 "agentic plants" → "agentic plans" (context)
- 23:56 "TPU operations" → "GPU operations" (context: the talk is about GPUs; Inference)
- 28:30 "gate activation function" → "GeGLU" (slide); "buyer bias terms" → "bias terms" (slide)
- 30:26 "Reformer paper" → "RoFormer paper" (context: RoPE comes from RoFormer)
- 34:58 "Inject Guard", "20 opens" → "InjectGuard", "20 open sources" (slide)
- 35:56, 40:22 "this specific Adam optimizer" → `adamw_torch_fused` (slide); "bad size of 60 64" → "batch size of 64" (notebook)
- 39:40 "in-color output ... CLR C CLS token" → "encoder output ... CLS token" (notebook)
- 41:29 "second phase space" → "Hugging Face Space" (demo screen)
- 43:04 "private key and then speak credentials" → "SSH key and MCP credentials" (slide)

## Open Questions

- The title's "$1" is not itemized in the talk (no GPU type, hours or price for the fine-tuning run); the 35 ms latency is given without hardware.
- Accuracy against the bar others set: 84.7% is the speaker's own result on his benchmark mix, and he calls it a baseline. [[Simon Willison]] calls a filter that catches "95% of attacks" "very much a failing grade" ([[2026-11-30 Harness Engineering Research]]); the talk reports accuracy only, not the attack miss rate (false negatives) that decides whether a guardrail holds, nor false positives. See [[Guardrail Classifiers#Open Questions]].
- Which model does the demo run? The notebook fine-tunes ModernBERT-large, while the Space says it uses a "pangolin-guard-base" model (41:38 screen); the reported accuracy is for the notebook run.
- The February 2026 supply-chain figure ("nearly four or 5,000 developers") is the speaker's; no other wiki source covers this incident yet.
