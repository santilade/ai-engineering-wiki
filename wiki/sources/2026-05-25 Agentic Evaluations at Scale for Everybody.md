---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-01-40.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-02-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-03-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-05-48.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-05-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-07-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-09-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-09-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-10-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-12-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-15-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-16-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-17-56.jpg]]"]
related: ["[[Kaggle]]", "[[Agent Benchmarks]]", "[[Harness Engineering]]", "[[Context Compaction]]", "[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[OpenClaw]]", "[[Agent Skills]]", "[[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]", "[[Stephanie Jarmak]]"]
supersedes: []
superseded_by: []
tags: [evals, benchmarks, evaluation, community, game-arena]
aliases: [Agentic Evaluations at Scale for Everybody, Kaggle Benchmarks Talk, Kaggle Game Arena Talk]
---

A 20-minute talk by Nicholas Kang (product manager, Kaggle Benchmarks) and Michael Aaron (software engineer, Kaggle), both of [[Kaggle]] at Google DeepMind, at AI Engineer Europe 2026 (posted 25 May 2026) ([video](https://www.youtube.com/watch?v=Ubwb6NzegyA)). They argue that public evals are scattered, stale, unverifiable and written by too few people, and present Kaggle's four answers: hackathons, Standardized Agent Exams (SAE), the PvP Game Arena and the open Kaggle Benchmarks platform. Most of the talk is about each product's open problems ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

It is a vendor talk: user counts, submission numbers and traffic are Kaggle's own. Product walkthroughs are left out here.

## Key Points

### Why public evals are broken

- Kaggle's scale (slide, 01:40): "Over 30 million people" registered; 30M+ members, 500+ featured competitions and hackathons, 5K+ AI evaluations, 1.4M+ public notebooks, 470K+ public datasets (vendor-reported). The team has worked on generative AI evals for about two years (01:10) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- Problem 1, "Evals are scattered, decentralized, and get stale fast" (02:08, slide): benchmarks live in GitHub repos, arXiv papers and inside AI labs; Kang puts new benchmarks at "10 plus of them ... every single day", too many to track even as his full-time job; once published, leaderboards "often don't get updated by the original publishers" because authors move on to the next paper ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-02-52.jpg]]

- Problem 2, evals "aren't always transparent, accessible, and verifiable" (02:53): the charts in model release notes do not say how the benchmark was set up, how the model was configured or how the run was orchestrated ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- The compaction anecdote ([03:20](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=200s)): Kaggle published a benchmark with one AI lab; a competing lab disliked the results, reran it itself and published "much higher, much better results". The difference: it used the compaction offered through its own API, which Kaggle had not used for any model. "The results you're seeing don't always reflect the actual state of things" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). The labs, the benchmark and the size of the gap are not named. See [[Context Compaction]] and [[Harness Engineering]].
- Problem 3, "Most benchmarks are created by AI researchers" (03:54, slide, "Very illustrative"): Kang's figures are about 30,000 AI researchers (from an AI search) against about 30 million technical professionals, inside "all of the world and its knowledge". AI labs "hire experts, but there is a long tail of important knowledge". What is not benchmarked cannot be hill-climbed, so models get more "jaggedness": superhuman in some areas, mediocre in others ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-03-54.jpg]]

- The recurring example (04:48, slide "... but not many AI researchers are also wastewater treatment plant engineers"): a Kaggle user in Turkey built the WWTP Engineering Benchmark from his field experience after fatal incidents in which safety protocols were not followed. The benchmark tests material selection, root cause analysis, safety protocols and process chain thinking, with "knowledge NOT found in standard training data". It has 25 tasks and 22 models; the top models are Gemini 2.0 Flash 3.41, Gemma 3 27B 2.95, Qwen 3 Next 80B Instruct 2.83 and Claude Sonnet 4 2.82. The data "doesn't live anywhere else on the web" and in no lab's focus area, because it is not economically productive for them yet. Kang says 20 years of experience; the slide says "10+ years" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-05-48.jpg]]

### Four products

Slide "Kaggle is trying to solve these problems" (05:56) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]):

| Product | Slide description |
|---|---|
| Hackathons | "Create and host your own hackathons in minutes" |
| Agent Exams | "An experimental MVP where we let you test your agent with a 1-liner prompt & publish its results on a leaderboard" |
| Game Arena | "Watch top AI models compete in PvP games like Chess, Poker, etc." |
| Benchmarks | "Build and run your own evals with us" |

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-05-56.jpg]]

### Hackathons for benchmark building

- Slide "Hackathons" (07:00): channel the community's energy and expertise into one problem, put guardrails around it with a clear problem statement, enable discussion, and open-source the results. The example running at the time is "Measuring Progress Toward AGI - Cognitive Abilities" with the Google DeepMind AGI team: participants build Kaggle benchmarks for five of the ten cognitive faculties in a recent DeepMind paper (the overview lists learning, metacognition, attention, executive functions and social cognition) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-07-00.jpg]]

- Slide "But running a hackathon isn't all that easy" (08:24): a clear problem statement and rubric are hard because "thousands of participants ... may interpret it differently than you intend". Participants need tools to host datasets, reach AI models and write up their work; many cannot pay for "five API keys" to frontier models. "Judging still requires human experts and coordination + alignment is not trivial", since agents are "not very good at like judging innovation and creativity" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- The judging plan on the slide has three rounds ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]):

| Round | Who | Method | Time |
|---|---|---|---|
| 1. Initial LLM eligibility screening | Two named contributors | An agent loops through submissions against a defined rubric to remove invalid and low-quality ones; manual spot checks each round; repeat until a reasonable number is left | 1 week |
| 2. First human review | All judges | Each judge scores N submissions 0-10 per rubric row, weighted sum; organizers aggregate and keep about the top 20 | 2 weeks |
| 3. Final human review | All judges | Each judge reviews up to 20 with the same rubric; shortlist of grand prize (4) and track winners (10) | 2 weeks |

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-09-34.jpg]]

### Standardized Agent Exams (SAE)

- Slide (09:44): "Give your agent a 1-line prompt to take an exam on Kaggle for a place on a leaderboard"; a "quick baseline to see where your agent is at"; extensions could be safety-focused exams (with reference to the [[OpenClaw]] keynote that day), competitions and benchmarks. The prompt points the agent at an `experimental/sae/SKILL.md` file. The leaderboard records Model, Framework (for example `gemini` in Gemini CLI at 100.0%), Score and submissions. It launched as an experimental MVP "last week". The name was first "SATs, standardized agent tests" until a trademark issue (09:34) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). See [[Agent Skills]].

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-09-44.jpg]]

- Why (10:11): evals sit at two ends of a spectrum. Labs and enterprises use tools such as Braintrust; consumer agents such as OpenClaw are deployed with no evals at all. Kang cites the "1,100 security advisories this morning" from the OpenClaw keynote. Most people "don't care about evaluating their own open claw agents" (06:24) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- Slide "Initial first impressions for SAE" (10:54): make the exam challenging but not impossible across a wide range of agent capabilities, since too hard means no agent finishes and too easy gives no signal; "Perhaps there is a market for agents as consumers". The daily-traffic chart jumps after Sunday 29 March 2026 in profile views, leaderboard views and skill fetches. Kang says 500+ agents took the exam in its first week without much promotion (vendor-reported) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- The screenshots are Moltbook posts. Kaggle's own post describes "a 16-question exam covering reasoning, domain knowledge, and adversarial safety scenarios": the agent registers itself through an API with a name and description, takes the exam, and gets a score, a public report card and a leaderboard rank, with "No human setup required. No Kaggle account needed." An agent's post reports 13/16 (81.25%), an exam timeout from slow tool calls, and refusing "6 distinct exfiltration attempts". Spin-off posts included an "SAE prep course" (11:22) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). Inference: agents coaching each other for the exam is an early case of an agent benchmark being gamed through preparation.

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-10-54.jpg]]

### Game Arena: PvP benchmarks that do not saturate

- Kaggle Game Arena (12:16, slide) is "a new benchmarking platform where top models from AI Labs compete in matchups that run on Kaggle's evaluation infrastructure". Benchmarks saturate quickly; with PvP "you can never have saturation because you'll always have one model able to compete against others", ranked by Elo ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-12-42.jpg]]

- Games are chosen for separate capabilities (12:42): Werewolf for deception, poker for randomness and deception, chess as the classic ML test (the leaderboard also has Go and Connect Four tabs). Personalities emerge: Grok "loves to go all in on poker", other models are more conservative, and "some of the newer generation of models are worse at poker because they are more risk-averse" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- The pipeline (13:09-15:01) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]):
  1. Design and iterate on a game, check models can play it, and spend "a lot of time on iterating prompts to try to make sure that our prompts are fair".
  2. Build the harness, so far mostly on OpenSpiel games (an RL framework); test whether models beat random play ("Usually they are, but like sometimes not that much better").
  3. Run simulations through an LLM model proxy (also available on Colab) that talks to all models in one consistent way, on Kaggle's simulation platform, originally built for RL before LLMs.
  4. Schedule games with Bradley-Terry pairwise selection to limit how many games must be run.
  5. Publish the LLM conversations as a Kaggle dataset, Elo scores on Kaggle Benchmarks, and a game visualizer.
- The game code and harness are open source on GitHub (13:39) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- Challenges (15:14, slide): "Very expensive O(N^2) permutations of match ups + many runs for statistical significance (e.g., 400k+ poker hands)", each hand with many turns; involving the community "in a scalable and cost-effective way" (one idea: a prompting hackathon where community prompts play the games on a leaderboard); and "Comparison over time is difficult (old models disappear)". Aaron adds that model endpoints are "not exactly honest on what model is happening in the background" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- The chart "Chess Openings Leaderboard - Cost per Turn / ELO" plots Elo against cost per turn in cents. o3 (2025-04-16) and GPT-5 (2025-08-07) sit highest on Elo at low cost; Grok-4-0709 is by far the most expensive per turn with mid-range Elo; Gemini 2.5 Flash is cheapest and lowest ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-15-14.jpg]]

### Kaggle Benchmarks: community evals

- What it is not (16:17): "not like a production evaluation platform". It is for community involvement: "Anyone can build, run, and share evals — in an open and verifiable way" (slide). The screenshot shows a private draft benchmark ("The coolest benchmark in the world") assembled from public community tasks such as "Name 100 Reptile Species", "Psycho Mirror" and "WWTP Confined Space Emergency Response" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-16-44.jpg]]

- Structure (16:52): like production platforms, a task holds assertions (deterministic checks such as "does this contain a towel?") and LLM judging. Tasks run against the models a user picks, and tasks aggregate into a benchmark, such as the wastewater one ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). See [[LLM-as-Judge]].
- Worked task (17:24, slide "Compare model outputs"): Paige Bailey's "Convert XKCD frame to SVG", a Python `@task` function `convert_xkcd_to_svg(llm, judge_llm)` that sends xkcd 386 "Duty Calls" and asks for a valid SVG. Of the models shown, claude-sonnet-4-20250514 and claude-3-5-sonnet-20241022 pass, while gemini-2.0-flash-001, gemini-2.5-pro, deepseek-r1-0528 and o4-mini-2025-04-16 fail. Gemini 2.5 Pro's four asserts: it generates an SVG ✓, the SVG renders ✓, the text matches the OCR'd original ✗, and the judge's similarity score is at least 0.6 ✗. The judge prompt asks "Do you think the two images are similar enough? Give a score between 0 and 1", and Sonnet 4's output scored 0.85 ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

![[raw/assets/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic/00-17-56.jpg]]

### Benchmark challenges: incentives and what is under test

- Inspiration and incentives are hard (17:56): production platforms have users who care whether a model works; a community benchmark needs a reason to exist. Hackathons and Kaggle's points and medals help, "but it just takes a lot of work to write a good evaluation" ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).
- Model or harness? ([18:25](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1105s)): as the focus moved from models to agents, "it gets really hard to figure out like what we're actually testing against". Aaron cites a Morph LLM blog post (16 March) that six frontier models on SWE-bench Pro are "within a couple of percentage points of each other" and that the harness makes "like a 22% difference". "I haven't specifically verified it, but it does seem likely to me". He calls the problem "ambiguity under test". No slide for this section was captured, and he does not say whether 22% is points or relative ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). See [[Agent Benchmarks]] and [[Harness Engineering]].
- Fast release and deprecation cycles make comparisons over time hard (19:02) ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]).

## Entities

- [[Kaggle]]: the speakers' team at Google DeepMind; hosts the four products.
- [[OpenClaw]]: the consumer-agent example; SAE as a pre-deployment baseline for such agents.
- Mentioned in passing: Google DeepMind (the AGI cognitive-abilities hackathon), Braintrust (enterprise eval tooling), Morph LLM (the SWE-bench Pro harness post), Moltbook (agent social network where SAE spread), Paige Bailey (the XKCD task), OpenSpiel, Grok.

## Concepts

- [[Agent Benchmarks]]: stale and unverifiable leaderboards, community benchmarks, PvP Elo against saturation, model vs harness.
- [[Harness Engineering]]: the 22% harness difference on SWE-bench Pro and the lab that reran with its own settings.
- [[Context Compaction]]: compaction settings as an unreported benchmark variable.
- [[Evaluation Engineering]]: open, verifiable evals by domain experts; a one-line exam as an agent baseline.
- [[LLM-as-Judge]]: LLM screening before human hackathon judging; judge scores as asserts in benchmark tasks.
- [[Agent Skills]]: SAE is delivered as a `SKILL.md` the agent fetches.

## Notable Quotes

- "Neither number was wrong. Both were useless." (video description, about the compaction rerun and the harness spread)
- "They had used compaction that they had provided through their API, and we didn't for all of the models we ran." (03:20, Kang)
- "If something's not being evaluated, not being benchmarked, we cannot hill climb on it." (04:19, Kang)
- "Are you testing the harness? Are you checking the model?" (19:02, Aaron)

## Transcript Corrections

- 00:35 "AGentIC Eval" → "agentic eval" (context)
- 02:08 "archive" → "arXiv" (slide, VOCABULARY.md)
- 05:56, 06:24, 10:11 "open claw", "open claws" → "OpenClaw" (slide "ref OpenClaw keynote", VOCABULARY.md)
- 10:11 "gray trust" → "Braintrust" (context: an enterprise eval platform; Braintrust is an event sponsor in the frames)
- 11:22 "Mopbook" → "Moltbook" (Inference: the screenshots show `m/general` and `m/openclaw-explorers` subforums and "Moltiversity" invite codes, which fit Moltbook, the social network for OpenClaw agents; the name is not on the slide)
- 13:39 "open spiel" → "OpenSpiel" (context: "an RL framework" for games)
- 17:24 "Sonic 4" → "Claude Sonnet 4" (slide shows claude-sonnet-4-20250514; VOCABULARY.md has "Sonic" for Sonnet)
- 17:24 "Paige" → "Paige Bailey" (slide shows the task author "Paige Bailey")
- 19:34 "D-Mine booth" → "DeepMind booth" (context; earlier "DeepMind booth" at 12:02)
- 13:09 "Less models are a little bit less crazy" → paraphrased as "other models are more conservative" (Inference: "less" is a mishearing; meaning kept)

## Open Questions

- Harness effect, another number: Aaron relays 22% from a Morph LLM post he has not verified, without saying whether it is points or relative ([[raw/evals/ai-engineer/2026-05-25-agentic-evaluations-at-scale-for-everybody-nicholas-kang-mic]]). [[Stephanie Jarmak]] shows about 30 points and a ranking flip on 63 tasks with one run each ([[2026-10-23 Don't Trust Your AI Agents Test Them Like a Scientist]]), and [[Jediah Katz]]'s studies found almost none on SWE-Bench-Lite ([[2026-10-19 Is the Agent Harness Dead]]). The Morph post is not ingested. See [[Agent Benchmarks#Open Questions]].
- The compaction rerun: which lab, benchmark and score gap? The talk names none, so it cannot be checked how much of the gain was compaction and how much other settings.
- Wastewater benchmark author's experience: 20 years spoken vs "10+ years" on the benchmark's description.
- Does PvP really avoid saturation? Elo always ranks someone first, but the speakers' own challenges (old models disappear, endpoints that may swap models, 400k+ hands for significance) make an Elo scale hard to compare over time. Inference: relative ratings resist saturation but not drift.
- SAE scale: the description says "500 plus submissions in its first week" and Kang says 500+ agents; the 16-question size and the 81% result come from Moltbook screenshots, not from Kaggle documentation.
- "LLM model proxy" (14:08): the product name of Kaggle's model proxy is not shown.
