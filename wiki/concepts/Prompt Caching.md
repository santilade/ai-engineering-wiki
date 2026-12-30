---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-08-10-how-codex-works-dominik-kundel-openai]]", "[[raw/software-factories/ai-engineer/2026-12-07-i-deleted-90-of-my-harness-and-it-got-better-philipp-schmid]]", "[[raw/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar]]", "[[raw/software-factories/ai-engineer/2026-01-09-spec-driven-development-agentic-coding-at-faang-scale-and-qu]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/self-hosting/ai-engineer/2026-10-29-how-revolut-cut-ai-coding-costs-90-with-self-hosted-open-mod]]", "[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]"]
related: ["[[Context Engineering]]", "[[Prompt Engineering]]", "[[Loop Engineering]]", "[[Model Context Protocol]]", "[[Manus]]", "[[Codex]]", "[[Google ADK]]", "[[OpenAI]]", "[[Context Compaction]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[Grok Bot]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Model Routing]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[Factory Missions]]", "[[2026-08-10 How Codex Works]]", "[[Dominik Kundel]]", "[[Responses API]]", "[[2026-12-07 I Deleted 90 Percent of My Harness]]", "[[Token Efficiency]]", "[[Model Gateway]]", "[[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]", "[[Tejas Kumar]]", "[[2026-01-09 Spec-Driven Development at FAANG Scale]]", "[[Kiro]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[Self-Hosted Inference]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, self-hosting]
aliases: [KV-Cache, KV Cache Design, Cache-Aware Context]
---

Laying out prompts and context so that each request reuses the cached prefix of the previous one, which cuts cost and latency. In agent loops, where input tokens far outnumber output tokens, the cache hit rate becomes a key metric ([[2026-11-30 Context Engineering Research]]).

## Explanation

- [[Manus]] made KV-cache hit rate its key metric: its input-to-output token ratio is about 100:1, and on Claude Sonnet cached input costs $0.30/MTok against $3/MTok uncached (10x) ([[2026-11-30 Context Engineering Research]]).
- Rules from Manus: keep the prefix stable (no second-precision timestamp at the top), keep context append-only, serialize JSON deterministically, and mask tools with logits instead of removing them mid-task ([[2026-11-30 Context Engineering Research]]).
- Without caching, the JSON sent in an agent loop grows quadratically over the run ([[2026-11-30 Loop Engineering Research]]).

## Examples

- [[Codex]] keeps the prompt append-only so each new prompt is an exact prefix of the last one. Changing tools, model, sandbox or working directory mid-loop breaks the cache, so Codex appends a new message instead ([[2026-11-30 Loop Engineering Research]]).
- [[Dominik Kundel]] names cacheability as one of three goals of Codex's context construction (with size and flexibility): model instructions are stable, while skills and the tool registry grow unpredictably with installed MCPs, so Codex defers tools and caps the skills list ([[2026-08-10 How Codex Works]]). Inference: [[Responses API]] WebSocket mode attacks a related cost, resending the history, by keeping state on the server and sending only the new items ([[2026-08-10 How Codex Works]]).
- [[Google ADK]] puts stable content first with a "static instruction" primitive ([[2026-11-30 Context Engineering Research]]).
- [[OpenAI]] moves stable instructions into a `developer` message at the start of the input, partly to support caching ([[2026-11-30 Prompt Engineering Research]]).
- The [[Model Context Protocol]] spec of 2026-07-28 says servers SHOULD return `tools/list` in deterministic order "to improve LLM prompt cache hit rates" ([[2026-11-30 Tool Engineering Research]]).
- [[Grok Bot]]: tuning cache hit rate, token efficiency and model mix cut cost and latency "without any hit to quality"; [[Jediah Katz]] reports 10% more effective usage on average (up to 35%) and time to reply down 65% at P50. Efficiency is one of the harness parts he says models cannot absorb, and the two harness studies he cites found big cost-per-task differences even where scores matched ([[2026-10-19 Is the Agent Harness Dead]]).
- Factory hosts open models on dedicated compute and passes caching discounts to users: on turn 2 the cached 5,200-token prefix (system prompt, tools, skills) bills at 10%, so the second message "can be 10x cheaper". Its speaker says the price passed to users "is just a pricing decision", since open models cache too when self-hosted ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Coinbase raised its cache hit rate from 5% to 60% as one lever that cut AI spend while token use kept rising (Factory slide citing Brian Armstrong, June 2026) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). See [[Model Routing]].
- A 16.5-hour [[Factory Missions|Factory mission]] (a Slack clone, May 2026 slide): 778.5M tokens, of which 744.9M were cache reads, 30.3M uncached input and 3.4M output; the speaker says Factory uses prompt caching "heavily" to offset the cost of long runs ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]). Inference: cache reads are about 96% of tokens.
- [[Philipp Schmid]]'s harness table (Gemini 4 Argon, 350+ tasks): cache hit rates of 89% (bash plus `view_media`), 84% and 76% (structured tools) and 72% (bash only) track dollars per task ($2.33, $3.01, $4.68, $5.33) more closely than raw token counts do ([[2026-12-07 I Deleted 90 Percent of My Harness]]). Inference from the slide.
- Same prompt, cache off versus on ([[Tejas Kumar]], November 2026, Claude Haiku 5.5): uncached 28,339 prompt tokens (0 cached) cost $0.0247; cached 36,648 prompt tokens (36,210 cached) cost $0.0089, "between two and 3X" cheaper despite more tokens. His `CONTEXT` sets `cache_control: { type: "ephemeral" }` ("cache everything up to the newest message") with the order "Stable first: tools, then the system prompt, then the conversation"; Haiku 5.5 prices on screen: input $0.10, cache write $0.125, cache read $0.01, output $0.50 per million tokens. He calls caching "absolutely essential, non-negotiable" and credits it for [[Claude Code]]'s generous usage ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]).

![[raw/assets/software-factories/ai-engineer/2026-12-03-build-a-coding-agent-harness-from-an-empty-loop-tejas-kumar/00-41-34.jpg]]
- [[Kiro]] (November 2025): "our number one concern actually is [prompt caching] hit rate"; Al Harris sees 90-95% cached tokens per turn, against sending 160k tokens to Bedrock cold, and that is why the team has not experimented much with incremental summarization. Changing MCP servers or tools mid-session busts the cache ([[2026-01-09 Spec-Driven Development at FAANG Scale]]). This is a practitioner statement of the cost the inference under Related Ideas describes.

- Skills whose scripts print instructions ([[Paul Bakaus]], June 2026): output from a script the skill runs is dynamic, so it is not cached even though the skill text is. He avoids the technique for skills run many times where caching matters and uses it for interactive work ([[2026-09-21 The Dark Arts of Skill Engineering]]).
- Self-hosted serving ([[Revolut]], Oct 2026): coding tasks need "above 90% cache hit"; cache hits and sticky sessions are among the parameters tuned on its GLM deployment, and cached tokens are free under its flat GPU pricing. Long context (256k to 1M) "costs KV cache, little gain", and TP8 over TP4 was chosen to leave enough KV cache ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). See [[Self-Hosted Inference]].

- Caching is not enough ([[Will Brown]], November 2026): "cached input is like the bottleneck in many agent costs", and even with high cache rates and falling cache prices an agent reprocesses much of its input to redo a workflow every time; his answer is to train recurring knowledge into the weights ([[2026-11-02 Your Company Should Train Its Own AI Models]]). See [[Continual Learning]].

## Related Ideas

- [[Prompt Engineering]]: vendor guides put the stable prefix first and dynamic content last ([[2026-11-30 Prompt Engineering Research]]).
- [[Context Engineering]]: "design for the KV cache" is one of its core techniques; cache busting is one of its failure modes ([[2026-11-30 Context Engineering Research]]).
- [[Context Compaction]] rewrites the history, so it resets the cached prefix. Inference: no source in the vault measures this cost.

## Open Questions

- What caching saves: [[Tejas Kumar]] describes it as not sending the history ("we never ever send a long message list every time"; only "the cached one A plus your latest message") ([[2026-12-03 Build a Coding Agent Harness From an Empty Loop]]), but his own loop sends the full `messages` array each call. Inference: with Anthropic-style caching the client still sends the whole prompt and the provider reuses the processed prefix, so the saving is in billed and processed input; not resending the history is what server-side state such as [[Responses API]] WebSocket mode does ([[2026-08-10 How Codex Works]]).
