---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/anthropic-demystifying-evals-for-ai-agents]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-06-your-ai-agent-is-hiding-its-mistakes-from-you-ben-holmes-war]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]", "[[raw/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix]]", "[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]", "[[raw/evals/ai-engineer/2026-05-14-ship-real-agents-hands-on-evals-for-agentic-applications-lau]]", "[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-28-19.jpg]]", "[[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]"]
related: ["[[Evaluation Engineering]]", "[[LLM-as-Judge]]", "[[Hamel Husain]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Self-Improvement Loop]]", "[[Retrospective Loop]]", "[[Shreya Shankar]]", "[[Thariq Shihipar]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[Generator-Evaluator Loop]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[Laurie Voss]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[LangSmith]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[Langfuse]]", "[[2026-10-17 How to Know If Your AI Agent Is Any Good]]", "[[Arize Phoenix]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[Phil Hetzel]]", "[[2026-05-14 Ship Real Agents]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[Human Evaluation]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [software-factories, evaluation, evals]
aliases: [Open Coding, Axial Coding, Failure Taxonomy]
---

Error analysis is the practice of reading traces, labeling failures and grouping them into a taxonomy with counts, to decide what to fix and what to evaluate ([[2026-09-18 AI Evals FAQ]]). Hamel Husain and [[Shreya Shankar]] call it the most important eval activity ([[2026-09-18 AI Evals FAQ]]).

## Explanation

- Steps: build a trace dataset; open-code it (free-form notes, focus on the first failure in each trace); axial-code the notes into a failure taxonomy and count each type; iterate until new reviews reveal no new failure modes ([[2026-09-18 AI Evals FAQ]]).
- "Start with error analysis, not infrastructure"; review 20-50 outputs after significant changes ([[2026-09-18 AI Evals FAQ]]).
- Multi-step pipelines: segment errors by stage and use transition failure matrices (last successful state vs first failure) to find hotspots ([[2026-09-18 AI Evals FAQ]]).
- Build automated evaluators only for failures that persist after prompt fixes ([[2026-09-18 AI Evals FAQ]]). Error analysis thus decides which [[LLM-as-Judge]] judges are worth building.

## Examples

- Anthropic: read transcripts before trusting scores ([[2026-01-09 Demystifying Evals for AI Agents]]).
- Anthropic's tool work: read raw tool-eval transcripts; what agents omit matters ([[2025-09-11 Writing Effective Tools for Agents]]).
- [[Thariq Shihipar]]: "the number one ... meta learning for designing an agent loop" is "to read the transcripts over and over again"; design questions such as skill vs API are settled by reading what the agent does ([[2026-01-05 Claude Agent SDK Workshop]]).
- Automated clustering ([[Warp]], Oct 2026): a daily agent receives the failing scorer reports (for example 50 of 200 conversations) with each grader's reason and is told to "find commonalities", then proposes skill or architecture changes ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). See [[Self-Improvement Loop]].
- [[Anthropic]] Applied AI (May 2026): for its evaluator agent, "the primary debugging loop was this, and not necessarily running more experiments": read what the agent did, find where its judgment diverged from yours, tune the prompt; read the whole trace, not a filtered log. Claude passes over many traces serve as a first pass; transcripts piped to files can be grepped or replayed by another agent that updates the prompts ([[2026-05-18 Build Agents That Run for Hours]]).

- Before writing criteria, [[SallyAnn DeLucia]]'s workshop opens one or two traces to take inventory (what users ask, which tools the agent called, what it answered, "was this an answer that you would share?") and asks "What would stop you shipping it?" and "Where in the trace would you look?" ([[2026-10-25 How to Write Your First AI Eval]]). Inference: a light, single-pass version of open coding.
- Read traces before writing evals ([[Laurie Voss]], [[Arize AI]], World's Fair 2026), "the most important practice in this entire workshop": in a 13-trace demo, reading showed 3 runs that tried to write the report to a non-existent disk and returned only "the report is saved", one endless web-search loop, and a confident but unverifiable report on a company with little public data. None would show as a failure without reading ([[2026-10-05 From Vibes to Production]]).
- Open coding in natural language first, no pre-made categories ("vague recommendation", "made up a number", "talked about the wrong ticker"), then axial coding into categories; ask why each failure happened, because the root cause picks the fix (retrieval failure, reasoning error, hallucination, scope violation). Rank by severity times frequency: one bomb-making answer in 100 outranks the most frequent category. His frequency table (looks good 5, possible hallucination 3, reasoning gap 2, unverifiable data 1, missing recommendation 1) used randomly assigned codes, as a format demo ([[2026-10-05 From Vibes to Production]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/00-48-38.jpg]]

- Each criterion of the later judge rubric maps to a failure seen here: "Your error analysis is what tells you what criteria to write" ([[2026-10-05 From Vibes to Production]]). See [[LLM-as-Judge]].
- A coding agent as coder ([[Laurie Voss]], [[Arize Phoenix]], October 2026): with Phoenix's error-analysis skill, Claude Code read 16 traces, did open and axial coding, and annotated each trace with its category, inventing `harness_leakage` for the agent asking for permissions it lacked (12 runs). Voss keeps manual reading "as a sampling technique", since agents "are not always going to find what you expected". His own reading found the 116% case: a report gave 50% buy, 52.6% hold and 13.1% sell by merging two searches, a reasoning error, not a retrieval failure: "the answer was wrong is a symptom. It's not a cause" ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]).

![[raw/assets/evals/ai-engineer/2026-10-17-how-to-know-if-your-ai-agent-is-any-good-evals-with-phoenix/00-48-06.jpg]]


- Agents as the first readers ([[Vivek Trivedy]], [[LangChain]], July 2026): LangChain sends agents to read other agents' traces with questions (bad interactions, behavior after compaction, model counterfactuals), because trace volume is growing faster than people can read; humans review summaries prepared for them, which matters most in legal and medical work ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). LangSmith Engine (vendor product) turns this into an issue list, for example "Agent stuck in retriever tool-call loop, hitting max_iterations" backed by about 20 traces in a week ([[2026-08-12 Improving Agents Is a Data Mining Problem]]).

- Experts comment, an LLM categorizes ([[Doneyli De Jesus]], [[Langfuse]], October 2026): sample 10–20% of production traces (or a filter such as disputes) into an annotation queue; the domain expert gives a couple of scores and "unfiltered, raw commentary" (for example "Citation is not there"), at about 10–30 seconds per trace; "you're not asking the SME to invent categories". An LLM then extracts the recurring failure modes from all comments, and those become the score dimensions (cites expected source, correctness, formal register, language match, must include) measured in every experiment ([[2026-10-18 Evals for High-Stakes AI Agents]]). Inference: open coding by the expert, axial coding by the model.

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-27-36.jpg]]

- Justifications mined by a coding agent ([[Phil Hetzel]], [[Braintrust]], AI Engineer Europe 2026): at the first maturity level a builder or subject matter expert gives each output a thumbs up or down "but more importantly" a written justification; at the next, the justifications go through Cursor, Claude Code or Codex to derive why the thumbs-downs happened, and those failure modes become LLM-judge and code scorers ([[2026-05-27 The Maturity Phases of Running Evals]]). Next on his list: topic modeling at scale over production traces to find failure modes automatically (no method shown) ([[2026-05-27 The Maturity Phases of Running Evals]]).

- A standing loop ([[Lyft]], July 2026): "Metrics should be actionable, but also the method that surfaces them." Five steps: deep-dive raw traces (read real conversations end to end), pinpoint failure modes (name the exact way each one breaks), prioritize actionable signal (keep metrics that change a decision), form fresh premises (hypothesize the next thing to check), iterate on new traces; run weekly or bi-weekly, "not a one-off audit". Ignoring the data is the anti-pattern that breaks the chain: no criteria, no labels, no judge validation ([[2026-07-19 Build Evals That Actually Matter]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-28-19.jpg]]

- Annotation queues as the intake (Lyft): rules route failed production traces to a queue where PMs and QA write free-form failure modes in a UI instead of raw JSON; annotated traces become offline cases and judge labels ([[2026-07-19 Build Evals That Actually Matter]]). See [[Human-in-the-Loop]].
- No separate reading step (Sofia Jakovcevic, [[Arize AI]], October 2026): her regression loop finds known failures by filtering traces on failing eval metrics, and calls the manual investigation of failures "the bottleneck", to be taken over by agents that read traces themselves ([[2026-10-24 Your Agent Fix Just Broke Something Else]]). See [[Self-Improvement Loop]].

## Related Ideas

- [[Evaluation Engineering]]: error analysis is its first step; it is also why Husain and Shankar oppose writing evals before seeing failures.
- [[LLM-as-Judge]]: each judge targets one failure type found by error analysis.
- Criteria drift (Shankar et al.): evaluation criteria change while people grade outputs, which supports grading real traces before fixing criteria ([[2026-11-30 Evaluation Engineering Research]]).
- [[Agent Observability]]: collecting the traces that error analysis reads.
- [[Human Evaluation]]: rating outputs against calibrated quality guidelines; error analysis reads failures to find categories, human evaluation scores outputs against fixed criteria.

## Open Questions

- Humans or agents first? Husain and [[Shreya Shankar|Shankar]] and [[Laurie Voss]] have people read and open-code traces before automating ([[2026-09-18 AI Evals FAQ]]; [[2026-10-05 From Vibes to Production]]); [[Vivek Trivedy]] points agents at traces first and gives humans summaries ([[2026-08-12 Improving Agents Is a Data Mining Problem]]); [[Warp]] has an agent cluster failures only after scorers have graded them ([[2026-11-06 Your AI Agent Is Hiding Its Mistakes From You]]). No source compares the failure types each approach finds.
- A split approach: Langfuse has the domain expert open-code and an LLM do the axial coding ([[2026-10-18 Evals for High-Stakes AI Agents]]), between Husain and Shankar's human coding and Trivedy's agents-first reading. No source checks whether LLM-made categories match what the experts meant.
- Voss moved between the two positions: in May he already says an LLM can run through traces and annotate them through Phoenix APIs while he reads by hand ([[2026-05-14 Ship Real Agents]]), by hand in June ([[2026-10-05 From Vibes to Production]]), a coding agent plus human sampling in October ([[2026-10-17 How to Know If Your AI Agent Is Any Good]]); no source compares the categories a human and an agent find on the same traces.
- A fourth variant: Hetzel's humans write a justification per verdict and a coding agent derives the failure modes from them ([[2026-05-27 The Maturity Phases of Running Evals]]), close to Langfuse's expert comments clustered by an LLM ([[2026-10-18 Evals for High-Stakes AI Agents]]); neither checks the derived categories against the experts' intent.
- Humans or agents first, another Arize voice: Jakovcevic wants agents to investigate failures and propose fixes because a human reading dashboards is "the ultimate bottleneck" ([[2026-10-24 Your Agent Fix Just Broke Something Else]]), while her colleagues Voss and DeLucia have people read traces first ([[2026-10-05 From Vibes to Production]]; [[2026-10-25 How to Write Your First AI Eval]]).
