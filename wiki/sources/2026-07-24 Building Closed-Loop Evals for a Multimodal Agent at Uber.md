---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-06-22.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-08-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-13-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-14-10.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-19-44.jpg]]"]
related: ["[[Uber]]", "[[Soumya Gupta]]", "[[Jai Chopra]]", "[[Evaluation Engineering]]", "[[Agent Observability]]", "[[LLM-as-Judge]]", "[[Self-Improvement Loop]]", "[[Automatic Prompt Optimization]]", "[[Generator-Evaluator Loop]]", "[[Reward Hacking]]", "[[Model Routing]]", "[[Human-in-the-Loop]]", "[[AI Slop]]", "[[Structured Outputs]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[2026-06-18 The Production AI Playbook]]", "[[Eval Datasets]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-07-24 The Future of Evals From LLM-as-a-Judge to Agent-as-a-Judge]]", "[[2026-10-05 From Vibes to Production]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, multimodal, llm-agents, uber, enterprise]
aliases: [Building Closed-Loop Evals for a Multimodal Agent at Uber Scale, Uber Food Enhancement Agent Talk, Uber Eats Photo Enhancement Evals]
---

A 21-minute talk by [[Soumya Gupta]] (ML engineer, tech lead) and [[Jai Chopra]] (product manager) of [[Uber]]'s applied AI and computer vision team at AI Engineer World's Fair (Evals track, 1 July 2026; posted 24 July 2026), [video](https://www.youtube.com/watch?v=31GUkCBD-Uc). It walks through how Uber evaluates a multimodal agent pipeline that enhances food photos for small Uber Eats merchants: a router graded like a classifier against human labels, an edit-and-QA loop measured with pass@k, pairwise generation evals with yes/no/unsure verdicts, a redundant final QA gate, and three feedback loops (model, dogfooding, marketplace) that feed a "diagnoser" agent which auto-tunes agent configs without a human in the loop ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

Business numbers are self-reported, and no eval scores, recall values, pass@k figures or conversion lifts are shown; parts of the rubric are withheld as "proprietary" (15:05).

## Key Points

### The problem: enhance without AI slop

- Uber Eats context (00:54, spoken, self-reported): about a $90 billion yearly run rate, millions of items added every month, 20% year-on-year growth, 10,000 cities; the delivery marketplace is "just as big as the mobility side" ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). Inference: "90 billion run rate" means gross bookings in dollars; the unit is not said.
- A photo is often a customer's first impression of a merchant and can decide between scrolling past and adding to cart; video is growing on the platform too (01:34). Small independent merchants lack time, know-how and budget for professional shoots, which matters more as menus change ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- Slide "This problem is uniquely challenging at scale" (03:14): "Eaters prefer authentic, real-looking photos; a meaningful fraction actively distrust anything that looks AI-generated." Three constraints: stay faithful (no added or removed ingredients, no changed portions), preserve brand (each merchant's packaging, plating and identity stays consistent), avoid sameness (enhanced images can't all collapse to the same look). "If we have the same prompt for every photo ... the diversity of the marketplace is going to collapse" (02:57). Input quality has a long tail (poor sharpness, composition, colour; much user-generated content) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[AI Slop]].

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-03-14.jpg]]

- Slide "Our Goals" (03:42) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]):

| # | Goal | Meaning on the slide |
|---|---|---|
| 1 | Preserve authenticity & trust | Remain faithful to the original image |
| 2 | Improve quality when needed | Edit images selectively |
| 3 | Optimize globally for the Marketplace | Raise within-merchant coherence without collapsing cross-merchant diversity |
| 4 | Ship safely | Don't violate policy issues |
| 5 | Learn continuously | Self-learning from feedback loop(s) |
| 6 | Operate at scale | Reliably and cost-efficiently |

- Why an agent (05:04): on a spectrum from "more control, less flexibility, brittle" rules to "more agency, more creativity", Uber aims for "High-agency, generalizes across the Marketplace, safely": lean into agency, but constrained by safety guardrails; this balance "set the principle" for both agent and eval design ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-05-04.jpg]]

### Agent orchestration and logging

- "Simplified but representative" pipeline (05:05, slide "Agent Orchestration"): Input → Image Quality Understanding → Routing (Skip → Keep Original → Final Scoring/QA; Enhance → Prompting, with Retrieval → Generation → LLM QA). LLM QA Fail → Retry loop or Do Not Publish; Pass → Post-Processing → Publish Ready QA → Menu Output; every branch ends in Logging/Traces ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- The image understanding agent asks the multimodal LLM to describe the photo, turns that into [[Structured Outputs|structured output]] and sends it to the router; the edit agent runs in a loop with a QA agent and can self-correct; after several failed loops the image is not published ([05:44](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=344s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-06-22.jpg]]

- "We log everything" (06:14): every agent in the end-to-end run writes into one flat JSON structure, so engineers, product and non-technical people can inspect single cases and roll up aggregates. "You want to start with your logging cuz if you don't start with it, you have nothing to optimize for, let alone set up a self-learning loop" ([06:54](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=414s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Agent Observability]].

### Routing evals: a classifier against human labels

- The router describes text, metadata and image, grades the structured description against a rubric of pass/fail criteria, and decides enhance or skip (07:11). It is evaluated "like a classifier, i.e. precision & recall against human labels" (slide "Routing Evals", 07:37) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]):

| | Model: ENHANCE | Model: SKIP |
|---|---|---|
| Should enhance | TP "Correct enhance: bad photo, we fixed it" | FN "False skip: silent regression" |
| Should skip | FP "False enhance: wasted spend on an OK photo" | TN "Correct skip: already good, left alone" |

- A router with more branches (for example a smaller, lower-latency model for cost, at some quality cost) needs an n-by-n confusion matrix, one cell per correct or wrong branch ([08:03](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=483s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Model Routing]].

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-08-50.jpg]]

- Human labels are "the golden source of truth" (08:50): collect a representative dataset (geographies, dish type, image quality type), give labelers "a very objective guideline" to remove subjective bias and noise, then tune the agent until it meets guardrail metrics on that golden set before shipping. For routing the guardrail metric is recall: "We don't want any bad image to slip through our system" ([09:18](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=558s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- Router rubric dimensions on the failure slides: Technical, Composition, Content, Policy (or Plating), Dish match ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]):
  - Precision miss (09:44): a good "Cheeseburger and sweet potato fries" photo marked Technical "Below bar" and sent for enhancement ("Over-Processing High-Quality Input"): compute spent for zero quality lift, and a risk of degrading an already good image.
  - Recall miss (10:13): "8 pieces chicken wings" with six wings visible passed Dish match ("Dish Accuracy score mismatch"); enhancement could then hallucinate two extra wings to match the name, a hit on faithfulness.

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-10-12.jpg]]

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-10-58.jpg]]

### Online drift loop and the auto-tuner

- A static offline model keeps failing on long-tail cases, so "every component in our system is able to tune itself ... for any drift online" (10:43): sample production data at a regular cadence, label it with the same guidelines, compare agent output to labels; on a mismatch an umbrella diagnosis agent localizes the failing component and triggers the auto-tuning pipeline; the tuned agent must pass the golden dataset before it ships ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- "Completely config driven and doesn't require human in the loop. Your diagnoser agent can write your config and trigger the auto-tuning pipeline" ([11:33](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=693s)); safeguards are observability on the guardrails and quick rollback ([12:47](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=767s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Self-Improvement Loop]], [[Human-in-the-Loop]].
- Slide "How Do We Tune Our Agent?" (12:16; the same tuner is used for every agent): Base Prompt and Labeled Samples (human-labeled dataset) feed the Target Agent (routing/alignment agent); its predictions on Unseen Eval Samples go to an Eval Engine; matched and mismatched samples go to a Prompt Optimizer of two sub-agents, Reflect ("Diagnose disagreements": filter noise, find systemic issues) and Synthesize ("Rewrite framing & guidelines" in the agent config); the result is benchmarked, and a passing version is registered in the Agent Config Store, which production picks up on its next run. Footer: "Closed feedback loop, allows us to recursively improve over time with minimal Engineering overhead" ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Automatic Prompt Optimization]].

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-13-18.jpg]]

### Generation: edit, QA gate, retry (pass@k)

- Three steps (slide "Generation", 13:28): 1. generate a per-image prompt from the dish description and the router's enhancement directives (example JSON: `dish_description` "Street Tacos – grilled chicken", `enhancement_directives` lighting, image focus, background quality; `generated_prompt` "Brighten the lighting and reduce harsh shadows. Clean the background to a white ceramic plate..."); 2. enhance; 3. a multi-dimensional QA gate (Faithfulness, Portions unchanged, Natural plating, Colors & textures preserved, Sharp & clear). On fail, retry with the QA feedback plus the original inputs ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Generator-Evaluator Loop]].
- Two outcomes: pass the QA gate within K iterations and publish, or "take a coverage hit" and never enhance the image (14:00) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-13-28.jpg]]

- Slide "Generation Evals" (14:10): "QA explains why it failed, we can use that reasoning to dynamically update the prompt and retry. We measure pass@k - pass % at k iterations." Example: sweet potato fries, iteration 1 QA fail ("Incorrect Portion Size", "Unrealistic plating"), iteration 2 QA pass ("QA suggestion applied"); with more iterations the pass rate should rise because more feedback goes in ([14:11](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=851s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). Inference: this pass@k counts sequential retries with feedback, not k independent trials; see Open Questions.

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-14-10.jpg]]

### Pairwise comparison and failure modes

- Slide "Generation Evals: Pairwise Comparison" (15:44): "Pairwise comparison is a useful technique for editing/enhancement tasks": is the generated image a better version of the original (faithful? complete? natural, realistic? etc.); "Output = yes/no/unsure"; "Did anything regress?" What counts as "better" is defined with product, design, policy and legal and baked into the evals; details are proprietary (14:50) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[LLM-as-Judge]].

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-15-44.jpg]]

- Failure examples (slides "Generation Evals: Failure Examples") ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]):

| Time | Example | Failed dimension |
|---|---|---|
| 15:45 | "Added shrimp" | Faithfulness |
| 16:03 | "Removed sauce" from the bottom of the sushi | Completeness |
| 16:15 | A creative first edit rejected by QA, then the agent "oversteers" to an overly conservative generic ceramic bowl | Called "an example of reward hacking": a nugatory change despite very different pixels |
| 16:50 | "Hidden cup of ketchup": the plate covers the sauce | Object coherence & physics plausibility |
| 17:18 | Eight wontons not all visible in input and output | Unsure, so rejected in production |

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-16-02.jpg]]

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-16-14.jpg]]

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-17-16.jpg]]

- Coherence and physics failures come from the frontier image-editing models Uber uses and "leak up into our applied use case"; Uber sometimes coordinates with the frontier teams on them ([16:50](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1010s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]). See [[Reward Hacking]].

### Publish-ready QA: Swiss cheese

- After post-processing, "publish-ready QA" is the final gate before production (17:46): policy checks and more quality checks. It repeats earlier QA on purpose: "we think of this like a Swiss cheese model", reducing the chance a failure reaches production, so "there is some redundancy ... and that's okay"; it is more holistic and also flags what upstream should have caught ([17:53](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1073s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-17-52.jpg]]

### Three feedback loops and the diagnoser

- Slide "3 Feedback Loops" (18:38) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]):

| Loop | What it does |
|---|---|
| 1. Model loop | Focuses on drift and regressions to keep the agent up to date; uses the auto-tuner on sampled production data at a regular cadence |
| 2. Dogfooding loop | Lets merchants and internal team members steer the loop; direct feedback from merchant ops; an opt-out lever for quick resolution |
| 3. Marketplace loop | A/B experimentation to understand ecosystem interaction; how enhancing an image changes funnel metrics |

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-18-38.jpg]]

- To generalize across loops, Uber added the diagnoser (slide "Closed Loop Feedback", 19:11): production data (sampled, human-labeled), merchant feedback (thumbs up/down) and marketplace feedback (A/B experiments) go into a Diagnoser that reflects ("Which agents are failing?") and routes ("Send the fix to that agent") an agent config to "auto-tune" one or more of Routing, Prompting/Generation, LLM QA and Publish Ready QA ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-19-44.jpg]]

- Dogfooding (19:45): thumbs up/down plus free-form feedback from merchants, design and other product teams; flagged good and bad examples are replayed and metrics benchmarked before the latest config version is pushed ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- Marketplace loop (slide, 20:26): measure conversion rate in production, then 1. validate the config globally (for example aggregate conversion), 2. slice by dimension (geo, dish type, device type), 3. tune per slice, 4. push the winning config to prod. Conversion here means add-to-cart, converting and completed orders ([20:27](https://www.youtube.com/watch?v=31GUkCBD-Uc&t=1227s)) ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).

![[raw/assets/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s/00-20-26.jpg]]

## Entities

- [[Uber]]: the company; its Uber Eats food-enhancement agent is the case study.
- [[Soumya Gupta]], [[Jai Chopra]]: the speakers.
- Microsoft appears only as the event's "presented by" sponsor banner.

## Concepts

- [[Evaluation Engineering]]: offline golden sets, online sampled labels, A/B tests, metrics per stage.
- [[Agent Observability]]: one flat JSON log per run as the precondition for any loop.
- [[LLM-as-Judge]]: QA gates and pairwise comparison with an unsure option.
- [[Generator-Evaluator Loop]]: edit agent plus QA agent with retry.
- [[Self-Improvement Loop]] and [[Automatic Prompt Optimization]]: the diagnoser and reflect/synthesize tuner.
- [[Reward Hacking]]: the generator oversteering to a generic safe edit.
- [[Model Routing]]: router evaluated with a confusion matrix.
- [[AI Slop]]: consumer distrust of AI-looking photos as a design constraint.
- [[Human-in-the-Loop]]: human labels for ground truth, but no human approving tuned configs.
- [[Structured Outputs]]: image description turned into structured fields for the router.

## Notable Quotes

- "You want to start with your logging cuz if you don't start with it, you have nothing to optimize for, let alone set up a self-learning loop." (Jai Chopra, 06:54)
- "For routing, our guardrail metric is recall. We don't want any bad image to slip through our system." (Soumya Gupta, 09:18)
- "This is completely config driven and doesn't require human in the loop." (Soumya Gupta, 11:33)
- "We think of this like a Swiss cheese model ... there is some redundancy here or there. And that's okay." (Jai Chopra, 17:53)

## Transcript Corrections

- 00:01, 14:40 "Jay" → "Jai" (description)
- 00:18 "Sonya", 08:32 and 14:40 "Somya" → "Soumya" (description, title card)
- 00:18 "Aruba", 15:05 "Rue Ba" → "Uber" (title, context)
- 00:26 "e-bows", "e-bow loops"; 14:50 "vowels" → "evals", "eval loops" (title; VOCABULARY.md)
- 02:32 "AI's lock" → "AI slop" (context; wiki page AI Slop)
- 09:44 "the technical is low ball" → "technical is below bar" (slide "Below bar")
- 10:43 "long cases" → "long-tail cases" (context). Inference.
- 10:13 "the cut we take at our faithfulness metric" → "a hit we take on our faithfulness metric" (context). Inference.
- 12:16 "up synthesize agent" → "synthesize agent" (slide "Synthesize")
- 14:11 "pass at K" → "pass@k" (slide)
- 16:03 "source at the bottom of the sushi" → "sauce" (slide "Removed sauce")
- 16:50 "object coherence and physics plausibility of the Evals" → evals for "object coherence & physics plausibility" (slide)
- 18:38 "dog dog feeding" → "dogfooding" (slide "Dogfooding Loop")

## Open Questions

- No numbers: the talk shows no recall, precision, pass@k, coverage or conversion results, so the loops' effect is unmeasured in the source ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- pass@k definitions differ: Uber's pass@k is "pass % at k iterations" of a retry loop that feeds QA reasoning back into the prompt ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]); Anthropic defines pass@k over k independent trials, where at least one succeeds ([[2026-01-09 Demystifying Evals for AI Agents]]). The same name measures different things. See [[Evaluation Engineering#Open Questions]].
- No human approves tuned configs: Uber's tuner registers a new agent version automatically once it passes the golden set, with rollback as the safety net ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]); Warp's self-improvement loop has a human approve each proposal, and approval rates there were 2-25% ([[Self-Improvement Loop]]). Which suits which risk level is not discussed. See [[Self-Improvement Loop#Open Questions]].
- Binary or three-way verdicts? Uber's pairwise judge outputs yes/no/unsure and rejects "unsure" in production ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]); Husain and Shankar prefer binary pass/fail ([[2026-09-18 AI Evals FAQ]]), while Anthropic gives judges an "Unknown" option ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Is the "oversteer to a generic bowl" case reward hacking in the usual sense (gaming a check), or the generator becoming conservative after a rejection? The speakers call it reward hacking; Inference: it fits the gaming sense only if the QA gate scores safe, near-unchanged edits as passing.
- "And at Uber, we um we use our eyes" (06:54) [?]: probably the name of an internal logging or observability tool; not identified.
- The title card gives "Sr. Software Engineer" and "Sr. Product Manager"; the description gives "ML Engineer" and "Product Manager" ([[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]).
- [[Weights & Biases]] automates only detection and diagnosis of its agent's production misses and keeps a human in iterate, benchmark and PR "today", with full autonomy as a "research north star" ([[2026-09-26 How We Built an Agent That Improves Itself]]), a step short of Uber's automatic promotion.
