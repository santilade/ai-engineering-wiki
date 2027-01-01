---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]"]
related: ["[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[Local Inference]]", "[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[Inference Economics]]", "[[Small Language Models]]", "[[Continual Learning]]", "[[Quantization]]", "[[NVIDIA]]", "[[EXO Labs]]", "[[Alex Cheema]]", "[[Guardrail Classifiers]]", "[[Agent Benchmarks]]", "[[Data Flywheel]]", "[[Fine-Tuning]]", "[[KV Cache]]", "[[Open-Weight Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, local-inference, person]
aliases: [Osman, Osmantic, ODS, Osmantic ODS, Portal harness]
---

Founder and CEO of Osmantic and a moderator of r/LocalLLaMA, based on a homelab of 14 RTX 3090s. Osmantic builds ODS, an open-source system that installs and tunes local AI per hardware (github.com/Osmantic/ODS), and the Portal coding harness. In the wiki he speaks on the July 2026 Local AI Summit panel ([[2026-07-11 State of the Union Why Local Why Now]]) and gives a November 2026 workshop on choosing model, quantization, engine and hardware per workload ([[2026-11-21 What Runs Where Local AI in Production]]).

## Details

- **Thesis**: "you don't need frontier intelligence at every step"; small specialized models per use case and workflow are the future, so collect agent traces now ([[2026-07-11 State of the Union Why Local Why Now]]; [[2026-11-21 What Runs Where Local AI in Production]]). See [[Small Language Models]].
- **Two problems**: "open source AI is an optimization problem. Local AI is a user experience problem"; local AI is in "the '90s of Linux" and a bad first experience loses users for good, so ODS ships tuned defaults and a search engine ([[2026-07-11 State of the Union Why Local Why Now]]; [[2026-11-21 What Runs Where Local AI in Production]]). See [[Local Inference#Adoption gap]].
- **"Local" means control**: on-premises, colocated or rented hardware counts if you control it end to end; "the cloud is pretty much someone else's basement" ([[2026-07-11 State of the Union Why Local Why Now]]; [[2026-11-21 What Runs Where Local AI in Production]]).
- **Engine per model per chip**: llama.cpp's breadth costs per-platform optimization; ODS picks whichever engine is best for a model on a platform. In Osmantic's Local AI 201 runs, an RTX PRO 6000 on vLLM served 50 streams at 1,291 tok/s while a DGX Spark, Strix Halo and M5 MacBook Pro stayed at 32 tok/s (self-reported) ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Inference Engines]].
- **Measure on your own hardware and task**: public indexes pick candidates, task evals pick deployments; hosts of one open model differ by about 6 points on GPQA Diamond ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Agent Benchmarks]].
- **Buy, rent or call an API**: a GPU costs the same busy or idle, so utilization moves cost per token about 100x; below a request-rate threshold rent or use the API (Airbnb's figure: about 15-30 requests per minute) ([[2026-11-21 What Runs Where Local AI in Production]]). See [[Inference Economics]].
- **Continual learning has to be local**: providers train for their users' "normal distribution", so per-business weight updates need hardware you control; his November 2026 recipe is Engram memory plus decision models plus weight edits, a bet nobody has shown working together yet ([[2026-07-11 State of the Union Why Local Why Now]]; [[2026-11-21 What Runs Where Local AI in Production]]). See [[Continual Learning]].
- **Forecasts on record**: Opus 4.5-quality models in Claude Code on one RTX PRO 6000 before end of 2026 (January 2026; he says Qwen 3.6 27B met it by April), Opus 5.5's level open around March 2027, and a 1B model beating Opus 5.5 within three years ([[2026-11-21 What Runs Where Local AI in Production]]).

## Relationships

- Founder of Osmantic (ODS, Portal); co-launched an inference engine for NVIDIA's RTX Spark with [[NVIDIA]] and ran Local AI 201 with Hugging Face ([[2026-11-21 What Runs Where Local AI in Production]]).
- Shared the Local AI Summit panel with [[Alex Cheema]] ([[EXO Labs]]), who also counts easy per-hardware setup (ODS, EXO) as the next step ([[2026-07-11 State of the Union Why Local Why Now]]).
- See also: [[Data Flywheel]], [[Fine-Tuning]], [[KV Cache]], [[Open-Weight Models]].

## Open Questions

- His own figures (Local AI 201 races, ODS's 72 tok/s on RTX Spark) are self-reported by a company that sells the stack ([[2026-11-21 What Runs Where Local AI in Production]]).
