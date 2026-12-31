---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-04-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-05-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-07-06.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-07-52.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-08-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-10-00.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-13-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-14-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-16-44.jpg]]"]
related: ["[[Hugging Face]]", "[[GPU Kernels]]", "[[Agent Skills]]", "[[Skill Evals]]", "[[Fine-Tuning]]", "[[Multi-Agent Systems]]", "[[Andrej Karpathy]]", "[[OpenCode]]", "[[Claude Code]]", "[[Codex]]", "[[Unsloth]]", "[[Steve Yegge]]", "[[Agent Observability]]", "[[Self-Improvement Loop]]", "[[Automatic Prompt Optimization]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-08-07 Compression at the Edge]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, gpu-kernels, fine-tuning, agent-skills, multi-agent, software-factories]
aliases: [Your Coding Agent Should Do AI System Engineering]
---

An 18-minute talk at AI Engineer Europe (posted 21 May 2026) by Ben Burtenshaw of [[Hugging Face]]. Coding agents are now accepted, so engineers should move "closer to the silicon": with the right [[Agent Skills|skills]] loaded, agents can write and benchmark CUDA kernels, fine-tune a model end to end from one prompt, and run a multi-agent research lab overnight. The second, "boring" point is that this needs standard open repos and primitives on the Hub (kernels, jobs, buckets, Trackio). Results are Hugging Face's own. Video: https://www.youtube.com/watch?v=JomVvNDjGb8

## Key Points

### Boss 1: kernels with an agent

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-04-40.jpg]]

- Kernel hackathons (GPU MODE, a recent AMD hackathon) and papers such as KernelBench show agents can write valid, optimized CUDA kernels; the open question is how to distribute them and get them into inference engines (01:59–02:56) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[GPU Kernels]].
- Efficiency splits into compute (FLOPs), memory (moving tensors, usually the bottleneck) and overhead (Python, PyTorch dispatch); an H100 does about a petaflop per second but has about 3 TB/s of memory bandwidth, so the GPU often waits. Kernels like FlashAttention raise arithmetic intensity, "keep the GPUs warm" (03:48–05:06) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).
- Hugging Face's `kernels` library distributes kernels as versioned Hub repos with a TOML file stating supported hardware and CUDA and software versions, so a kernel writer becomes "a kernel publisher, just like a model publisher" (slide 05:20: unified tooling, reproducibility, native PyTorch compatibility) (05:06–06:07) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-07-06.jpg]]

- Skills are "file-based context" that turn a zero-shot task into a few-shot one; Hugging Face puts maintained skills inside each project (`kernels skills add`, `hf skills add`, `gradio skills add`) and keeps experimental ones in a separate Hugging Face skills repo. The kernels skill centres on benchmarking scripts and reference examples (06:08–07:52) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[Agent Skills]].

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-07-52.jpg]]

- Result (slide 07:52): an agent-written Qwen3-8B RMSNorm kernel gave a 1.94x average speedup on H100 (the description says 1.88x); comparable results with Claude Code on Opus 4.5, Codex on "gpt-3.3-codex" (as written; Inference: GPT-5.3-Codex) and OpenCode on GLM-5. On end-to-end LTX-Video generation (H100) the chart shows custom kernels alone at 2.70 s versus 2.87 s baseline, torch.compile at 2.14 s and optimized kernels plus torch.compile at 2.01 s. Burtenshaw calls it "not a state of the art speedup", just low-hanging fruit on hardware a model was not tuned for (07:52–08:36) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

### Evaluating skills with upskill

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-08-36.jpg]]

- upskill (open source, maintained by Hugging Face) generates a skill, generates an eval for it, and compares models on the same skill, as "a gateway to using cheaper and open models with skills" (08:37) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[Skill Evals]].
- On the h100-diffusers-kernels skill (slide 08:36): gpt-oss went from 40% to 20% accuracy with the skill (-20) using 11% more tokens; Haiku 0% to 20% with 51% fewer tokens; Kimi 20% to 60% with 91% fewer tokens (515,297 to 48,651); Opus 40% to 40% with 8% more tokens. The spoken summary ("GPT-OSS is slightly less accurate using the same tokens") understates the drop ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

### Boss 2: fine-tune from one prompt

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-10-00.jpg]]

- "Fine-tune Qwen3-0.6B on the dataset open-r1/codeforces-cots": the Hugging Face blog "We Got Claude to Fine-Tune an Open Source LLM" (4 December 2025) has Claude Code run SFT, DPO or GRPO through HF CLI skills, on GPUs run by Hugging Face Jobs. A second post (20 February 2026) does the same with [[Unsloth]] for cheaper training. The video description reports 35% on LiveCodeBench for the fine-tuned Qwen3-0.6B; the talk shows no score (09:26–10:14) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[Fine-Tuning]].

### Boss 3: a multi-agent research lab

- [[Andrej Karpathy]]'s autoresearch (built on nanoGPT and nanochat) had Claude Code edit a training script experiment by experiment, improving bits per byte. Burtenshaw found one agent iterating alone odd and distributed it as "AutoLab" (10:16–11:18) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-13-20.jpg]]

- Roles: a **researcher** scouts Hugging Face papers (via its CLI) for ideas and turns them into hypotheses; a **planner** keeps the experiment queue; **workers** each get one git worktree and one hypothesis, implement it in the training script and launch it as a Hugging Face Job on H100s; a **reporter** monitors jobs and syncs a Trackio dashboard. A **reviewer** rejects duplicates and stale ideas. The main branch holds the train script and a score file; workers submit patches (11:22–12:54) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[Multi-Agent Systems]].
- Implemented as an [[OpenCode]] agent configuration, also in [[Codex]] and [[Claude Code]], and separately in [[Steve Yegge]]'s Gas Town ("wild west stuff"); it is "more just a conceptual implementation" (12:16–12:43) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-14-40.jpg]]

- Prompts (13:50–15:12): run one autonomous research pass with defined roles; the planner proposes up to two fresh single-change experiments; a shared HF bucket holds storage so scripts are not re-uploaded. The planner template carries current state (master hash, master val_bpb 0.962777), a do-not-repeat list of failed experiments with their deltas, and the hyperparameters it may change; the reviewer gets failed and successful experiments and the latest score ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). Burtenshaw says the tables are verbose and could be trimmed. See [[Self-Improvement Loop]].
- Trackio, Hugging Face's open-source metrics dashboard, stores data as plain parquet, so an agent can skip the UI and query or chart it (a Gantt chart of agent runs); it also takes events, warnings and email notifications "if your agents are kind of going rogue" (13:08–16:45) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]). See [[Agent Observability]].

![[raw/assets/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten/00-16-44.jpg]]

### Takeaways

- Verifiable experiments (training a model, writing CUDA kernels) are easy to hand to agents (16:45) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).
- "Agents work best with primitives. Do not abstract. Expose, well." An abstracted API the agent cannot get behind "is a ceiling" (17:18–17:25) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).
- "The Hugging Face hub is ready", with storage, tracking, compute and versioning (17:30) ([[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]).

## Entities

- [[Hugging Face]] (speaker's employer; kernels, upskill, Trackio, Jobs, buckets), [[Andrej Karpathy]] (autoresearch), [[Unsloth]], [[OpenCode]], [[Claude Code]], [[Codex]], [[Steve Yegge]] (Gas Town). Ben Burtenshaw is named in plain text; Merve Noyan's fine-tuning talk is mentioned (see [[2026-08-07 Compression at the Edge]] for her panel).

## Concepts

- [[GPU Kernels]], [[Agent Skills]], [[Skill Evals]], [[Fine-Tuning]], [[Multi-Agent Systems]], [[Self-Improvement Loop]], [[Agent Observability]], [[Automatic Prompt Optimization]].

## Notable Quotes

- "We need to go kind of closer to the silicon and tackle harder problems." (01:14)
- "It takes a task from being zero-shot to being few-shot." (06:40)
- "Agents work best with primitives. Do not abstract. Expose, well." (slide, 17:24)

## Transcript Corrections

- 02:10 "GPU mode" → "GPU MODE"; "kernel bench" → "KernelBench" (context)
- 09:00 "Kimmy" → "Kimi" (slide)
- 09:46 "Qwen 3 6B" → "Qwen3-0.6B" (slide)
- 10:00 "Onslaught" → "Unsloth" (slide)
- 10:29 "Andre Karpathy", "Auto Research" → "Andrej Karpathy", "autoresearch" (wiki page)
- 11:22 "archive papers" → "arXiv papers" (context)
- 12:16 "open code" → "OpenCode"; "Gastown" → "Gas Town" (wiki pages)

## Open Questions

- The RMSNorm speedup is 1.94x on the slide and 1.88x in the description.
- The LTX-Video chart suggests torch.compile gives most of the gain (2.87 s to 2.14 s) and custom kernels add little on top (2.01 s), which fits [[Daniel Han]]'s advice to try torch.compile before writing kernels ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). Inference: the slide is the evidence; the speaker did not draw this conclusion.
- No AutoLab results (score gains, cost per night) are given; compare [[Alex Cheema]]'s warning that unguided autoresearch is "a slot machine" ([[2026-05-26 Run Frontier AI at Home]]).
