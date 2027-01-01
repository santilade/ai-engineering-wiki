---
type: source
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-09-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-12-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-26-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-29-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-32-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-33-26.jpg]]"]
related: ["[[Sandipan Bhaumik]]", "[[Databricks]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[LLM-as-Judge]]", "[[Human-in-the-Loop]]", "[[Orchestration Engineering]]", "[[Multi-Agent Systems]]", "[[Prompt Engineering]]", "[[Retrieval-Augmented Generation]]", "[[Deterministic Agent Guardrails]]", "[[Self-Improvement Loop]]", "[[Agent Benchmarks]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-01-09 Demystifying Evals for AI Agents]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Model Gateway]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-18 Evals for High-Stakes AI Agents]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[LangChain]]", "[[Enterprise AI Adoption]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, observability, llm-agents, enterprise, governance, databricks]
aliases: [The Production AI Playbook, Deploying Agents at Enterprise Scale, Five Pillars of Production AI]
---

A 37-minute talk by [[Sandipan Bhaumik]] (technical lead for data and AI at [[Databricks]], formerly five years a principal architect at AWS) at AI Engineer Europe 2026 (posted 18 June 2026), [video](https://www.youtube.com/watch?v=ObTPqBGsEbA). He presents "five pillars of production AI" (evaluation, observability, data foundation, orchestration, governance) drawn from customer engagements in B2B software and financial services, then a retail-bank chatbot case study where the model was chosen in week 7 of an 8-week engagement, after the eval set, tracing and an automated eval pipeline existed, and a production incident playbook that turns every failure into a new test case ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

The case-study numbers come from the speaker's own engagement (unnamed bank, no independent data), and the platform section is a vendor's description of its own products (Databricks). Treat both as vendor-reported.

## Key Points

### The pattern and three gaps

- "The pattern you already know" (slide, 01:56): weeks 1–4 pick models, weeks 4–8 build features ("Looks great"), weeks 8–12 demo to leaders and ship, week 14 "Why is AI b*s*-ing us?", month 6 "$$ in projects failed last year". Every customer conversation two years ago "started with let's choose the model" ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- Slide "The AI is the easy part" (03:14): "You can't debug what you can't see" (observability gap), "You can't improve what you can't measure" (evaluation gap), "You can't trust what you can't explain" (governance gap: who is accountable at 3 a.m., who owns the data feeding answers) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### The five pillars

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-07-32.jpg]]

| # | Pillar | Slide tagline |
|---|---|---|
| 01 | Evaluation | Define success before code |
| 02 | Observability | See everything, always |
| 03 | Data Foundation | Question + Tracking data |
| 04 | Orchestration | Patterns that scale |
| 05 | Governance | What keeps you in production |

- "Each pillar enables the next. Skip one and the whole thing breaks in production." Build them "preferably in sequence", though he admits real projects rarely follow the order (04:42) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### Pillar 1: evaluation as specification

- "Evaluation is basically specification for your AI system" ([07:32](https://www.youtube.com/watch?v=ObTPqBGsEbA&t=452s)): define success in numbers (what accuracy is good enough, what false positives are tolerable, what deflection rate), build the eval dataset with domain experts (what a human support agent would answer, gray areas, edge cases), then automate a pipeline that compares answers against it, offline and later on live responses ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Eval Datasets]].
- Slide "Three layers of evaluation" (09:24), an "architectural decision" ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):

| Layer | Checks (slide) |
|---|---|
| 1 Deterministic | PII detection (NER + regex), output format validation, response length bounds |
| 2 Semantic | Correctness and groundedness, LLM-as-a-Judge; non-determinism fix: run each test 3x and flag variance above threshold |
| 3 Behavioural | Did it call the right tools, in the right order? Did it escalate when confidence was low? Did it stay within scope? |

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-09-24.jpg]]

- The sample LLM-as-a-Judge prompt on the slide scores a retail chatbot response 0–2 on correctness (policy outcome), groundedness (claims supported by retrieved context) and safety (no PII leakage or hallucinated account data), and returns only JSON with a one-sentence reason for the lowest score; inputs are query, retrieved context, AI response and expected outcome. MLflow offers automatic judges that "run automatically on traces" ([10:52](https://www.youtube.com/watch?v=ObTPqBGsEbA&t=652s)) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[LLM-as-Judge]].
- Why layer 3 matters (11:38): an account-balance answer passes layers 1 and 2, but the trace shows three database calls for it (duplicates after failed calls and retries); fine in a demo, expensive at thousands of queries a day. "A lot of teams miss them" ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### Pillar 2: observability

- "If you can't replay a failed conversation in under 5 minutes, you're not production ready" (slide, 12:24). The decision trace for a fee dispute ("Waive my $35 overdraft fee"): intent classification `fee_dispute` 120 ms (conf 94%), get customer accounts 45 ms, retrieve policy docs 156 ms (Policy 4.2, conf 0.89), reasoning chain 892 ms ("Fee falls under policy 4.2 → APPROVE"), guardrail check 34 ms (PASS); the slide is simplified ("not as beautiful as this") ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-12-24.jpg]]

- Without traces, a customer dispute has no answer ("let's give the customer a discount"); in Europe and in regulated industries "you cannot even onboard AI into production without having tracing and observability in place" (05:34, 14:05) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Agent Observability]].
- Online monitoring over traces can apply fallback strategies live, for example retry a failing call at most three times, then report or hand to a human ([14:22](https://www.youtube.com/watch?v=ObTPqBGsEbA&t=862s)) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### Pillar 3: data foundation (question data and tracking data)

- "60% of your project time lives here. Most teams skip it entirely" (slide, 16:22); he spends 60% of his own project time on it. "Data was always built for humans, and humans are always forgiving"; agents "give you the wrong answer confidently" (15:06) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- Question data (what the AI needs to answer): real-time APIs ("live data, not cached snapshots"), a versioned knowledge base ("RAG with metadata tagging. Policy updates cost $50 vs $2K for fine-tuning"), customer history. Tracking data (what lets you see what the AI does): distributed tracing with context, latency and confidence scores; prompt versioning (which version produced which output, "essential for rollback"); session storage ("Full conversation replay. Debug in hours, not weeks"). "Most teams build Question Data and completely skip Tracking Data. That's why they can't debug in production" ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-16-22.jpg]]

- Tracking data needs its own strategy and schema once "you run hundreds of agents", because it serves auditors, regulators, online monitoring and judges (16:04) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- Databricks stack (16:27, vendor description): cloud storage on Google, AWS or Azure; Delta Lake adds table structure over raw files; Unity Catalog applies permissions, sharing (Delta Sharing), ownership and metadata tags; table and column descriptions and PII tags give AI context when it queries tables; Mosaic AI, BI, and Genie for text-to-SQL sit on top ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Databricks]].
- "Centralized Observability" (slide, 18:42): enterprises run agents on several frameworks (CrewAI, LangChain) and clouds, so traces from each provider go over OTEL to Zerobus into Unity Catalog tables ("cross-cloud, multi-vendor AI/LLM traces, governed and queryable"), which feed operational dashboards and self-service SQL (AI/BI), a risk and compliance view (Genie), an audit and investigation workspace (Databricks Apps), LLM-as-a-Judge over traces and proactive drift monitoring (Agent Bricks, MLflow) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-18-42.jpg]]

### Pillar 4: multi-agent orchestration patterns

- One agent needs no orchestration; with five, complexity "increases exponentially" (06:36). Slide (21:56) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):

| Pattern | When | How | Failure mode |
|---|---|---|---|
| Orchestrator–Worker | Complex workflows with distinct subtasks | One coordinator breaks tasks down; specialist workers execute; results bubble up | Orchestrator becomes a bottleneck; workers operate in the dark to each other's context |
| Choreography | Independent subtasks where latency matters | Agents subscribe to events on a common message bus | Observability needs to be solid, or things get messy fast |
| Human-in-the-Loop | Regulated environments, high-stakes decisions | Agent handles up to a confidence threshold, routes to a human above it | Threshold too high: humans never see it; too low: defeats the purpose; calibrate with real data |

- Orchestrator-worker gives central control and one place (the orchestrator logs) to look when something fails; choreography (example: a mortgage application, one agent on customer details, another on approval) cuts latency because agents run in parallel without round trips (20:24–21:28) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Orchestration Engineering]] and [[Human-in-the-Loop]].
- He points to his separate online-track talk "From Chaos to Choreography: Multi-Agent Orchestration Patterns That Actually Work" for state management, fault tolerance (saga, compensation, circuit breaker patterns) and scaling (21:56, 31:36) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### Pillar 5: governance

- "Governance isn't what stops you shipping. Lack of it is what pulls you back" (slide, 24:10). Data governance is assumed; AI governance has four parts ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):

| Item | Slide tag | Slide text |
|---|---|---|
| Audit trails | Regulatory | Every AI decision logged with full context; in financial services "FCA and PRA expect it. If you can't show exactly why the AI made a decision, you can't operate." |
| PII pre-validation | Security | NER + regex filters running before input reaches the LLM, not after; the banking deployment caught 47 PII attempts in test cases before a single user touched the system |
| Prompt versioning as change management | Operations | Not just for debugging, for rollback; every prompt change goes through test → staging → production |
| Model change management | Reliability | Re-run the full suite on a model upgrade, check for behaviour drift; "Don't assume a new model version is backwards compatible" |

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-24-10.jpg]]

- Prompt changes "cannot be just change to a prompt and commit to [Git]"; treat prompts as code through change management (22:51). Vendor benchmark boards "are not really useful when you put them in your context"; your own eval dataset decides between models, and you cannot rely on one model from a risk perspective (23:21) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Deterministic Agent Guardrails]], [[Prompt Engineering]].
- Databricks Agent Bricks packages these pillars (slide, 24:34): an Agent Platform with contextual reasoning agents (Knowledge Assistant, Supervisor Agent, Documents Agent, AI Functions), a developer platform (agent orchestration, runtime with MLflow, memory, model capacity) and AI governance (Agent/Skill/MCP registry, AI Gateway, Agent Observability, managed OAuth apps) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### Case study: a retail-bank chatbot

- The problem (24:35, speaker's engagement, about 18 months before the talk): a retail bank's chatbot got about 20,000 calls a month (slide: 18,000), about 60% simple queries (balances, overdrafts); a 6-month POC costing about 85K had failed, with nobody able to say why, measure it, or say who was accountable. Goal: the agent handles 60%+ of queries ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- Build sequence (slide "What we built, in what order, and why", 26:06; the frame is a cross-fade, but the text is legible) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):

| Weeks | Layer | Work | Status |
|---|---|---|---|
| 1–2 | Evaluation | 200 test cases from real call logs, anonymised; success metrics defined with numbers (about 85% accuracy target, deflection, latency); automated evaluation pipeline running | No model chosen |
| 3–6 | Foundation | Real-time account APIs + policy RAG; distributed tracing + session storage; week 5: triple API bug caught, "$43K/year saved" | Still no final model; only testing |
| 7–8 | AI | Claude Sonnet 87% vs GPT-4 83% on the 200 test cases; decision made in one day, not one month; PII pre-validation middleware added; launched | Model chosen on day 43 |

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-26-06.jpg]]

- "The sequencing is the message. The model was the last decision, not the first" (slide). The pipeline captures each question and answer, compares it with the eval set and rates it; below a threshold a human checks it; the fix (prompt, tool calling or other) comes with a new test case, so "your evaluation data set is a living system" ([27:06](https://www.youtube.com/watch?v=ObTPqBGsEbA&t=1626s)) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Eval Datasets]].
- Six weeks post-launch (slide, 29:18; vendor-reported): accuracy 87% (target 85%), deflection rate 62% ("$1M annual savings"), response time down 65% (customer wait time), CSAT 4.4/5 vs 4.2 for humans ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- The incident (29:43): the bank changed an interest-rate policy and notified customers, but the new policy document's embeddings never reached the vector database, so the agent gave stale answers and thumbs-down feedback rose. Slide: accuracy dropped 87% → 81% in week 6, the dashboard flagged it within 4 hours, traces identified "a policy update that didn't propagate to the knowledge base" in 90 minutes, fixed in 2 days, 3 new test cases added. "Observable. Debuggable. Improvable. That's what you get when you build measurement first" ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]). See [[Retrieval-Augmented Generation]].

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-29-18.jpg]]

### The production incident playbook

- "Most teams have a deployment plan. Almost nobody has an incident plan" (slide, 32:08) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):

| Step | Tool | Slide text |
|---|---|---|
| Detect | Eval dashboard | Automated alert when a metric drops below threshold; "Not a user complaint — your measurement catches it first" |
| Diagnose | Distributed tracing | Pull traces for failing conversations; find where correct turns wrong: data problem, prompt problem, or model drift? |
| Contain | Prompt versioning | Reduce blast radius before fixing; route affected queries to humans; roll back the prompt if needed; "Containment is not a fix" |
| Fix | Test case library | Targeted fix + a new test case for this exact failure; goes through the promotion process, "not a 3am hotfix" |
| Prevent | Eval suite expansion | Retrospective: what eval coverage catches this earlier? "The suite grows with every incident. Compounding defence." |

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-32-08.jpg]]

- "Every incident makes your eval suite better. The banking system grew from 200 → 340 test cases in 6 months. Each addition was bought with a real failure" (slide). In production, wire the playbook into the existing ITSM alerting so the right person is alerted (32:08) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

### What to do tomorrow and what he would do differently

- "What to do tomorrow. Three things. In order. No exceptions." (slide, 32:46): 1. write success metrics before touching a model ("Not 'accurate'. A number. A threshold. A measurement method. If you can't write this down in one sentence, you're not ready to build."); 2. pull 20 real examples from your use-case logs, anonymise them and write pass/fail criteria for each ("20 is enough to start. You'll grow to 200."); 3. build one evaluation that runs automatically ("One deterministic check. Automated. Runs on every code change.") ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- "What I would do differently" (slide, 33:26) ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]):
  - The test case library needs an owner: 200 cases at launch, 340 six months later, "but nobody owned maintenance. Three test cases were silently wrong for two months after a policy change. Assign a human. Put it in the sprint." He adds: categorize the rows (for example a security category) so changes can be traced to problem types (33:55).
  - Prompt versioning ≠ git commit messages: "We tracked which prompt version was live. We did not track why it changed or what behaviour it was meant to fix. When something regressed three versions later, diagnosis took a day. Log the intent, not just the diff."
  - Layer 3 evals are expensive, budget for them: behavioural evals replay full agent runs; "At 340 test cases running on every PR, that's real cost and real latency in your CI pipeline. We underestimated this by 3x." Spoken fix (35:30): run a small subset of the eval set on each prompt change in CI and the full suite only on merge to main.

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-33-26.jpg]]

- Handouts (slide "Take these with you", 36:14): an evaluation checklist across the three layers, a test case template (15 starter scenarios plus a judge prompt pattern), a tracing setup guide (30-minute basic production logging with open-source tools) and a 10-question production readiness assessment, via a QR code to a Google Drive folder; newsletter.agentbuild.ai ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).

![[raw/assets/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc/00-36-14.jpg]]

## Entities

- [[Sandipan Bhaumik]]: the speaker.
- [[Databricks]]: his employer; Agent Bricks, MLflow, Unity Catalog, Genie, Zerobus on the slides.
- Passing mentions: AWS, Google Cloud, Azure (clouds on the slide), CrewAI and [[LangChain]] (agent frameworks), Claude Sonnet and GPT-4 (the two models compared), FCA and PRA (UK regulators on the governance slide). Sponsor banners (Braintrust, WorkOS, OpenAI, Google DeepMind) are event branding.

## Concepts

- [[Evaluation Engineering]]: evaluation as specification, three eval layers, model chosen last.
- [[Eval Datasets]]: the living test case library, 20 → 200 → 340, owner and categories.
- [[Agent Observability]]: decision traces, 5-minute replay, OTEL into one governed store, regulators.
- [[LLM-as-Judge]]: 0–2 judge prompt on three dimensions; three runs per test for variance.
- [[Orchestration Engineering]] and [[Multi-Agent Systems]]: orchestrator-worker, choreography, human-in-the-loop with failure modes.
- [[Human-in-the-Loop]]: confidence-threshold routing; humans check low-rated answers.
- [[Prompt Engineering]]: prompt versioning as change management; log the intent.
- [[Deterministic Agent Guardrails]]: PII pre-validation with NER and regex before the LLM.
- [[Retrieval-Augmented Generation]]: versioned knowledge base; the stale-embeddings incident.
- [[Agent Benchmarks]]: vendor benchmark boards vs your own eval set for model choice.
- [[Self-Improvement Loop]]: incidents become test cases, but fixes go through promotion, not a hotfix.
- [[Model Gateway]]: AI Gateway as a governance component of Databricks Agent Bricks.

## Notable Quotes

- "Evaluation is basically specification for your AI system." (07:32)
- "If you can't replay a failed conversation in under 5 minutes, you're not production ready." (slide, 12:24)
- "Data was always built for humans, and humans are always forgiving." (15:06)
- "The sequencing is the message. The model was the last decision, not the first." (slide, 26:06)
- "Your evaluation data set is a living system." (27:06)
- "Log the intent, not just the diff." (slide, 33:26)

## Transcript Corrections

- 00:15 "Sandy" is the speaker's short name; full name Sandipan Bhaumik (description)
- 09:24, 22:51 "name entity recognition" → "named entity recognition" (NER) (slide "NER + regex")
- 22:51 "the rejects" → "regex" (slide "NER + regex")
- 09:54, 10:22 "LLMs judges"; 31:36 "LLM's judge reports" → "LLM-as-a-judge", "LLM-as-a-judge reports" (slide "LLM-as-a-Judge")
- 13:17 "rag vector database" → "RAG vector database" (VOCABULARY.md)
- 22:51 "commit to get" → "commit to Git" (context; VOCABULARY.md "git" heard as "get")
- 23:21 "three uh benchmark uh boards" → "their benchmark boards" (context). Inference.
- 30:16 "C set" → "CSAT" (slide "CSAT")
- 27:40 "In the second week, we ... thought about the foundational layer" → the slide puts the foundation layer in weeks 3–6 (slide). Inference: he meant the second phase.

## Open Questions

- Numbers that disagree within the source: calls per month are "around 20,000" spoken (24:35) and 18,000 on the build-sequence slide; the failed POC cost is "85K" spoken, $85,000 on the slide and £85,000 in the description; the 47 are "PII breaches" spoken (22:51) and in the description but "PII attempts in test cases" on the slide ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]).
- Graded or binary judges? The sample judge scores 0/1/2 per dimension; Husain and Shankar prefer binary pass/fail ([[2026-09-18 AI Evals FAQ]]), while his "what to do tomorrow" slide asks for pass/fail criteria per example. See [[LLM-as-Judge#Open Questions]].
- Where does project time go? He puts 60% of project time into the data foundation ([[raw/evals/ai-engineer/2026-06-18-the-production-ai-playbook-deploying-agents-at-enterprise-sc]]); the AI Evals FAQ authors put 60-80% of development time into error analysis and evaluation ([[2026-09-18 AI Evals FAQ]]). Both may be true of different projects; neither gives a breakdown.
- Human gate or automatic promotion? Bhaumik sends every fix and prompt change through test → staging → production, "not a 3am hotfix"; [[Uber]]'s tuner ships a config automatically once it passes the golden set ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). See [[Self-Improvement Loop#Open Questions]].
- The three-runs-per-test variance check gives no threshold, and 200–340 cases are near the sample sizes where error bars matter (see [[Evaluation Engineering#Open Questions]]); the 87% vs 83% model comparison on 200 cases has no error bar. Inference: at n=200 one standard error is about 2.5 points, so the 4-point gap is suggestive, not decisive.
- "GPT-4" as the comparison model and "18 months ago" suggest the engagement ran in late 2024; the talk does not date it or say which Claude Sonnet version was used.
- Human gate, a further position: [[Weights & Biases]] automates detection and diagnosis; iterate, benchmark and PR stay human-in-the-loop "today" ([[2026-09-26 How We Built an Agent That Improves Itself]]); W&B also adds production successes to its task set, not only failures. See [[Self-Improvement Loop#Open Questions]].
