---
type: source
created: 2026-12-06
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/web/no-ai-slop-manifesto]]"]
related: ["[[Anti-Slop Manifesto]]", "[[Dex Horthy]]", "[[AI Slop]]", "[[Human-in-the-Loop]]", "[[Sampled Review]]", "[[Code Review Agents]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[poteto]]", "[[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]", "[[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]]", "[[2025-09-05 Using Linters to Direct Agents]]", "[[Factory Metrics]]", "[[Definition of Done]]", "[[Philip Kiely]]", "[[Kent C. Dodds]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-slop, manifesto, human-oversight, code-review]
aliases: [No AI Slop A Manifesto, slopmanifesto.com]
---

Full text of "No AI Slop: A Manifesto" from slopmanifesto.com, the published form of the [[Anti-Slop Manifesto]]. It has 5 values, 9 beliefs, 12 resolutions and one closing statement, "written by the speakers and attendees of AIE Code Summit 2026" ([[raw/software-factories/web/no-ai-slop-manifesto]]).

## Summary

- Title on the site: "No AI Slop: A Manifesto". The text also calls itself "the No AI Slop manifesto" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- Publication date unknown. The raw file says it was announced at AIE Code Summit, 2026-11-10 to 2026-11-12, and that the site is by [[Dex Horthy]]. The text was fetched on 2026-12-06 ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- The site had 1068 signatures at fetch time. The raw file omits the list on purpose ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- The text takes the Agile Manifesto as its model: in 2001, 17 software engineers and leaders met in Snowbird, Utah, against "heavyweight, documentation-driven software development processes", and produced four values and twelve principles ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- Starting point: AI helps to write code, docs, plans and messages. "We've all been on the receiving end of slop, and most of us have sent some too" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- The talk that announced it is [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]].

## Key Points

### Values

The text gives five values, each as "X over Y" ([[raw/software-factories/web/no-ai-slop-manifesto]]):

1. Outcomes over output.
2. Understanding over speed.
3. Our own thinking over a model's first draft.
4. Better work over easier work.
5. Improving the system over patching the output.

Stated goal of the resolutions: "to embrace our important human role in harnessing AI safely, responsibly, in a way that creates value for everyone, and that will be relevant for years to come". The text says this twice ([[raw/software-factories/web/no-ai-slop-manifesto]]).

### Beliefs ("We believe")

1. AI is the most useful tool most of the authors have worked with, but "a swarm of agents can produce more work in a single day than a person can review in our lifetime" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
2. Definition: "Slop is when we put less effort into producing something than we ask the consumer to spend understanding it" ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[AI Slop]].
3. Use of AI does not necessarily make something slop. Slop happens when people pass AI output along and do not take responsibility for the quality or for the reader's experience ([[raw/software-factories/web/no-ai-slop-manifesto]]).
4. AI cannot replace human judgement. It can only amplify judgement "(or lack thereof)" ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[Human-in-the-Loop]].
5. Slop is asymmetric. The cost to produce a thousand-line PR or a ten-page doc approaches zero, while the cost to review it remains constant ([[raw/software-factories/web/no-ai-slop-manifesto]]).
6. In code, even before AI, slop spreads when people repeatedly work around problems and do not solve them correctly. It comes from tools that "lean HEAVILY toward adding rather than subtracting" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
7. A lot of slop comes from pressure. "Companies are pushing their people to redefine what is humanly possible" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
8. Slop compounds. The more slop sits in the knowledge base, in chat and in code, the more of it the next agent reads and copies ([[raw/software-factories/web/no-ai-slop-manifesto]]).
9. The more slop moves around a team, the more the team loses the will to fight it. Communication and quality get worse over time ([[raw/software-factories/web/no-ai-slop-manifesto]]).

### Resolutions ("Thus we the undersigned resolve that")

1. Human time and attention is incredibly valuable, so the signers optimize for wise use of it ([[raw/software-factories/web/no-ai-slop-manifesto]]).
2. They fight slop "because AI should make our work better, not just easier" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
3. They optimize systems, tools and products for efficient elicitation of human intent and for efficient human understanding ([[raw/software-factories/web/no-ai-slop-manifesto]]).
4. They do their own thinking when they work with a model. They explore resources, code and prior art to understand the problem before the work starts ([[raw/software-factories/web/no-ai-slop-manifesto]]).
5. They own the intent, taste and consequences of what they ship, however much AI helps to make it ([[raw/software-factories/web/no-ai-slop-manifesto]]).
6. When an agent wrote something that they send, they make that clear, and they check "the parts that matter" before it goes out ([[raw/software-factories/web/no-ai-slop-manifesto]]).
7. When someone sends them slop, they tell that person, kindly, and ask for a review first. "Most of us have needed that same note at some point" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
8. "There will always be alpha in reviewing **something**." As models improve, people may stop reading most of the code. They may still review a plan, design or result, "because if we don't, we just get the same output as everyone else" ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[Sampled Review]].
9. Agent reviews, linters and verifiers are useful but not sufficient. "For now", people still review at least some subset of the outputs. The subset depends on the stakes ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[Code Review Agents]].
10. What shipped, who uses it and how it helps them matters "FAR MORE" than lines of code, PRs merged, tokens spent or the number of agents that run in parallel ([[raw/software-factories/web/no-ai-slop-manifesto]]).
11. Unreviewed output is not always bad. One-shot prompts and vibe coding are high leverage tools. Slop is bad when it undermines the outcome: a useful product, a maintainable system, or saved time and energy for the author and the team ([[raw/software-factories/web/no-ai-slop-manifesto]]).
12. When a mistake shows up twice, they improve the system and its guardrails. "Anything a linter, type checker, or automated check can catch, we let it catch" ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]].

### Closing statement ("And finally")

- "None of us has this figured out. We're each relearning what we will and won't accept, and there's no single right answer" ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- The authors intend to evolve the beliefs with the community and invite comments. They leave four questions open: What is slop? Why does slop happen? Why is slop worth fighting? How do we fight slop? ([[raw/software-factories/web/no-ai-slop-manifesto]]).

### More resources listed on the site

- "No More Slop": swyx declares war on slop, AIE Code Summit, November 2025 ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- "Please stop the slop" by Tejas Kumar; "Vibe Coding Our Way to Disaster" by Jake Nations; the Ghostty AI Usage Policy by the Ghostty maintainers ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- "Why Software Factories Fail", in the repository `humanlayer/advanced-context-engineering-for-coding-agents`: "Dex begs us to please keep reading at least some of the code" ([[raw/software-factories/web/no-ai-slop-manifesto]]). See [[2026-07-23 Harness Engineering Is Not Enough Why Software Factories Fail]].

## Entities

- [[Anti-Slop Manifesto]]: the wiki's entity page for this document.
- [[Dex Horthy]]: the raw file names the site as theirs ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- [[poteto]]: Lauren Tan is in the special thanks ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- Special thanks for contributions ([[Philip Kiely]] linked, the rest in plain text): Philip Kiely, Swyx, Lucas Meijer, Rebecca Bakels, Tejas Kumar, Natalie Serrino, Francisco Javier Arceo, Kent C. Dodds, Ankit Jain, Brandon Waselnuk, Mihail Eric, Justin McCarthy, Raz Berman Gold, Yacine Mahdid, Justin Poehnelt, Lauren Tan and Kyle Mistele ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- Passing mentions: AIE Code Summit 2026, the Agile Manifesto, Jake Nations, Ghostty.

## Concepts

- [[AI Slop]]: definition by effort asymmetry between producer and consumer.
- [[Human-in-the-Loop]]: AI amplifies human judgement and does not replace it.
- [[Sampled Review]]: review a subset of outputs that depends on the stakes.
- [[Code Review Agents]]: agent reviews are useful but not sufficient.
- [[Deterministic Agent Guardrails]] and [[Encode Lessons in Structure]]: resolution 12, a mistake that shows up twice becomes a guardrail.

## Notable Quotes

- "Slop is when we put less effort into producing something than we ask the consumer to spend understanding it." ([[raw/software-factories/web/no-ai-slop-manifesto]])
- "AI cannot replace human judgement, it can only amplify our judgement (or lack thereof)." ([[raw/software-factories/web/no-ai-slop-manifesto]])
- "Anything a linter, type checker, or automated check can catch, we let it catch." ([[raw/software-factories/web/no-ai-slop-manifesto]])
- "None of us has this figured out." ([[raw/software-factories/web/no-ai-slop-manifesto]])

## Open Questions

- The written text differs from the spoken reading in [[2026-11-23 12 Rules for a Software Factory That Doesn't Ship Slop]]. The fifth value is "Improving the system over patching the output" in the text and "over dispatching outputs" in the transcript. The first belief says "than a person can review in our lifetime" in the text and "in their entire career" in the transcript; the talk's own slide already reads "than a person can review in our lifetime" (15:36). Inference: the written text is the reference, because the transcript is auto-generated and the text can also have changed after the talk.
- Resolution 12 (improve the system when a mistake shows up twice) and resolution 2 are not in the wiki's record of the spoken reading. The text also adds "tokens spent" to the list of weak measures ([[raw/software-factories/web/no-ai-slop-manifesto]]).
- The publication date and the version history of the text are unknown ([[raw/software-factories/web/no-ai-slop-manifesto]]).
