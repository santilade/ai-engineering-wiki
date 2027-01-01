---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]"]
related: ["[[EXO Labs]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Local Inference]]", "[[Prefill-Decode Disaggregation]]", "[[Inference Economics]]", "[[NVIDIA]]", "[[Ahmad Osman]]", "[[2026-08-07 Compression at the Edge]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Speculative Decoding]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, person]
aliases: [Cheema]
---

Co-founder and CEO of [[EXO Labs]], which builds software to run frontier open models on local hardware. In the wiki he gives a 1h45 workshop (April 2026, posted May) on why local inference is a memory problem and how EXO clusters Macs and NVIDIA boxes ([[2026-05-26 Run Frontier AI at Home]]), and speaks on the July 2026 Local AI Summit panel ([[2026-07-11 State of the Union Why Local Why Now]]).

## Details

- **Local inference is decode-bound**: what matters is memory capacity, memory bandwidth and energy per byte; prefill matters less when the harness keeps the prompt cached ([[2026-05-26 Run Frontier AI at Home]]). See [[Local Inference#Hardware that decides decode]].
- **"A 100x" left in price-performance** across kernels, orchestration, harness, models and hardware; he forecasts near-frontier performance for about $5,000 within about 18 months, against about $40,000 and 20 tok/s for GLM 5.1 on four Mac Studios in April 2026 (forecast) ([[2026-05-26 Run Frontier AI at Home]]).
- **Heterogeneous local hardware**: run prefill on a compute-dense box and decode on a high-bandwidth one, streaming the KV cache between them ([[2026-05-26 Run Frontier AI at Home]]). See [[Prefill-Decode Disaggregation]].
- **Batching erodes**: multi-agent fan-out, search-based test-time scaling and per-user weights give a single local user batch sizes above one, and per-user weights would "completely break cloud unit economics" ([[2026-05-26 Run Frontier AI at Home]]). See [[Inference Economics]].
- **Skeptical of hype**: 1-bit quantized or expert-pruned demos and unguided autoresearch runs ("a slot machine"); EXO plans open benchmarks that pair speed with quality ([[2026-05-26 Run Frontier AI at Home]]).
- **July 2026 panel**: names EXO's milestones (Llama 405B on two MacBooks, Nemotron 3 Ultra on four DGX Sparks at 30 tok/s), the 10x DGX Spark speedup with [[NVIDIA]], about three speculative-decoding breakthroughs in one week, and frontier models bootstrapping open setups ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Speculative Decoding]], [[Open-Weight Models]].

## Relationships

- Leads [[EXO Labs]]; partner of [[NVIDIA]] on the DGX Spark work.
- Cites [[Andrej Karpathy]] ("not your weights, not your brain").
- Shared the July 2026 Local AI Summit panel with [[Ahmad Osman]] (Osmantic) ([[2026-07-11 State of the Union Why Local Why Now]]).
- See also: [[Self-Hosted Inference]].

## Open Questions

- His April 2026 workshop says prefill "doesn't actually matter that much" locally, while the same session's main demo speeds up long prefills ([[2026-05-26 Run Frontier AI at Home#Open Questions]]).
