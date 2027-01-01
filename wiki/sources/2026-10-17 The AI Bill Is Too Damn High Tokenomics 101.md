---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-06-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-14-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-31-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-33-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-43-10.jpg]]"]
related: ["[[Inference Economics]]", "[[Self-Hosted Inference]]", "[[Model Routing]]", "[[Prompt Caching]]", "[[Token Efficiency]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Small Language Models]]", "[[AI Slop]]", "[[Factory Metrics]]", "[[TypeSafe AI]]", "[[Pi Coding Agent]]", "[[Claude Code]]", "[[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-09-19 Vertical Mobility Inference from MVP to Trillion-Parameter Workloads]]", "[[2026-10-20 Same GPU 50 Percent More Output]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[Fable]]", "[[METR]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, inference, inference-economics, agent-cost, model-routing, fine-tuning]
aliases: [Tokenomics 101, The AI Bill Is Too Damn High]
---

A 55-minute workshop at AI Engineer New York (12 October 2026, posted 17 October 2026) by Eugene Cheah, CEO and founder of Featherless AI, an inference provider serving more than 40,000 open models, and part of the team behind the RWKV open model project. He gives four moves for cutting an inference bill at scale, in order: measure token spend, right-size models, buy capacity well, and check the processes that consume the tokens ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). Video: https://www.youtube.com/watch?v=Ti-BmGU1_mQ

Disclosure on his own slide: "We sell inference." The customer numbers below are Featherless's own deployments and are vendor-reported; he says the advice "applies to any provider, with open or closed models" (02:13). He also says it is not for organizations spending under about $10K a month, which gain more from finding strong use cases than from optimizing the bill (02:34) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

## Key Points

### What scale looks like

- One customer serves 2 trillion tokens a day at $0.03 per million tokens (about $60K a day), on 512 AMD GPUs, with a private 400B MoE model he calls "Opus 4.8 class" (01:18, slide); "you can't get that price anywhere" on the public market (33:38) (vendor-reported) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). Inference: the "400B MoE" reading of the captions is probable; the caption price "0.3" is overridden by the slide's $0.03.

### Move 1: measure

- Ask who knows the total token spend, then by department, team and use case: hands drop at each level; "easily 30 40%" of customers who reach Featherless start with "a single shared key that everyone in the organization used" (03:30). Split keys by department and major use case; "API keys shouldn't be that hard to issue" (04:26) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- Measuring informs everything after it: which teams deserve fast tokens ("don't pay for ultra on a background agent"), what dedicated capacity to buy, and which teams spend the most tokens and whether they are productive (04:26). "If you are not measuring, you can pretty much ignore everything else I say" (09:14). Featherless is open-sourcing a key-splitting "tokenomics tracking tool" (08:40) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Two tracks with opposite economics** (05:12): the *agentic* track (long-running, multi-tenant agents such as coding agents run overnight with repeated compaction, maximizing context) and the *process automation* track (call centers, email routing, transcription, maker-checker and approval flows, OCR and transaction risk: short context, task-isolated, "a volume game") ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- "More usage. Mostly more agents" (06:32, slide): sampled team of 5 developers averaging 8 continuously running agents, 1.1M requests a month (one every 2.5 seconds), about 2.7 million tokens a minute and 116 billion a month; about $150K a month on Opus 4.8, under $10K a month on GLM 5.3 on one dedicated node (4x MI325X), "and they didn't see any disruption"; they also moved background agents to run while the team slept (vendor-reported) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-06-32.jpg]]

- Process volume (07:28): millions to tens of millions of decisions a day; one telco peaks at 10 million messages a minute (New Year is the worst), screening messages for a kids' safe-phone feature ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

### Move 2: right-size

- "If all you have is a hammer, everything looks like a nail" (09:40): innovation labs apply AI, sometimes [[Fable]], "to really the silliest of things" ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- The open-closed gap closed in 2026 (10:54): before the Opus 5.5 update, Kimi K3 beat Opus on public UI-design benchmarks; in customer benchmarks StepFun 5 reached "near Opus" quality in finance use cases while about 10x smaller; DeepSeek V4.1 Flash is popular across all workloads because it is easy to prompt, though "benchmark score doesn't seem to justify" it ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). His field guide (slide, "will probably be outdated in a month", October 2026):

| Task | Open models |
|---|---|
| Finance, agentic | StepFun 5 |
| General web, agentic | MiniMax M3 |
| Coding | GLM 5.3, GLM 5.3 Flash |
| Design | Kimi K3, GLM 5.3 Flash |
| Classifier | Simple Jev with Qwen 27B |
| Special highlight | DeepSeek V4.1 Flash |
| Specialized fine-tunes | Qwen, Gemma |
| Vision | Gemma, Qwen |

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-10-54.jpg]]

- **Agents mostly read** (13:40, slide): in the same 116B-token sample at Opus 4.8 list prices, output is under 1% of tokens but 17% of cost; fresh input is 13% of tokens and 50% of cost; cached input is 86% of tokens and 33% of cost. Context is over 80% of spend because "every step re-reads the conversation", so "caching and a right-sized worker matter more than the price of output" ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Prompt Caching]].

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-14-04.jpg]]

- **Plan with the smart model, build with the cheap one** (14:37): the best model plans and reviews; a faster, cheaper worker (GLM 5.3 Flash, DeepSeek V4.1 Flash) implements, because implementation is the token-heavy loop of edit, test, check, repeat ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Nobody switches models to save the company money** (15:47, slide): without a tight budget and at similar speed, developers keep 98% of traffic on the best model; with a faster worker, 87% moved by choice (13% stayed on the largest model). "People feel latency, not the bill. Make the cheaper option the fast one." Budgets set too low fail the other way: the smart model is burned in a day and everyone falls back "as if the smarter model didn't exist" (17:02). Some harnesses automate the switch, escalating from a weak baseline to a smarter model when needed (16:19) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Two sets of keys** (17:44): fast tokens for user-facing agents, cheaper slow tokens for background agents and CI/CD, scheduled for off hours; control it at the key level ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Model labels, not model names** (19:27, slide): departments ask for `smart` (GLM 5.3), `fast` (GLM 5.3 Flash) or `finance-agent` (StepFun 5); change what a label points to in one place and iterate on models without telling users, or offer a "-preview" variant. Without it, teams were still on Llama 2 in 2026 "because no one switched the option" (20:05) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Model Routing]].
- **Process track: three rungs, cheapest effort first** (21:02): right-size (the smallest general model that passes your test), classify (a decision model instead of text generation), fine-tune (a model trained on your domain). "How do I know the smaller model is good enough?" is the wrong question: set up test cases and evals, try models (even "download 10 models from Hugging Face"), take the cheapest that passes, then fine-tune (21:34) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- A major telco went from $250K to $7.6K a month on customer support (slide: "95% lower inference cost") by splitting traffic off its closed model, then fitting and fine-tuning smaller ones (22:14) (vendor-reported) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Classifiers are back** (12:42, 22:44, slide): Jev-style decision models pick from a fixed list and return a confidence with no generated text; they are prefill-only, "commonly 10x cheaper" and faster, but cannot chat. Call centers classify millions of calls a day this way, and "you'll be surprised at how many percentage of your AI traffic is classification traffic", even in support, where answers are often predefined text. Featherless's open-source Simple Jev replicates the Jev API for open models ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[TypeSafe AI]].

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-22-44.jpg]]

- **Fine-tuning pays at volume** (23:30, 24:04): coding teams mostly want the best general model, so fine-tuning for coding is hard to keep up with; domain tasks are different. AT&T's OTel and OTel 2.0 (Featherless was a launch partner) serve customer support and telco tasks such as cell-tower arrangement at 27B and 7B sizes, routine calls on the smaller one with classifier-triggered escalation; Shopify fine-tuned for its proprietary web-store configuration language. Slide trade-off: "Models age. A 2.0 means fine-tuning is a recurring cost"; a classifier is "the cheapest thing to specialize" ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Bootstrapping a specialized model** (25:34, slide): (1) start on a frontier model; (2) collect, then fine-tune; (3) split the traffic, measuring quality (for example customer satisfaction) as you go; (4) cut over but keep a shadow: a small percent still goes to the large model, building the dataset for the next round, so you "ride the wave" of better models (27:42). Check terms of service before distilling from a closed model; some labs embrace it, and he says Google offers a dedicated API for this ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Fine-Tuning#Distillation]].

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-27-38.jpg]]

- Unit economics move fast (28:11): the best MoE models at 27B to 32B that run on the most expensive MacBook Pro are "already much better than GPT-4", so a fine-tuned model that fits a laptop runs far more efficiently on servers at scale ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

### Move 3: buy capacity well

- **"For every 2x of speed, it's 3x the cost and it compounds"** (30:07): on one GLM 5.3 node, one agent gets 112 tok/s; 16 agents sharing it get 64 tok/s each and 1,034 tok/s total, about 9x lower cost per token on the same node at the same monthly price. Slide footnote: "buying speed outright costs more: the faster hardware was about 11.5% quicker at about 3x the price" (vendor-reported). Thousands of tokens a second is possible on Cerebras, and costs more (29:44) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-31-10.jpg]]

- Featherless's first two sizing questions are model quality and target tokens per second; customers mostly pick 20 to 30 tok/s ("ChatGPT speed without too much thinking") up to 60, some 120, depending on the length of the task chain (30:32, 31:10). "Pay for speed only where a person is waiting" (31:38, slide): interactive (a person watching: pay the premium), agent work (slower per stream, far cheaper per token), background (nobody waiting: large batches overnight at the lowest price). A slight tweak down "can easily save two times the cost" with minimal customer impact ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Dedicated for the base load, on-demand for the bursts** (32:22, slide): traffic is bursty over a base load, since someone always runs something; dedicated capacity sized to the base is the biggest saving in the market. Sizing above the base can still save: "Idle capacity is fine. A slice pays for itself once it is busy more than dedicated price ÷ on-demand price of the time." Heavily spiky workloads cap dedicated capacity and spill to the public cloud; regulated finance may only allow dedicated (32:53, 33:04) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). Inference: at a dedicated price of 40% of on-demand, a slice breaks even at 40% busy.

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-33-04.jpg]]

- "The shape of your usage decides the savings for dedicated capacity" (34:08, slide): sustained around-the-clock usage saves most; always-on base with daily peaks saves some ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

### Move 4: check your processes

- "Tokens are not work done" (34:32). Second-hand figures on his ROI slide (34:52): about 90% of nearly 6,000 executives say AI had no productivity impact over three years (NBER and Atlanta Fed working paper, Feb 2026); 80% of users feel more productive but 6% of organizations see a significant effect on earnings (McKinsey State of AI 2026); 7% of leaders report a measurable return on AI spend (KPMG Global AI Pulse Q2 2026). Engineering slide (35:56): Faros AI (10,000+ developers) 98% more PRs merged, 91% longer review times, delivery unchanged; a [[METR]] controlled trial where experienced developers felt 20% faster and measured 19% slower on early-2025 tools; 40% of desk workers received "workslop" last month, losing about two hours each time (BetterUp and Stanford) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Factory Metrics]].
- People get faster, organizations do not: CI/CD (and CPU) become the first bottleneck in coding, then trust and review; an agent that does everything right still slows things down if it lacks the tests and validation that build trust (35:56, 36:24) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **How one task gets paid for twice** (37:22, slide): a large change is generated and handed over unreviewed; the lead cannot trust code nobody owns; the lead rebuilds it with their own agents; two sets of tokens plus the lead's time. "The first pass bought nothing." The same happens with decks and reviews: "output without an owner" (39:52). Fixes are human processes: better tests to automate filtering, smaller and more modular merges (39:04) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **The slop grenade** (42:07, slide): "a large AI-generated change, deck or document, handed over without the author reviewing or cleaning it up"; it lands on the team lead or manager, and its cost is "double work"; the term came up on Twitter from a Shopify executive ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[AI Slop]].
- **Three rules only leaders can set** (42:24): own what you hand over ("I own every text that is generated ... It's not my AI agent"); measure outcomes, not usage; and a third, "pass the smaller thing", faded on the captured frame. Inference: the third rule matches his advice to split changes into smaller, reviewable units ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- **Cost per accepted outcome** (43:10, slide): tokens × price ÷ outcomes someone actually used. "A cheap model that fails a third of the time costs more than a dear one that works"; "tokens consumed measure activity. They do not measure work"; review and rework time belong in the cost. He calls it a flawed measurement: AI is like a supplement for a team, and some teams are better than others with or without it (43:38, 44:27) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Token Efficiency]].

![[raw/assets/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea/00-43-10.jpg]]

- Six questions for Monday (44:34): who spends what by team and workload; what you must test to use a cheaper model; what your base load is; who sets the default model for each team; which workloads have a person waiting; how much of what you generate is used ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).

### Q&A

- Fine-tuning method (45:02): mostly SFT; RL suits coding because data is easy to generate in the loop, but finance has no RL environments. Focus on evals, not method: when Jev came out, his prompt-tuned Qwen 27B (not fine-tuned) beat most 27B fine-tunes on Hugging Face's 10,000-question benchmark, though later fine-tunes beat it (46:32) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- Golden traces (48:02): keep a smaller golden-trace set and weight it more heavily; papers suggest small models also learn from failed traces with thinking tokens; the usual target is near-same eval (maybe -1%, sometimes +10%) at "100x" lower bill. Golden samples "sometimes require humans to actually look at the data" ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- Harness lock-in (50:04): "[[Claude Code]] is the example of fully locked in"; the first move is making the harness switchable. Teams often switch to [[Pi Coding Agent|Pi]], which people report gets lower cost with the same model because it is simple, and is easy to adapt by prompting the agent to modify it. A path in: keep Claude Code as planner and have it call Pi with a fast (around 100 tok/s) model for implementation via a bash command, rather than MCP, which "unless done right" lacks file-system access (51:33, 52:12) ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- Caching (53:03): large customers get a dedicated cache, which also solves PII concerns since the cache serves only that customer ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]).
- Auto-routing (53:33): he prefers task-based routing (labels per department) over turn-based; turn-based routing must be limited to two or three models (for example GLM 5.3 and GLM 5.3 Flash), because switching among 30 models every turn means "your low cache hit rate will start to wreck your optimization" ([[raw/self-hosting/ai-engineer/2026-10-17-the-ai-bill-is-too-damn-high-tokenomics-101-eugene-cheah-fea]]). See [[Prompt Caching]].

## Entities

- Eugene Cheah, Featherless AI (inference provider, 40,000+ open models; RWKV): plain text, one talk in the wiki.
- [[TypeSafe AI]] (Jev), [[Claude Code]], [[Pi Coding Agent]], [[Fable]], [[METR]].
- Passing mentions: AT&T (OTel models), Shopify, Cerebras, Hugging Face, Google Gemini, Devin, Faros AI, NBER, McKinsey, KPMG, BetterUp, Stanford, Walmart (step-stool anecdote), the Sunflower model (Uganda), StepFun, MiniMax, Kimi, GLM, DeepSeek, Qwen, Gemma.

## Concepts

- [[Inference Economics]], [[Self-Hosted Inference]], [[Model Routing]], [[Prompt Caching]], [[Token Efficiency]], [[Fine-Tuning]], [[Open-Weight Models]], [[Small Language Models]], [[AI Slop]], [[Factory Metrics]].

## Notable Quotes

- "Don't pay for ultra on a background agent. That's just dumb." (04:26)
- "Nobody really switches their model to save the company money." (15:47)
- "For every two x of speed, it's three x the cost and it compounds." (30:07)
- "Tokens are not work done." (37:07)
- Slide: "People feel latency, not the bill. Make the cheaper option the fast one." (15:44)

## Transcript Corrections

- 00:12 "Felis AI", 00:52 "Fiddler's" → "Featherless AI" (description, slide)
- 00:30 "the Arabic AI open source project" → "the RWKV open model project" (bio slide)
- 01:18 "0.3 per million tokens" → "$0.03 per million tokens" (slide)
- 01:34 "400 Android BM OE model" → "400B MoE model" (context; Inference)
- 01:34 "MI215" left as "MI215" [?]; the 5-developer slide names MI325X for a different deployment
- 06:32, 15:06, 18:56, 54:27 "GRM 5.3", "GR553", "JM 5.3" → "GLM 5.3" (slide)
- 11:22 "step one five model" → "StepFun 5" (slide)
- 11:49, 15:06 "DeepSeek-V4 and Flash", "Deep Seek 4.1 flash" → "DeepSeek V4.1 Flash" (slide)
- 12:42, 22:44, 46:32 "JAF", "Jeff", "simple JAF", "simple Jeff" → "Jev", "Simple Jev" (slide, VOCABULARY.md)
- 13:40 "cash heavy" → "cache heavy" (context)
- 15:06 "Gemini 5.3 flash" → "GLM 5.3 Flash" (slide lists GLM 5.3 Flash for coding; Inference)
- 24:04 "open dialogue models" → "OTel models" (slide; Inference)
- 26:57 "the 80/20 example" → "the AT&T example" (context; Inference)
- 42:07 "slot grenade" → "slop grenade" (slide)
- 46:32 "Quen 27B" → "Qwen 27B" (slide, VOCABULARY.md)

## Open Questions

- How big is the saving? Cheah's customers report about 15x for coding agents ($150K to under $10K a month) and 95% for a telco (vendor-reported); [[Revolut]] reports 1/10 of its frontier invoice (self-reported) ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); imec measures about 25% over the Opus API for GLM-class coding on bought hardware ([[2026-10-31 When Running Your Own AI Models Beats Paying for APIs]]). Inference: Cheah's figures combine a model switch, a dedicated node and off-hours scheduling, and do not say whether quality was measured beyond "no disruption".
- How fast must agent tokens be? Cheah's customers mostly choose 20 to 60 tok/s; Revolut targets more than 200 tok/s for its coding agents ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]). Different workloads and budgets; no source measures the productivity cost of slower agents.
- Unclear captions: the 2T-token customer's GPU ("MI215" [?]), the harness that automates escalation ("some harness like M" [?]), the stronger agents named next to Opus ("Astra" [?]), a locked-in harness ("Mboni" [?]) and a data-refinement company ("adapted adoption AI" [?]).
- Possible source for another line: the fourth move (process, ownership, ROI of AI spend) fits an enterprise-adoption line more than self-hosting.
