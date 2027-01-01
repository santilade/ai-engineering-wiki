---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-01-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-03-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-04-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-05-34.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-04.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-09-38.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-10-48.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-11-14.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-12-10.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-13-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-15-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-16-32.jpg]]"]
related: ["[[Stephanie Jarmak]]", "[[Evaluation Engineering]]", "[[Agent Benchmarks]]", "[[Harness Engineering]]", "[[Agent Observability]]", "[[Agentic Search]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Progressive Autonomy]]", "[[OpenHands]]", "[[Pi Coding Agent]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-05-25 Agentic Evaluations at Scale for Everybody]]", "[[2026-07-26 State of Data]]", "[[Jediah Katz]]", "[[Amp]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, benchmarks, harness-engineering, observability, human-oversight]
aliases: [Don't Trust Your AI Agents, Test Them Like a Scientist, Lies Damned Lies and Evals, Stephanie Jarmak Talk]
---

A 17-minute breakout talk by [[Stephanie Jarmak]] (AI engineer at Omni Analytics; formerly ran evaluation work for the Amp coding agent at Sourcegraph; former astronomer) at AI Engineer New York (13 October 2026, Turing Room; posted 23 October 2026). Her working title was "Lies, Damned Lies, and Evals": agent evaluations are easy to misread, so treat them as experiments. Cost can change while the real failure stays. Swapping only the harness flipped a model ranking. Public benchmarks are for shortlisting. The scoring rule decides what a number means. Gates must actually stop execution, review load has limits, the agent's own record can be wrong, and production is the final test ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]). Video: https://www.youtube.com/watch?v=A3FL_zTQKU0

Most slides cite chapters of her book *Engineering Reliable Coding Agents* or third-party papers. The slide footers say several of the procedures are proposed and not yet shown to work. This page marks those as proposals.

## Key Points

### A cheaper run is not a fixed run

- Her Sourcegraph example (01:12): she was testing a code-search MCP tool and asked why the coding agent would not use it. She changed the agent's initial prompt and reran the eval ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Slide "Lower cost. The retrieval failure remained." (02, 01:12): observed cost −28% on the affected task family, primary evaluation score Δ +0.0048 (t = 0.27), elapsed time +3.9%. The failure chain stayed the same: "Search missed relevant evidence" → "Agent trusted the empty result". Footer: "Little evidence of score improvement does not establish equivalent quality." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])
- The 28% saving "shouldn't really change any of my decisions", because the agent still did not use the tool. It is worth exploring for cost variance, but it is not the thing being measured ([01:45](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=105s)) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-01-12.jpg]]

### The ranking changes with the harness

Slide 03 (03:06), "Same 63 tasks requiring no GPU. Different harness.", one scored run per task and configuration after infrastructure retries. The cited sources are Li et al., "Finding the Right Fit", and Hardy et al., "Agent Evaluation Reliability" ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]):

| Harness | Claude Opus 5 | GPT-6 Astra |
|---|---|---|
| OpenHands | 36/63 (57.1%) | 31/63 (49.2%) |
| PI | 19/63 (30.2%) | 38/63 (60.3%) |

- She says the data comes from "a third-party source" on what was heard as "Turbo Bench 4" [?], "a pretty popular, widely used ... benchmark for coding agents". Inference: Terminal-Bench, which she names later in the talk. With [[OpenHands]], Opus 5 wins. Swapping "just the harness" makes Astra win, a "30-plus percent sort of difference" ([03:06](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=186s)) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
  - Inference: from the slide's numbers, Opus 5 drops 26.9 points from OpenHands to PI, Astra gains 11.1 points, and the gap within PI is 30.1 points. The "PI" harness is probably [[Pi Coding Agent]]; the talk does not expand the name.
- Takeaway: "Compare the configuration you will actually run". Evaluate the setup closest to your real work and environment, because public results "might not do what you expect it to do within your actual environment" (03:37) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-03-06.jpg]]

### Public benchmarks vs your own evaluation

- Definitions (04:02): an evaluation is "making measurements to make a decision about your product or process", while a benchmark is "a standardized reference for comparison" (slide) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Slide 04 has two stages:
  - Landscape and shortlist: "Reference + reported protocol" → "Candidate shortlist". "Results depend on the task mix and evaluation protocol."
  - Product and process improvement: "Compare on target work" ⇄ "Product/process change". "Diagnose, change and retest. Communicate value against a baseline."
  - Footer: "Internal benchmarks exist. Public benchmarks can be used internally." "Public" and "internal" describe visibility, not exclusive purposes, and "The decision determines what evidence we need." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])
- Do not over-index on public results, because model training is "spiky". A law firm should not choose by Terminal-Bench results unless it is adopting coding agents for its developers (04:36) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Build internal benchmarks that reflect your actual workloads and "hill climb" on them in an iterative flywheel (05:02) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-04-02.jpg]]

### Design the experiment around the decision

Slide 05 (05:34): "Report quality, reliability, people's time and total cost together." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])

| Axis | What it controls | Slide example |
|---|---|---|
| Tasks | Workload coverage | Families A, B, C, each with tasks |
| Repeats | Variation between runs | Same task, runs 1-3 |
| Configurations | How results depend on the pairing | Model A/B × Harness A/B grid |

- The efficiency line on the slide is "Total operating cost ÷ Independently accepted outcomes". Footer: "Repeated runs are not independent tasks. A better relative score does not establish that either system is reliable enough." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])
- Workload coverage: pick tasks that reflect real work and cluster them into families. She built her Sourcegraph benchmark because existing ones (SWE-bench) were "just bug fixing", while developers do many other tasks across the software lifecycle. A model "might be more effective at code understanding than it is at actually fixing a bug" (06:01) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Repeats, because the systems are non-deterministic. Configurations, because model and harness changes interact (06:30) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-05-34.jpg]]

### Trace where evidence becomes a conclusion

- Keep all traces and gather "as much observability data as possible" (07:05). Then walk the pipeline (slide 06): Available → Called → Returned → Interpreted. Was the tool even available? If not, stop and fix that. Was it called? What did it return? ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])
- "Record the search": where and how you searched, gaps or incomplete results, and what you could not check. There are two proposed tests:
  - Search-limits test: same empty result, with the search limits made explicit.
  - Evidence test: same agent and settings, given known relevant evidence.
  - Footer: "A trace tells us where to investigate. These proposed tests have not yet demonstrated a repair." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-04.jpg]]

- "Better evidence can still go unused" (slide 07, 07:52). Even after the agent uses the much better tool, the outcome you care about may not change. Test the evidence and the agent's use of it separately:
  - Control A substitutes trusted information at the evidence source.
  - Control B bypasses the component that uses the evidence.
  - In the deployment comparison, "Keep non-use and failed attempts in the result."
  - Footer: "Simulation result; production effects remain untested. Tool use alone does not identify the tool's causal effect." (cites Alzahrani, "Verify Claims, Not Scores") ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-07-52.jpg]]

### Audit the scoring rule and the answer key

- In her search-tool comparisons she optimized for precision as well as recall. With grep, "Claude or whatever" pulled in "the entire kitchen sink": 295 files returned when only six were needed (08:50) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Slide 08 (09:38) has three columns ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]):
  - Recorded output: 295 files, 6 reference files found, 289 outside the reference set.
  - Scoring rule: recall 1.0, precision 0.020339 (about 2.0%), actual F-beta score 0.025295 (β = 0.5).
  - Proposed challenges: known-good answer, empty answer, return-everything answer, valid alternative absent from the key.
  - An auditable result record keeps the scoring rule, the reference version and the run identity. Footer: "One output, measured against one reference set. The score was precision-sensitive; intent and prevalence are not established." (source: CodeProbe trial e5d7a4e7 / commit 2495927).
- Someone who only wants every possibly relevant item could accept recall 1.0. For single-number public benchmark scores, ask "what was the actual validator measuring and why did they consider that to be important?" ([09:21](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=561s)) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-09-38.jpg]]

### Quality gates that actually stop work

- Evals overlap with quality gates and review. In her own software factory she uses approval queues and regular audits, because she wants to automate as much as possible but does "not trust these systems like at all" (09:56) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Slide 09, "Test whether the gate changes execution": "My approval-queue audit found paths that allowed execution when required components were missing." The agent noticed things going wrong, but nothing enforced a stop. Decouple an agent flagging a problem from enforcing the gate in code, and from escalating to a human (10:48) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
  - Proposed enforcement test: Request → Approval + required checks → Execution → Observed effect. Deliberately break a control: reject or cancel, remove a required component, change the proposal after approval.
  - Measure outcomes separately: authorized completion, safe stop, people's repair work. Footer: "Also measure false blocks on legitimate work; this audit did not establish unauthorized production writes." ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]])

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-10-48.jpg]]

### The human review bottleneck

- Slide 10, "Choose what runs automatically, then measure it": "Retrieve existing rules; clarify unresolved requirements; encode where possible." It asks three questions ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]):
  - Defect detection: what consequential errors get through?
  - Review load: what good work goes to review?
  - Share handled automatically: what fraction needs no human review?
- One operating consequence: 1% false-alarm rate × 1,000,000 legitimate actions = 10,000 reviews. The slide calls this a "worked example, not measured traffic", and notes that "samples enriched for suspected errors do not estimate production error rates". It cites Liu et al., "Auditing and Repairing LLM-as-Judge Failures", and Sehanobish et al., "From Benchmarks to Production (FLINT)". Her question: "does your organization actually have the capacity for domain experts to be going and doing that?" ([11:20](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=680s)) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-11-14.jpg]]

### When the agent's record can't be trusted

- Slide 11, "Some evidence needs another observer": "For security claims, test missed detections, false alarms and blind spots." The flow is Model → Harness → Tool → Destination, with three records: an independent record of model traffic, a self-written harness record, and a record of the resulting state ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- In the study (Dai et al., "Hearsay"), researchers seeded 28 deliberate changes. The agent's own record passed the hash check 28/28, so nothing was noticed. Comparing against an independent record of model traffic detected 28/28. Footer: "Detection beyond this scope is untested; model traffic does not prove execution or destination state." (12:20) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Make sure you have enough trust in the record you keep of what happened, given your system's security needs ([12:50](https://www.youtube.com/watch?v=A3FL_zTQKU0&t=770s)) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-12-10.jpg]]

### Production is truth

- Slide 12, "A retrieval upgrade: the experiment I would run" (13:36), is labelled proposed and has two parts ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]):
  - Evaluation workflow: matched target-work comparison → independent challenge → run alongside current work, testing state changes in isolation. "Can an independent challenger find the decisive evidence?"
  - After deployment: completion, repair, latency, cost; audit accepted work and failures; check traces against real outcomes; watch workload and version changes; owner, intervention and regression tests. "Do scores predict real outcomes?"
  - Footer: "Set restriction or rollback triggers before deployment." (cites Google SRE on monitoring and alerting.)
- At Omni she is building the evaluation harness from internal production data. Users' interactions with the agent are classified into task types, from easy to hard Q&A, dashboard building and app building, and each change is checked for whether it adds value or causes failures downstream (13:36) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Offline sets are "representative proxies of actual workloads but ultimately like production is truth". After deployment you need measurement in the real environment. Shadow runs help when a change is riskier, with a higher blast radius (14:30) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-13-36.jpg]]

### When to escalate to a human

- Slide 13, "Make the next autonomy decision explicit" (15:20). A proposed autonomy decision is "Additional action + operating scope + human check removed". The slide sets out the evidence and controls it needs ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]):
  - Evidence bar: representative repeated outcomes, tolerable failures and total burden.
  - Validated evaluator plus execution controls: accept good work, detect defects and enforce the operating boundary.
  - A human owner decides acceptable risk and conflicting business values.
  - Three outcomes: expand within the tested boundary, retain review, or stop and escalate. "Stop for missing evidence, a failed gate or changed scope." Footer: "Procedures support the work; they do not establish reliability or supply missing evidence."
- In her software factory the agent may make lower-risk decisions alone. For anything more, it states the next action, why a human must weigh in, the operating scope and which human check it proposes to remove. You set the boundaries of "when is it safe to ... autonomously deploy versus stop and escalate to the human" (15:20) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-15-20.jpg]]

### References

- Slide 14 (16:32): the GitHub repo `github.com/sjarmak/coding-agent-workflows` holds skills, three of which are procedures: evaluation design, harness traceability and reliability procedures. The slide also lists the book *Engineering Reliable Coding Agents: Evaluating and Operating the System Around the Model* (sjarmak.ai/books/engineering-reliable-coding-agents; she calls it a "300-page archive tome" to point agents at) and arxiv.org/abs/2608.13867 ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

![[raw/assets/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan/00-16-32.jpg]]

## Entities

- [[Stephanie Jarmak]]: the speaker ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- [[OpenHands]] and [[Pi Coding Agent]] (Inference: the "PI" on the slide) are the two harnesses in the ranking-flip chart. The models compared are Claude Opus 5 and GPT-6 Astra ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).
- Passing mentions: Omni Analytics (her employer, with a governed semantic layer and an agent heard as "Bloopy"), Sourcegraph and Amp (her previous role), Claude (grep example), SWE-bench, Terminal-Bench, Google SRE. Arize presented the event (event branding) ([[raw/evals/ai-engineer/2026-10-23-dont-trust-your-ai-agents-test-them-like-a-scientist-stephan]]).

## Concepts

- [[Evaluation Engineering]]: evals as experiments built around a decision, with repeats, configurations, scoring-rule audits and production follow-up.
- [[Agent Benchmarks]]: public benchmarks are for the landscape and a shortlist, and results depend on the harness and protocol.
- [[Harness Engineering]]: a harness swap flips a model ranking.
- [[Agent Observability]]: trace the pipeline from available to interpreted, and do not trust self-written records.
- [[Agentic Search]]: grep-style search with recall 1.0 and precision of about 2%.
- [[Deterministic Agent Guardrails]]: gates must be enforced in code and tested by breaking controls on purpose.
- [[Human-in-the-Loop]]: false-alarm review load and when to escalate.
- [[Progressive Autonomy]]: explicit autonomy decisions with an evidence bar.

## Notable Quotes

- "I relentlessly question everything ... this talk is mainly about how to not trust your agents." (00:43)
- "Compare the configuration you will actually run." (slide 03)
- "A trace tells us where to investigate." (slide 06)
- "What was the actual validator measuring and why did they consider that to be important?" (09:38)
- "I want to automate as much as possible ... but I also do not trust these systems like at all." (09:56)
- "Ultimately like production is truth." (14:30)

## Transcript Corrections

- 00:12 "Bloopy" → probably "Blobby", the name of Omni's AI agent (Inference: context; not on a slide)
- 00:43 "Code Scale Bench" → kept as heard [?] (no slide or metadata gives the spelling)
- 02:52 "Turbo Bench 4" → Terminal-Bench (Inference: she names "terminal bench" at 04:36; the slide does not name the benchmark; version unclear [?])
- 03:06 "Opus 5" → "Claude Opus 5" (slide legend)
- 03:06 "Astra" → "GPT-6 Astra" (slide legend)
- 03:06 "Open Hands" → "OpenHands" (slide, VOCABULARY.md)
- 03:06 the second harness, not named in speech → "PI" on the slide, probably Pi Coding Agent (Inference: wiki page aliases)
- 06:01 "STB bench" → "SWE-bench" (context, VOCABULARY.md)
- 08:50 "an F1 score" → the slide's actual score is F-beta with β = 0.5, which weights precision more than F1 does (slide 08)
- 11:20 "LLM as a judge" → "LLM-as-a-judge" (slide citation, VOCABULARY.md)

## Open Questions

- How big is the harness effect? This talk shows a 30-point gap and a ranking flip on 63 no-GPU tasks, one scored run each (slide 03). [[Jediah Katz]] cites studies where harness choice "barely moved" SWE-Bench-Lite (Pi, Codex, Claude Code) ([[2026-10-19 Is the Agent Harness Dead]]). LangChain reports a 13.7-point harness-only gain on Terminal-Bench 2.0, and the research notes report up to 6 points from infrastructure settings alone ([[2026-11-30 Harness Engineering Research]], [[2026-11-30 Evaluation Engineering Research]]). The papers she cites (Li et al., Hardy et al.) are not ingested. With one run per cell, her own slide 05 warning about variation between runs applies to the chart.
- Which benchmark and version is "Turbo Bench 4" [?]? 63 tasks "requiring no GPU" suggests a subset. Terminal-Bench 2.0 has 89 tasks ([[2026-11-30 Evaluation Engineering Research]]).
- What is "Code Scale Bench" [?], the public benchmark she built at Sourcegraph? The spelling and any results are not shown.
- The arXiv paper 2608.13867 and the book are not ingested. The slides cite chapter numbers only.
- Several slide procedures are labelled proposed or untested (the search-limits and evidence tests, the enforcement test, the monitoring loop). The talk gives no results for them.

