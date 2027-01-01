---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]"]
related: ["[[Notion]]", "[[AI Product Engineering]]", "[[Inference Economics]]", "[[Model Routing]]", "[[Open-Weight Models]]", "[[Lethal Trifecta]]", "[[Multi-Agent Systems]]", "[[SemiAnalysis]]", "[[Philip Kiely]]", "[[Simon Willison]]", "[[Codex]]", "[[Vercel]]", "[[Software Factory]]", "[[Baseten]]", "[[Claude Managed Agents]]", "[[Evaluation Engineering]]", "[[Prompt Caching]]"]
supersedes: []
superseded_by: []
tags: [product, inference-economics, model-routing, open-weight-models, security, software-factories]
aliases: [Notions Token Town, Token Town, Sarah Sachs Talk, How Not to Go from AI-Pilled to AI-Poor]
---

A 24-minute AI Engineer World's Fair keynote (posted 23 July 2026; "today is all about software factories") by Sarah Sachs, who leads the AI engineering teams at [[Notion]] and negotiates its model contracts, on "how not to go from AI-pilled to AI-poor". Her argument: cost is the structural barrier to AI products and factories; "your supplier is your competitor", so an application company cannot win on token economics and should win on product, stay model agnostic (Notion's auto model handles about 75% of traffic), use open-weight models for moderate tasks and CPUs for deterministic jobs. The last third turns to security (the lethal trifecta) and a demo of Claude, Codex and Decagon agents working inside one Notion task ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

Video: https://www.youtube.com/watch?v=-I5W5QVAT8E

Notion's numbers (75% auto-model traffic, the governance dashboard, "over three minutes saved on a given task") are self-reported; the 88% / 2% adoption figures on the maturity slide have no stated source.

## Key Points

### Why cost decides

- Notion's thesis: it has always been the "durable system of record" and point of collaboration, now between humans and agents, humans and humans, agents and agents. Its maturity curve runs from AI as a thought partner, to AI as an assistant (single tasks), to AI as teammates (repetitive work; Notion's agents, launched "almost a year ago"), to AI as the system (critical workflows interfacing with each other). The slide marks 88% of companies stuck at the first two levels and 2% at level 4; Notion's explanation is siloed data without a durable system of record (02:30–04:36) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-04-08.jpg]]

- "Cost is a structural barrier to entry": it makes products hard to serve and factories hard to build, and is "one of the largest reasons why things do not happen at scale successfully today". Her headline slide shows Uber burning through its 2026 AI budget in four months and Microsoft reporting AI's cost problem (04:36–05:30) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).
- The monthly pricing traps, "real scenarios that we face at Notion": a reasoning model is upgraded at the same per-token price but uses three times as many output tokens; a new version costs 40% more and its predecessor is deprecated within four months. "Are you growing 40% in that time period?" Auto-upgrading gives either customers or investors a bad deal (05:34–06:39) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).
- The Fortune 500 has dedicated AI teams; "everyone else negotiates alone, with no leverage". She frames her job as negotiating for the "Fortune 5 million" and sharing lessons that scale down to companies without traffic to bargain with (06:39–07:22) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

### Your supplier is your competitor

- A lab that serves a first-party product sells you tokens at a surcharge that you resell with another surcharge; "that's not really value you can defend", and tied to one provider "you have no exit" (07:28–08:14) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Inference Economics]].
- Evidence on the slide: [[SemiAnalysis]] bought each Anthropic and OpenAI subscription plan and ran long-horizon coding tasks until the weekly limit, finding plans "far more generous" than the assumed ~$2,000 of API tokens per $200 plan: approximate maximum spend $400 (Claude Pro, $20), $2,000 (Max 5x, $100), $8,000 (Max 20x, $200), $700 (ChatGPT Plus), $3,500 (Pro 5x) and $14,000 (Pro 20x). Her reading: labs charge their own product's customers far less than they charge API buyers (08:14–08:40) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-08-14.jpg]]

### Win on the product, not the token

- The slide's two levers: data flywheels (reinforcement fine-tuning on open weights; use your product's own intelligence; reduce dependence on frontier pricing) and product moats (compelling UI, orchestration, architecture and integrations "to justify the cost"). Know when you need capability, low price or latency; "you don't always need what is usually the slowest but the most capable model" (08:44–09:23) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[AI Product Engineering]].
- "Train the best model" is crossed out for "build the best product that uses many models"; "bet on the frontier, not on the lab" (09:23–09:45) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-09-22.jpg]]

- Not all traffic is equal. Moderate tasks (changing a database field, triaging an email inbox, summarizing meeting notes) versus frontier tasks (autonomous agent paths, large-scale data analysis, deep research journeys): "when you triage an email inbox, if we're charging you to do that on Opus, we're ripping you off and ourselves". She cites a Citadel memo on a bifurcation between frontier and everyday use, and says where that line sits for a product depends on the builder's own expertise (09:45–10:47) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Model Routing]].

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-10-24.jpg]]

- Providers are incentivized down one of two paths: be the best reasoning model and price everything above what AI could do before "as high as you kind of want", or be a worse model priced just below the top ("like a dollar per million tokens cheaper"), like gas stations clustering next to each other; so "price does not correlate with capability growth" (10:47–11:53) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-10-46.jpg]]

### Option 1: stay model agnostic

- The "best" frontier model changes fast (Artificial Analysis intelligence-over-time chart): an applied AI company marketing one lab is "a red flag" for her, because a single-provider deal for a larger discount means serving customers a non-frontier product "like half of the time". "Optionality is your leverage"; being unable to walk away is "probably the most expensive decision you'll make" (12:01–13:01) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-12-42.jpg]]

- Notion's auto model sits above the named state-of-the-art models and handles about 75% of traffic; Notion switches models underneath and offers the choice to customers without vendor lock-in, its "AI Switzerland approach". The slide shows a Notion task board with Codex, Cursor, Claude, Decagon and Serval agents as assignees (13:01–13:41) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-13-14.jpg]]

- The model-agnostic playbook (slide): (1) build for multi-model, run infrastructure across all major providers ("if you can't walk away, you have no leverage"); (2) evaluate on value, not tokens, on a cost-per-capability-per-second basis; (3) switch fast, switch often, every 2 to 3 weeks as models drop; (4) give frontier labs something back, detailed eval scorecards and feedback on why Notion switched; (5) forgo discounts for optionality. She concedes it is hard to "kill the cache" and switch models mid-transcript, and says it need not be per thread: treat the harness as the model-interoperability layer (13:41–14:06) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Model Routing]], [[Prompt Caching]].

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-14-06.jpg]]

- Trajectory-level evals: when Notion chose Parallel as its web search provider, Parallel was not the cheapest or fastest per call, but evals over entire web-search trajectories showed the difference; eval partnerships are something Notion trades with labs "instead of extraordinarily large commits" (14:06–15:00) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Evaluation Engineering]].

### Option 2: open weights for moderate tasks

- Open-weight models "are now strong enough to handle these workloads", and RL on top extends what they cover. Two levers on the slide: cost (stop overpaying for capabilities you don't need on routine tasks) and negotiating leverage (a credible alternative puts downward pressure on frontier pricing, which an oligopoly of two or three labs otherwise lacks) (15:00–15:35) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Open-Weight Models]].

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-15-34.jpg]]

- Kimi K2.6 in Notion ("gigantic industry shift", slide): open weight closing the gap, plays like a top-class agentic model, cheaper direct inference-provider pricing, "outperforming GPT 5.2", reliable for quality, price and latency; the Notion model picker on the slide lists Sonnet 4.6, Opus 4.6, Opus 4.7, Gemini 3.1 Pro, GPT-5.2, GPT-5.4 and Kimi K2.6. She calls GLM-5.2 the next open model that "probably does best here", and says open weights are no longer only for SFT on small tasks (15:35–16:00) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-15-58.jpg]]

- Judge on your own system, not external benchmarks: your tool errors, the latency you actually need. A slide borrowed from [[Philip Kiely]] ([[Baseten]]; chart sourced "Inference Engineering, 2026") shows open models trailing closed ones on software-engineering capabilities but reaching each level later: "the gap gets covered eventually", so a task that closed models handle well enough today is "probably covered by open weight" in six months (16:00–16:57) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-16-24.jpg]]

### Option 3: CPUs over GPUs, and governance

- Notion Workers (recently launched): many jobs are discrete code, and "you don't need an LLM to turn a CSV into a PDF", to call Notion tools when there is a CLI, or to run deterministic SQL queries: "this is where people become token poor very quick" (16:57–17:28) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-16-56.jpg]]

- Bonus option, governance: visibility into who uses what data, maintainability and control; model optionality lets you offer customers more. Notion's admin view shows credits used against a monthly allowance, members creating custom agents, live custom agents and runs completed (example workspace figures on the slide) (17:28–17:53) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-17-48.jpg]]

- Final tips for negotiating with labs: architecture over model choice; open-weight optionality does not mean offering every model; build product value that transcends tokens (17:53–18:00) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-18-00.jpg]]

### The challenge of the next six months

- "The challenge of the next six months doesn't have to do with capabilities. I think it has to do with security." The [[Lethal Trifecta]] ([[Simon Willison]]'s term): private data, untrusted content (ingestion, MCP, email) and external communication (including payloads in a web search); "the more autonomous your system is, the more unsupervised this risk is" (18:09–18:42) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-18-16.jpg]]

- The other two challenges on the slide: sandboxes and computers ("safe execution environments, not bigger models, unlock agents"; better determinism and better token economics) and multi-agent orchestration ("govern what agents see, do, and send out, and what persists"). Persistence of enterprise knowledge is "really not discussed enough"; most software factories today have engineers "babysitting the factory", and agent orchestration is "one of the most difficult tasks of making factories work" (18:42–19:38) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). See [[Multi-Agent Systems]], [[Software Factory]].

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-19-00.jpg]]

### Demo: agents from several vendors in one task

- In a Notion task page ("Show deleted blocks"), a Claude agent, via the managed-agent capability launched that day, scopes the task into a spec (problem, why it matters, suggested solution, open questions) and asks a question; a teammate is tagged in, and a Decagon agent summarizes what users say in support conversations; Claude then writes the PR (a `DeletedBlock` component, 14 new unit tests) and a Codex agent reviews it, finds two issues and pushes fixes. "This isn't a markdown file. This is an active document"; "you're not committing to a lab" (19:46–22:08) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]). Inference: "manage agent capability" refers to [[Claude Managed Agents]] running inside Notion; the demo does not name it.

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-20-00.jpg]]

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-21-48.jpg]]

- Internally, "almost all of our polish and large feedback" is coordinated through Notion's software factories: a Slack feedback router files bugs to the right team and coding agents take the first step (self-reported). [[Vercel]] runs a similar chain (slide: Staging Ship for intake, Ship-DX for launch prep, Ship Closer for release verification). Customers report "over three minutes saved on a given task" (self-reported, no baseline) (22:08–22:58) ([[raw/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion]]).

![[raw/assets/product/ai-engineer/2026-07-23-notions-token-town-sarah-sachs-notion/00-22-32.jpg]]

## Entities

- [[Notion]] (speaker's company), [[SemiAnalysis]] (subscription analysis), [[Philip Kiely]] and [[Baseten]] (borrowed slide), [[Simon Willison]] (lethal trifecta), [[Codex]] (PR review agent), [[Claude Managed Agents]] (inference), [[Vercel]] (factory chain).
- Sarah Sachs (no page; first source featuring her). Plain mentions: Parallel (web search provider), Decagon (customer-voice agents), Serval, Cursor, Citadel (memo), Artificial Analysis (chart), Kimi K2.6 and GLM-5.2 (see [[Open-Weight Models]]).

## Concepts

- [[AI Product Engineering]] (win on product, not tokens), [[Inference Economics]] (supplier as competitor, pricing traps), [[Model Routing]] (auto model, cost per capability per second), [[Open-Weight Models]] (the moderate middle, leverage), [[Lethal Trifecta]], [[Multi-Agent Systems]] (cross-vendor agents in one document), [[Software Factory]], [[Evaluation Engineering]] (trajectory evals), [[Prompt Caching]] (the cost of switching mid-transcript).

## Notable Quotes

- "Your supplier is your competitor." (07:28)
- "When you triage an email inbox, if we're charging you to do that on Opus, we're ripping you off and ourselves." (10:33)
- "Optionality is your leverage. If you don't have the capability to walk at any point, you are stuck." (12:43)
- "You don't need an LLM to turn a CSV into a PDF." (17:06)
- "The challenge of the next six months doesn't have to do with capabilities. I think it has to do with security." (18:09)

## Transcript Corrections

- 00:51 "AI pled" → "AI-pilled" (slide title)
- 01:30, 01:40 "Anna Winter" → "Anna Wintour" (description)
- 04:08 "sturable system of record" → "durable system of record" (context)
- 07:46 "search charge" → "surcharge" (context)
- 08:14 "Dylan in some analysis" → "Dylan at SemiAnalysis" (slide shows the SemiAnalysis post; inference: Dylan Patel)
- 13:41 "build for multimodal" → "build for multi-model" (slide)
- 15:06 "igopoly" → "oligopoly" (context)
- 15:35 "Kimmy 26" → "Kimi K2.6" (slide)
- 15:35 "52, GPT 52" → "GPT-5.2" (slide)
- 15:35 "GLM 52" → "GLM-5.2" (wiki page Open-Weight Models)
- 16:00 "Philip at BE 10" → "Philip [Kiely] at Baseten" (slide, VOCABULARY.md "Base 10")
- 18:16 "Simon Wilson" → "Simon Willison" (wiki page)
- 20:04 "manage agent capability" → "managed-agent capability" (inference: context)
- 21:32 "Codeex" → "Codex" (slide)
- 22:08 "Rejieve" → "Rajeev" (slide)
- 22:26 "Verscell" → "Vercel" (slide)

## Open Questions

- The 88% / 2% figures on the maturity slide have no stated source or sample; the speech says "88% of people can't even get past AI as an assistant".
- "Switch every 2-3 weeks" sits against the cache cost of switching that Factory and Eugene Cheah weigh (see [[Model Routing#Open Questions]]); Sachs concedes the cost but gives no number.
- "Outperforming GPT 5.2" for Kimi K2.6 is Notion's claim on the slide, with no benchmark or task set named.
- Sachs's thesis that subscriptions undercut API buyers rests on SemiAnalysis's estimate of maximum spend per plan, not on measured average use.
- 19:38 "me telling Tay to tell people to buy Notion AI" [?]: the name is unclear (the slide is a photo; dropped).
