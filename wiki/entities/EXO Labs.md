---
type: entity
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]"]
related: ["[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Speculative Decoding]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, company]
aliases: [EXO, exo, ExoLabs, Exo Labs, Alex Cheema]
---

Company building software to run large open models on local hardware, co-founded and led by Alex Cheema, who has worked on local AI "for over two years" as of July 2026. Its stated mission is "to make AI more accessible" ([[2026-07-11 State of the Union Why Local Why Now]]).

## Details

- Milestones Alex Cheema names: Llama 405B on two MacBooks (dense, about 2 tokens/s, "so it wasn't useful"); DeepSeek V3/R1 at decent speed on a Mac Studio or DGX Spark; Nemotron 3 Ultra (550B) on four DGX Sparks at 30 tokens/s and GLM 5.2 on a DGX Station, both demoed at the July 2026 Local AI Summit ([[2026-07-11 State of the Union Why Local Why Now]]).
- DGX Spark work with [[NVIDIA]]: about three weeks in a conference room at NVIDIA headquarters, with NVIDIA experts swarming the room, gave about 10x over NVIDIA's existing Spark playbook. Method: vLLM as the inference back end, quantizing and tuning models for local, re-tuning data-center defaults for the Spark; no new computer science (self-reported, no benchmark numbers given) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Views: local "soon ... will be the default" as devices shrink and compression improves; "we already have the hardware"; open source explores many paths in parallel (speculative decoding had about three breakthroughs in one week) and the best one spreads; use frontier models to bootstrap efficient open setups ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Local Inference]].
- Ahmad Osman counts EXO with Osmantic's ODS as tools for easy kickstart on specific hardware ([[2026-07-11 State of the Union Why Local Why Now]]).

## Relationships

- Partner of [[NVIDIA]] on the DGX Spark.
- Runs [[Open-Weight Models]] (Llama, DeepSeek, GLM, Nemotron) on [[Local Inference]] hardware.

## Open Questions

- Alex Cheema's "creator of local.ai" [?] in the captions is unclear ([[2026-07-11 State of the Union Why Local Why Now]]).
