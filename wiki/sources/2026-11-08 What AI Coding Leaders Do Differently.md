---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-01-28.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-04-04.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-05-14.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-08-12.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-09-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-10-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-12-24.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-13-56.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-14-38.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-17-50.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-19-08.jpg]]"]
related: ["[[McKinsey]]", "[[Factory Metrics]]", "[[2026-12-06 Faros AI Engineering Report 2026]]", "[[2026-09-30 The State of AI in Software Development]]", "[[2026-10-24 AI Writes the Code So What's Left for Engineers]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Software Factory]]", "[[Theory of Constraints]]", "[[Agent Skills]]", "[[Product Engineer]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[Code Review Agents]]", "[[AI Slop]]", "[[Deterministic Agent Guardrails]]", "[[Encode Lessons in Structure]]", "[[Spec-Driven Development]]", "[[Context Engineering]]", "[[Token Efficiency]]", "[[Frontier Development]]", "[[DX]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[2026-08-28 AI-Native Organisations Run on Skills]]"]
supersedes: []
superseded_by: []
tags: [software-factories, metrics, ai-adoption, organizational-change, agent-skills, code-quality]
aliases: [What AI Coding Leaders Do Differently, Scaling Agentic PDLC, McKinsey AI Coding Leaders Talk, What Top Companies Do Differently in AI Coding]
---

A 20-minute leadership-track talk by three [[McKinsey]] consultants (Martin Harrysson, Prakhar Dixit, Shilpa Khatana) at AI Engineer New York (13 Oct 2026; posted 8 Nov 2026), slide title "Scaling agentic PDLC: From AI-assisted coding to an agent-run product lifecycle". From client surveys they claim the top 20 to 25% of large companies now see "2x end-to-end improvements", and name four shifts those companies make: redesign the flow, small pods with merged roles, the system around the agents rather than the tools, and change management with telemetry. They add that quality is slipping as code generation speeds up, that the bottleneck moves to requirements, release and compliance, and that impact is still mostly unmeasured ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). Video: https://www.youtube.com/watch?v=21tuT-e4NVo

The talk is consulting material: the headline 2x claim comes from McKinsey's own client surveys with no method shown, and most numbers on the slides are relayed from third-party studies, cited one line each. "PDLC" (product development life cycle) is the talk's word for the whole cycle, not only the software part ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

## Key Points

### Where companies are (Harrysson)

- Slide "Agentic PDLC is climbing out of the trough": a hype cycle (innovation trigger, peak of inflated expectations, trough of disillusionment, slope of enlightenment, plateau of productivity) with an "Are you here?" dot on the slope (01:28) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- A McKinsey survey of clients at the end of the previous year found "a huge mismatch" between expectations and reality: most large companies reported "relatively meager performance improvements" although everyone used AI in software development (01:55) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- A new survey "just a few months ago" of "a few hundred" clients and large enterprises found "a 20 25% of companies" seeing "pretty massive benefits": not 10 to 20% faster coding, but "real, you know, 2x like end-to-end improvements" ([2:30](https://www.youtube.com/watch?v=21tuT-e4NVo&t=150s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). No metric, sample size or method is given. See [[Factory Metrics]].
- Many clients tried "more tools in the same process", and "it's just not working" (03:56) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-01-28.jpg]]

### The four shifts

- Slide "Where organizations get the agentic PDLC right" (04:04): A, operating model ("Redesign the flow — don't overlay agents on it"); B, talent ("2–4 person pods with new roles, not smaller squads"); C, technology ("The system around the agents, not the tool"); D, change management and telemetry ("The foundation that decides whether A–C stick") ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-04-04.jpg]]

**A. Operating model** (Dixit, 05:14; slide 4) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):

- "1-day cycles, not 2-week sprints — agents run the night shift, humans review in the morning." The two-week scrum sprint "doesn't work anymore"; clients move to Kanban-style one-to-two-day flows, with humans validating output and rerunning the loop. Once the agent flows are set up, "you can't go back" ([5:14](https://www.youtube.com/watch?v=21tuT-e4NVo&t=314s)). See [[Human-in-the-Loop]].
- "A review gate on every AI-led step: validate the output, then fix the instruction." Clients decide where human review sits, and when confident in a loop "they take the human review back and let the loop go to the next one" (05:48). See [[Progressive Autonomy]].
- "One discovery loop; an orchestrator agent becomes the human interface" (slide only).
- The autonomous loops covered build and test "last year or even 6 months ago", and now extend to the product side and release (06:14).
- "Standardized artifacts double as the audit trail": organisations of more than about 500 to 600 people store data and context in many ways, so templates for the artifacts that feed the loop (PRDs, specs) are "very critical" (06:48). See [[Spec-Driven Development]].

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-05-14.jpg]]

**B. Talent** (Dixit, 07:20; slide 5) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):

- "Pods of 2–4 replace squads of 8–10 — over 50% leaner, at equal quality." In speech: more teams, smaller teams, which "doesn't necessarily mean that people are reducing head count" ([7:20](https://www.youtube.com/watch?v=21tuT-e4NVo&t=440s)).
- "Roles collapse: PM/PO/BA → Definer, Dev/QA → Builder, DevOps → Agent Ops." Most visible at banks and other large enterprises with many layers of roles; "I don't think the industry has agreed on what they will be called" (07:34). See [[Product Engineer]].
- "2x capacity at flat headcount within 18–24 months" and "Orchestration and spec-writing in; syntax out" (slide only).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-08-12.jpg]]

**C. Technology** (Dixit, 08:13) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):

- The tooling is "quote unquote solved": the question is how to organise the stack around the tools in your context ([8:13](https://www.youtube.com/watch?v=21tuT-e4NVo&t=493s)).
- The organisation's edge is "the semantic layer": its IP, context and knowledge. At large clients much of it sits "in the head of like SMEs, people who've been there for 20 years"; agents need it "again and again", so it has to be written down (08:42). See [[Context Engineering]].
- The trust layer (governance, security, stability of what agents build) is "becoming increasingly more and more important" (09:11).

**D. Change management and telemetry** (Dixit, 09:24; slide 7) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):

- Pilots and front-runner teams are easy, especially greenfield, and they make the published reports ("this team did this and like got 10x productivity in like 6 days, whereas it would have taken 9 months"); real change means scaling across very large engineering organisations ([9:24](https://www.youtube.com/watch?v=21tuT-e4NVo&t=564s)).
- Before rolling the agentic PDLC out, settle operating model, talent structure, stack and "how are you going to think about your cost for those agents"; "AI FinOps has obviously become very important" (09:53). See [[Token Efficiency]].
- Slide 7: "Usage is managed, not hoped for — enablement where gains are thinnest, not on power users"; "Outcome KPIs from day one: 3x time to market, 2x quality, ROI floor of 2x value to agent-compute cost"; "Guardrails before scale: a token budget with a named owner, verification as an enforced gate" (slide only). See [[Deterministic Agent Guardrails]].

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-09-24.jpg]]

### Curating skills

- Slide 8, "Curation beats volume — govern the catalogue, don't grow it": "~1.9M public skills available", "Dozens loaded into a single agent", "2–3 actually help". Sources on the slide: McKinsey client experience; SkillsBench 2026; Snyk ToxicSkills; agentskills.io; MCP registry, Sept 2026 (10:24) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). See [[Agent Skills]].
- "Three tiers, three different bars": **Configurable** ("One common skeleton, parameterized by repo, stack, regulatory perimeter"); **Golden path** ("Mandatory, centrally owned, evaluated. Deliberately few."); **Sandbox** ("Anyone builds; nothing loads by default. Promotion needs evals + usage.") (slide) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- In speech: skills are not scarce, curation is; "there will only be a few handful of those that are actually meaningful for your organization". A client searching for a skill to write a product requirement document found "like 1,700 skills that you can download just for that one task"; the result is "paralysis in decision-making" ([10:52](https://www.youtube.com/watch?v=21tuT-e4NVo&t=652s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-10-24.jpg]]

### Faster code, lower quality (Khatana)

- Slide 9, "As agents write most of the code, quality is slipping" (11:46, sources: GitClear 2026; Veracode Spring 2026 GenAI Code Security Report; CMU; Faros AI 2026) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):
  - +81% duplicated code blocks; refactoring fell 21% → 3.8% (GitClear, 623M changes).
  - ~55% security pass rate, flat for two years (Veracode, 150+ models).
  - +42% code complexity, persisting after the line spike (CMU, 806 repos).
  - +54% bugs per developer; incidents per PR ~3x (Faros, 22,000 developers). These match the Faros report's +54% and +242.7% ([[2026-12-06 Faros AI Engineering Report 2026]]).
  - "The fix: build quality in — policy & exemplars as context, executable gates as code."
- In speech: more commits and PRs would explain more incidents in absolute terms, but "even on a per developer basis, even on a per PR basis" the trend is down ([11:46](https://www.youtube.com/watch?v=21tuT-e4NVo&t=706s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). See [[AI Slop]].
- Coach developers and testers to review what was generated with "equal emphasis" to generating it (12:24) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- Feed agents curated golden examples, not "the average of your code base", plus policies and standards, throughout the cycle rather than at a final quality gate; encode rules at each checkpoint from PRD to code: maintainable, not complex, merges well with other branches (12:42–13:43) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-12-24.jpg]]

- Slide 10, "Five stages that make each cycle better than the last" (13:56; sources: McKinsey client experience; Anthropic Claude Code best practices) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]):
  1. **Curate**: golden examples and reference implementations, not the codebase average.
  2. **Feed forward**: thin rules, 2–3 focused skills, exemplars and checks the agent can't skip.
  3. **Generate**: spec and tests first; a reviewer model stronger than the implementer.
  4. **Verify**: mutation score, not coverage; agentic review on 50–80% of PRs; SAST backstop.
  5. **Capture**: every escaped defect and incident becomes a new exemplar, rule or eval.
  - "A closed loop: capture feeds back into curate — policy and quality are the same pattern." See [[Encode Lessons in Structure]], [[Code Review Agents]].

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-13-56.jpg]]

### The bottleneck moves (Khatana)

- Slide 11, "As build & test compress, the bottleneck moves" (14:38; sources: McKinsey client experience; 20,574-session agent study; LinearB 2026; Gartner June 2026): traditional PDLC Reqs, Design, Build, Test, Review, Release; in the agentic PDLC build and test shrink, "moving constraints elsewhere" ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). See [[Theory of Constraints]].
  - **Upstream, requirements and design**: "Ambiguous inputs; ~56% of defects originate here. Agents mine tickets & draft the PRD." In speech: connect agents to enterprise context (logs, customer logs, emails) and link it back to what has to be built ([14:38](https://www.youtube.com/watch?v=21tuT-e4NVo&t=878s)).
  - **Downstream, release**: "Review time +441%; AI PRs wait 5.3x. Review by blast radius, not by line." Map enterprise release requirements and plan for them up front.
  - **Sideways, risk, legal, compliance**: "Weekly CAB built for quarterly trains. Turn policy into machine-readable gates." Example: a bank's customer-facing app had rules on colour schemes and whether a colour-blind person can tell buttons apart; traditionally someone walks over to that team. Risk, compliance, governance and design requirements "also have to be encoded into the agents" (15:06–15:37).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-14-38.jpg]]

### Measuring impact (Harrysson)

- Slide 12, "Adoption is near-universal, impact goes unmeasured" (16:22; sources: Stack Overflow 2025; JetBrains 2025; MIT NANDA 2025; Gartner 2025/2026; Faros AI 2026; McKinsey): "84–90% of developers have adopted AI coding tools"; "20% use engineering metrics to measure AI impact"; "40%+ of agentic AI projects may be cancelled by 2027" ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). See [[Factory Metrics]].
- "Measure outcomes, not activity": time to value (idea-to-production lead time), value realized (% of releases hitting their success metric in 90 days), quality and risk ("The guardrail that keeps the rest honest") (slide) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- In speech: "there's no quick quick answer here", a perennial topic in software. Clients mostly measure things that are "not new"; a couple of tech clients use AI to "score the value of what you are building" and spend tokens on what drives most value, "incredibly hard to do" ([17:05](https://www.youtube.com/watch?v=21tuT-e4NVo&t=1025s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- Near-term "cheat code": halve pod size, create twice as many teams, and keep the same mental math ("three teams for eight weeks") while the teams are half the size; "you see a ton of acceleration", though measurement has to get more sophisticated over time ([18:20](https://www.youtube.com/watch?v=21tuT-e4NVo&t=1100s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-17-50.jpg]]

### Wrap-up

- Closing slide: "Redesign the flow. Build quality in. Measure outcomes, not activity. The tooling is settled. The system around the agents is the work." (19:08) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).
- Value comes from "getting 100 different things right" in a coordinated way, not one new tool; where a year of work once gave 20%, McKinsey now sees "2x 3x and and beyond type improvements on on many metrics in a relatively short amount of time" ([19:33](https://www.youtube.com/watch?v=21tuT-e4NVo&t=1173s)) ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]).

![[raw/assets/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp/00-19-08.jpg]]

## Entities

- [[McKinsey]]: the speakers' firm and its software engineering transformation practice.
- Speakers: Martin Harrysson (intro, measurement, wrap-up; "20 plus years" in the space), Prakhar Dixit (four shifts, skills) and Shilpa Khatana (quality, bottleneck). Inference: the split comes from the caption speaker-change markers and the speaker insets on the frames; the skills section (10:24) follows "maybe Shilpa you want to take that" without a speaker-change marker, and the woman speaking on the frames begins at 11:35. No person pages: the talk is their only source in the wiki.
- Passing mentions (slide citations): GitClear, Veracode, CMU, [[2026-12-06 Faros AI Engineering Report 2026|Faros AI]], LinearB, Gartner, Stack Overflow, JetBrains, MIT NANDA, SkillsBench, Snyk ToxicSkills, agentskills.io, the MCP registry, Anthropic (Claude Code best practices).

## Concepts

[[Software Factory]], [[Factory Metrics]], [[Theory of Constraints]], [[Agent Skills]], [[Product Engineer]], [[Human-in-the-Loop]], [[Progressive Autonomy]], [[Code Review Agents]], [[AI Slop]], [[Deterministic Agent Guardrails]], [[Encode Lessons in Structure]], [[Spec-Driven Development]], [[Context Engineering]], [[Token Efficiency]], [[Frontier Development]].

## Notable Quotes

- "Redesign the flow — don't overlay agents on it." (slide, 04:04)
- "You don't want that to be the average of your code base. You really want to curate golden examples" (12:42)
- "Curation beats volume — govern the catalogue, don't grow it." (slide, 10:24)
- "The tooling is settled. The system around the agents is the work." (slide, 19:08)

## Transcript Corrections

- 00:22, 00:47 "Agentech" → "agentic" (slides "agentic PDLC"; context)
- 00:47 "Martin Harrison" → "Martin Harrysson" (description, title)
- 01:55 "agent decoding" → "agentic coding" (context)
- 09:53 "your agent APDLC" → "your agentic PDLC" (slides; context). Inference.
- 09:53 "AI finops" → "AI FinOps" (context)
- 09:11 "at AI itself is the trust layer" → "at AI [Engineer] itself" (context: the conference). Inference.

## Open Questions

- The 2x claim: McKinsey says the top 20 to 25% of a few hundred surveyed companies see "2x end-to-end improvements", and "2x 3x and beyond" on many metrics ([[raw/software-factories/ai-engineer/2026-11-08-what-ai-coding-leaders-do-differently-martin-harrysson-shilp]]). [[DX]]'s telemetry from 400+ companies says "nobody hit 2x" on PR throughput, with top performers "in the 70% range" ([[2026-09-30 The State of AI in Software Development]]); Factory's slide puts the top adopter quartile at +108.5% ([[2026-09-27 What It Actually Takes to Build a Software Factory]]). McKinsey's is a survey with no named metric; DX's is system data on one metric. Recorded on [[Factory Metrics]].
- Adoption share: the slide says 84 to 90% of developers have adopted AI coding tools (Stack Overflow, JetBrains 2025), while Faros finds 60% use at least one AI tool weekly ([[2026-12-06 Faros AI Engineering Report 2026]]). "Adopted" and "weekly use" differ.
- LinearB's wait multiple: "AI PRs wait 5.3x" (slide, LinearB 2026) against "agent PRs wait 4.6x longer for a reviewer" (LinearB, 8M PRs, on Voss's slide) ([[2026-10-24 AI Writes the Code So What's Left for Engineers]]). Possibly different editions or definitions.
- GitClear's refactoring numbers: "refactoring fell 21% → 3.8%" and "+81% duplicated code blocks" (GitClear 2026, 623M changes) against the workbook's GitClear figures, refactoring 25% to under 10% and copy/paste 8.3% to 12.3% (211M lines, 2020 to 2024) ([[2026-10-13 Modern AI Engineering Workbook]]). Different editions; both kept.
- "Dozens loaded into a single agent; 2–3 actually help" cites SkillsBench 2026; the wiki's SkillsBench 1.1 figure is curated skills raising resolution from 33.9% to 50.5% ([[2026-07-14 Don't Ship Skills Without Evals]]). The slide does not say how "2–3 actually help" was measured.
- "~56% of defects originate" in requirements cites a "20,574-session agent study" that is not named.
- "Pods of 2–4 … at equal quality" and "2x capacity at flat headcount within 18–24 months" are slide claims with no source line beyond McKinsey; the talk gives no quality measure.
- "The tooling is settled" sits against sources that find tooling still matters for cost and frontier tasks ([[2026-10-19 Is the Agent Harness Dead]]).
