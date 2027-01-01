---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]"]
related: ["[[AI Product Engineering]]", "[[Evaluation Engineering]]", "[[Error Analysis]]", "[[Model Routing]]", "[[Product Engineer]]"]
supersedes: []
superseded_by: []
tags: [product, evals, consumer-ai]
aliases: [78 Percent Wanted This AI Feature, Why AB Testing for AI Products Is Weird, Supriya Subudhi Talk]
---

A 15-minute AI Engineer New York breakout (14 October 2026, posted 31 October) by Supriya Subudhi, product manager at Bumble (a dating app with over 20 million monthly active users), on why a positive A/B test for an AI feature "is actually just where the journey begins". Her case is AI photo feedback for dating profiles, with five lessons: users ask for it, then ignore it (78% said yes in research, 10 to 15% used it); the average win hides the tail (tips telling smiling people to smile more); green dashboard, red bill (the best model cost about 10x a simpler approach, plus eval costs); swap the model and the result flips (a cheaper model shrank the effect, so the win came from the model, not the concept); and there may be no global rollout (the feature stayed US-only for legal reasons) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).

Video: https://www.youtube.com/watch?v=CvmZtAPmAW4

Figures are Bumble's own; the talk gives no sample sizes.

## Key Points

### The feature and the frame

- A/B testing compares two versions (or a feature against what is live); for GenAI consumer features a positive result starts the decision rather than ending it (00:12–01:31) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).
- AI photo feedback: users add profile photos without knowing what works, so the app gives AI-generated suggestions built on Bumble's expertise about what works in a dating profile (01:31–02:38) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-01-16.jpg]]

### 1. Users ask for it, then ignore it

- Research almost unanimously named not knowing whether a profile was good enough; almost 78% of people shown AI guidance said they would love feedback; in the 50/50 A/B test only 10 to 15% used the feature. "General openness to AI doesn't predict whether people will use a specific AI feature" (slide) (02:38–04:13) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).
- Fix: integrate AI into flows users already take rather than a standalone feature to find (offer feedback while adding photos; prompt a profile check when matches dry up), with education and awareness, and "always measure what people do, not what they say they will" (04:18–05:19) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-02-40.jpg]]

### 2. The average win hides the tail

- Top-line metrics were good (more photos added, more profile changes than control), but some outputs were wrong, such as telling people to smile more when they were already smiling (05:19–05:50) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).
- Scope of error differs by product: two bad songs out of four in an AI DJ playlist is fine; a budgeting app telling you to spend $2,000 you do not have is not. So: strict guardrails where the feature can harm (never suggest changing what people cannot control, such as skin color or height); read real outputs with eval tooling; judge success by the long tail and by segment (women versus men, languages and countries, since French output may differ from English) (05:50–07:54) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]). See [[Error Analysis]].

### 3. Green dashboard, red bill

- They started with the best LLM for quality, about 10x the cost of a simpler approach, plus the cost of running evals. Unlike a recommendation model, whose cost is mostly up front and grows slowly with users, a generative feature's cost "grows with every use": the more successful, the bigger the bill (slide chart, illustrative) (07:54–09:04) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).
- Do not jump to the best model first, and know why you use AI at all (peers get top-down mandates to add AI). Short-term revenue and long-term brand equity justify different budgets; her example is Amazon's shopping assistant, possibly worth running for retention even if recommendations are imperfect (09:04–10:37) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-08-06.jpg]]

### 4. Swap the model, flip the result

- Switching to a cheaper model cut cost and the effect with it, because accuracy fell: the A/B win "was due to the model that we were testing, not the concept of giving feedback itself". Eval setups let them compare models on data sets and costs and iterate on prompts quickly; they ended on "the cheapest option which helped us get the good result" (10:37–11:49) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]). See [[Model Routing]], [[Evaluation Engineering]].

### 5. There may be no global rollout

- Meta's AI product she names launched only in the US and Canada; regulation differs by country and non-compliance carries financial and legal risk. Bumble's feature shipped in the US and was blocked in most other countries until cleared legally (11:49–12:56) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).
- Everyone, PM, product engineer or forward-deployed engineer, must become a generalist who thinks about compliance early. Choose a point on a spectrum: design for every market's restrictions, launch the best version in one market only, or pay for per-country versions; "if you build the best thing, but you can't get it in the hands of users, it doesn't mean anything" (12:56–13:54) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]). See [[Product Engineer]].

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-11-48.jpg]]

### Five questions

- Are people using it, or only saying they want it? Have you read real outputs, not only the average? Does it still pay off after all costs? Is a win on the best model something you can afford? Are you clear legally on which markets you can ship in? (13:54–14:30) ([[raw/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu]]).

![[raw/assets/product/ai-engineer/2026-10-31-78-wanted-this-ai-feature-almost-nobody-used-it-supriya-subu/00-14-30.jpg]]

## Entities

- Bumble (speaker's company; no page, one talk). Spotify (AI DJ), Amazon (shopping assistant), Meta (plain mentions).

## Concepts

- [[AI Product Engineering]], [[Evaluation Engineering]] (A/B tests and offline evals), [[Error Analysis]] (read real outputs by segment), [[Model Routing]] (cheapest model that keeps the effect), [[Product Engineer]] (generalist with compliance in scope).

## Notable Quotes

- "A positive result from an AB test is actually just where the journey begins. It's not where it ends." (01:16)
- "Openness to AI doesn't actually predict whether people are going to use the feature." (03:43)
- "If you build the best thing, but you can't get it in the hands of users, it doesn't mean anything." (13:31)

## Transcript Corrections

- 05:19 "the average win hit the tail" → "the average win hides the tail" (slide)
- 11:49 "Muse AI" [?]: Meta's AI product is named as heard; not on a slide (see Open Questions)
- 12:19 "legal applications" → "legal implications" (inference: context)

## Open Questions

- 11:49 "Meta recently launched Muse AI" [?]: the product name is unclear from the captions and is not on a slide.
- The slide "Swap the model, flip the result" was not captured among the frames; lesson 4 is from the speech.
