---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-02-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-04-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-05-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-10-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-11-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-16-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-17-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-17-34.jpg]]"]
related: ["[[Agent Benchmarks]]", "[[Evaluation Engineering]]", "[[Verifier's Law]]", "[[Post-Training]]", "[[Reward Hacking]]", "[[Eval Datasets]]", "[[Validation Engineering]]", "[[Open-Weight Models]]", "[[Anthropic]]", "[[Data Flywheel]]", "[[Taste]]", "[[LLM-as-Judge]]", "[[Harness Engineering]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[2026-11-02 Your Company Should Train Its Own AI Models]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[2026-10-19 Is the Agent Harness Dead]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, post-training, rl-environments, data-markets]
aliases: [State of Data, Sean Cai State of Data, A Field Guide to AI Data Markets]
---

An 18-minute talk by Sean Cai (independent; author of the "State of Data" essay series, January to June 2026) in the Posttraining & Midtraining track of the AI Engineer World's Fair (1 July 2026; posted 26 July 2026), deck subtitle "A field guide to AI data markets". He argues that the scarce input to model improvement is process data from real work, that most vendor benchmarks are contrived data packaged as a "north star" and then sold back as training data to climb them, and that a single leaderboard number under a single scaffold is "one sample from a distribution nobody measured". Video: https://www.youtube.com/watch?v=ZyIoTOAbRfs

The talk is an opinion piece from someone inside the data market, with no published method for his finance runs; treat the numbers as the speaker's own, unreplicated results. At the end he announces his own company (RL as a service for enterprises), so the closing recommendations are also a pitch.

## Key Points

### The data market and why it fragments

- Data is to the white-collar revolution what coal and iron were to the Victorian age; "TAM = all of human labor. The supply chain is unbundling" (01:15, slide) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The labeling picture (rooms of annotators labeling images, as at Scale AI around 2019) is real but "the least interesting part"; what is scarce and badly priced is the data that takes a model from generalist competence to real expertise (00:38–00:50) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The supply chain on the slide runs raw data (records of real work) → traces (reasoning, decisions) → environments and rubrics (tasks + reward) → evals ("the finished good"). "A modern RL dataset isn't labels. It's environments, verifiers, judge-model inference, and the research talent to run them. Selling data is selling model improvement" (slide) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- "Fragmentation is the equilibrium" (01:48, slide): two years ago vertically integrated vendors (he names Mercor, Surge and Scale AI) did every step because only that made unit economics work; now specialists win at sourcing people, building environments, designing rewards and running evals. Quality does not scale linearly with quantity, so labs mandate vendor diversification "on the scale of like 20 to 30 different vendors" and keep the pool fragmented on purpose ([01:48](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=108s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-02-20.jpg]]

- Data is "the underfunded leg" (03:14–04:14, slide from his April 2026 essay): model improvement velocity is a function of compute, data and talent, with an imbalance penalty when one lags (his formula `L = k(C+D+T)(3(CDT)^(1/3)/(C+D+T))^β`, β = 3). The slide's table puts capex at $250B (2024), $450B (2025) and "1T?" (2026) against AI revenue of $40B and $50B, an ROI of 0.16x and 0.11x; "Compute races toward a trillion; data spend stays flat" ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). The figures are his, with no source given.

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-04-14.jpg]]

### State data vs process data; type 1 vs type 2

- State-based data is the final output or saved file (rows in an ERP), the next-token-prediction data of 2023, and mostly personal data "wrapped in privacy law". Process-based data is the trajectory: the reasoning trace and sequence of decisions that take a professional from a blank page to finished work (04:24) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Quality axis (04:51): type 1 data is a pure capture of real workflows (GitHub commits, session replays) with minimal reward shaping by non-experts; type 2 is contrived: hire experts, put them in an arbitrary setting and have them manufacture examples. Type 2 was the right start when models read "at a first grade level", but type 1 "is what gets you from 20 to 80%" because the realism is inherited from the work itself ([04:51](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=291s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Data depreciates as the frontier moves, so the only durable supply is a live business you partner with, "not a dead startup's code bases like so many data companies out there are buying today" (05:19) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- "The dirty secret of the industry though is that everybody sells type two and bills it as type one" ([05:40](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=340s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The GPQA-style playbook of 2024 (Inference: expert-written hard question sets) "falls apart on long horizon unverifiable work" (02:31) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

### The three axes of verification

- Jason Wei's Verifier's Law, as the slide puts it: "trainability ∝ verifiability" (05:54). Cai splits verifiability into three axes ([06:22](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=382s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]):
  - Asymmetry: can you break the task into checkable steps?
  - Veracity: is there consensus on what "correct" means?
  - Proliferation: how often does the world hand you fresh verified examples ("proof")?
- "Coding matured first because GitHub solved all three at once" (slide): unit tests give objective, decomposable correctness, the community agrees on what working code means, and commit messages are effectively infinite free reasoning traces. Bio, cyber, finance, health care, law and taste sit low, and their verified examples are locked inside enterprise workflows that no Web 2.0 system captured (06:55–07:25) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). See [[Verifier's Law]].
- That is why AI companies get approached to sell their Slack and Jira logs, he says, naming (Inference) Mercor (07:25) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The axes are predictive: after code came search, then finance, then health care and law; next he expects cyber, biology and scientific discovery, and "maybe even taste, which is probably the most unverifiable" (07:40–07:52) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-05-52.jpg]]

### How contrived data manufactures fake benchmarks

- "You're hillclimbing imaginary mountains" (08:14, slide): (1) hire experts, (2) generate tasks with ChatGPT, (3) cherry-pick the ones where the model fails, (4) sell the set as a hard "north-star" benchmark, then "sell the data to hillclimb the same benchmark". "It's Goodhart's law with a profit motive" ([08:14](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=494s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The slide's Goodhart box: when a measure set by people who are not true domain experts becomes a target, "the benchmark measures nothing real, and CapEx gets pointed at imaginary mountains"; labs, vendors and enterprises all sit in a "fog of war" about which data improves a model ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- The structural tell: contrived benchmarks only test a single, isolated, in-distribution question, so they cannot test whether a model sustains correct reasoning across a long, dependent episode (08:52) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- "The harness is the product" (slide): "Even clean benchmarks measure the scaffold. Format swings of 76 pts; a GLM 5.1 stop-token shim worth 0.34 reward, bigger than most published frontier deltas". He cites Anthropic blog posts and other researchers for cross-harness and cross-infrastructure differences being "the primary cause" of benchmark divergence (09:12) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Benchmarks such as (Inference) FrontierCode and DeepSWE have high false-positive and false-negative rates "that are not immediately obvious when you look at the above-head stats" (09:30–09:43) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- "A single benchmark number under a single scaffold is like basically one sample from a distribution [that] nobody measured", hence "benchmark psychosis" ([09:43](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=583s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-10-02.jpg]]

### Three finance tasks, every frontier model

- Setup (10:08): he keeps an internal, Vals AI-like set of private benchmarks (Inference: Vals AI, heard "Val's AI"). Three finance tasks from three real-world vendors: an ARR waterfall reconciliation, an LBO valuation memo and a long/short pair trade for a hedge fund. All are long-horizon and not cleanly verifiable, graded with "relatively robust" deterministic verifiers paired with an LLM judge, re-graded criterion by criterion ([10:08](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=608s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). See [[LLM-as-Judge]].
- Results on the slide "The leaderboard is one noisy sample" ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]):
  - Regression: Opus 4.7 → 4.8 got worse on analyst rubrics; over-reflection made it average beginning ARR and conflate logo with revenue retention in 35–40% of rollouts, errors 4.7 never made.
  - Opposite failures: GPT 5.5 and Opus 4.8 score within three points, then split: GPT nails the arithmetic and loses the methodology, Opus nails the methodology and loses the arithmetic, "trained for different deliverables". Rubric-level analysis shows where each lab's post-training went (11:00).
  - Harness > model: GLM 5.1 looks unusable until a one-line stop-token fix lifts it 0.34 reward and ties the Anthropic flagship, more than the gap between adjacent leaderboard models.
- A single number is "like taking a Swiss Army knife and using the screwdriver bit to cut cheese and concluding the knife is broken" (11:20). These rubric-level receipts go into RL-environment reports sent to labs, which no leaderboard shows (11:37) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-11-36.jpg]]

### How to read the next domain

- Data spend as a leading indicator (12:04): in January [[Anthropic]] spent heavily on cybersecurity data from new vendors and in March–April on biological data; two to three months later came (Inference) Mythos and Claude for Life Sciences ([12:04](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=724s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). The slide calls lab data spend "the lagging indicator of which markets are maturing", the opposite word.
- His checklist ("a method, not a hot-take", slide) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]):
  1. Classify the profession's tasks on the three axes (asymmetry, veracity, proliferation).
  2. Apply the long-horizon bar labs use: enforced step depth, heterogeneous tools that are not interchangeable, state transitions that constrain future actions, mandatory failure recovery. Vendors define "long horizon" very differently in their specs (12:30).
  3. Check five raw-data signals: sequential decisions against one entity, an inferable expert action per step, outcomes recorded by independent parties, a bounded vocabulary, economically valuable high-wage work.
  4. "Demand hillclimbness, not difficulty": pass@1 = 0 but pass@32 = 30% is trainable; pass@256 = 0 is "just a benchmark".
  5. Read lab data spend.
- "Hot now" on the slide: bio, cyber, finance, health, legal ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Caveat, robotics (13:21): the modality is unsettled (egocentric video vs teleoperation vs UMI), and he finds "a huge degree of unsophistication" among robotics data vendors (offers of "100,000 hours of iPhone video" as ego data). Vendor choice is entangled with an open research question: "Don't die on a modality hill" ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Environment companies that succeed are "research accelerators", a boutique industry; they are venture-scale only if the infrastructure they build helps an enterprise use case (13:55) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-16.jpg]]

### Where the value sits

- Slide from his February 2026 essay, "RL Addressability in Task Distributions in Advanced White Collar Work" (14:22): share of white-collar tasks (y) by task horizon (x). Short-horizon tasks (data entry, spreadsheet entry, portal navigation) are one-shottable by current models; the bulk and the long tail (domain-specific software, specific knowledge, bespoke mandates) need long-horizon task buildout for RL. "The long-horizon tail is where the value, and the data buildout, both concentrate"; the application-viability threshold moves right every time someone builds a real-world data pipeline ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-14-42.jpg]]

### The model layer will not lock in

- "No one holds the railroad forever" (14:44, slide): no pioneer of an infrastructure technology has held more than 10% of its market long-term; railroads got nationalized, AWS and Google never captured the app layer. OpenAI and Anthropic "carve fiefdoms" (anti-distillation pressure, export appeals, enterprise exclusivity), which the slide calls railroad rents that erode ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- "GLM 5.1 surpassing GPT on real-world rubrics is the first hard proof the app layer is no longer bottlenecked on a single lab" (slide; spoken "GLM 5.2"). Models differ on efficiency and modality, so they are not fungible like electricity: no nationalization, but no durable lock-in either (15:36) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). See [[Open-Weight Models]].

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-16-00.jpg]]

### Data companies become enterprise and "neolabs"

- Successful data companies are pivoting to enterprise, with "an incredibly large amount of their revenues" already enterprise (16:02) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Once enterprises own their intelligence rather than rent it from labs, they need an abstraction layer that does not exist yet; he lists three of "five jobs" (16:29): serve and route small models by cost, latency and performance profile; manage RL datasets across base-model migrations, so that swapping to a new open-source base reruns post-training automatically instead of starting over; and the "Antikythera mechanisms", bespoke systems that translate messy business context into evals and training signal ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]). See [[Post-Training]].
- "We are all neolabs" (17:04, slide): data → model → eval → app/services, and value accrues at the app and services end. "Data businesses don't stay data businesses" ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- Two takeaways ([17:09](https://www.youtube.com/watch?v=ZyIoTOAbRfs&t=1029s)) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]):
  - Researchers: "Stop outsourcing your definition of realism to the same vendors you buy evals and tasks from. That's letting the test-writer grade the test" (slide).
  - Builders: "The moat isn't the data. It's the pipeline into real work, plus the infra to keep re-training on it as the models improve underneath you" (slide).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-17-04.jpg]]

- Close (17:34, slide): "The bottleneck was never intelligence. It's operationalization." The Antikythera mechanism was a computer held back "not by the math but by a world that couldn't yet reproduce it"; his is "the machine that turns messy business reality into model-actionable training signal", and the slide claims whoever builds it "builds something 100x more valuable than Palantir". He announces he is building it, monetizing companies' data assets and offering RL as a service to enterprises (self-promotion) ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).

![[raw/assets/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data/00-17-34.jpg]]

## Entities

- Sean Cai (speaker; independent; essays at seancai.com, "State of Data", January to June 2026). No page: one talk.
- [[Anthropic]]: data spend on cyber and bio vendors before its launches; Opus 4.7 → 4.8 regression on his finance rubrics.
- [[OpenAI]] and Anthropic as "company towns"; GPT 5.5 in the finance runs.
- Mentioned without pages: Scale AI, Surge, Mercor, Handshake (Inference), Jason Wei, Vals AI (Inference), GPQA, GLM 5.1 (see [[Open-Weight Models]]), FrontierCode and DeepSWE (Inference; see [[Agent Benchmarks]]), Palantir, AWS, Google.

## Concepts

- [[Agent Benchmarks]]: contrived benchmarks, harness noise, single-scaffold numbers.
- [[Verifier's Law]]: the three axes of verification.
- [[Post-Training]]: the RL data market, process data, type 1 vs type 2 data, hillclimbability.
- [[Reward Hacking]]: Goodhart's law at the market level, vendors selling data to climb their own benchmarks.
- [[Eval Datasets]]: realism comes from real work, not vendor-manufactured tasks.
- [[Evaluation Engineering]]: rubric-level, cross-harness evaluation instead of one leaderboard number.
- [[Validation Engineering]]: verifiability decides which tasks can be checked.
- [[Open-Weight Models]]: GLM 5.1 stop-token shim; app layer decoupling from labs.
- [[Data Flywheel]]: another route by which work data reaches labs (vendors buying logs and codebases).
- [[Taste]]: the least verifiable domain on his list.
- [[LLM-as-Judge]]: deterministic verifiers paired with a judge on long-horizon finance tasks.
- [[Harness Engineering]]: "the harness is the product"; a one-line stop-token shim beats a model upgrade.

## Notable Quotes

- "The dirty secret of the industry though is that everybody sells type two and bills it as type one." (05:40)
- "It's Goodhart's law with a profit motive." (08:36)
- "A single benchmark number under a single scaffold is like basically one sample from a distribution [that] nobody measured." (09:43)
- "Stop outsourcing your definition of realism to the same vendors you buy evals and tasks from. That's letting the test-writer grade the test." (17:04, slide)
- "The moat isn't the data. It's the pipeline into real work, plus the infra to keep re-training on it as the models improve underneath you." (17:04, slide)

## Transcript Corrections

- 00:12 "Remarque handshake" → "Mercor, Handshake" (Inference: context, data vendors named with Surge and Scale AI)
- 01:15 "a Remarque or Surge or Scale AI" → "a Mercor or Surge or Scale AI" (Inference: context)
- 00:50 "what scares and badly priced" → "what's scarce and badly priced" (description: "The scarce asset")
- 02:31, 16:55 "Antikythera mechanisms"; 17:34 "a ticket through mechanisms" → "Antikythera mechanisms" (slide)
- 02:31 "the GPQA cell playbook" → "the GPQA-style playbook" (Inference: context)
- 04:24 "reasoning trade trace" → "reasoning trace" (description)
- 05:19 "the most appreciable asset" → "the most depreciable asset" (description: "Static datasets depreciate")
- 05:54 "there's a reason why cloud science came out so far" → unclear "[?]" (possibly Claude Code, since the next point is coding maturing first; not used)
- 07:25 "Mercari" → "Mercor" (Inference: context, a data vendor buying Slack and Jira logs)
- 09:30 "the frontier squeezes of the world and the deep squeezes" → "the FrontierCodes ... and the DeepSWEs" (Inference: context, false-positive and false-negative audits of both; VOCABULARY.md)
- 10:08 "Val's AI" → "Vals AI" (Inference: context, private finance benchmarks)
- 10:34 "over-engineered self-reflection" → "over-reflection" (slide); 10:50 "Opus 4.08" → "Opus 4.8" (slide)
- 12:30 "Metis and Cybor and Claude bio / life sciences" → "Mythos and cyber and Claude for Life Sciences" (Inference: context, Anthropic launches after cyber and bio data spend; VOCABULARY.md)
- 15:09 "real-world brands in their road" → "railroad rents" (slide)
- 15:36 "GLM 5.2" → "GLM 5.1" (slide; the speaker may have misspoken, see Open Questions)
- 16:29 "costly latency and performance profiles" → "cost, latency and performance profiles" (context); "I to manage your RL data sets" → "two, manage your RL data sets" (context)
- 16:02 "I'm recording a handshake" → unclear: "[?]" (possibly vendor names; not used)

## Open Questions

- No method published for the finance runs: number of rollouts, judge model, rubric and which "three real-world vendors" supplied the tasks are not given, and the GLM 5.1 shim, the 76-point format swing and the 35–40% regression rate cannot be checked ([[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]).
- GLM 5.1 or 5.2? The slides say GLM 5.1 for both the stop-token shim and "surpassing GPT on real-world rubrics"; he says "GLM 5.2" at 15:36. GLM 5.2 was released in June 2026 ([[Open-Weight Models]]).
- Leading or lagging? He calls lab data spend an "upstream indicator" of the next products, while his slide calls it "the lagging indicator of which markets are maturing".
- Benchmark trust, agreement with [[Daniel Han]]: both say public benchmarks cannot be taken at face value and both cite high false-positive/false-negative rates for FrontierCode and DeepSWE-type benchmarks ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). They differ on the fix: Han wants benchmarks that are hard to benchmax and verifiable without an LLM; Cai grades long-horizon, unverifiable finance tasks with deterministic verifiers plus an LLM judge and reads them rubric by rubric. See [[Agent Benchmarks#Open Questions]].
- Harness effect: he calls cross-harness differences "the primary cause" of benchmark divergence; [[Jediah Katz]]'s cited studies find almost no harness effect on SWE-Bench-Lite and MLE-Bench ([[2026-10-19 Is the Agent Harness Dead]]), while [[Stephanie Jarmak]] shows a 30-point flip ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]).
- Synthetic vs real: Cai says type 2 (contrived) data cannot get models from 20% to 80% and is mis-sold as type 1; [[Will Brown]] builds "blended, real and synthetic" environments from production traces ([[2026-11-02 Your Company Should Train Its Own AI Models]]). Both put real work data at the center; they differ on how much synthetic data helps.
- The capex, revenue and ROI table and the "no pioneer held more than 10%" claim have no source on the slide.
- "Cloud science" [?] (05:54): possibly Claude Code; the sentence is too garbled to be sure which product he means.
- Possible new line: market structure of the model layer (railroads, AWS, lock-in) is a strategy tangent, kept here only in summary.
