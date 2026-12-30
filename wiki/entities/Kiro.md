---
type: entity
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/insight-helios]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/ai-engineer/2026-08-28-from-ai-assisted-to-ai-native-building-a-frontier-developmen]]"]
related: ["[[OpenSpec]]", "[[Spec-Driven Development]]", "[[Spec Kit]]", "[[Addy Osmani Agent Skills]]", "[[Insight Helios]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-23 Insight Helios Demo]]", "[[Spec Frameworks Compared]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[2026-08-28 From AI-Assisted to AI-Native]]", "[[Frontier Development]]", "[[Clare Liguori]]"]
supersedes: []
superseded_by: []
tags: [software-factories, spec-driven-development, coding-agents]
aliases: [AWS Kiro]
---

AWS agentic IDE and coding assistant with spec features ([[2026-11-29 OpenSpec Repo]]). Most sources in the wiki name it from outside; [[Clare Liguori]]'s talk is the one AWS source, with Amazon's internal results ([[2026-08-28 From AI-Assisted to AI-Native]]).

## Details

- [[OpenSpec]]: "Powerful but you're locked into their IDE and limited to Claude models" ([[2026-11-29 OpenSpec Repo]]).
- OpenSpec 2.0 retired Amazon Q Developer support (it cannot load skills) and tells those users to use Kiro ([[2026-11-29 OpenSpec Repo]]).
- [[Addy Osmani Agent Skills]] lists a native Kiro integration among its install targets ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- "Steering Documents" is also Kiro's name for project-level context files; the [[Insight Helios]] demo page notes the same term, as general knowledge rather than a claim from the demo ([[2026-11-23 Insight Helios Demo]]).
- First-hand AWS source ([[Clare Liguori]], senior principal engineer working on Kiro, June 2026): Kiro is AWS's agentic coding assistant. It can generate the feature specification for the engineer, so iterating on intent happens in a document rather than in code ([[2026-08-28 From AI-Assisted to AI-Native]]).
- Amazon's internal results with Kiro: the Bedrock Mantle team built a new inference data plane "entirely with Kiro" with six people in 76 days (estimate: 30 people, 18 months); a Prime Video Financial Systems sprint cut a delivery estimate from 90 to 24 weeks; in the Amazon Stores pilot 90% of 50 teams used Kiro, and gains depended on whether they changed how they worked (4.5x median) or "sprinkled" Kiro on their old way (under 3x) ([[2026-08-28 From AI-Assisted to AI-Native]]). See [[Frontier Development]].
- Liguori speaks of "skills files" and "steering files" as the files teams update after each agent mistake, matching the steering term above ([[2026-08-28 From AI-Assisted to AI-Native]]).

## Relationships

- One of the two alternatives OpenSpec compares itself with, next to [[Spec Kit]] ([[2026-11-29 OpenSpec Repo]]).
- [[Stanislav Zmiev]]'s graph starts spec-driven development at Kiro's launch and ends it at GPT-5.4 ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]).

## Open Questions

- No Kiro documentation is in the wiki; the "limited to Claude models" claim comes from a competitor ([[2026-11-29 OpenSpec Repo]]).
- Liguori's talk is a vendor source (AWS, about its own tool) with internal, self-reported numbers; it does not address OpenSpec's claim that Kiro is limited to Claude models ([[2026-08-28 From AI-Assisted to AI-Native]]).
