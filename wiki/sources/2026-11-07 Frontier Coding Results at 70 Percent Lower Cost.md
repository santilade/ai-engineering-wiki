---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]"]
related: ["[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Model Routing]]", "[[Token Efficiency]]", "[[Agent Benchmarks]]", "[[Theory of Constraints]]", "[[Prompt Engineering]]", "[[Context Engineering]]", "[[OpenAI]]", "[[Anthropic]]", "[[Gemini]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, orchestration, agent-cost, benchmarks, research]
---

A 31-minute research talk by Nouha Dziri (senior research scientist at Cohere; Mila, Allen Institute) at AI Engineer Code Summit SF (Nov 2026; posted 7 November 2026) on teams of coding agents: a lead that delegates to workers beats a solo agent on long tasks but costs 4 to 7 times more, so the paper treats team design as a compute-allocation problem. Hundreds of runs on ProgramBench and Commit0 give three rules: put workers at the stage where the task is stuck, delegate in one early burst, and pair a strong lead with cheap workers, which reaches near all-frontier results at about 70% lower cost (author-reported) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). Video: https://www.youtube.com/watch?v=maitMe9HCvw

## Key Points

### Teams as a third axis of inference-time compute

- Two classic ways to make an agent stronger at inference time are think longer (one longer chain) and sample more (independent parallel attempts); on long tasks both hit a filling context window, and each sample still does the whole task. A team is "a new axis": the lead keeps the task, workers start with a fresh context, read files, run tests and dig through logs, and send back "only a compact result" (00:22–01:44) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Multi-Agent Systems]] and [[Context Engineering]].
- A first "society of agents" experiment did not self-organize: agents preferred to build their own versions, discussed things that did not matter, stepped on each other's toes and reported back to the lead (02:30–03:11) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-01-44.jpg]]

### Team design as compute allocation

- A team configuration is c = (stage, worker model, number of workers, lead model); stage is where workers go: planning (P), implementation (I), verification (V) or all (PIV). The metric is efficiency, "reward per added dollar" over the solo agent: η = (R_c − R_solo) / (C_c − C_solo), in reward points per $100 (04:20) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Token Efficiency]].
- The harness is deliberately minimal and hierarchical (built on a mini-SWE-agent-style base; Inference: "mini-sweet agent" as heard), with every choice exposed so one can change at a time. All agents work through a bash tool in one shared workspace; the lead hands out work with a `delegate_agent` tool, decides team size, merges results, and can resume, kill or correct a worker; workers see only their subtask and can message other workers (05:06–06:25) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Orchestration Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-04-20.jpg]]

- **Blocking vs asynchronous lead**: a blocking lead waits for every worker; an async lead keeps working and supervises. With a minimal prompt the async lead "doesn't know when to wait": it builds on its own guesses, ignores or redoes late reports, and sometimes submits while workers are still running, so their work is lost (06:26–09:03) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-06-44.jpg]]

### The benchmarks

- **ProgramBench**: 200 programs (from jq and ripgrep to SQLite, FFmpeg and PHP); the agent gets an executable it can run but not read plus docs, probes it for interface, edge cases and behavior, rebuilds it, and is scored on hidden behavioral tests. On FFmpeg the best leaderboard model passes about 10% of tests (06:56–07:48) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Agent Benchmarks]].
- **Commit0** (Commit0-Lite on the slide): a skeleton, docs and unit tests are given, so the plan is known (18:31) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-07-10.jpg]]

### Results (GPT-5.6 Sol unless noted; author-reported)

- Teams beat a single agent, at 4–7× the cost: with a minimal prompt a blocking-lead team gains +9.7 points over solo; blocking beats async but costs more and runs longer (07:48–09:03) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).
- A heavy "PIV" prompt (explicit explore-and-plan, implement and verify tracks, folders to write in, adversarial verifier workers) lifts the solo agent +5.6 points (52.1% → 57.7%) and closes the gap: blocking and async teams both reach about 63%, because the lead is told when to wait. She calls the prompt tuning "not ideal cuz we spent too much time there"; teams still cost 6–7× solo (09:05–11:08) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Prompt Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-09-52.jpg]]

- **Workers at one stage only** (plan, implement or verify): on ProgramBench planning-only delegation matches the full PIV team's reward at half the cost; η for planning is 3.8 against at most 2.4 for the next best stage ("each planning dollar buys almost 1.6 more"); more implementation or verification workers raise cost with solo-level reward (11:32–14:24) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Theory of Constraints]].
  - Why: ProgramBench exposes only a black box, so discovery is the bottleneck; several workers probe different parts in fresh contexts and each hands back a compact report, so "the lead learns more than it could do alone" (14:24–15:11).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-14-24.jpg]]

- **One early burst**: with planning guidance all 674 delegation calls (per run, average) happen in one burst before any code is written; with PIV guidance the same burst happens, then the lead keeps delegating, +830 calls during implementation and verification with no reward gain (about $500 as spoken); planning gets 2.4× more reward per delegation call (15:12–16:46) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).
- **Why implementation workers fall short** on ProgramBench: only the lead explored, so the plan is incomplete; each worker sees a narrow slice; given more context, workers overstep and build features nobody asked for; 84% of messages go to the lead and nobody sees who is doing what; the lead pays for the gaps by stitching duplicated work, so latency rises and reward falls (16:46–18:22) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-18-30.jpg]]

- **The bottleneck differs by task**: on Commit0 implementation is the best stage to delegate (in 8 of 10 team setups on the slide); doubling implementation workers gave the biggest gain (results in the paper's appendix). "You need to allocate more agents at the software engineering stage that bottlenecks your task" (18:31–19:38) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-19-38.jpg]]

### Cheap workers, strong lead

- With GPT-5.6 Luna, Terra and Sol (cheapest to strongest), a Sol lead with Luna planning workers gets almost the same reward as Sol with Sol workers at about 60% lower cost. The reverse fails: "cheap workers can't make up for a weak lead". "The lead sets the ceiling and the workers set the price": a Terra lead with Luna workers (51%) still trails Sol working alone (57%) (19:50–22:02) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]). See [[Model Routing]].
- Left alone the lead spawned about five workers on average. Imposing 2 to 16 Luna planners under a Sol lead kept raising reward; the 16-planner team is 38% cheaper than the all-Sol planning team and 70% cheaper than Sol workers at every stage (PIV). Budget stopped them before a ceiling; more implementation or verification workers did not help (22:08–23:38) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-22-08.jpg]]

### How agents communicate

- Every agent had a send-message tool to any other agent. 84% of messages went worker → lead, fewer than one worker-to-worker message per task (4% of messages): "even when they can talk to each other, they actually behave like a hierarchy". The pattern holds across models, including Claude Opus 4.7 and Gemini (23:39–24:42) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).
- Peer messaging did not raise reward in their harness: about half of Luna's messages were malformed and rejected; Sol writes 3.4× more message text than Luna with no gain; messaging cost Luna teams 4–7 points and changed nothing for Sol and Terra, because messages were mostly status reports the lead already had (24:42–25:44) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).
- She does not conclude peer messaging is unnecessary: at larger scale agents should talk directly. She attributes the result partly to the harness and task: the lead split work into independent pieces and workers could not see who else was in the sandbox, so a message board might have helped (25:44–27:04) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-27-06.jpg]]

### Not every model knows how to lead

- Same harness and tools across model families: GPT-5.6 teams delegate often and gain up to about 7 points; Claude Opus 4.8 gains almost 6; Claude Opus 4.7 rarely delegates and gains little; Claude Haiku 4.5 and the Gemini Flash models (3.7, 3.8) delegate as much as GPT-5.6 but gain nothing. Two things must go right: "the lead chooses to delegate" and "it makes good use of what comes back" (27:06–28:08) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-28-08.jpg]]

### Takeaways and open problems

- Three takeaways: teams are a real new axis for inference-time compute but cost several times more (up to +10 points); "where you put agents matters more than how many", so find the bottleneck and scale the team there; a strong lead with cheap workers gets near-frontier results at a fraction of the cost (28:08–28:59) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).
- Open problems on her slide: hierarchy vs self-organization for thousands of agents (can agents design the team from task, budget and deadline? "We think so"); alternative communication as projects outgrow one lead, emergent or trained; per-task prompt tuning of the lead does not scale; multi-agent safety and security, since "errors propagate through delegation" and teams run 24/7 unsupervised (29:00–31:03) ([[raw/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz]]).

![[raw/assets/software-factories/ai-engineer/2026-11-07-how-to-get-frontier-coding-results-at-70-lower-cost-nouha-dz/00-29-00.jpg]]

## Entities

- [[OpenAI]] (GPT-5.6 Luna, Terra, Sol), [[Anthropic]] (Claude Opus 4.8, Opus 4.7, Haiku 4.5), [[Gemini]] (3.7 and 3.8 Flash): the model families tested as leads.
- Cohere, Nouha Dziri, ProgramBench, Commit0: no pages (single source). The paper and blog are linked by QR code only; first authors named as heard, "Kenan and Daniel".

## Concepts

- [[Multi-Agent Systems]] (teams vs solo, peer messaging), [[Orchestration Engineering]] (blocking vs async lead, delegation bursts), [[Model Routing]] (strong lead, cheap workers), [[Token Efficiency]] (reward per added dollar), [[Theory of Constraints]] (delegate at the bottleneck stage), [[Prompt Engineering]] (minimal vs heavy lead prompt), [[Agent Benchmarks]] (ProgramBench, Commit0), [[Context Engineering]] (fresh-context workers return compact reports).

## Notable Quotes

- "The lead sets the ceiling and the workers set the price" (21:31).
- "Where you put agents matters more than how many" (28:35).
- "Even when they can talk to each other, they actually behave like a hierarchy" (24:00).
- The async lead "doesn't know when to wait" (08:15).

## Transcript Corrections

- 00:00 "Alan Institute" → "Allen Institute" (Ai2 logo on the title slide)
- 01:09 "a new axe for scaling" → "a new axis for scaling" (slide "A new axis for scaling inference-time compute")
- 05:06 "mini-sweet agent" → "mini-SWE-agent" (context; Inference)
- 05:54 "how many workers to spout" → "spawn" (context)
- 06:56 "program bench" → "ProgramBench" (description, slide)
- 14:07 "planners paralyze this probing" → "parallelize" (context)
- 16:46 "an arrow slice" → "a narrow slice" (context)
- 18:31 "commit zero" → "Commit0" (description; slide "Commit0-Lite")
- 21:31 "Terra with Luna workers still feels Sol working alone" → "still trails" (context; slide numbers 51% vs 57%)
- 22:37 "workers at every stage here for the PID" → "PIV" (slide legend)
- 24:27 and 27:06 "Cloud", "office 4.8.4.7.5", "Hi crew" → "Claude", "Opus 4.8, Opus 4.7, Haiku 4.5", "Haiku" (slide "Not every model knows how to lead a team")
- 25:14 "Tora Terra" → "Terra" (slide)
- 28:08 "teams are now a real nuance for instance and compute" → "a real new axis for inference-time compute" (slide 01:44, context)
- 22:02 "Meta's Meta reasoning work" [?]: a recent paper on better controllers raising what the same workers achieve; author and title unclear
- 30:20 "the Penny Lane incident" [?]: an incident with autonomous agent teams; name unclear

## Open Questions

- Peer messaging: in this harness worker-to-worker messages were rare and did not raise reward, and Dziri blames partly the harness (no visibility of other agents); [[Factory AI|Factory]] reports peer-to-peer "direct communication" fragments state and leaves it out of Missions ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Whether a shared message board changes the result is untested.
- Parallel implementation workers: no gain on ProgramBench but the best stage on Commit0, where the spec is given; this fits Factory's serial writers for open-ended work but suggests parallel writers pay when tests and skeleton pin the plan (Inference).
- Cost basis: reported costs are dollars of inference for the team; latency is mentioned but not reported in numbers. Paper URL and first authors' full names are not in the capture.
- "Meta's Meta reasoning work" [?] and "the Penny Lane incident" [?] are unclear references.
