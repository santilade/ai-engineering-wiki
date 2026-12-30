---
type: concept
created: 2026-12-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/web/factory-2-0-from-coding-agents-to-software-factories]]", "[[raw/software-factories/warp/transcript.txt]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-07-24-full-workshop-setting-yourself-up-for-success-jason-liu-open]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]"]
related: ["[[Factory AI]]", "[[Tereza Tížková]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-06-15 Factory 2.0]]", "[[2026-11-30 Warp Factories Talk]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Factory Benchmarks]]", "[[Prompt Caching]]", "[[Harness Engineering]]", "[[Orchestration Engineering]]", "[[Warp Factories]]", "[[Software Factory]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Factory Missions]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-07-24 Setting Yourself Up for Success]]", "[[Jason Liu]]", "[[Token Efficiency]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[Oracle]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Romain Huet]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[Model Gateway]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]"]
supersedes: []
superseded_by: []
tags: [software-factories, model-routing, cost, harness]
aliases: [Automatic Model Routing, Model Router, LLM Routing, Factory Router, Router]
---

Model routing sends each agent task to one of several models, usually the cheapest one predicted to do the task well enough, and falls back to another model or provider when it fails. In software factories it is sold as a way to cut cost and also gain reliability and speed, and as part of staying independent of any single model vendor ([[2026-09-27 What It Actually Takes to Build a Software Factory]]; [[2026-06-15 Factory 2.0]]).

## Explanation

### Why route

- Factory's "model independence" requirement: each model trades off cost, performance and speed differently, no one model fits every need in an enterprise, so the organization chooses models on purpose or uses a Router that picks per task, automatically or by rule; "best" can mean cost, performance, speed or a mix ([[2026-06-15 Factory 2.0]]).
- [[Tereza Tížková]] (Factory, Sep 2026): new frontier models and benchmarks arrive constantly and no one can predict the winner, so be agnostic. Routing also brings reliability (failover between providers), model fallbacks weighted by price and uptime, and speed (open models are often faster) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- "Token optimization is winning over just cost saving": Coinbase's AI spend fell while token use kept rising, with routing listed next to better default models (GLM 5.2), a cache hit rate raised from 5% to 60%, and "no limits on spend, but needs impact" (slide citing Brian Armstrong, June 2026) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

### How a router decides (Factory's design)

- Four steps: assign the task (with per-group defaults and permissions, e.g. marketing vs engineering); classify its difficulty from the prompt, codebase, tools in use and similar signals; set a threshold of what is enough; pick the cheapest model above it ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- The classifier (about 2 s) "reads the first user message, recent tool calls and repo signals, then emits a scalar quality probability for each model". Example weights: message 0.30, recent tools 0.20, repo size 0.15, language mix 0.20, difficulty 0.15. With a threshold of 0.78, Kimi K2.6 (0.81, cheapest) beats MiniMax-M2.7 (0.88) and Claude Opus 4.7 (0.95) for a JWT middleware refactor ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- If the chosen model fails, the router upgrades mid-task; the design goal is to classify well enough that this is rare ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

![[raw/assets/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí/00-07-46.jpg]]
- Per-role choice rather than per-task routing: [[Luke Alvoeiro]] (Factory, May 2026) says no single model or provider is best at planning (slow, careful reasoning), implementation (code fluency, fast generation, tool use) and validation (strict instruction following), so [[Factory Missions]] puts a chosen model in each seat, with validation ideally from a different provider "to make sure that it's not biased by the same training data". Factory calls the skill "Droid whispering": knowing how models fail and how failures compound over a multi-day run. "If locked into one model family, you're constrained by that family's weakest capability" ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).

## Examples

- Factory Router vs Claude Opus 4.7 (Factory's benchmark, which its speaker calls "very conservative"): Terminal-Bench 2, 99% of the pass rate at 20% lower cost per session; Legacy-Bench, 96% at 25% lower cost ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Factory's stack puts routing in its own layer: model router, cost and policy rules, bring your own key, "every route visible" ([[2026-12-06 12-Factor Factories and the War on Slop]]). The router "learns to optimize resources" ([[2026-06-15 Factory 2.0]]).
- [[Warp Factories]]: custom model routing ("LLM routing rules, self-improving") in the inference layer, and private benchmarks that replay past factory tasks against model configurations to build "a model routing strategy for your own code and stack" ([[2026-11-30 Warp Factories Talk]]). See [[Factory Benchmarks]].
- [[Jediah Katz]] lists model routing in the context and orchestration layer of a harness, and tuned the model mix (with cache hit rate and token efficiency) to cut Grok Bot's cost and latency "without any hit to quality" ([[2026-10-19 Is the Agent Harness Dead]]). See [[Harness Engineering]].
- [[Anthropic]] Applied AI (May 2026): from Opus 4.5 on, Opus plans and Sonnet executes (Sonnet 4.5, then Sonnet 4.6, "Opus-level intelligence at the Sonnet price"); with cost concerns, use Opus 4.6 for planning and Sonnet 4.6 for coding, with evals per sub-agent. Haiku 4.5 made sub-agent swarms economical ([[2026-05-18 Build Agents That Run for Hours]]).
- Reasoning effort as a routing knob ([[Jason Liu]], [[OpenAI]], July 2026): "the biggest misconception here is that like [xhigh] will give me the best results"; low and medium reasoning on GPT-5.5 suffice for most non-coding work (his Chief of Staff runs at medium), and xhigh "is just like think more". He uses GPT-5.3-Codex-Spark only for simple computer-use tasks; with unlimited tokens and background automations, latency rarely matters to him ([[2026-07-24 Setting Yourself Up for Success]]).

- [[Ignacio Martinez]] ([[Oracle]], 2026): route difficult problems to a frontier LLM and easy ones to an open-weights SLM inside the harness; his opinion is that "the future is mixture of small experts", task-specific models of about 100 million parameters behind an orchestrator, and some companies charge about 10% of the tokens their routing saves ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]).

- Speed as a dimension ([[Romain Huet]], [[OpenAI]], July 2026): GPT-5.3-Codex-Spark showed what speed unlocks, but people want frontier intelligence, so GPT-5.6 Sol runs on Cerebras at 750 tokens a second, "a pretty substantial PR written in like 10 seconds", enough to try five or six approaches in parallel and pick the best. On cost, GPT-5.6 Terra matches GPT-5.5 at half the price and Luna costs $1/$6 per million input/output tokens (figures as spoken) ([[2026-07-09 The Golden Age of AI Engineering]]).

- [[Uber]] (June 2026) puts a smart router in its [[Model Gateway]], after identity, redaction, guard models and the cache; slide learning from its coding agent: "Engineers choose the task, not the model. Model routing is the platform's job". It also splits code review by model size: a smaller, faster model in the inner loop, a powerful reasoning model in the outer loop ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- Routing between harnesses, a prediction ([[Tejas Kumar]], November 2026): a "super-harness" that decides which sub-harness to use (for example invoking Codex when the user is coding "without you thinking about code") or creates the harness it needs on demand; he frames ChatGPT and Codex as two specialized harnesses that such a layer would merge ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

## Related Ideas

- [[Prompt Caching]]: caching and routing pull in different directions. Inference: a model switch starts a new cache, since [[Codex]] notes that changing the model mid-loop breaks the cache ([[2026-11-30 Loop Engineering Research]]); Factory's slide lists "how do open models compete here?" among users' questions and answers by caching on self-hosted open models ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- [[Orchestration Engineering]]: "router" there usually means sending a request to a specialized handler or subagent (Anthropic's routing workflow, LangChain's router pattern), not choosing a model; the mechanisms overlap (a classifier up front) but the target differs ([[2024-12-19 Building Effective Agents]]; [[2026-11-30 Orchestration Engineering Research]]).
- [[Factory Benchmarks]]: private benchmarks are how a team learns which model clears which threshold on its own work ([[2026-11-30 Warp Factories Talk]]).

## Open Questions

- All routing numbers in the wiki are vendor self-measurements (Factory's two benchmarks, Warp's WarpBench); none compares routers against each other.
- How much does mid-task upgrading and lost cache cost? Factory says "you still overall are faster probably"; no number is given ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
