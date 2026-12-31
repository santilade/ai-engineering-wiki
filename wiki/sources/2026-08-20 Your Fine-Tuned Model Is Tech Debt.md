---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-02-04.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-09-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-26.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-36.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-52.jpg]]"]
related: ["[[Fine-Tuning]]", "[[Agent Skills]]", "[[Context Engineering]]", "[[Inference Economics]]", "[[Retrieval-Augmented Generation]]", "[[Eval Datasets]]", "[[LLM-as-Judge]]", "[[Claude Code]]", "[[Bitter Lesson]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]", "[[2026-06-02 What Lies Beneath the API]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, fine-tuning, agent-skills, inference-economics]
aliases: [Your Fine-Tuned Model Is Tech Debt, Calcification Tax]
---

A 16-minute World's Fair talk (Leadership track, 30 June 2026; posted 20 August 2026) by Dan Bjornn, senior data scientist at Lease End, a lease-buyout financing company. His fine-tuned intent classifier for a customer SMS assistant helped bring in $12M of revenue at 50x ROI within a year, yet each fix took a week and the model locked them to one version and one architecture: the "calcification tax". Rebuilt on skills, prompts and context over a model-agnostic agent framework, fixes ship in under an hour, accuracy rose and total cost fell. A practitioner's counter-case to fine-tuning; revenue and ROI figures are self-reported. Video: https://www.youtube.com/watch?v=4loPnxvWWhg

## Key Points

### The bet

- The first version (late 2024) was a workflow on top of RAG: search a vector database of past messages already labeled with intent (for example "call me tomorrow" → talk later, "I've got time now" → talk now); it missed conversational nuance (00:22–01:54) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). See [[Retrieval-Augmented Generation]].

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-02-04.jpg]]

- "The bet" (slide 02:04): better accuracy (everything hinged on intent: talk now, schedule, opt out), lower cost at volume and lower latency from smaller models (thousands of messages a day in real time), a narrow structured task (six intent categories, ideal for SFT), and vendor control (move the data to any new model). Pipeline: collect examples, label with an LLM judge, review by hand, holdout sets, fine-tune, check metrics, "a data scientist's dream" (01:54–03:58) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). See [[LLM-as-Judge]].
- Within a year: $12M revenue at 50x ROI, "quietly accumulating debt underneath" (04:02) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).

### How it failed

- "The confused confirmer": after an appointment confirmation for the next day, a customer's "sounds good" got "Great, I'm calling you right now". "The over-eager puppy": a "good morning" reply to outreach triggered an immediate call; both reached production (04:24–06:04) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).
- Each fix: gather failing examples, synthesize more with an LLM if too few, validate by hand, label into intent bins, review again, then train. Training took about an hour and was the shortest step; fixing one failure reintroduced older ones ("whack-a-mole"), so a round took about a week (06:04–07:56) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-09-12.jpg]]

- Triage before any retrain (slide 09:12): how frequent is it, is it hurting customer experience too much (ignoring a repeatedly stated call time; a scheduled call whose payload was malformed so nobody followed up), and can it wait for the next retrain or take a band-aid fix. "We ranked our own known bugs by how much customer pain we could tolerate" (08:02–09:24) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).

### The calcification tax

- Model lock-in: training data does not transfer cleanly between versions of one provider's model, and across providers the data format, data volume and training interface all differ, so they stayed on the same model and could not afford upgrades (09:31–10:34) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).
- Architecture lock-in: built when workflows were "the gold standard" for production, they could not adopt newer agentic architectures while keeping the old one alive (10:34–11:14) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).

### The rebuild

- The "aha" (slide 11:14): using [[Claude Code]], they never changed the model per task, only the skill and context: "drop in some context, behavior reliably changes. No fine-tuning. No retraining." They migrated the workflow to skills, tools and resources the skills load, as an early production test of an in-house model-agnostic agent framework (11:14–12:14) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). See [[Agent Skills]], [[Context Engineering]].

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-26.jpg]]

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-12-50.jpg]]

- Before and after (slides 12:26, 12:50): before, a triage cycle waited for a critical mass of problems, then the week-long training cycle; after, find a problem, adjust the system prompt or affected skill, validate on a curated set collected from production, iterate a few times and deploy by uploading markdown files to an S3 bucket, under an hour end to end (12:14–13:34) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). See [[Eval Datasets]].

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-36.jpg]]

- Results (slide 14:36): cost per message went up (better models, higher API cost), but accuracy was "far better than it ever was with fine-tuning", fix time fell from days to minutes, the model was unfrozen (OpenAI, Anthropic or any other), and total cost went down because far less time went into keeping it running (13:36–14:52) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). No accuracy figures were shown. See [[Inference Economics]].

### Before you fine-tune

![[raw/assets/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards/00-14-52.jpg]]

- Cross your reason off the list (slide 14:52): better accuracy (the rebuild beat the fine-tune), lower cost at volume ("I was looking at the wrong costs"), lower latency (marginal gains that made no practical difference), narrow structured task ("our textbook case still became tech debt"), vendor control ("not as simple as just plugging the data in"). What remains: privacy and data control, or self-hosted and offline needs, and even there be cautious (14:54–15:57) ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]). See [[Fine-Tuning#When to fine-tune]].
- "The final gate" (slide 16:08): "Fine-tune only when you literally cannot call a frontier model, and even then, your decision still has to beat the tax" ([[raw/self-hosting/ai-engineer/2026-08-20-your-fine-tuned-model-is-tech-debt-a-50x-roi-house-of-cards]]).

## Entities

- [[Claude Code]] (the "aha"). Lease End and the speaker have no pages.

## Concepts

- [[Fine-Tuning]], [[Agent Skills]], [[Context Engineering]], [[Inference Economics]], [[Retrieval-Augmented Generation]], [[Eval Datasets]], [[LLM-as-Judge]], [[Bitter Lesson]].

## Notable Quotes

- "We ranked our own known bugs by how much customer pain we could tolerate." (slide 09:24)
- "Fine-tune only when you literally cannot call a frontier model, and even then, your decision still has to beat the tax." (slide 16:08)

## Transcript Corrections

- 00:01 "Dan Bjorn" → "Dan Bjornn" (title, description)
- 12:51 "simp system prompt" → "system prompt" (context)

## Open Questions

- Direct conflict with the pro-training talks: Modal calls treating models as swappable backends "a losing strategy once you compete on agent economics" and argues for owning the model with RL ([[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]); Bjornn concludes the opposite from a production fine-tune. Inference: his task was SFT on a six-class classifier with a week-long manual data loop, not RL on an agent harness, and his "fix in an hour" depends on frontier models being good enough at the task; the sources do not settle which regime generalizes.
- No accuracy numbers before or after the rebuild, and no per-message or total cost figures, are given; "total cost went down" counts staff time.
