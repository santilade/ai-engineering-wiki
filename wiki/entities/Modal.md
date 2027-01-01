---
type: entity
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-06-what-is-an-inference-engine-anyway-charles-frye-modal]]", "[[raw/self-hosting/ai-engineer/2026-07-11-state-of-the-union-why-local-why-now-nvidia-osmantic-roboflo]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/evals/ai-engineer/2026-10-26-how-to-test-your-agents-on-real-tasks-with-harbor-xander-son]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-06-02-what-lies-beneath-the-api-benjamin-cowen-modal]]", "[[raw/self-hosting/ai-engineer/2026-11-09-training-your-own-agent-models-with-rl-is-now-practical-jaso]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]", "[[raw/evals/ai-engineer/2026-06-06-evals-are-broken-use-them-anyway-ara-khan-cline]]"]
related: ["[[2026-10-06 What Is an Inference Engine Anyway]]", "[[Inference Engines]]", "[[Self-Hosted Inference]]", "[[Speculative Decoding]]", "[[KV Cache]]", "[[Agent Sandboxing]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[Harbor]]", "[[verifiers]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[CoreWeave]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Runpod]]", "[[Inference Control Plane]]", "[[2026-06-02 What Lies Beneath the API]]", "[[Fine-Tuning]]", "[[Post-Training]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-07-24 Everything Is a Rollout]]", "[[2026-06-06 Evals Are Broken Use Them Anyway]]", "[[Ramp Inspect]]", "[[2026-11-03 Your AI Agents Shouldn't Care Where They Run]]", "[[Admission Control]]", "[[GPU Kernels]]", "[[Inference Economics]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, evals, inference, company, serverless-gpu]
aliases: [Modal Labs, Modal Endpoints, modal.com, Benjamin Cowen]
---

Serverless GPU cloud (modal.com). In the wiki it shows up two ways: as a platform where teams deploy and autoscale inference engines on hundreds or thousands of GPUs, and as one of the sandbox providers that agent and eval harnesses run code on. Charles Frye works on inference there ([[2026-10-06 What Is an Inference Engine Anyway]]).

## Details

- **Inference platform**: Frye has helped teams "deploy and optimize their inference on hundreds or thousands of GPUs on the Modal platform"; his own demo (a VLM placard generator using a Qwen model on SGLang) ran on Modal, and its endpoint dashboard showed autoscaling relieve a traffic spike (TTFT and inter-token latency rising, new replicas draining the queue). The October 2026 product plug: Modal Endpoints, an "initial baseline of reasonably optimized inference engine deployment" to start from (vendor description) ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Cold starts**: GPU memory snapshotting and a custom file system to make serverless GPU cold starts faster, described in its "truly serverless GPUs" blog post (vendor description, not detailed in the talk) ([[2026-10-06 What Is an Inference Engine Anyway]]).
- **Engine and kernel work**: Frye says the team worked on the page-size-one, radix-style KV caching now inside FlashAttention 4; Modal blog posts on host overhead (modal.com/blog/host-overhead-inference-efficiency) and speculative decoding (modal.com/spec-is-all-u-need) are on his slides ([[2026-10-06 What Is an Inference Engine Anyway]]). See [[KV Cache]], [[Speculative Decoding]].
- **DFlash**: Alex Cheema credited Modal with the SGLang team for one of a week's speculative-decoding breakthroughs (DFlash draft models for Qwen; attribution inferred from captions) ([[2026-07-11 State of the Union Why Local Why Now]]).
- **One model per GPU**: Superlinked's slide lists Modal (with TEI) as the one-model-per-GPU pattern its own packing scheduler competes with (vendor comparison) ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- **Sandbox provider**: harnesses such as [[Harbor]] and [[verifiers]] run trials or RL rollouts on Modal alongside Daytona and E2B ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]; [[2026-07-13 Modern Post-Training Deep Dive]]). See [[Agent Sandboxing]].
- [[Ahmad Osman]] (November 2026) points to Modal's CLI for renting GPUs on the fly, so a colleague or a local agent can start a short job and stop it when done (Modal named from context) ([[2026-11-21 What Runs Where Local AI in Production]]).

- **Fine-tuning and RL platform** (Benjamin Cowen, forward-deployed ML engineer, AI Engineer Europe, 2026): Modal pitches "fine-tuning + serverless" as the middle of the spectrum between frontier APIs and self-run Kubernetes clusters: SFT and GRPO examples in about 300 lines each, vLLM serving in 200, on-demand hyperparameter sweeps, and unified sandbox and GPU APIs; a customer scaled to 50,000 to 100,000 sandboxes for RL rollouts in one quarter (vendor-reported). Decagon is named as a customer ([[2026-06-02 What Lies Beneath the API]]). See [[Fine-Tuning]], [[Post-Training]].
- Agent RL (October 2026, Jason Mancuso): training clusters (GA that month), inference endpoints and sandboxes composed into RL; capacity is aggregated across 15 to 20 providers, so 4-8 node clusters schedule fast while 16-32 contiguous nodes are hard. Its answer: compressed sparse weight deltas and an off-policy correction recipe, so rollouts run fleet-wide on mixed GPUs and precisions, about 15% cheaper. Built on Miles and SGLang; code promised (self-reported) ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]).
- Sandbox backend in a Harbor Exec demo (Alex Shaw, July 2026): map-reduce rollouts over Codex sessions ran on Modal ([[2026-07-24 Everything Is a Rollout]]).
- Cline runs its Harbor benchmark containers on Modal ("Modal's online containers", Ara Khan slide, 2026) ([[2026-06-06 Evals Are Broken Use Them Anyway]]).

## Relationships

- Works with the SGLang and vLLM projects as a deployment target; see [[Inference Engines]].
- Competes for inference workloads with providers such as [[Baseten]], [[Together AI]] and [[FriendliAI]] (Inference: no source compares them).
- See also: [[Admission Control]], [[GPU Kernels]], [[Inference Economics]].

## Open Questions

- DFlash's authorship: Cheema's attribution to Modal and the SGLang team rests on captions, and Baseten's slides name DFlash without authors ([[2026-07-11 State of the Union Why Local Why Now]]; [[2026-09-19 What's New in Inference Engineering]]).
