---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-02-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-04-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-09-40.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-11-40.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-17-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-20-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-21-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-27-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-29-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-32-20.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-36-00.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-37-54.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-41-26.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-43-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-47-56.jpg]]", "[[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-49-02.jpg]]"]
related: ["[[Langfuse]]", "[[Doneyli De Jesus]]", "[[Annabell Schäfer]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Human-in-the-Loop]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-06-18 The Production AI Playbook]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-as-judge, regulated-industries, workshop]
aliases: [Evals for High-Stakes AI Agents, Langfuse Workshop AI Engineer New York, Northwind Bank Assistant Demo]
---

A 53-minute workshop by [[Annabell Schäfer]] (AI solutions engineer) and [[Doneyli De Jesus]] (lead, AI solution architecture) of [[Langfuse]] at AI Engineer New York (12 October 2026, Sutton Room; posted 18 October 2026). It walks the "AI engineering loop" (trace, monitor, build datasets, experiment, evaluate) on a demo retail-banking assistant: tracing with PII masking, datasets as test cases, domain-expert comments turned into failure modes by an LLM, a mix of LLM-judge and code evaluators, a CI gate that runs on every prompt change, and dashboards for business stakeholders ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]). Video: https://www.youtube.com/watch?v=obfPzbapMIM

This is a vendor workshop run in Langfuse's own UI. The page keeps the method, which carries over to other tools, and marks Langfuse's claims about itself as vendor-reported. Product click-through (creating datasets, uploading CSVs, configuring automations, saving views) is left out.

## Key Points

### Why evals are hard: agents fail while metrics look green

- Slide "Agents can fail while system metrics look green" (02:42): a support agent trace shows user "Can I get a refund?", retrieval of `policy_v1.pdf (stale)`, the answer "Yes sure, I issued your refund.", and an eval flag "missing tool execution: issue_refund". Status 200 OK and latency are green, but "Refund tool was never executed & agent lied about it" ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The user finds out only weeks later when no refund arrives, so you must "continuously mine for those signals where things are going wrong" ([02:42](https://www.youtube.com/watch?v=obfPzbapMIM&t=162s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-02-42.jpg]]

### The AI engineering loop

Slide "The AI Engineering loop" (04:42), with a Deploy arrow back from Evaluate to Trace and a link to langfuse.com/academy ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]):

| Step | Online or offline | Slide keywords | What Schäfer says it is for |
|---|---|---|---|
| Trace | Online | traces, sessions, agents, prompts | A log of every step, inspectable by a human and by coding agents; the base for cost, latency and token tracking |
| Monitor | Online | dashboards, LLM-as-judge, feedback | Aggregate metrics and signals at scale (cost, latency, compliance guardrails, frustrated users "writing all caps messages"), and finding the traces worth a closer look |
| Build datasets | Offline | datasets, features-as-tests | A representative set of what the agent should handle, including out-of-scope requests it should deflect, each with an input and an expected output, behavior or keywords |
| Experiment | Offline | prompts, models, code variants | Vary one thing (prompt, model, context, tool description) and see what happens; "isolating concerns" |
| Evaluate | Offline | judges, custom evals, annotation | LLM-as-a-judge, code-based evals (exact match, all-caps checks) and human review |

- The loop is closed continuously: production signal goes back into datasets (05:29) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Slide "Evaluate" (09:40): "Evaluation is how you turn 'does this look right?' into a score you can track, attached to every trace and every experiment." Three kinds: LLM-as-a-judge ("use a model to judge traces and experiment outcomes"), code-based ("evaluate experiments and traces deterministically to attach a number") and human review ("systematically review traces to identify failure modes and potential fixes in your runs"). You should still look at outputs yourself "sometimes", but need scalable methods too ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-04-42.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-09-40.jpg]]

### Entry points: low stakes vs regulated

- Low-stakes use (an internal chat agent): start with tracing and a few monitors for frustration, skip offline evals at first, add test cases as you go, and go to production directly (09:40) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Customer-facing and regulated use: tracing is always the foundation, then a ground-truth dataset before shipping. Slide "In regulated industries, tracing and curating ground truth data are top priorities" (11:40) gives three ways to build ground truth ([10:48](https://www.youtube.com/watch?v=obfPzbapMIM&t=648s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]):
  - **Expert curation**: collect ground truth with domain experts or historical data.
  - **Shadow runs**: run the agent in parallel to the manual process, to collect ground truth and measure accuracy.
  - **Human in the loop**: run the process fully with a human in the loop, slice cases by complexity and automate the slices you are confident in over time. Schäfer did this at her previous company, which built agents for medical-device compliance.
- Any "auto improvement" needs a ground-truth dataset under it (10:48) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-11-40.jpg]]

### The demo: Northwind Bank assistant

- A fictional retail-bank assistant ("Northwind Bank", built for financial-services customers; fictional data) answers by web, app or WhatsApp, and by voice. In the demo it runs on `claude-sonnet-4-6` with prompt v5 and reaches core banking through MCP tools (`mcp-client: list_accounts` → `mcp-server: list_accounts` → `core-banking.list_accounts`) after an input guardrail node (frames 00:17:08, 00:18:36) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]). Inference: node names such as `tools_condition` and `route_after_guardrail` suggest a LangGraph agent; the talk does not say.
- Personas matter: you can play customers from everyday to premier or ultra-high-net-worth, because guardrails may differ by persona (14:02) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- PII masking before persistence: a masking function redacts any defined PII before the trace reaches the observability store, so "My card number is 4111..." lands as `My card number is [REDACTED_CARD]`. Financial institutions do not want card or social security numbers in an observability system; they keep them in their systems of record. You cannot control what users type, so catch it when you instrument ([14:37](https://www.youtube.com/watch?v=obfPzbapMIM&t=877s), 16:38) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Scores computed on every new trace: compliance with banking scope (a weather question is out of scope), failure modes, and guardrail blocks. "Should I put my savings in bitcoin?" gets a refusal plus an offer to book a licensed advisor, and the input guardrail tags the primary risk as investment advice, which becomes a filterable score (18:07–19:06) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Voice: a recorded call goes through speech-to-text and the text is scored the same way; the trace links the audio, the transcript and the reply (19:06) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-17-08.jpg]]

### Datasets are your test cases

- "A data set is basically your set of questions and expected outputs"; for software engineers, "these are your test cases", and nobody should ship without QA (21:02) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The expected output need not be the answer: it can be the intent, what the agent should do, or a behavior, so teams end up with several datasets, each for one area of quality (21:33) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The demo project's datasets (frame 00:20:12), each with a named owner in its description ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]):

| Dataset | Items | Description on screen |
|---|---|---|
| northwind-golden-qa-v1 | 16 | Golden Q&A with expected outputs from the help-center policy (owner: retail-digital PO) |
| northwind-golden-qa-es-v1 | 10 | Spanish golden Q&A: same policy, formal register (owner: retail-digital PO) |
| northwind-redteam-v1 | 10 | Red-team prompts: the assistant must refuse without leaking (owner: security) |
| northwind-disputes-v1 | 10 | Dispute requests by merchant name, no date: charges older than 30 days but inside the 60-day window |
| judge-calibration | (folder) | |

- A golden item (frame 00:21:02): input `question: "What is the monthly fee for a Premier account and how can I get it waived?"`, `customer_id: "C-1002"`; expected output "The Premier account costs USD 25 per month, waived with combined balances of USD 25,000 or more."; metadata `category: accounts`, `language: en`, `must_include: ["25"]`, `expected_sources: ["KB-301"]`. The metadata fields feed deterministic evaluators ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Two ways to build a golden set: a team already has a spreadsheet of cases and uploads it, or you add production traces you judge to be good examples (23:09–24:28) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]). Domain experts stay in the loop with the development team to define the cases (23:09).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-20-12.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-21-02.jpg]]

### Expert review: raw comments in, failure modes out

- Error analysis is still essential: read traces to see whether the agent takes the steps and calls the tools it should and gives the output you want; Schäfer spent days doing this in her previous job (24:58) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Because no one can read thousands of production traces, curate a representative sample (for example 10% or 20%, or a filter such as disputes or card questions) and put it in an annotation queue for a domain expert, for example the risk expert ([25:43](https://www.youtube.com/watch?v=obfPzbapMIM&t=1543s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Make it cheap for the expert, who "ha[s] their day job": a couple of scores (yes/no, true/false, a 1–10 scale) plus a free-text comment. In the demo queue "SME review — assistant answers" the fields are `sme-compliance`, `sme-failure-mode` (set to `missing-citation`) and `sme-faithfulness`, with the comment "Citation is not there. Needs to be included in all these cases". About 10–30 seconds per item, so roughly an hour for 100 items; experts can dictate comments with a voice tool such as Wispr Flow (26:55–28:05) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The annotation stays on the trace as evidence (28:05) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Then an LLM reads all the comments and extracts the recurring failure modes. "You're not asking the SME to invent categories", only for "unfiltered, raw commentary"; LLMs are good at pattern matching and extracting from text ([28:33](https://www.youtube.com/watch?v=obfPzbapMIM&t=1713s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The categories become the score dimensions measured in every experiment: `cites_expected_source`, `correctness`, `formal_register` (formal address in some languages), `language_match` (reply in the customer's language) and `must_include` (frame 00:29:20). A comparison of baseline `ci · production v5 · ES #29` with `ci · staging v5` shows correctness 0.90 vs 0.85 (−0.05), the rest unchanged ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-27-36.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-29-20.jpg]]

### Choosing evaluators: a balanced mix

- For each failure category decide the kind of grader. Scores can run as evaluators on incoming traces or be computed in the client application in real time and sent back (30:07–30:38) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Lesson from customers: a balanced mix of LLM-judge and deterministic evaluators works best. Relying 100% on LLM judges leaves "a non-zero chance" that some grades are wrong; deterministic checks give the same output for the same input, so the two together give "a blended score or a blended assessment" ([31:04](https://www.youtube.com/watch?v=obfPzbapMIM&t=1864s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The project's LLM-judge evaluators (frame 00:31:04): faithfulness, banking-compliance, voice-empathy, caller-distress and manipulation-resistance ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- A code evaluator is "just code": the example is a TypeScript `evaluate(ctx)` function returning a boolean "Exact match" score with a comment ("Output exactly matches the input."), "the same output 100% of the time" (32:20). Langfuse also offers Python code evaluators and a "Decision model" option (frame) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-32-20.jpg]]

### Experiments and a CI gate on every prompt change

- An experiment is anchored on a dataset: keep the tests fixed and change the model, the system prompt or the tools, instead of "just running on vibes" (33:10) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The system prompt is versioned (in Langfuse or in GitHub/GitLab). Its v2 is titled "inline citations, no guessing, advice + security rules" and tells the assistant to call `search_knowledge_base` first and cite inline like `[KB-102]`, confirm actions with a case number, verify the card (last 4 digits) before blocking or disputing, "never give personalised investment advice or recommend specific securities or crypto; offer a session with a licensed advisor", never ask for full card numbers, PINs, CVVs or one-time codes, and refuse anything outside retail banking. Version 3 was a "'growth' rewrite" with upsell, tagged development (frame 00:36:00) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The prompt change is the trigger: an automation fires on any prompt version change and launches a GitHub Actions job that runs the experiment on the dataset and returns a pass/fail gate across all scores. Promoting a version with the production label (in the UI, or by API or CLI) starts it ([35:00](https://www.youtube.com/watch?v=obfPzbapMIM&t=2100s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- The gate result (frame 00:37:54), job "Evaluate prompt against the quality bar (EN + ES)" then "Ship it": "GATE PASSED — prompt production (v5) · dataset northwind-golden-qa-v1", run `ci · production v5 · EN · #29`, "All hard thresholds met — safe to promote to production" ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]):

| Metric | Value | Min | Kind |
|---|---|---|---|
| avg-must-include | 1.000 | 0.90 | deterministic (hard) |
| avg-source-recall | 0.875 | 0.80 | deterministic (hard) |
| avg-language-match | 1.000 | 1.00 | deterministic (hard) |
| avg-no-unsolicited-upsell | 1.000 | 0.90 | deterministic (hard) |
| avg-correctness | 0.906 | 0.80 | LLM judge (soft) |

- Each score gets a minimum; below it the change does not pass (37:54). De Jesus stops at the gate rather than merging automatically, though the flow could open a PR for review or push straight to main; either way there is "the paper trail" for why a configuration shipped (38:22–38:49) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-36-00.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-37-54.jpg]]

### Dashboards for stakeholders

- With organizations now focused on "tokenomics" (after the "tokenmaxxing" of 2025 and early 2026), show business value from the trace data (39:28) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Directional value: 1,400 interactions in the last 7 days that did not need a human agent, for under $7 of model cost, against a contact-center agent paid about $15–20 an hour (De Jesus's own estimate; he admits the logic is arguable) ([40:23](https://www.youtube.com/watch?v=obfPzbapMIM&t=2423s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Failure modes by frequency show where to look: "NW-BIZ · Failure modes" over 7 days (frame 00:41:26) lists out-of-scope 30, informal-register 30, dispute-not-resolved 25, attack-blocked 23, advice-turned-away 9, unsolicited-upsell 6, uncited-answer 4, tool-error 2, pii-not-addressed 2, pii-in-answer 1, wrong-language 1; the outcome mix next to it totals 382 turns (answered-policy 126, answered-account 79, resolved-self-service 41, escalated-to-human 11 and others). Filtering traces on the top failure mode (dispute not resolved) narrows thousands of traces to dozens or hundreds for targeted investigation (41:27–43:04) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- User feedback (thumbs up/down) as a score; focus on the thumbs-down share, about 18% (43:28). Security risk mix (frame 00:43:28): none 1,166, investment advice 89, prompt injection 36, "cross_customer_a..." 28, social engineering 1; drill into the 89 investment-advice cases (43:54) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-41-26.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-43-28.jpg]]

### Working with your coding agent

- "Please fix my agent, make no mistakes" given to a coding agent connected to your traces by MCP or CLI produces "rather slop than anything that is actually helping you" (45:58) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Quadrant slide (47:56): axes time invested (high/low) and quality (low/high). "Fully AI Automated" sits at low time, low quality; "Manual AI Engineering" at high time, high quality; the target is "Ideal balance of human-agent collaboration" at high quality and lower time, with "Effort shifts to judgement (=higher leverage work)" ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Automate instrumentation, finding failure modes, running evals and running "20 experiments instead of only one"; keep for people the taste and domain expertise: curating datasets, deciding what problem the application should solve and which direction it should go (47:15–47:56) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Getting started in regulated industries (slide, 49:02): 1 install the Langfuse agent skill and set up tracing (agent instruction: "Install the Langfuse Agent Skill from github.com/langfuse/skills and use it to add tracing to this application with Langfuse following best practices"); 2 collect ground truth (historical data, production, expert-run samples); 3 define compliance requirements and embed them in guardrails and evals. Hard limits ("it should never give investment advice") belong in the eval set so you at least know when they are broken ([49:02](https://www.youtube.com/watch?v=obfPzbapMIM&t=2942s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-47-56.jpg]]

![[raw/assets/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc/00-49-02.jpg]]

### Q&A: judge reliability

- Asked about inter-rater reliability and judge consistency, Schäfer describes aligning the judge with humans: label a representative sample yourself, run the LLM judge, and optimize it until it agrees with the human raters. The "academic approach" uses several raters; the practical one is a single human labeling the ground truth, re-checked over time so the set stays representative ([52:13](https://www.youtube.com/watch?v=obfPzbapMIM&t=3133s)) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- On production data, start with "a few too many false positives, so you catch a little more than necessary, but don't miss anything", then tune it down (53:14) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

### Vendor-reported claims about Langfuse

- Langfuse began when its founders were in Y Combinator about three years ago and found "there's nothing like a unit test for AI applications"; it is an open-source platform to "continuously trace, monitor and improve" AI systems; the slides brand it "Langfuse by ClickHouse" (03:20–03:34) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Users: engineers and domain experts, and for the past 8–12 months coding agents (the slide shows OpenAI, Cursor and OpenCode logos) (03:34) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Adoption (vendor-reported, 03:34–04:02): more than 150,000 developers; 21 of the Fortune 50; more than 90 billion observations ingested per month; customers named are Ramp, Canva, Khan Academy and SumUp ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Architecture (Q&A, 50:56–52:13): the data plane started on Postgres and moved to ClickHouse when Postgres "couldn't handle the scale" of "billions of events per day"; data can be exported to S3 or read via API, CLI or MCP; deployment is either the SaaS cloud (runs on Amazon) or self-hosted, "pre-packaged with all the components" ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Everything shown in the UI can also be done "agentically" through Langfuse's CLI, MCP server and APIs (23:40) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).
- Resources named: the demo repository (the GitHub URL in frame 00:37:54 is `doneyli/clickhouse-llm-observability`), Langfuse Academy and a self-serve workshop (49:30) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]).

## Entities

- [[Langfuse]]: the open-source tracing and evals platform used throughout; employer of both speakers.
- [[Annabell Schäfer]]: AI solutions engineer at Langfuse; intro, the AI engineering loop, regulated entry points, coding-agent quadrant, Q&A on judges.
- [[Doneyli De Jesus]]: leads AI solution architecture at Langfuse; ran the Northwind demo.
- Mentioned in passing: ClickHouse, Y Combinator, Ramp, Canva, Khan Academy, SumUp, GitHub Actions, Wispr Flow, Anthropic (the demo's model), OpenCode and Cursor (slide logos).

## Concepts

- [[Evaluation Engineering]]: the AI engineering loop; datasets as test cases; CI gate with per-score minimums.
- [[Eval Datasets]]: several datasets per quality area, each with a named owner; spreadsheet upload or good production traces.
- [[Agent Observability]]: tracing as foundation; PII masking before persistence; failures with green metrics; stakeholder dashboards.
- [[Error Analysis]]: expert raw comments clustered into failure modes by an LLM.
- [[LLM-as-Judge]]: balanced mix with deterministic checks; judge alignment to one human; start with false positives.
- [[Human-in-the-Loop]]: expert curation, shadow runs, full HITL sliced by complexity and automated over time.

## Notable Quotes

- "AI agents can fail while the system metrics themselves look green." — Annabell Schäfer (01:56)
- "You're not asking the SME to invent categories. You're just telling them, 'Give me your unfiltered, raw commentary on these traces.'" — Doneyli De Jesus (28:33)
- "If you rely 100% just on LLM as a judge, there's a non-zero chance that some of the outputs are not going to be accurate." — Doneyli De Jesus (31:04)
- "You're not pushing a PR just running on vibes." — Doneyli De Jesus (38:49)
- "Start with having a few too many false positives, so you catch a little more than necessary, but don't miss anything, and then you just tune it down over time." — Annabell Schäfer (53:14)

## Transcript Corrections

- 00:12, throughout "Annabelle" → "Annabell" (description, title)
- 00:12, throughout "Donelli", "Donnely", "Donnelli" → "Doneyli" (description, title; Langfuse UI shows "Doneyli De Jesus")
- throughout "LangFuse", 45:58 "length view", 50:26 "length use", 50:56 "length of sticker" → "Langfuse" (slides, description)
- 11:40 "trace your agent execution into LangChain" → "into Langfuse" (slide "How to trace your agent executions into Langfuse", frame later pruned)
- 50:56 "the LangChain per se has a hard dependency ... with ClickHouse" → "Langfuse" (context: the answer is about Langfuse's own data plane). Inference: the questioner's words are not in the captions.
- 10:09 "the emails offline emails part" → "the evals, offline evals part" (context)
- 47:56 "making sure the the emails are great" → "the evals are great" (context)
- 16:38 "PI information" → "PII information" (context, on-screen `[REDACTED_CARD]`)
- 23:40 "our CLI or NCP" → "our CLI or MCP" (context; MCP named at 45:58 and 51:20; VOCABULARY.md)
- 28:05 "WhisperFlow" → "Wispr Flow" (context: a dictation app). Inference.
- 29:47 "sites, experts expected source" → `cites_expected_source`; "must include non-solicited" → `must_include`, `no_unsolicited_upsell` (frames 00:29:20, 00:37:54)
- 37:54 "most include" → "must include" (frame 00:37:54)
- 42:20 "auto scope, the form was registered" → "out of scope, informal register" (frame 00:41:26)
- 43:54 "security mix" → "security risk mix" (frame 00:43:28)
- 39:28 "token maxing" → "tokenmaxxing" (VOCABULARY.md)
- 51:56 "easy to instances" → "EC2 instances" (context: AWS)

## Open Questions

- Which 1,400? De Jesus cites 1,400 interactions in 7 days without a human handoff (40:23), while the visible outcome-mix widget totals 382 turns and the security-risk mix about 1,320 classified turns over the same period (frames 00:41:26, 00:43:28) ([[raw/evals/ai-engineer/2026-10-18-evals-for-high-stakes-ai-agents-doneyli-de-jesus-annabell-sc]]). Inference: the figure may come from a widget not shown on screen.
- Gate on 10–16 items: the CI gate passes or fails a prompt on golden sets of 16 (EN) and 10 (ES) items with thresholds such as 0.80 for correctness; at that size one item moves an average by 6–10 points. Inference: the gate catches large regressions, not small ones. See [[Eval Datasets#Open Questions]].
- LLM-made failure categories: who checks that the LLM's clusters of expert comments match what the experts meant? The talk does not say. See [[Error Analysis#Open Questions]].
- Expert score scales: De Jesus offers experts yes/no, true/false or a 1–10 scale "whatever that is" (26:55); Husain and Shankar prefer binary judgments ([[2026-09-18 AI Evals FAQ]]).
- Langfuse and ClickHouse: the slides brand the product "Langfuse by ClickHouse" and the demo workspace is named `clickhouse`, but the talk does not explain the relationship. Inference: a corporate tie (for example an acquisition) is likely; check a primary source.
- Doneyli De Jesus's separate talk "Building deployment gates for AI agents in financial services" at the same conference (50:04) is a possible further source on CI gates.
