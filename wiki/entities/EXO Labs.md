---
type: entity
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]"]
related: ["[[2026-07-11 State of the Union Why Local Why Now]]", "[[NVIDIA]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Open-Weight Models]]", "[[Quantization]]", "[[Speculative Decoding]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[Alex Cheema]]", "[[Prefill-Decode Disaggregation]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Ahmad Osman]]", "[[Tailscale]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, company]
aliases: [EXO, exo, ExoLabs, Exo Labs]
---

Company building software to run large open models on local hardware, co-founded and led by [[Alex Cheema]], who has worked on local AI "for over two years" as of July 2026. Its stated mission is "to make AI more accessible" ([[2026-07-11 State of the Union Why Local Why Now]]).

## Details

- Milestones Alex Cheema names: Llama 405B on two MacBooks (dense, about 2 tokens/s, "so it wasn't useful"); DeepSeek V3/R1 at decent speed on a Mac Studio or DGX Spark; Nemotron 3 Ultra (550B) on four DGX Sparks at 30 tokens/s and GLM 5.2 on a DGX Station, both demoed at the July 2026 Local AI Summit ([[2026-07-11 State of the Union Why Local Why Now]]).
- DGX Spark work with [[NVIDIA]]: about three weeks in a conference room at NVIDIA headquarters, with NVIDIA experts swarming the room, gave about 10x over NVIDIA's existing Spark playbook. Method: vLLM as the inference back end, quantizing and tuning models for local, re-tuning data-center defaults for the Spark; no new computer science (self-reported, no benchmark numbers given) ([[2026-07-11 State of the Union Why Local Why Now]]).
- Views: local "soon ... will be the default" as devices shrink and compression improves; "we already have the hardware"; open source explores many paths in parallel (speculative decoding had about three breakthroughs in one week) and the best one spreads; use frontier models to bootstrap efficient open setups ([[2026-07-11 State of the Union Why Local Why Now]]). See [[Local Inference]].
- [[Ahmad Osman]] counts EXO with Osmantic's ODS as tools for easy kickstart on specific hardware ([[2026-07-11 State of the Union Why Local Why Now]]).

### The EXO app (April 2026 workshop)

- Mission: "drive down the cost of running frontier AI systems locally", working across models, software and hardware; the name comes from exocortex ([[2026-05-26 Run Frontier AI at Home]]).
- One background app per device; devices discover each other, form a mesh over any connection (Thunderbolt, Ethernet, Wi-Fi), and EXO picks how to split each model "instance" from a live view of the physical topology. Every device serves the same HTTP API and dashboard; remote access goes through [[Tailscale]], not bundled ([[2026-05-26 Run Frontier AI at Home]]).
- Cluster state is event-sourced: each node writes an append-only log, logs are merged, and a new node replays the history, so requests survive devices joining, sleeping or leaving ([[2026-05-26 Run Frontier AI at Home]]). See [[Agents as Distributed Systems]].
- RDMA over Thunderbolt 5 cut Mac-to-Mac latency from about 300 µs to single-digit microseconds, which made tensor parallelism (two synchronizations per layer) faster than a single device rather than only bigger (self-reported) ([[2026-05-26 Run Frontier AI at Home]]).
- Demo: GLM 5.1 (about 1T parameters, 4-bit, almost 400 GB) tensor-parallel over MLX RDMA on four 512 GB Mac Studios; Qwen3.5-35B-A3B at 80.5 tok/s on two of them (on screen). Instances can mix engines: MLX on Macs, vLLM (CUDA) on an NVIDIA box ([[2026-05-26 Run Frontier AI at Home]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs/01-17-06.jpg]]

- Heterogeneous split: prefill on a DGX Spark-class box (an ASUS build, about $4,000), decode on a MacBook, KV cache streamed over 10 Gb Ethernet; about 7.2 s to 4.8 s to first token on a paper-summary prompt, "around 2x" on a larger one (self-reported live demo) ([[2026-05-26 Run Frontier AI at Home]]). See [[Prefill-Decode Disaggregation]].
- Kernel fusion on Qwen 3.5 for Apple silicon: +30% after finding the model ran about 50% under its theoretical speed (self-reported) ([[2026-05-26 Run Frontier AI at Home]]).
- New models need converting to MLX; a new checkpoint of a supported architecture (GLM 5.1 after GLM 5) needs only a weight conversion, while Gemma 4's unusual KV cache took real work ([[2026-05-26 Run Frontier AI at Home]]).
- Planned: a public benchmark site with thousands of runs (models, quantizations, pruning) pairing speed with quality and intelligence per joule, showing the Pareto frontier for a budget ([[2026-05-26 Run Frontier AI at Home]]).
- Not to be confused with Exo, a research agent runtime paper (arXiv 2611.00463, October 2026) that Osman cites ([[2026-11-21 What Runs Where Local AI in Production]]).

## Relationships

- Partner of [[NVIDIA]] on the DGX Spark.
- Runs [[Open-Weight Models]] (Llama, DeepSeek, GLM, Nemotron) on [[Local Inference]] hardware.
- Led by [[Alex Cheema]].

## Open Questions

- Alex Cheema's "creator of local.ai" [?] in the captions is unclear ([[2026-07-11 State of the Union Why Local Why Now]]).
