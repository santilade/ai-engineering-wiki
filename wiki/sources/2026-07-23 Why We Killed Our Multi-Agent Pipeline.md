---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]"]
related: ["[[Multi-Agent Systems]]", "[[Graph Engineering]]", "[[Ontology Engineering]]", "[[Graph RAG]]", "[[Claude Code]]", "[[Bash Is All You Need]]", "[[Context Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, multi-agent, knowledge-graphs, case-study, retrieval]
---

A 15-minute talk by Subbiah Sethuraman (head of AI engineering) and Abhilash Asokan (director of AI engineering) of ZS Associates at AI Engineer World's Fair 2026 (Graphs track, 2 July 2026; posted 23 July 2026). Their first pharma commercial-analytics system copied an analyst's four steps with one agent per step and an orchestrator; each agent got its fact right but the final advice was incoherent. They rebuilt it by watching [[Claude Code]] work in an empty directory: deterministic signal detection before the agent, one agent that owns the reasoning and spawns sub-agents only for focused lookups, and an expert-built knowledge graph used as a control plane whose edges are hypotheses ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). Video: https://www.youtube.com/watch?v=u6jJcIFDLE4

## Key Points

### V1: one agent per analyst step

- A commercial analyst works in four steps: signal detection (for example a drop in prescriptions), root cause (competitor, payer coverage, rep activity), action, and outlook (01:25–02:21) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]).
- V1 built an agent for each: signal detection, source localization (is a national drop concentrated in a region or a payer?), driver attribution, and synthesis (action plus outlook), connected by an orchestrator agent (02:33–03:20) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-03-20.jpg]]

- The packet it produced: Brand A new prescriptions down 18% in Territory X over four weeks; cause, Payer Y moved Brand A to a worse coverage tier so patients pay more and walk away at the pharmacy counter; action, send more sales reps to doctors; outlook, healthy. The cause was right, the action ignored it, and the outlook followed the wrong action: "there is no single agent which is owning ... the end-to-end picture" (03:26–04:32) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-04-06.jpg]]

### Why it failed: "Not the model. The way we split the work."

- Slide: (1) a language model was deciding the signal, "a question statistics should answer, not a model"; (2) context was lost at every handoff: "Each agent passed on its conclusion, not its reasoning. The clue that explained the drop never reached the agent writing the advice"; (3) no shared understanding of the business: each agent inferred from raw tables how pharma metrics such as TRx relate, and nothing told them what drives prescriptions or in which direction (04:42–05:57) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Context Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-04-42.jpg]]

### The rebuild: derive the architecture by watching a bare agent

- Instead of redesigning topology, skills, tools or handoff schemas, they opened an empty directory, ran Claude Code with only bash and the database, gave it one real KPI decline and watched. Slide: "What the agent touches, we derived from traces. Where the math lives, we decided up front" (06:01–06:54) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Bash Is All You Need]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-06-54.jpg]]

- Fix 1, statistics finds the signal and the agent explains it: left alone, the agent sometimes ran statistics and sometimes barely looked before calling something a signal. Signal detection became a deterministic pipeline (statistical methods, guardrails, thresholds, prioritization) that scans each KPI for anomalies and broken trends and puts signals on a queue; the agent wakes when a signal arrives. "The agent's job is to investigate, not to identify"; slide: "A language model is a reasoning engine, not a statistics engine" (07:01–07:58) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Graph Engineering]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-07-58.jpg]]

- Fix 2, one agent owns the investigation: Claude Code kept writing a function and querying the database, so that became a tool, and the process consolidated into a single analyst agent. Parallelism stayed; distributed judgment went. The main agent spawns sub-agents dynamically for focused investigations (for example rep activity in a region) and gets back results, "not the reasoning or the judgment" (08:05–09:22) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Multi-Agent Systems]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-09-28.jpg]]

### The knowledge graph as a control plane

- Inferring relationships from tables did not scale and produced relationships that did not exist in the data. ZS domain experts mapped the pharma commercial domain as a knowledge graph: geography (national, region, territory, account, HCP), payers and coverage tiers, brands, and KPIs with secondary and tertiary KPIs and which drives which (09:28–10:51) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Ontology Engineering]].
- The graph "is not just something the agent looks up for data. It is a control plane": it dictates which paths the agent may take and which hypotheses it may evaluate. WHERE comes first (localize the decline across region, territory, payer, account combinations), WHY only after WHERE (which KPI drives which). "Every edge is a hypothesis", and the agent does not go outside the graph, which bounds the search. Slide: "The graph didn't just add context. It structured the investigation" (10:56–12:25) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]). See [[Graph RAG]].

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-10-56.jpg]]

- The loop: traverse (the graph proposes the next move), query (pull the real numbers), reason (keep or kill the edge), repeat until the hypotheses run out or a root cause survives; the surviving path in the example is tier down, cost up, abandonment up, NRx down (12:34–13:28) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-12-34.jpg]]

- Result (self-reported): after 50+ turns and "a whole lot of tokens", 20–30 minutes for what an analyst produced in three or four weeks (13:28) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]).

### Takeaways (slide)

- Architecture should be derived, not designed; separate the deterministic from the agentic; give one agent end-to-end ownership of the reasoning (it may still use sub-agents, tools and skills); treat the graph as a control surface, not just a lookup layer (13:44–14:36) ([[raw/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an]]).

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-13-44.jpg]]

![[raw/assets/software-factories/ai-engineer/2026-07-23-why-we-killed-our-multi-agent-pipeline-subbiah-sethuraman-an/00-14-36.jpg]]

## Entities

- [[Claude Code]]. ZS Associates, Subbiah Sethuraman, Abhilash Asokan: no pages (single source).

## Concepts

- [[Multi-Agent Systems]], [[Graph Engineering]], [[Ontology Engineering]], [[Graph RAG]], [[Bash Is All You Need]], [[Context Engineering]].

## Notable Quotes

- "Each agent passed on its conclusion, not its reasoning" (slide, 04:42).
- "The agent's job is to investigate, not to identify" (07:53).
- "The knowledge graph is not just something the agent looks up for data. It is a control plane for the agent" (10:56).

## Transcript Corrections

- 00:12 "I had AI engineering" → "I head AI engineering" (context)
- 02:21 "top farmers" → "top pharmas" (context)
- 06:01 "Sufiyan", 08:05 "Subair" → Subbiah (description; speaker names)
- 06:26, 08:05 "Cloud Code", "cloud code" → Claude Code (VOCABULARY.md; description)
- 08:59 "rapid activity" → "rep activity" (context; Inference)
- 09:57 "the former domain" → "the pharma domain" (context; Inference)
- 11:31 "a pair or an account" → "a payer or an account" (context)
- 05:33, 11:04 "TRX" → TRx (total prescriptions; slide shows NRx) (context)

## Open Questions

- 11:04 "that's our uh contact for how to find the where" [?]: possibly "context" or "contract"; unclear.
- The 20–30 minutes versus three to four weeks comparison is self-reported, with no accuracy evaluation shown.
