---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]"]
related: ["[[Self-Hosted Inference]]", "[[Inference Engines]]", "[[Prefill-Decode Disaggregation]]", "[[Prompt Caching]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]"]
supersedes: []
superseded_by: []
tags: [evals, self-hosting, inference-benchmarking, performance]
aliases: [Are LLM Performance Benchmarks Reliable, Inference Perf Talk]
---

A 16-minute talk at AI Engineer World's Fair (Inference track, 2 July 2026; posted 19 September 2026) by Ashok Chandrasekar (staff software engineer, Google; llm-d benchmarking SIG lead) and Jason Kramberger (software engineer, Google; Inference Perf co-maintainer) on why inference performance benchmarks often cannot be reproduced. Single-process Python harnesses silently deliver less load than requested and inflate the latency they measure, temperature 0 inflates throughput, and the same dataset is processed differently by different tools. Their fix is Inference Perf, a CNCF project from the Kubernetes serving working group: a multi-process load generator that reports whether it kept up, declarative configuration, and a shared workload catalog. This is about serving-performance benchmarks, not model-quality benchmarks. Video: https://www.youtube.com/watch?v=l1-D89bAuOA

## Key Points

### What production-scale benchmarking needs

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-03-48.jpg]]

- The ecosystem: model-server benchmarks (vLLM, SGLang; developer-focused Python scripts), competitive-analysis tools (MLPerf, SemiAnalysis, Artificial Analysis; comparing accelerators), web load tools (Locust, Grafana k6) and production-scale LLM benchmarks for a whole serving stack, the talk's focus (01:03–02:11) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).
- A production stack such as llm-d has online and batch workloads, inference pools of many servers, prefill/decode disaggregation and autoscaling. Its benchmark must sustain high load and concurrency, simulate real workloads, report accurate metrics and percentiles, and sweep loads to find saturation and check SLOs such as P90 time to first token (02:47–04:34) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]). See [[Self-Hosted Inference]], [[Prefill-Decode Disaggregation]].

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-04-44.jpg]]

- Four common pitfalls, behind their repeated failure to reproduce others' published numbers: production-scale accuracy, metric observability (is the harness itself failing?), reproducibility and stochasticity, and input dataset quality (04:34–05:29) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

### The pitfalls, measured

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-05-24.jpg]]

- Requested vs achieved QPS, target 200: single-process on 2 vCPU 38.6 QPS, multi-process on 2 vCPU 65.5, single-process on 44 vCPU 171.5, multi-process on 44 vCPU 199.6. Python's global interpreter lock makes a single-process harness CPU bound, and it reports results as if it ran 200 (05:29–06:35) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-06-32.jpg]]

- Latency inflation: against a zero-latency simulated server at 1,000 QPS, single-process tools added up to 58 s of artificial delay while collecting streamed tokens; the multi-process design added under 1 ms (0.63 ms). A thrashing client reads as a bottlenecked server (06:35–07:16) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-08-06.jpg]]

- Reproducibility: a shared result claiming 20% better throughput had temperature 0; on identical hardware temperature 0 gave 6,767 tokens/s against 5,573 at 0.7, a 21% variance from configuration alone. The same public dataset (ShareGPT, 3K requests at 10 QPS) produced 1,052,100 input tokens in one tool and 702,412 in another, a 50% discrepancy from different sampling and truncation (07:19–08:06) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]). See [[Inference Engines]].

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-08-26.jpg]]

- More open questions for any harness: ignore EOS for deterministic output length, the effect of random data on expert routing in MoE, prefix cache hit rate, inter-token and inter-chunk latency, deep-token ratio, multi-turn chat and concurrency, high-fidelity trace replay. "A lot of times you diagnose it as your server or inference stack problem but ... it could be your benchmark harness" (08:06–08:39) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]). See [[Prompt Caching]].

### Inference Perf

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-08-52.jpg]]

- A CNCF project spun out of the Kubernetes serving working group: declarative configuration for reproducible runs, a load generator that gets around the GIL across processes, and client metrics reported next to server metrics so a failing tool can be told from a failing system under test (08:39–09:52) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-09-52.jpg]]

- The main process queues requests by planned time (Poisson, constant rate or fixed concurrency); worker processes with their own event loops pull from the request queue and record when each request actually fired against its plan (09:52–10:34) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-10-34.jpg]]

- Load fidelity at a 5,000 QPS target: Locust (Python) 1,634, MLPerf (C++/Python) 1,944, Inference Perf 4,998, k6 (Go) 5,000; Inference Perf keeps up and "most importantly actually report[s] that it was able to keep up" (10:34–11:00) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-11-42.jpg]]

- Configuration goes beyond model, prompt count and sequence lengths: an agentic load configuration replays conversations with input and output length distributions (11:00–11:51) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-12-48.jpg]]

- A published workload catalog (multi-turn generation, tree of thought, agentic code generation, batch summarization) gives each scenario a natural-language narrative plus configuration variables in generic terms, so other tools can adopt the same workloads; Prism, a UI in the llm-d project, shares workloads and results (11:51–12:50) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-14-00.jpg]]

- A Prism result for the agentic code-generation workload on TPUs at production scale (eight replicas): combined llm-d optimizations against a plain Kubernetes service in front of the replicas, reaching "almost hundreds of thousands of tokens per second" (Google-reported; chart of total tokens/s against normalized TPOT) (12:50–14:02) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

### Principles for valid benchmarking

![[raw/assets/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j/00-15-04.jpg]]

- Client concurrency: never use single-process tools for production thresholds; require multi-process architectures above 400 QPS. Metric fidelity: measure actual dispatch against target schedule so the client cannot quietly throttle traffic. Fix stochastic variables: temperature 0 forces greedy decoding and accelerates generation artificially. Context-aware datasets: standardize prompt structures and report prefix cache hit ratios to prevent sequence-based TTFT variance (14:02–15:04) ([[raw/evals/ai-engineer/2026-09-19-are-llm-performance-benchmarks-reliable-ashok-chandrasekar-j]]).

## Entities

- None with pages. Google, llm-d, Inference Perf, Prism, CNCF, Locust, k6, MLPerf, SemiAnalysis and Artificial Analysis are plain mentions.

## Concepts

- [[Self-Hosted Inference]], [[Inference Engines]], [[Prefill-Decode Disaggregation]], [[Prompt Caching]], [[Evaluation Engineering]], [[Agent Benchmarks]].

## Notable Quotes

- "A lot of times you diagnose it as a your server or inference stack problem but in a lot of cases it could be your benchmark harness." (08:28)

## Transcript Corrections

- 00:22 "Ashok Chandra Seeker" → Ashok Chandrasekar (title, slide)
- 00:47 "Jason Kroger" → Jason Kramberger (title, slide)
- 00:22 "LLMD" → llm-d (description)
- 00:22, 08:52 "inference perf", "inferencepf" → Inference Perf (description)
- 01:03 "VLM, SGLAN" → vLLM, SGLang (VOCABULARY.md)
- 01:28 "MLPF", "semi analysis" → MLPerf, SemiAnalysis (slide, VOCABULARY.md)
- 01:28 "locus, graphfana, ksix" → Locust, Grafana k6 (slide)
- 03:01 "pre-fill decode disagregation" → prefill/decode disaggregation (wiki page)
- 06:03 "shad core mission", "mission" → shared-core machine, machine (context)
- 07:46 "shar GPD" → ShareGPT (slide)
- 09:52 "poison process" → Poisson process (context)

## Open Questions

- Which harnesses were tested is not named on the QPS and latency slides; results for the named tools appear only in the 5,000 QPS chart.
- How this relates to the wiki's other benchmark protocols (NVIDIA's warm-up and Docker protocol, Runpod's workload ladder; see [[Self-Hosted Inference]]): Inference: as summarized in the wiki, none of them checks achieved against requested load, which is this talk's central point.
