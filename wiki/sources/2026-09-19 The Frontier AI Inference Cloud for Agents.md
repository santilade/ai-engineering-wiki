---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]"]
related: ["[[FriendliAI]]", "[[Byung-Gon Chun]]", "[[Self-Hosted Inference]]", "[[Prompt Caching]]", "[[Open-Weight Models]]", "[[Kilo Code]]", "[[Long-Running Agents]]", "[[Multi-Agent Systems]]", "[[Baseten]]", "[[2026-09-19 What's New in Inference Engineering]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[MiniMax]]", "[[Long Context]]", "[[Together AI]]", "[[GPU Kernels]]", "[[Inference Economics]]", "[[2026-09-08 Deep Dive on LLM Inference at Scale]]", "[[2026-11-09 Your Self-Hosted LLM Needs to Say No]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[Inference Control Plane]]", "[[2026-09-19 Operating Distributed Inference Systems at Scale]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[Admission Control]]", "[[KV Cache]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, open-weight-models, kv-cache, vendor-talk]
aliases: [Frontier AI Inference Cloud for Agents, Byung-Gon Chun FriendliAI Talk, Agentic Inference Talk]
---

A 15-minute vendor talk by [[Byung-Gon Chun]] (Gon), founder and CEO of [[FriendliAI]], at the AI Engineer World's Fair (Track 9 "Inference", 2 July 2026; posted 19 September 2026): https://www.youtube.com/watch?v=Hvb2LfMH58c. His argument is that agentic inference is a different problem from chat. The unit of work is the task, not the request, so a serving stack should optimize end-to-end task latency. FriendliAI does this with four "pillars": prefix caching, KV cache management, cache-aware routing and agent-aware optimization ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

All performance and cost numbers are FriendliAI's own (vendor-reported). The customer testimonial is quoted by the vendor, and the competing provider in the demo is not named.

## Key Points

### Who FriendliAI is

- FriendliAI grew out of a research team at Seoul National University. "We are the team that invented continuous batching", and its Orca work "inspired [vLLM]". It is headquartered in San Francisco and has a team in Seoul (slide "Who we are", 01:24) ([00:40](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=40s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). Inference: "Seoul National University" is reconstructed from the captions ("S National University") and the Seoul office.
- He names two trends behind 2026 as "the year agents go into massive production": agent adoption is "going exponential", and open-weight models "have reached the frontier", which makes agents economic (01:25) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-01-24.jpg]]

### One task, two models, one bill

- The same coding agent and prompt (build a tower defense game) ran on GLM-5.2 on FriendliAI and on Anthropic's Opus 4.8. Both completed the workflow. "The important point is not that the outputs are identical", but that both are "clearly usable for many agentic workflows" (02:06) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-02-02.jpg]]

Slide "Frontier-quality agents at a fraction of the cost" ([02:46](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=166s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]):

| Model | Provider | Tokens | Cost |
|---|---|---|---|
| claude-opus-4-8 | Anthropic | 407,296 | $1.523 |
| zai-org/GLM-5.2 | FriendliAI | 259,332 | $0.269 |

- Headline: "5.6x cheaper for the same agent task". The video description says "roughly five and a half times".
- Inference: per token that is about $3.74 per million for Opus against $1.04 per million for GLM-5.2, a 3.6x price gap. The rest of the 5.6x comes from GLM using about 36% fewer tokens on this one run. It is one run of one task, with no repeat count.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-02-46.jpg]]

- "But [model] cost is only one part of the story": to make agents fast and reliable, "the inference stack itself has to change" (03:12) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

### The unit is the task, not the request

- Chat versus agents (slide "From chat requests to agent tasks", 03:28). In chat, the unit is a request: a human asks, the model replies, the human reads, and latency is the time to one response. In an agent, the unit is a task: many model calls plus tool calls, run autonomously, and latency is the time to finish the whole task. "The user does not really care about the latency of one individual request" ([03:58](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=238s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-03-28.jpg]]

- An agent runs a session of tasks. Each task loops plan (an LLM call), act (call a tool) and observe (append the result to the context) until it is done. Inference alternates with non-LLM tool execution, so there are gaps between LLM calls, and an agent can spawn sub-agents in parallel (04:16) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). See [[Multi-Agent Systems]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-04-16.jpg]]

### Consecutive steps share a huge prefix

- Slide "Context accumulates, prefixes repeat" (05:00) shows prompt and completion length distributions from FriendliAI's internal coding-agent runs with GLM-5.2, which it uses day to day. Inputs are "much longer" and grow as the task proceeds, because every observation is appended to the context ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).
  - Reading the chart: prompt lengths peak around 50k to 100k tokens, with a long tail past 600k. Completions are almost all under about 2k tokens (axis to 30k). Inference from the slide; the medians are not labelled.
- "Consecutive agent steps usually share a huge prefix. If we [recompute] the same prefix every time, we are burning a lot of compute on work we already did." He calls this "one of the biggest opportunities in agentic inference" ([05:25](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=325s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). See [[Prompt Caching]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-05-00.jpg]]

- How token-hungry agents are (slide "One task can run hundreds of steps", 06:34): a deep-research-style task, "Explain the speculative decoding framework in vLLM", ran with Claude Code and GLM-5.2 on FriendliAI. It had multiple stages of sub-agents, each running several inferences and tool calls. The slide's labels say "tens-hundreds inferences per task", "minutes-hours wall-clock per task" and "growing context" ([06:12](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=372s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). See [[Long-Running Agents]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-06-34.jpg]]

### Agentic inference is a different problem

Slide "Agentic inference is a different problem" ([06:35](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=395s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]):

| # | Property | Consequence (speech) |
|---|---|---|
| 01 | Context accumulates and grows | prefixes repeat across steps |
| 02 | Non-model work is interleaved | tool time sits between model calls |
| 03 | The number of calls is input-dependent | "you can't really plan around a fixed request rate" |
| 04 | The real metric is end-to-end task latency | not single-request latency |

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-02.jpg]]

### Four pillars of an agentic inference cloud

- Slide "Key engineering" (07:26) lists four pillars: 01 prefix caching, 02 KV cache management, 03 cache-aware routing, 04 agent-aware optimization ("the next frontier"). The slide adds "everything else": model-level optimization, techniques to reduce errors, fast kernels, resilient serving. In speech he also names sparse attention for long context ([07:27](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=447s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). See [[GPU Kernels]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-07-26.jpg]]

- **Prefix caching** (08:08): compute the KV for the shared prefix once and cache it, then on later steps reuse it and process only the new suffix. "Reading from cache is much cheaper than [recomputing] prefill", so TTFT improves and every step uses less compute. "The longer the task runs ... the more valuable this becomes." Slide: "Reuse ≪ recompute. Each step pays only for the green suffix" ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-08-08.jpg]]

- **KV cache management** ([08:41](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=521s)): "caching only works if the KV cache actually fits and can move around efficiently". FriendliAI uses "frugal [?] memory management" to pack more active context into each GPU's memory, and "KV contigation [?]" to shrink the memory footprint. It uses hierarchical caching across GPU memory, host memory and disk to "go beyond GPU limits", and distributed caching so one prefix can be served across replicas, not only inside one instance ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). No slide for this pillar was captured.
- **Cache-aware routing** ([09:26](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=566s)): "a [naive] load balancer may spread requests evenly across GPU clusters, but it can destroy cache locality". A cache-aware router sends each request to the pod that already holds its prefix, "turning a [cold] prefill into [a] cache [hit]", while still balancing load so no pod becomes a hot spot. In the slide, both Task A requests go to GPU pod 1, which holds prefix A. Slide goals: "Maximize KV cache hits; Balance load; Win at cluster scale" ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-09-26.jpg]]

- **Agent-aware optimization** ([10:07](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=607s)): "most systems schedule each LLM [call] as if it were independent". If the optimizer knows the call is part of a longer agent program, it can preempt the right work, speculatively prefill context for a likely next step, and make cache eviction decisions from agent-level context. The goal is to cut end-to-end latency, "not just make one call look fast". The slide shows an agent program (c1 → tool → c2 → tool → c3) feeding "Scheduling, caching, and routing based on program-level context" over the GPUs ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). Inference: the captions say "unlikely next step"; "likely" fits speculative prefill.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-10-56.jpg]]

### Same model, two providers

- Demo ([11:00](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=660s)): GLM-5.2 in [[Kilo Code]] builds a simple mobile game ("Model Crush Saga") through FriendliAI's model API and through an unnamed "Inference Provider A". FriendliAI finished end to end in 1m 47s. In the captured frame, Provider A is still "Writing response..." at 2m 2s. He credits the "[agent-centric]" cloud design ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). Inference: "agent-centric" is reconstructed from the captions ("Asenticentric"). Provider A's finish time is not shown.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-11-06.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-11-14.jpg]]

### The production agent stack

- Slide "A winning production agent stack" (12:08) has three layers: an agent (Kilo, OpenCode, Claude Code, Cursor, Pi, OpenClaw, Hermes Agent, "and more"), an open-weight frontier model (GLM-5.2, MiniMax M3, Kimi K2.7, "and more") and FriendliAI as the inference layer, adding up to "a faster, lower-cost production agent". In his words, the model gives "frontier quality capability and better economics", and the inference cloud gives "the speed, reliability and end-to-end [task] performance" (11:27) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). See [[Open-Weight Models]].

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-12-08.jpg]]

- Customers named (slide "Trusted in production", 12:44): [[Kilo Code]] ("a hugely popular [agentic] AI coding tool serving millions of users") and LG. Kilo testimonial as read by the speaker: over the past year Kilo Code tested several inference providers hosting open and closed models. "In a split test of [GLM-5] usage compared against other third-party providers and direct usage from the model lab [Z.ai], [FriendliAI] was consistently seven times faster with a significantly lower error rate", and it is now "a core component of the [Kilo] stack" ([12:45](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=765s)) ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]). Vendor-reported; "seven times faster" on which metric (TPS, TTFT or task time) is not said.

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-12-44.jpg]]

### Deploy your way

Slide "Deploy your way" ([13:20](https://www.youtube.com/watch?v=Hvb2LfMH58c&t=800s)): "same stack, three ways to deploy" ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]):

| Option | What it is |
|---|---|
| Model API | serverless API for frontier open-weight models; "the fastest way to start" |
| Dedicated Endpoints | your own isolated deployment with guaranteed SLAs for production |
| BYOG (Bring Your Own GPU) | FriendliAI's inference stack on your own infrastructure |

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-13-20.jpg]]

- Takeaways (slide "What to remember", 13:50): frontier open-weight models make production agents economically scalable; agentic inference demands optimizing the task; FriendliAI is "the inference cloud built for agents" ([[raw/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu]]).

![[raw/assets/self-hosting/ai-engineer/2026-09-19-the-frontier-ai-inference-cloud-for-agents-byung-gon-gon-chu/00-13-50.jpg]]

## Entities

- [[Byung-Gon Chun]]: speaker, founder and CEO of FriendliAI.
- [[FriendliAI]]: the vendor; inference cloud for open-weight models.
- [[Kilo Code]]: customer, demo harness and source of the 7x testimonial.
- Plain text: Claude Code (harness for the deep-research example), Anthropic (Opus 4.8 in the cost comparison), LG (customer), Z.ai (GLM maker; "zai-org" on the slide), MiniMax M3 and Kimi K2.7 (open models on the stack slide), vLLM (inspired by Orca, per the speaker), the Orca paper (not the Orca agent IDE in this wiki), OpenCode, Cursor, Pi, OpenClaw and Hermes Agent (agents on the stack slide), Microsoft (event sponsor banner).

## Concepts

- [[Self-Hosted Inference]] (agentic workloads, deployment options, cost comparison)
- [[Prompt Caching]] (prefix caching, hierarchical KV cache, cache-aware routing, agent-aware eviction)
- [[Open-Weight Models]] (GLM-5.2 vs Opus 4.8 on one task)
- [[Long-Running Agents]] and [[Multi-Agent Systems]] (tens to hundreds of inference steps per task, sub-agents in parallel)
- [[GPU Kernels]] (fast kernels listed under "everything else")
- Related talk from the same track: [[2026-09-19 What's New in Inference Engineering]] ([[Baseten]]'s KV-aware routing, offloading and sharing).

## Notable Quotes

- "We are the team that invented continuous batching." (00:40)
- "The user does not really care about the latency of one individual request. The user cares about when the whole task is completed." (03:58)
- "Consecutive agent steps usually share a huge prefix. If we [recompute] the same prefix every time, we are burning a lot of compute on work we already did." (05:25)
- "Agent inference is not just chat with more requests. It's a different problem." (06:35)
- "A [naive] load balancer may spread requests evenly across GPU clusters, but it can destroy cache locality." (09:26)
- "Most systems schedule each LLM [call] as if it were independent." (10:07)

## Transcript Corrections

- 00:22 "I'm gone, founder and CEO of friendly AI" → "I'm Gon, founder and CEO of FriendliAI" (title, slide); "friendly AI" / "friendly" → "FriendliAI" throughout (slide)
- 00:40 "S National University" → "Seoul National University" (Inference: context, Seoul office on slide)
- 01:06 "orca work inspired 3LM" → "Orca work inspired vLLM" (slide "our Orca work inspired vLLM")
- 01:06 "a team in soul" → "a team in Seoul" (slide "San Francisco + Seoul")
- 01:25 onward "open rate motors", "openw rate motor", "motor(s)" → "open-weight models", "model(s)" (slide)
- 02:06 "anthropics opus 4.8" → "Anthropic's Opus 4.8" (slide "Anthropic/Opus-4.8")
- 02:46 "Opus 4.8 cost about a $150" → "about $1.50" (slide: $1.523)
- 02:46, 05:46, 11:00 "unfriendly AI" → "on FriendliAI" (context)
- 03:28 onward "model cores", "tool cores", "calls" heard as "cores" → "model calls", "tool calls" (slide "many model calls plus tool calls")
- 05:46 "explained the spec decoding framework in VLM using code" → "'Explain the speculative decoding framework in vLLM' using Claude Code" (slide)
- 06:12, 06:35, 13:50 "test" (latency, completed) → "task" (slide "end-to-end task latency")
- 06:35 "Tour work is interled" → "Tool work is interleaved" (slide "Non-model work is interleaved")
- 07:02 "agentic goal close" → "agentic workloads" (Inference: context)
- 07:27 "KB cache", "cash aware routing" → "KV cache", "cache-aware routing" (slide); "fast corners", "resilience serving" → "fast kernels", "resilient serving" (slide)
- 08:08 "Asian steps" → "agent steps" (context); "recmp computing prefill" → "recomputing prefill" (context)
- 09:26 "knife load balancer" → "naive load balancer" (description); "part" → "pod" (slide "GPU pod 1"); "a cord prefill into one cache ship" → "a cold prefill into a cache hit" (Inference: context, slide "prefix hit")
- 10:07 "fronture" → "frontier" (slide "the next frontier"); 10:34 "ant latency" → "end-to-end latency" (Inference: context)
- 10:34 "an unlikely next step" → "a likely next step" (Inference: context)
- 11:20 "Asenticentric" → "agent-centric" (Inference: context)
- 11:27 "Minimax and Kimi" → "MiniMax M3 and Kimi K2.7" (slide)
- 12:09 "Hilo is a hugely popular Asantic AI coding tool" → "Kilo is a hugely popular agentic AI coding tool" (slide "Kilo")
- 12:45 "GLM5" → "GLM-5"; "the model lab G.A.I." → "the model lab Z.ai" (Inference: context, "zai-org" on the 02:46 slide)
- 13:13 "the killer stack" → "the Kilo stack" (Inference: context)
- 13:20 "serless API" → "serverless API" (context)
- 14:23 "friendly.ai" → "friendli.ai" (slide)

## Open Questions

- Unclear terms in the KV cache management pillar: "frugal [?] memory management" (packs more active context per GPU) and "KV contigation [?]" (reduces memory footprint). The second may be KV compaction or KV quantization; no slide was captured.
- The cost comparison is one run of one task. The per-token gap (about 3.6x) and the token-count gap (GLM used about 36% fewer tokens) are not separated on the slide, and no repeat runs or quality scores are shown (Inference from the slide).
- "Seven times faster" in Kilo's split test: the metric (throughput, TTFT or task completion) and the GLM-5 settings are not given. The comparison includes direct Z.ai usage.
- "Inference Provider A" in the 1m 47s demo is not named, and its finish time is not shown.
- How FriendliAI's cache-aware routing compares with [[Baseten]]'s KV-aware routing and Revolut's sticky sessions ([[2026-09-19 What's New in Inference Engineering]], [[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]) is not measured in any source. All three describe the same idea at different scales.
- Whether the BYOG option runs FriendliAI's engine on customer-owned or customer-rented GPUs, and what it costs, is not said.
