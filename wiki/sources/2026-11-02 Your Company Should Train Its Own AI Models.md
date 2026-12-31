---
type: source
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-01-20.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-02-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-03-44.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-04-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-06-10.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-06-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-10-22.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-17-08.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-18-14.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-19-28.jpg]]"]
related: ["[[Will Brown]]", "[[Prime Intellect]]", "[[verifiers]]", "[[prime-rl]]", "[[TypeSafe AI]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[Post-Training]]", "[[Fine-Tuning]]", "[[Open-Weight Models]]", "[[Self-Hosted Inference]]", "[[Continual Learning]]", "[[Data Flywheel]]", "[[Model Routing]]", "[[Evaluation Engineering]]", "[[Human-in-the-Loop]]", "[[Prompt Caching]]", "[[Self-Improvement Loop]]", "[[Bitter Lesson]]", "[[Revolut]]", "[[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[2026-07-26 State of Data]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Reward Hacking]]", "[[Inference Economics]]", "[[2026-06-02 What Lies Beneath the API]]", "[[2026-11-09 Training Your Own Agent Models With RL Is Now Practical]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, continual-learning, fine-tuning, model-routing, evaluation]
aliases: [Your Company Should Train Its Own AI Models, Self-Improving Organizations, Will Brown Self-Improving Organizations Talk]
---

A 20-minute keynote by [[Will Brown]] (applied research lead, [[Prime Intellect]]) at AI Engineer New York (posted 2 November 2026), slide title "self-improving organizations": the business case for a company training its own models on open weights. Agents relearn a company's implicit knowledge (preferences, where things live, who decides) every session at full input cost; that knowledge is data, not rules, so it belongs in the weights. His path: workflow discovery with frontier models, skills, evals built from traces, routing and decision models, then nightly continual training, with decision-card interfaces that turn human choices into labels. Example: a partner company's knowledge-work model trained for about $300K, "an employee scale investment" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). Video: https://www.youtube.com/watch?v=5SRjPT2Eo7A

The talk is the business argument; the mechanics (environments as evals, verifiers, prime-rl, the post-training family, hosted LoRA vs full fine-tuning) are in his July 2026 workshop, [[2026-07-13 Modern Post-Training Deep Dive]], and are not repeated here.

## Key Points

### From chatbots to organizations

- OpenAI's five levels of AI capability (chatbots, reasoners, agents, innovators, organizations) were climbed faster than expected: 18 months earlier, at AI Engineer New York, reasoners were new and agents did not exist yet; the next question is what it means for a large enterprise, not just an agent-heavy startup, to be "AI native" (01:21–02:19) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-02-32.jpg]]

- Why Prime Intellect builds what it builds (02:36): it does "roughly ... the sorts of things that you would do inside of a big lab", because it expects a near future where open-source models are "readily available to train and deploy on your own workflows, on your own data, in your own harnesses", growing with the organization and compounding its institutional knowledge, "in addition to" frontier-lab models ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- The stack slide (03:44), as of November 2026 ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]):

| Platform | | Open source | |
|---|---|---|---|
| training | managed RL on your environments | [[verifiers]] | environments for evaluation and training |
| evaluations | compare models and agents on your tasks | [[prime-rl]] | async RL training at scale |
| inference | serve open models and the ones you train | Prime Agent | a coding and research agent |
| sandboxes | isolated code and tool execution | INTELLECT series | open models and training data |
| observability | metrics, rollouts, logs, checkpoints | | |
| research partnerships | environment design and model development | | |

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-03-44.jpg]]

### The knowledge that never gets written down

- The older the organization, the more of its knowledge is implicit: some is explicit (code bases, emails, processes, rules), but much lives "in between the lines" of emails and meeting notes and in "who talks to who": the on-paper org chart vs the real one (03:45–04:51) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Slide "what organizations know" (04:08): how the work gets done → procedures, checklists, habit; past decisions and how they turned out → memos, drives, people's memory; customers, contracts and numbers → its systems; who decides, who to ask → "the org chart, and the real one"; judgment, norms, what good looks like → people (highlighted) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-04-08.jpg]]

- Agents are good at combing large unstructured text for patterns no single person sees (one team has solved what keeps recurring in others), and the goal is to make that a continuous loop that improves both agents and the organization, not a one-off audit (04:51–05:43) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

### Why agents relearn everything, and what it costs

- Human coworkers learn on the job; agents learn "in relatively primitive ways" through in-context learning (a skill file someone wrote, looking around a code base) and never get the institutional latent knowledge, so they rediscover things every session (05:43) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Slide "what agents relearn" (06:10): preferences ("leverage" → "use", "we're excited to" → "we shipped": corrected again today); where things live (three searches before `finance/2026/pricing.xlsx`: found it, again); how the team works (who signs off on refunds, which template for renewals, is Friday's report still due: asked every session); the biggest model (frontier model, full context every call, same task as yesterday: "paying to relearn") ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-06-10.jpg]]

- Cost argument ([06:10](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=370s)): "cached input is like the bottleneck in many agent costs", and even with good cache rates and falling cache prices an agent still reprocesses a lot of input to redo a workflow every time; baking more into the model avoids it ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Prompt Caching]].

### Rules live in code, patterns live in data

- Slide "rules and patterns" (06:30): a spectrum from rules that "live in code" (scripts, skills, procedures: "written down, searched") to patterns that "live in data" (preferences, friction, heuristics, trends); the "learned" bracket spans the whole line. Institutions run on data their employees learn implicitly and models "never really get a chance to learn", which keeps agents from being "true co-workers" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-06-30.jpg]]

- Context or weights (07:01): things "don't just go in the weights right away", you "need to earn it"; but each model generation improves "not because the prompt is better, but because they train them more". "Training is useful, training works, training is why we see the progress we do" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Contextual preferences ("in this setting this thing that you did was not exactly what I wanted and I would have preferred this instead") should become durable learning, not another line in AGENTS.md "which kind of accumulates and then you have to refactor it all the time"; this feedback is already close to the shape of training data (09:19–09:46) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

### The game of telephone behind frontier training

- How a frontier model learns, say, a combination of Salesforce tools ([08:06](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=486s)): an expert who used them at a former job shares knowledge on an expert-network site; the expert-network company passes the data to someone who builds RL environments; the environment is sold to a lab researcher who is not a domain expert either; it is refined into a training pipeline for the next frontier run. The process works but is "relatively inefficient", has many steps, is "relatively secret", and the person who knows the thing never supervises the training run ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Data Flywheel]].
- Prime Intellect's aim is to close that gap, so the person who corrects an agent day to day trains it directly (08:45–09:19) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Frontier models also have a knowledge cutoff: you "can't really talk to the models about the news of the past 6 months", so they relearn a world model in context every time; organizations will want models that understand "what is going on in the organization at an intuitive level" (10:22) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

### Types of learning

- Slide "types of learning" (10:22): four layers ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]):

| Layer | Items | Spoken gloss |
|---|---|---|
| People | decisions, reviews, what good looks like | things people do |
| Harness | orchestrator, routing, decision model | skills and memory at the harness layer |
| Knowledge | docs, skills, search | file systems and databases, retrieved with tools and code |
| Models | frontier, open, your checkpoints | broad world knowledge, with a cutoff |

- An arrow runs from the harness layer ("traces") down to the models layer ("checkpoints"): harness traces become your own checkpoints ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Continual Learning]].

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-10-22.jpg]]

### Evals as test cases: treat the model like a code base

- "The version of continual learning that I think is like most practical for most organizations is just treating a model kind of like a code base": a life cycle, test cases, features, assets, as software development has for code ([11:15](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=675s)) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Using agents already produces the assets: traces hold your prompts and your feedback on what the model did. Making evals has been painful enough that many organizations skipped it, but agents can now write much of the eval creation, especially as they are trained on robust eval practice (11:41–12:09) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Evaluation Engineering]]. This repeats the July workshop's "evals open the door to post-training" ([[2026-07-13 Modern Post-Training Deep Dive]]).

### Routing and decision models

- The "decision model craze" of the preceding weeks ("with Jev"; Inference: [[TypeSafe AI]]'s Jev) and routing for cost optimization (teams "spend very large amounts of money on [Claude] every month") are the same shape of problem: clear labels, a right answer, and room for a human or another agent to give feedback (12:09–13:09) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Routing data: have the big and the small model do the same task, judge whether the small one was as good; if so, route more of that kind of task to the small model. Routing "needs to kind of live in the harness" ([12:43](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=763s)) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Model Routing]].
- Decision models learn to mimic a human's judgment in a situation; approvals are labels, as with tool-call approvals in Claude Code (which most people now auto-accept), but for each organization's bespoke rules and preferences. "A very believable form of continual learning that a lot of people could just plug in tomorrow" (13:09–13:43) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Slide "decisions and routing" (13:50): a task from the work → decision model in the harness → a frontier model (slow, expensive), a smaller open model (fast, cheap) or your trained model (fast, cheap, fits the work); outcome, cost and latency flow back: "outcomes become rewards" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-13-50.jpg]]

- Larger projects (13:50–14:52): much of Prime Intellect's work is with organizations that turn traces from a high-volume production deployment into "rich, robust environments that are blended, real and synthetic" for long-running agents; agents, with enough orchestration, tooling and humans in the loop, do much of the environment building, more automated with each generation of open and closed models (self-reported) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Post-Training]].

### Decision cards: interfaces that turn decisions into training data

- Brown's own setup (14:52–16:21): widget-style "decision cards" that agents generate on the fly, "a very practical form of dynamic UI", personalized like tool-call approval but specific. They sidestep the oscillation between one agent thread and twenty ("what we really want to do are make decisions"): agents run with ideas and come back when a decision is needed. Easier for humans than finding the question in a long thread, the human counterpart of a decision model, and "perfect data" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Human-in-the-Loop]].
- The slide example (17:08): "CLAIMS TRIAGE · NIGHTLY MODEL — Promote tonight's model? Better on four of five suites. Slower on handwritten forms." with per-suite bars (routing, coverage, fraud flags, letters, handwritten in red) and buttons Promote / Hold / Show cases; queued cards beside it: reply to Northwind about the delayed shipment (drafted), which model handles invoice disputes (a/b ready), refund above the policy limit (needs a call), new pattern in failed onboarding calls (12 traces), retire the old intake checklist (suggested) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-17-08.jpg]]

- Because each choice is an explicit label, a model "can directly improve on" it, which "will get around a lot of the problems that we kind of hear about in reward hacking" ([16:21](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=981s)) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Reward Hacking]].
- It need not cover every model in the stack: the orchestration-layer models or the decision models are an entry point for compounding preferences and latent knowledge into weights (16:52) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

### Cost: a $300K model, an employee-scale investment

- A partner company ("a Paper Instruments" [?], "friends of ours", using some of Prime Intellect's tooling) trained a model "for 300k" that is "kind of Pareto frontier optimal for knowledge work", such as spreadsheets and slides ([17:08](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=1028s); description: "an example model trained for about $300K") ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). Self-reported by a partner vendor; no benchmark, base model or breakdown is shown.
- "It's like an employee scale investment for an org to do ... you could like go hire a software engineer or you could like train a model", and the spend can be spread over time as knowledge compounds (17:27) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).
- Demand is growing "month after month" because open models are "good enough that you can get them to be much better and also much more personalized" by turning your domain, harness and environment into a training setting (17:27–18:12) (self-reported) ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Open-Weight Models]].

### A nightly loop

- Internal prototype (18:14, slide "a nightly loop"): collect traces; every night see the proposed experiment, look at what was flagged as issues, and kick off a training run. The dashboard has Environments Hub, Training, Inference, Evaluations, Continual Learning and Traces sections, plus On-Demand GPUs, Reserve Clusters and Instances; it plots "reward per RL step, M7" with a held-out eval, and a "checkpoint × suite eval matrix" of held-out accuracy per distribution suite (v0 = original distribution) for checkpoints M0 to M10, each "scored on every suite it has seen" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). Inference: the matrix is a forgetting check, since each new checkpoint is re-scored on the earlier suites.

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-18-14.jpg]]

- Capacity reuse ([18:35](https://www.youtube.com/watch?v=5SRjPT2Eo7A&t=1115s)): "Maybe your inference capacity in the day is serving your agents. At night, employees are not using them as much, and you can use that capacity for training instead": the path to "for real continual learning in the weights" ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]). See [[Self-Hosted Inference]].

### The adoption path

- Slide "the adoption path" (19:00–19:28), from "one person, once" to "the whole organization, every day": workflow discovery (frontier models on real work) → skills (what repeats, written down) → evals (from the traces of work at volume) → routing (the right model for each task) → continual training (the loop runs on its own record). Training comes last, once you want "the economies of scale" and compounding from your own data ([[raw/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime]]).

![[raw/assets/self-hosting/ai-engineer/2026-11-02-your-company-should-train-its-own-ai-models-will-brown-prime/00-19-28.jpg]]

## Entities

- [[Will Brown]], [[Prime Intellect]] (Prime Agent, INTELLECT series), [[verifiers]], [[prime-rl]].
- [[TypeSafe AI]] (Jev, named as the decision-model trend; inferred).
- Named in passing: OpenAI's levels of AI capability, Claude Code tool approvals, Salesforce (example domain), "a Paper Instruments" [?] (the $300K model).

## Concepts

- [[Continual Learning]], [[Post-Training]], [[Fine-Tuning]], [[Data Flywheel]], [[Self-Improvement Loop]].
- [[Evaluation Engineering]], [[Model Routing]], [[Human-in-the-Loop]], [[Reward Hacking]].
- [[Open-Weight Models]], [[Self-Hosted Inference]], [[Prompt Caching]].
- [[Bitter Lesson]] (see Open Questions).

## Notable Quotes

- "Training is useful, training works, training is why we see the progress we do." (07:20)
- "The human who knows this thing is not supervising the training run." (08:45)
- "The version of continual learning that I think is like most practical for most organizations is just treating a model kind of like a code base." (11:15)
- "It's like an employee scale investment for an org to do. Where like you could like go hire a software engineer or you could like train a model." (17:27)
- "At night, employees are not using them as much, and you can use that capacity for training instead." (18:35)

## Transcript Corrections

- 00:16 "Prim and Elect", 02:33 "Primer and Elect", 13:50 "Prim and Elect" → Prime Intellect (slides, VOCABULARY.md)
- 19:28 "Primer AI" → Prime Intellect (slide footer, description URL primeintellect.ai; context)
- 06:10 "cash rates", "cash costs" → cache rates, cache costs (context)
- 09:19 "your agent's MD" → your AGENTS.md (VOCABULARY.md)
- 12:09 "with Jev", 15:39 "Jeff style" → Jev, [[TypeSafe AI]]'s decision model (wiki page, VOCABULARY.md; Inference: no slide names it)
- 12:09 "spend very large amounts of money on cloud every month" → on [Claude] (Inference: context, cost of frontier coding agents)
- 08:06 "buy someone" → by someone (context)
- 17:08 "a Paper Instruments" [?]: company name unclear, kept as heard

## Open Questions

- Answers the July workshop's open point on getting real-world feedback into environments ([[2026-07-13 Modern Post-Training Deep Dive]]) only in outline: traces, agent-written evals, decision-card labels and nightly runs; no customer before/after numbers are given here either.
- The $300K model: company name unclear ("a Paper Instruments" [?]), and no base model, data size, benchmark or comparison with frontier APIs is shown; "Pareto frontier optimal for knowledge work" is unverified.
- Tension with [[Revolut]]'s path: Revolut got its savings by self-hosting an off-the-shelf GLM with no training ([[2026-10-29 How Revolut Cut AI Coding Costs 90 Percent]]); Brown puts training last on the adoption path, after skills, evals and routing. Inference: compatible (Revolut sits at the routing stage), but no source shows the marginal gain of training over off-the-shelf open models for a company like Revolut.
- Tension with the [[Bitter Lesson]] pages: Zmiev and others argue hand-built structure loses to bigger general models ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]); Brown agrees training drives progress but argues for training on private data the labs never see, close to [[Charlie Holtz]]'s "real alpha" exception ([[2026-09-27 Orchestras Not Factories]]). Whether a company checkpoint keeps up with the next frontier release is not addressed beyond the July talk's "your model should get better, too".
- Decision cards are presented as avoiding reward hacking because labels are explicit; no evidence is given, and human-label RLHF has its own failure modes (not discussed).
- Off-line tangent: AI-native organizations as an organizational-design topic (agents surfacing inefficiencies across teams, the real vs paper org chart); possible source for a new line on AI in organizations.
