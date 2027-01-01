---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]"]
related: ["[[Enterprise AI Adoption]]", "[[Factory Metrics]]", "[[Agent Skills]]", "[[Token Efficiency]]", "[[Model Routing]]", "[[Cursor]]", "[[Claude Code]]", "[[2026-09-30 The State of AI in Software Development]]", "[[2026-08-11 Agents Codebases and Teams]]", "[[SpaceX AI]]"]
supersedes: []
superseded_by: []
tags: [enterprise, metrics, leadership, agent-skills]
aliases: [It's Not the Model It's You, Better AI Models Won't Fix Your Engineering Team, Jellyfish Throughput Decomposition]
---

A 16-minute AI Engineer New York talk (14 October 2026, leadership session, posted 22 October) by Nicholas Arcolano, head of AI and research at Jellyfish, which joins AI coding-tool telemetry with engineering workflow data. Using a natural experiment (Cursor pushing users to Grok) and a curated set of about 50,000 engineers at 447 companies, he splits what drives merged PRs per engineer per week: the tool under 1%, how well you use it (skills) 3%, how much (tokens) 9%, where you work 12%, the individual 75%. AI has not re-sorted who the top engineers are ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).

Video: https://www.youtube.com/watch?v=Ve2bAarPA2I

Vendor data: Jellyfish's own customer telemetry. The only output metric is merged PRs per engineer per week; asked about quality, he said there is "no quality metric here".

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-00-22.jpg]]

## Key Points

### Clubs and models

- The golf analogy: PGA average driving distance rose from 257 yards (1980) to 306 (2026), about 20%, with a roughly 15-yard jump in the solid-core-ball era around 2000 that was pure technology; models likewise keep getting better (Artificial Analysis frontier chart) (00:40–02:38) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- Jellyfish's full data set covers "hundreds of thousands of developers, about 1,300 companies" (02:38–02:59) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-01-24.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-02-38.jpg]]

### A natural experiment: the Grok switch

- Around SpaceX's announced acquisition of Cursor, Cursor promoted Grok in its UI and changed auto mode; the weekly share of Cursor requests on Grok went from 0% to 47% between June and September 2026, while Claude, GPT and others fell from 53% to 22% (slide), "the biggest model change that we've ever seen" (02:59–03:52) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- Change in merged PRs per engineer after July, relative to colleagues at the same company, against each engineer's share of requests moved to Grok (about 12,000 engineers on the slide): the cloud centres on zero with no statistical correlation; "output didn't change" (03:52–04:44) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]). See [[Cursor]].

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-03-46.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-03-52.jpg]]

### What drives output

- Curated set: about 50,000 engineers at 447 companies, Cursor and Claude Code users, March to September 2026; output is merged PRs per engineer per week. Factors: the tool (harness and model together, "your clubs"), how well you use it (skills, Cursor rules, harness customization: "knowing how to get out of a bunker"), how much you use it (token spend), where you work (company and team: "the course"), and you (what remains distinct holding the rest constant). Slide "How much each one matters" (rounded, pulled together across analyses): the tool <1%, how well 3%, how much 9%, where 12%, you 75% (04:54–07:14) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- The tool: comparing engineers with themselves, going all in on one model family changed weekly merged PRs by −3.5% (Opus), −2.0% (Sonnet), −4.8% (GPT/Codex); Claude Code instead of Cursor +0.8%; agentic instead of autocomplete −0.5%, confidence intervals overlapping zero: "statistically, it's kind of a nothingburger" (07:14–08:20) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]). See [[Model Routing]].

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-06-14.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-07-38.jpg]]

### Skills and tokens

- "Heavy skill use is still rare" (slide, share of engineer-weeks, Cursor): as of September 2026, 46% had no skill use, 30% 1–9 runs, 13% 10–29 runs and 12% 30+ runs a week. Skill use is only 3% of the variance because few use it; where used it moves output "way more than model choice": 30+ skill runs per engineer per week gives about a 30% bump in PR throughput, holding the rest constant (08:20–10:00) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]). See [[Agent Skills]].
- "Token spend hits diminishing returns" (from his World's Fair talk, about 500,000 developer-weeks in two-percentile bins): more tokens, more merged PRs on a saturating curve, "like rocket fuel"; the top 10% against the median is about 2x the output for about 10x the tokens (10:00–11:16) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]). See [[Token Efficiency]].

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-09-22.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-10-16.jpg]]

### Where you work, and who you are

- Where you work splits about one third team, two thirds company (codebase, review process, culture). Holding AI consumption fixed, the top 10% company has about 2x the merged PRs of the bottom 10%, the same gain as spending 10x the tokens; "this is what leaders can control" (11:23–12:40) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- Engineers differ more than companies: about a 3.5x spread between the bottom and top 10% relative to colleagues at the same company (12:40–13:42) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- "AI didn't re-sort your roster" (slide; about 10,000 engineers ranked against their own colleagues before and after starting to use AI): 44% cycle out of the top quartile in a normal half-year against 41% through the switch to AI; 8.5% (about 1 in 12) climb from the bottom quartile to the top normally, 4.9% (about 1 in 20) through the switch. "Your best engineers before AI by and large are still your best engineers"; craft still matters (13:42–15:02) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).
- Leaders cannot make the tools better and may have less freedom to buy them as costs tighten; they control people and organization: "unlike golf, you can change the course" (15:02–16:16) ([[raw/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc]]).

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-11-44.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-13-06.jpg]]

![[raw/assets/enterprise/ai-engineer/2026-10-22-better-ai-models-wont-fix-your-engineering-team-nicholas-arc/00-13-52.jpg]]

## Entities

- Jellyfish (speaker's company; no page). Nicholas Arcolano (no page, first source featuring him; his World's Fair token talk is not ingested). [[Cursor]], [[Claude Code]], Grok, SpaceX, Artificial Analysis (plain mentions).

## Concepts

- [[Enterprise AI Adoption]] (hub: what leaders can control), [[Factory Metrics]] (Jellyfish's numbers), [[Agent Skills]] (rare but +30%), [[Token Efficiency]] (diminishing returns), [[Model Routing]] (model choice barely moves throughput). Compare DX's field data in [[2026-09-30 The State of AI in Software Development]].

## Notable Quotes

- "If you're not getting the outcomes that you want with AI, chances are it's actually not the model, the problem is you." (00:22)
- "Statistically, it's kind of a nothingburger." (08:07)
- "Unlike golf, you can change the course." (15:46)

## Transcript Corrections

- 02:08 "artificial analysis" → "Artificial Analysis" (slide source; VOCABULARY.md)
- 04:54, 07:38 "Claude code", "Cloud Code" → "Claude Code" (VOCABULARY.md)
- 07:38 "chat GPT" → "GPT / Codex" (slide)
- 10:36 "token span" → "token spend" (slide)
- 16:20 "Jellyfish AI engineering trends" → jellyfish.co/ai-engineering-trends (slide)

## Open Questions

- The shares are of explained variation in merged PRs per week, pooled across analyses and rounded; the statistical model is not shown, and "you" may absorb anything unmeasured.
- Merged PRs are a throughput proxy with no quality or size control; the talk does not say whether tool or model choice changed quality, reverts or incidents. This limits comparison with DX's median +7.7% throughput and volatile change failure rate ([[2026-09-30 The State of AI in Software Development]]) and with self-reported outliers on [[Factory Metrics]].
- The token curve says more spend buys more output; Aditya Khandelwal warns that "dashboards reward tokens burned, not judgment applied" ([[2026-08-11 Agents Codebases and Teams]]). Both can hold: spend correlates with PRs, but rewarding spend is another matter.
