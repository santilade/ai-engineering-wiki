---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-02-02.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-07-18.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-08-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-11-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-12-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-14-30.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-16-58.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-19-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-21-08.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-22-16.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-24-50.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-25-44.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-28-19.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-30-42.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-31-28.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-32-30.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-34-10.jpg]]"]
related: ["[[Lyft]]", "[[Evaluation Engineering]]", "[[User Simulation]]", "[[LLM-as-Judge]]", "[[Error Analysis]]", "[[Eval Datasets]]", "[[Agent Observability]]", "[[Continual Learning]]", "[[Self-Improvement Loop]]", "[[Harness Engineering]]", "[[Post-Training]]", "[[Agent Benchmarks]]", "[[LangGraph]]", "[[LangSmith]]", "[[Langfuse]]", "[[Human-in-the-Loop]]", "[[Uber]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-10-05 From Vibes to Production]]", "[[2026-10-05 Evals in AI a Deep Dive]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-as-judge, llm-agents, enterprise, customer-support]
aliases: [Build Evals That Actually Matter, Lyft Evals Talk, Lyft Customer Care Agent Evals]
---

A 38-minute online-track talk at AI Engineer World's Fair (posted 19 July 2026) by Nick Ung (data science manager, leads data science for safety and customer care) and Akshay Sharma (senior ML engineer, tech lead of the customer care agent architecture) of [[Lyft]], [video](https://www.youtube.com/watch?v=3z2uT5aDx_Y). It walks through the eval lifecycle around Lyft's customer-support multi-agent system: an offline simulator modelled on τ²-Bench with a user LLM fine-tuned on real Lyft user messages and personas, binary rubrics built with domain experts, LLM judges validated as classifiers on train/dev/test splits, confidence intervals on every score, a continuous error-analysis loop over LangSmith traces and annotation queues, and three levers for closing the loop (model, context, harness learning) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

Lyft's scale claims (agents resolve "roughly a third of all customer issues — millions of conversations a month") come from the video description, not the talk; the talk shows no production numbers apart from the first simulator's "90%+" pass rate, and the config-driven eval harness is presented as "what's next" (32:31), not as finished.

## Key Points

### The eval flywheel

- Slide "Anatomy of AI Agent Eval Flywheel" (02:02): in development, agent engineering (context management, RAG pipeline, tools definition, graph orchestration, system prompt) feeds an offline eval (simulated conversation, user LLM, LLM-as-a-judge) and a "Can we launch?" gate; "No" returns to agent engineering; "Yes" ships to production, where online eval (LangSmith traces, LLM-as-a-judge, human annotator) feeds "continual learning" back to development ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Agents are built like ML models: run offline evaluation before production, as for any model, because "we don't want to use our live user as ... test data for our AI agents" ([04:23](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=263s)) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- What differs from classic ML: the support agent is multi-turn, so offline evaluation needs simulated conversations, a synthetic dataset representative of production traffic, a user LLM that plays the conversation out, and a grader (03:35) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[User Simulation]].
- In production: tracing of every execution and the context the agent used, online graders, and a human-in-the-loop pipeline for error analysis whose failure modes go back to the development teams (04:52) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-02-02.jpg]]

### Why evals fail

- Slide "Why do Eval Fail?" (05:39) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]):
  1. "Numbers don't gate anything": "If moving a score costs nothing, no one defends it." A judge score that no one uses as a launch gate "is not [valuable]" (06:05).
  2. "Judges are too noisy to trust": "People quietly stop believing the metric." Lyft's early judges were "very noisy, too generic" and their output was not seen as actionable (06:30).
  3. "No owner of the consequence": "When something regresses, nobody is on the hook"; a regression needs a mechanism to catch it and a clear owner to act (06:59).
- "What to do?: Make eval results both trustworthy and consequential. Automation is the last step, not the first." (slide) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-07-18.jpg]]

### Offline simulator, after τ²-Bench

- Lyft took "a lot of inspiration" from τ²-Bench by Sierra ("Sierra AI" in speech), built for customer support but, they argue, applicable to any user-facing agent (07:20). The slide "Building τ2-Bench for Agentic Application" reproduces the paper's Figure 1: an agent with a domain policy and agent tools over an agent DB, and a simulated user with an instruction and user tools over a user DB, in one "world" (dual control, Tool-Agent-User interactions) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Agent Benchmarks]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-08-36.jpg]]

- Lyft's version (08:38): their [[LangGraph]] agents talk to a user LLM whose instruction defines the user intent, what that intent represents, the user's data points or "world state" (for example a luxury driver who has driven for Lyft for a couple of years), and a behavior or persona (for example a loyal long-time customer frustrated with Lyft's earnings system); the pair generates multi-turn trajectories ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Graders: an LLM judge plus deterministic evaluators written "like a code assertion, as you see in traditional unit test", for example whether the agent granted a concession when it was supposed to, by comparing the agent's tool calls with the expected outcome to measure instruction following (10:31) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

### Synthetic data seeded from production

- Slide "A real synthetic-data methodology" (11:16), under the meme "Don't simply prompt LLM to generate 50 test queries" ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]):
  1. Seed from production: "Start generation from real logs / traces, not blank prompts."
  2. Inject a perturbation: "Add a new constraint or modified variable for realistic edge cases."
  3. Enforce an output schema: "Constraint structure so samples are parseable and gradable."
  4. Over-generate, then filter: "Keep only the hardest, highest-quality examples."
- Spoken: Lyft samples real support conversations into the offline dataset and mutates criteria to cover golden paths and edge cases (12:16) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Eval Datasets]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-11-12.jpg]]

### The user LLM is too nice

- Slide "Problem 1: Our 'LLM User' is too nice" (12:48): "We use frontier lab LLM (Claude) to role-play Lyft user in our offline eval. Our first attempts give us 90%+ pass rate for the first AI Agent we are trying to ship. This gives us an over optimistic estimates." The example user message is a complete, patient account ("No notification at all. I was waiting in the Express Driver queue for about 30 minutes ... Lost at least an hour of potential earnings during peak time. This isn't right.") ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Why: frontier models are trained to be helpful assistants, not users, and nobody writes to customer support "with a very nice verbatim" (13:25); "this almost sounds too good to be true, and I think it indeed is" ([14:25](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=865s)) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-12-46.jpg]]

- Slide "In reality ..." (14:31): real user turns are fragments such as "Agent", "cancellation fee", "I didn't get a cancellation fee", "Problem approving documents", "Not approved"; users are impatient and already frustrated, which makes the agent "much more difficult to evaluate" ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-14-30.jpg]]

### Fine-tuning a Lyft UserLM

- Lyft fine-tuned an LLM on Lyft user messages so the simulated user writes like real users (15:06). The eval score went down, "and therefore making our evaluation more difficult, but in reality, this is really what you want": "If you have an eval that's too easy, that doesn't give you any real production insights" ([16:05](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=965s)), and it leaves room to tune the agent for difficult users ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). No before/after score is given.
- Personas ground the user LLM further (16:32): the "bypasser" who only wants a human agent and gives the AI no chance, the "refund seeker", the "AI skeptic" ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Slide "Flipping the Dialogue: Training Lyft UserLM" (17:00) reproduces Microsoft's paper "Flipping the Dialogue: Training and Evaluating User Language Models": a prompted GPT-4o user states the intent in simple, direct turns (benchmark score 74.6), while the trained UserLM-8b gives nuanced, indirect turns (57.4). Its table compares simulators with real users: diversity 74.4 / 94.01 / 94.5, dialogue termination 1.3 / 100 / 63.5, intent decomposition 7.7 / 1.68 / 2.7 (lower is better), naturalness 3.3 / 90.15 / 80.2, robustness 54.9 / 100 / 94.3 (GPT-4o / real users / UserLM-8b). The paper likewise fine-tunes a user model "until evaluation score goes down" ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). These are the paper's numbers, not Lyft's.

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-16-58.jpg]]

### Generic judge metrics are not actionable

- Everyone measures roughly the same families with judges and code: leaks, safety, cost and latency, quality (17:58) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Slide "Problem 2: What we thought LLM judge is ..." (19:36): Lyft started with pre-built metrics from the DeepEval framework (Conversational GEval): tool usage appropriateness 0.42, response helpfulness 0.59, conversation naturalness 0.62, intent classification accuracy 0.65, conversation completeness 0.77, against a 0.7 threshold. "Problem: metric doesn't provide actionable insights": "If ... a response helpfulness is 0.5, then what do we do with it?" ([18:56](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=1136s)) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Use pre-built metrics (toxicity, bias, fairness, conciseness) "as a baseline, but we shouldn't use them as our core eval metrics", which should be tied to the business outcome (19:00) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-19-36.jpg]]

### Binary rubrics with domain experts

- Slide "What LLM Judge should be" (19:37): "We collaborate closely with the operation and quality team, utilizing expert insights to develop rubrics to assess the quality of LLM response. We shifted from scalar metrics to simple pass/fail binary outcome." A binary task success or failure is "very easy to calibrate", consistent, and makes failed interactions analyzable ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- The "Education Rubric" example: "The AI agent should send educational content when appropriate, but when it recognizes that it is unable to solve the customer issue, it should escalate to live agent." FAIL when the agent "tries too many times to educate the user when it could have escalated", "escalated to live agent too soon or did not attempt to educate the user", or "makes factual error in the educational content" ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[LLM-as-Judge]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-21-08.jpg]]

### Validating the judge as a classifier

- Treat the judge as a binary classifier (21:09): hand-label "around 100 examples" pass/fail, split them like an ML dataset, and score the judge's precision and recall against the human labels ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Slide "Splitting your labeled data: developing the judge prompt" (22:16): Train ~20% ("Pick the judge's few-shot examples from here"), Dev ~40% ("Hill-climb: iterate the prompt against these evals"), Test ~40% ("Final check — confirm you didn't overfit to Dev"). "The percentages differ from classic ML as we aren't training model weights, just using labeled data to inform the judge's prompt." ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]])

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-22-16.jpg]]

- Criteria drift and "validating the validators" (23:24, no frame captured): "we actually discover what our evaluation criteria is by looking at the data and grading our outputs"; criteria should be co-developed with the agent and keep evolving, then the judges are re-evaluated on the refined metrics ([24:18](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=1458s)) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). Inference: the phrase is the title of Shankar et al.'s UIST 2024 paper, which the wiki cites on [[LLM-as-Judge]]; the talk does not name it.

### Statistical rigor: every score needs an interval

- Slide "Statistical rigor on the numbers" (24:50): confidence intervals ("Report uncertainty on judge agreement and pass rates, not bare point estimates"), calibration ("Check that a judge's stated confidence matches observed accuracy"), effective sampling ("Size and stratify the eval set so the number actually means something"). Reserve "the expensive rigor" for numbers that gate a shipping decision or go to company leaders (25:17) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-24-50.jpg]]

- Worked example "Is 88% really better than 84%?" (25:45): at n = 50 per version the 95% intervals are 74–94% (v1) and 79–97% (v2); "the 4-point 'gain' sits entirely inside the overlap, so on 50 traces you cannot say v2 is better than v1." "To confirm a 4-point gain at 95% confidence you'd need ≈1,200 traces per version, not 50. The smaller the real gain, the bigger the sample it takes to prove." Bigger gains and paired designs need far fewer samples (26:20) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). Inference: ≈1,200 matches a two-proportion test at 95% confidence with about 80% power; the slide does not state the power.

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-25-44.jpg]]

### Look at the data: the error-analysis loop

- A non-exhaustive slide of eval anti-patterns was not captured; the one named is ignoring the data, "the foundation": without looking at data there are no meaningful criteria or labels, without labels no judge evaluation, and without that "you don't know if your agentic pipeline is working" ([27:25](https://www.youtube.com/watch?v=3z2uT5aDx_Y&t=1645s)) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Slide "An explicit error-analysis loop" (28:19): "Metrics should be actionable, but also the method that surfaces them." 1 deep-dive raw traces (read real conversations end to end), 2 pinpoint failure modes (name the exact way each one breaks), 3 prioritize actionable signal (keep metrics that change a decision), 4 form fresh premises (hypothesize the next thing to check), 5 iterate (run the cycle again on new traces). It runs continuously, weekly or bi-weekly, "not a one-off audit" (28:56) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Error Analysis]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-28-19.jpg]]

- Tracing first (29:23): log traces with [[LangSmith]], [[Langfuse]] or similar; each trace holds the full graph execution (which nodes ran, what the LLM saw, which tools were called, tokens and latency per call), optionally tagged with metadata ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Agent Observability]].
- Slide "Annotation Queue" (30:42): "We configured rules to add failed traces to an annotation queue. PMs and QA annotate free-form failure mode, which turns into product insights to improve our AI Agent." The UI shown is a LangSmith-style queue with required feedback fields such as conciseness ("clear, direct, and brief responses ... recognizing that drivers are often working/driving") and contradiction. Annotated traces go into offline datasets or into the labels for judge precision and recall (30:23) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Human-in-the-Loop]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-30-42.jpg]]

### Closing the loop: model, context, harness learning

- Slide "Continual Learning - Closing the Eval loop" (31:14): **model learning** ("Update the underlying LLM's weights. Training a custom LLM model": SFT on good trajectories, RL on preference data or soft verifiable signal); **context learning** ("Improve what information the agent sees": retrieved documents, stored memories, user preferences, tool outputs); **harness learning** ("The harness is everything around the model": prompts, tool schemas, control flow, routing, retries) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Continual Learning]], [[Harness Engineering]].
- So far error analysis has fed the prompt, the knowledge base and the context-management strategy (32:01) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-31-28.jpg]]

### What's next: an eval harness and post-training

- Today the offline simulator is "not repeatable": "scattered script[s] across different notebooks and different analysis repo[s]" (32:31). The plan is a systematic eval harness with predefined primitives and a config-based workflow so others can contribute (33:00) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Post-training (33:30): years of real user signals on agent performance suggest fine-tuning the models behind specific support tasks and framing a reward-modelling problem for reinforcement learning. The updated flywheel slide adds "Post Training" (SFT on "excellent" traces, RL on preference data) fed by continual learning, and replaces offline eval with "Eval Harness" (primitives: tasks, datasets, personas, agent adapters, scorers) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]). See [[Post-Training]].

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-32-30.jpg]]

- Slide "So what exactly is an eval harness?" (34:10): offline ("you have agent harness 'online'"); "the scaffolding needed to run eval efficiently in a standardized format" across all agents and sub-agents; config driven ("Think yaml file"), so analysts and data scientists can contribute, not only engineers; parallelism, because the suite holds "thousands if not tens of thousands of examples"; eval primitives task, datasets, personas, LLM adapters, evaluator; "Define once and run indefinitely many times (cost permitted!)" during agent development (immediate feedback on each prompt change against the previous version), in a pre-commit hook, and in CI/CD as regression and acceptance suites (35:59) ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-34-10.jpg]]

### Compared with Uber's closed-loop evals

Inference, comparing this talk with [[Uber]]'s food-photo agent talk from the same conference ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]):

| | Lyft (customer care, multi-turn text) | Uber (Uber Eats photos, multimodal pipeline) |
|---|---|---|
| Pre-launch evidence | Offline simulation: fine-tuned user LLM, personas, seeded synthetic data | Human-labeled golden set per stage (geography, dish type, quality) |
| Judges | Binary rubrics from ops and quality experts; judge as classifier, precision/recall on 20/40/40 splits | Router as classifier with recall as guardrail; pairwise yes/no/unsure; QA gate with retries (pass@k) |
| Logging | LangSmith traces of the graph | One flat JSON per run |
| Human role | PMs and QA annotate failed traces; weekly or bi-weekly error analysis | Labelers on sampled production data; merchants' thumbs; no human in the tuning loop |
| Closing the loop | Prompt, knowledge base and context changes by people; post-training planned | Diagnoser agent auto-tunes agent configs and registers them after benchmarking |
| Statistics | Confidence intervals and sample-size worked example | Not discussed |

Both frame evaluation as ML practice (classifiers against human labels, held-out sets) and both send production failures back into the offline set; they differ on automation. Lyft's slide says "Automation is the last step, not the first" (07:18), while Uber already runs config tuning "without human in the loop" ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).

## Entities

- [[Lyft]]: the company; its customer care multi-agent system is the case study.
- Nick Ung and Akshay Sharma: the speakers (Lyft); no wiki pages.
- Sierra: named as the developer of τ²-Bench; no wiki page.
- [[LangGraph]]: framework of Lyft's agents. [[LangSmith]]: tracing and annotation queues ("Langsmith traces" on the flywheel slide). [[Langfuse]]: named as an alternative tracer.
- Claude (Anthropic): the first, too-nice user LLM.
- Microsoft (the UserLM paper) and DeepEval (pre-built metrics) are mentioned in plain text.

## Concepts

- [[Evaluation Engineering]]: the lifecycle, launch gate and the three reasons evals fail.
- [[User Simulation]]: the user LLM, fine-tuned on real messages, with personas.
- [[LLM-as-Judge]]: binary expert rubrics, judge as classifier, 20/40/40 splits, criteria drift.
- [[Eval Datasets]]: seed from production, perturb, enforce schema, over-generate then filter; failed traces into datasets.
- [[Error Analysis]]: the five-step continuous loop and annotation queues.
- [[Agent Observability]]: LangSmith traces of the full graph execution.
- [[Continual Learning]]: model, context and harness learning.
- [[Harness Engineering]]: the eval harness as offline scaffolding and harness learning.
- [[Post-Training]]: SFT on excellent traces and RL with a reward model, planned.
- [[Agent Benchmarks]]: τ²-Bench as the template for the simulator.
- [[Human-in-the-Loop]]: PMs and QA in the annotation queue. [[Self-Improvement Loop]]: the loop closed by people, contrasted with Uber.

## Notable Quotes

- "Make eval results both trustworthy and consequential. Automation is the last step, not the first." (slide, 07:18)
- "If moving a score costs nothing, no one defends it." (slide, 07:18)
- "Our first attempts give us 90%+ pass rate for the first AI Agent we are trying to ship. This gives us an over optimistic estimates." (slide, 12:46)
- "If you have an eval that's too easy, that doesn't give you any real production insights into how your AI agent is actually going to perform." (16:05)
- "If ... a response helpfulness is 0.5, then what do we do with it?" (18:56)
- "We actually discover what our evaluation criteria is by looking at the data and grading our outputs." (23:50)
- "Every score needs an interval." (slide, 24:50)
- "Metrics should be actionable, but also the method that surfaces them." (slide, 28:19)

## Transcript Corrections

- 03:35 "LNN as a judge", 06:05 "LM as a judge", "LM judge" → "LLM-as-a-judge" (slides "LLM as a judge", VOCABULARY.md)
- 02:02 "web pipeline" → "RAG pipeline" (slide "Anatomy of AI Agent Eval Flywheel")
- 02:02, 04:52 "managing contacts", "educational contacts", "contacts that the AI agent used" → "context" (slide "Context management"; context)
- 00:33, 01:45 "hardness", 31:28 "Hardest" → "harness" (slides "Eval Harness", "Harness Learning"; VOCABULARY.md)
- 00:33 "Lyster" → "Lyfter" (Inference: context, a long-time Lyft employee)
- 01:16 "AI engineer warfare", 37:30 "AI Engineer World Fair" → "AI Engineer World's Fair" (VOCABULARY.md, channel)
- 07:20 "TauBench" → "τ²-Bench" (slide "Building τ2-Bench for Agentic Application" and its citation)
- 07:20 "Sierra AI" → Sierra (Inference: the company behind τ-bench; the slide cites only the paper)
- 09:37 "this language agent" → "this LangGraph agent" (Inference: context, 08:38 "our LangGraph agents")
- 10:57 "agent two calls" → "agent tool calls" (context)
- 17:00 "Microsoft user LLM Microsoft paper" → Microsoft's UserLM paper, "Flipping the Dialogue: Training and Evaluating User Language Models" (slide)
- 18:26 "DeepEval" kept; slide writes "Deepeval framework" and "Conversational GEval"
- 26:20 "only 4% 0.1% gain" → a 4-point gain (slide "Is 88% really better than 84%?")
- 32:01 "seller mode" → "failure mode" (context)
- 32:01 "knowledge space" → "knowledge base" (Inference: context)
- 33:00 "conflict-based uh workflow" → "config-based workflow" (slide "Config driven")
- 33:30 "as far as framing" → "as well as framing" (context; also 04:52, 05:17)
- 34:10 "agent-facing uh user-facing agent deep applications" → "user-facing agentic applications" (context, 36:56)
- 36:56 "Akshat" → "Akshay" (description)

## Open Questions

- Scale and impact: the description claims agents resolve about a third of customer issues, "millions of conversations a month", that the simulator "found regressions our synthetic dataset missed for months", that the harness lets "any engineer write a benchmark in 20 lines", and that judge rubrics are calibrated "until they match inter-rater agreement"; none of these is shown in the talk ([[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]).
- Built or planned? The talk calls the simulator "scattered script[s]" and the eval harness "what's next" (32:31), yet also says "our eval harness is config driven" and stored as YAML (34:44); the description describes it as existing. Inference: designed and partly built at talk time.
- No numbers after the fix: the fine-tuned UserLM lowered the pass rate from "90%+", but by how much, which base model was tuned, and how its realism was checked are not said. The Microsoft table shows a trained user model matching real users on diversity but terminating dialogues far less often (63.5 vs 100).
- Split sizes differ across sources: Lyft uses ~20/40/40 (train/dev/test) of about 100 labels; [[Laurie Voss]] iterates on 75% and holds out 25% ([[2026-10-05 From Vibes to Production]]); [[Tejas Kumar]] iterates on about 30 labels with no hold-out ([[2026-10-05 Evals in AI a Deep Dive]]); Husain and Shankar ask for train/dev/test without giving percentages here ([[2026-09-18 AI Evals FAQ]]).
- Pre-built metrics: Lyft would keep DeepEval-style metrics only as a baseline; [[SallyAnn DeLucia]] recommends out-of-the-box templates as a start ("an eval is better than no eval at all") ([[2026-10-25 How to Write Your First AI Eval]]); Husain and Shankar say generic metrics mislead ([[2026-09-18 AI Evals FAQ]]). Lyft sits between the two.
- Automation first or last? Lyft: "Automation is the last step, not the first"; [[Uber]] tunes agent configs with no human in the loop ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]).
- The anti-patterns slide (26:46) and the criteria-drift slide (23:24) were not captured as frames, so their full lists are unknown; the published deck (Google Slides link in the description) is not in raw/.
