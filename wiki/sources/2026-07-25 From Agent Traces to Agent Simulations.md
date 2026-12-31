---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-01-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-03-52.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-05-12.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-07-36.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-08-32.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-12-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-13-06.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-14-24.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-15-10.jpg]]"]
related: ["[[Snorkel AI]]", "[[Harbor]]", "[[Arize AI]]", "[[Evaluation Engineering]]", "[[Factory Benchmarks]]", "[[Agent Benchmarks]]", "[[User Simulation]]", "[[Agent Observability]]", "[[Eval Datasets]]", "[[Reward Hacking]]", "[[LLM-as-Judge]]", "[[Human Evaluation]]", "[[Self-Improvement Loop]]", "[[Long-Running Agents]]", "[[Harness Engineering]]", "[[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]", "[[2026-07-19 Build Evals That Actually Matter]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-06-02 Task Fidelity Scaling Laws]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, benchmarks, simulation, observability]
aliases: [From Agent Traces to Agent Simulations, Rustem Feyzkhanov Snorkel Talk, Agent Simulations Talk]
---

A 20-minute talk by Rustem Feyzkhanov, who leads the AI platform team at [[Snorkel AI]], in the Evals track of the AI Engineer World's Fair (1 July 2026; posted 25 July 2026). His case: traces show what an agent did once, under one state of the world; to compare agent variants you rebuild that world (database, APIs, files, MCP tools, a simulated user) as a packaged task with an oracle and hidden verifiers, run it offline, and wire the resulting private benchmark into the release process the way tests gate code ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]). Video: https://www.youtube.com/watch?v=Ib5t2RLtxvM

Snorkel sells benchmarks and simulation environments, so the talk argues for its own business; its scale figures are vendor-reported. The method (task anatomy, CI gates for tasks, the two loops) does not depend on Snorkel's product. The talk's slides are linked in the video description (a Dropbox PDF, "Agent-Simulations-Talk.pdf").

## Key Points

### Three takeaways

- Every company needs a benchmark: "the only way to reliably evaluate, release, and improve your agents". It has to be as close to production as possible (real tools, real API services, policies and workflows), and it has to be part of the agent lifecycle: "It's not a static benchmark. It's a constantly populated data set from your production traces" ([00:42](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=42s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Closing slide "AgentOps requires simulation" (16:28): (1) traces explain what happened; simulations test what would happen; (2) every company needs a benchmark built from its own workload; (3) every agent-stack change should pass the benchmark before it ships ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### Why Snorkel (vendor-reported)

- Snorkel calls itself a data-as-a-service company that sells benchmarks and produces them at scale, treating benchmark construction "as an engineering discipline". Slide (01:18): it builds expert-authored datasets, simulation environments, evaluation pipelines, multi-layer quality pipelines, secure sandbox execution and frontier-lab collaborations, and runs "Millions of agent simulations per month" (vendor-reported). Lessons it claims from building benchmarks at scale: high-volume simulation runs, secure sandbox execution, expert-authored environments, dense rewards plus verifier design, production-like task construction, release-relevant evaluation. Environments are built with both agents and subject-matter experts ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### A trace is evidence, not an experiment

- Most agent evaluation focuses on traces (input prompt, the agent's actions, its output), which are good for finding production failures but weak for testing variants. A/B testing in production can compare configurations, but database state and tool versions differ between runs, so you "never fully compare apples to apples" ([01:52](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=112s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Slide example: a user says "I was charged twice for April. Fix it now."; the agent calls `billing_api.lookup_invoice(user_id)`, sees status `disputed`, attempts the refund workflow and replies "I've adjusted your bill."; observed failure: it "should have escalated the dispute to a specialist". What drifts between runs: user intent, DB/API state, tool versions, context/history, wall-clock time. "Great for finding real failures. Weak for comparing variants — it happened once, under one state of the world." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-01-52.jpg]]

- Offline simulation turns traces into repeatable experiments (02:38): extract and cluster production traces into representative tasks, run agent configs A, B, C (model, prompt, tools, harness) against an offline benchmark with the same task, environment, seed, state and tools, and compare success rate, cost per success, latency, retries and trace quality. Offline and bounded, so one task can run "thousands of times in parallel" with every configuration "judged on the same footing" (slide) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### Public benchmarks orient, private benchmarks ship

- Public benchmarks cover narrow domains: SWE-bench fixes GitHub issues, Terminal-Bench tests agents in a terminal, and a computer-use benchmark heard as "Co- Bench" [?]. Your benchmark should match your company's use cases, tools, policies and production environment. "Public benchmark is useful to orient and build your prior, but your private benchmark is useful to ship" ([03:08](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=188s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Public benchmarks report pass rate, which shows the frontier; shipping also needs cost per solved task, latency and retries (03:52). Slide "What you actually need to compare" (illustrative): Agent A 82% success at $0.18 per success, fast, low retries ("best $ / success"); Agent B 79%, $0.26, medium; Agent C 88%, $0.21, slow, high retries ("highest success"). "A bigger model can be cheaper per success. Optimize successful outcome per dollar and per second." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-03-52.jpg]]

- Test the full stack, not the model: thinking level, prompt, harness, skills and tools all vary, "because in your production, you don't care about the model, you care about the full system", while environment and evaluators stay the same between runs (04:34) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### The simulation flywheel

- Slide "The simulation flywheel" (05:12): Simulate → Measure → Diagnose → Generate data → Improve agent, looping back with harder benchmark tasks. Make it work (short term: model selection, baseline pass rate, trace debugging); make it right (mid term: regression testing, release gates, prompt/tool/harness iteration); make it fast (long term: cost tuning, latency tuning, RL/post-training). "Evaluation becomes a data engine, not just a scorecard." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- The "trifecta": the benchmark is the agent's evaluation, its release integration test and a training set; Snorkel's website has an example of using simulation environments to fine-tune a small model to match a large one on specific tasks (vendor-reported; not shown) (05:41) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-05-12.jpg]]

### Anatomy of a simulation task

- The run: the agent gets an input prompt, works against the environment (APIs, MCP tools, database, files) and produces output, a trace, the environment's final state and artifacts; verifiers then produce metrics (06:34). The oracle runs the same sequence with a known-good solution in place of the agent, to prove the task is solvable: "if it's not solvable, agent won't be able to solve it" ([07:05](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=425s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Format: he points to the [[Harbor]] format, "done by the same team who maintains Terminal Bench", as one of the most popular (07:37). Slide layout: `simulation_task/` with `instruction.md` (agent-visible goal), `environment/` (Dockerfile, `services/`, `fixtures/`; Docker Compose for several containers), `oracle/solve.sh` (known-good solution), `verifiers/` (`test_outputs.py`, `trace_checks.py`), `metadata.toml` (resources, tags) and `baselines/model_results.json`. Agent-visible: spec and environment; verifier-only: oracle and checks, hidden from the agent; metadata: resource limits, tags, stored baselines. "Harbor-style task abstraction: a task is a packaged artifact — spec + environment + oracle + verifiers + metadata — not just a prompt and a test. portable · runnable · repeatable · comparable." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-07-36.jpg]]

### The environment is mini-production

- The environment must behave like production without running production for every experiment: database, API services, tools and files match production, and the agent should not be able to tell it is in a simulation (08:32). Real users cannot be in a task, so the user is simulated: an LLM with its own prompt and extra context that mimics human behavior. Slide: the agent-visible zone is a simulation sandbox with network disabled or controlled, holding the simulated user, database, API service, files/fixtures and MCP/tools; "Mocks preserve production contracts, not production data". The verifier-only zone (oracle solution, hidden checks, tests) is "walled off from the agent — this is what prevents leakage and cheating". "Small enough to run in parallel. Realistic enough to preserve production contracts." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-08-32.jpg]]

- Build it like integration tests (09:20): a database snapshot instead of the production database, sidecar containers for API services, databases and MCP tools, mocked APIs with the same contract. Slide "Simulation environment patterns": multi-container (app, DB, API as separate services), MCP servers (tools over the same protocol as prod), simulated user ("an interactive counterpart that adapts"), skills (reusable, packaged capabilities), multi-step (shared state evolving over time), production-like APIs (same contract, mocked locally); "Choose patterns based on what your production agent actually touches." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- Long-horizon tasks that span hours are split into intermediate steps, each with its own prompt and verifiers, and the simulation can stop early once the agent is failing ([09:48](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=588s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### Verifiers: simulate worlds, not just grade outputs

- Traditional verification checks the output (as coding checks the code); a simulation yields much more: the final environment state (database state, API responses, user replies), the trace and artifacts, and the verifier reads all three (10:24). Slide: "Don't just grade the output. Simulate the world the agent operates in." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- Three kinds of checks (11:00): deterministic checks for things easy to check, such as final output and tool calls; LLM-as-a-judge, "harness as a judge" or agent-as-a-judge for trace quality and whether the agent's planning was right; and subject-matter experts reviewing some traces and outputs, not everything, only where agent behavior and verifiers disagree. Use one or both kinds of automated check, depending on the use case ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

### Debug the benchmark before you debug the model

- What goes wrong with benchmark tasks (12:07): the agent realizes it is in a simulation and reward hacks it; the task is too simple or the verifiers too broad, so the agent always passes; the verifiers are wrong, so it always fails; results vary a lot between runs. These must be caught while building the benchmark; benchmark development is "an art on its own" and a [craft] culture each team shipping agents has to build (Inference: "card culture" heard) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Slide table of symptoms, causes and fixes: correct answer fails → brittle grader → normalize output or use a semantic check; everyone passes → silent saturation → add harder, adversarial tasks; result looks too good → leakage or a shortcut → trace review and isolate the hidden verifier; score swings between runs → noise, not signal → pin seeds, average over runs; model blamed for a crash → infra failure miscounted → separate infra errors from task failures; agents disagree wildly → underspecified task → tighten the spec and acceptance criteria ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-12-06.jpg]]

### Treat benchmark tasks like software

- "Benchmark is software. It's code. It's files." It needs its own CI pipeline (13:06). Slide gates and what each catches: build environment (reject: missing deps, bad image, missing fixtures); oracle passes (reject: unsolvable task, wrong spec, broken env); no-op fails (reject: leakage, trivial task, broken reward); deterministic across runs (quarantine: flaky tests, random data, time deps); leakage/anti-cheat checks (shortcut paths, exposed tests, cheating); sample agent baselines (too easy, too hard, no signal); approve and store pass rates (ready for release gating). "Two gates do most of the work: the oracle must pass; a no-op must fail." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- Several agent runs per task show it is solvable and hard; tag each task simple, medium or hard by how often agents succeed, then approve it into the benchmark ([13:33](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=813s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-13-06.jpg]]

### Build-time loop: change one thing, fix it in the right layer

- Slide "Build-time loop: every change becomes an experiment" (13:57): establish a baseline (current agent config) → run the eval set (repeatable benchmark) → read failures (read traces, identify the layer) → change one thing (model, prompt, tool, skill, harness) → rerun and record the experiment (Arize AX), comparing to baseline; fail, regression or unclear signal goes back to the eval set, a pass goes to production release. "Failing experiments loop back into development. Passing experiments become release candidates." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- The anti-pattern is fixing everything in the prompt ("Never do this or only do that ... critical"). With the full stack under test, put the fix where it belongs: context overload → fix the harness; a missing procedure → a skill; a required output schema → structured output ([14:24](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=864s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-14-24.jpg]]

### Two loops in production

- Once the agent is in production there are two loops (15:10). Benchmark expansion loop: the production agent emits traces to observability (traces, sessions, spans, failures, cost, latency; Arize AX on the slide), selected failures become benchmark cases (task specs, labels, metadata), new cases go to the simulation runner. Agent config loop: agent config variants (model, prompt, tools, harness) run in the simulation runner (sandboxed environments, verifiers), experiments are recorded (runs, evaluator scores, metadata, artifacts; Arize AX), a release decision (ship, hold, iterate) compares them, and the approved config is promoted to production. "Observability finds failures. Simulation makes them repeatable. Experiments make changes comparable." ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]])
- The observability piece and the experimentation piece must be connected: "they're two sides of the same coin" (15:48) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

![[raw/assets/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno/00-15-10.jpg]]

### Q&A

- Splits: like classic ML, keep a held-out set the agent never sees during experimentation, for example 80/20, depending on the use case (17:00) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Coverage: include both "bread and butter" use cases and edge cases (tools failing, database problems), like an integration suite with happy paths and edge cases (18:19) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Handcrafted or generated? Agents write much of it now, so what is handcrafted changes; the most important work is building the environment once and the context that mimics production (18:45) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).
- Humans and verifiers: Snorkel has many subject-matter experts, but they need not review everything; look for cases where the agent and the verifiers disagree (a task that should have passed is marked failed, or a trace is judged not optimal), and there have the expert tune the reviewing agent ([19:15](https://www.youtube.com/watch?v=Ib5t2RLtxvM&t=1155s)) ([[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]).

## Entities

- [[Snorkel AI]]: the speaker's company; sells benchmarks and simulation environments.
- [[Harbor]]: the task format he recommends, credited to the Terminal-Bench team.
- [[Arize AI]]: Arize AX appears on his slides as the observability and experiment store.
- Rustem Feyzkhanov: leads Snorkel AI's AI platform team (slide: "AI Platform Engineering, Snorkel AI"); x.com/ryfeus, ryfeus.io. No page: one talk in the wiki.
- Passing mentions: SWE-bench, Terminal-Bench, WebArena (description only), Docker, Docker Compose.

## Concepts

- [[Factory Benchmarks]]: private benchmarks built from your own traces, against public ones.
- [[Agent Benchmarks]]: public benchmarks as a prior, not a release signal.
- [[Evaluation Engineering]]: offline simulation as the next stage of agent evaluation.
- [[Agent Observability]]: traces as evidence; observability and experiments connected.
- [[Eval Datasets]]: tasks reconstructed from traces, gated in CI, split and tagged by difficulty.
- [[User Simulation]]: the simulated user as one component of the environment.
- [[Reward Hacking]]: agents hacking the simulation; walled-off verifiers; the no-op gate.
- [[LLM-as-Judge]]: judges, harness- and agent-as-judge for trace quality.
- [[Human Evaluation]]: experts only where verifiers and agents disagree.
- [[Self-Improvement Loop]]: the two loops and the simulation flywheel.
- [[Long-Running Agents]]: multi-step tasks with per-step verifiers and early stop.
- [[Harness Engineering]]: put each fix in the right layer, not the prompt.

## Notable Quotes

- "It's not a static benchmark. It's a constantly populated data set from your production traces." (01:09)
- "Public benchmark is useful to orient and build your prior, but your private benchmark is useful to ship." (03:41)
- "In your production, you don't care about the model, you care about the full system." (04:52)
- "Two gates do most of the work: the oracle must pass; a no-op must fail." (slide, 13:06)
- "Observability finds failures. Simulation makes them repeatable. Experiments make changes comparable." (slide, 15:10)

## Transcript Corrections

- 00:20 "Rustam" → "Rustem" (title, slide)
- 01:52 "relation can analyze it" → paraphrased as an evaluation reading the trace (context; Inference)
- 03:08 "SweepBench" → "SWE-bench" (VOCABULARY.md)
- 03:08 "TerminalBench" → "Terminal-Bench" (VOCABULARY.md, wiki page aliases)
- 03:08 "Co- Bench" → left as "Co- Bench" [?] (unclear: a computer-use benchmark; the description names WebArena, slides not seen for this line)
- 04:34, 05:41, 14:51 "hardness" → "harness" (VOCABULARY.md, slides "harness iteration", "harness")
- 05:41 "error training" → "RL training" (slide "RL / post-training"; Inference)
- 05:41 "small plan model ... large plan model" → "small model ... large model" (context; Inference)
- 12:38 "card culture" → "craft culture" (context; Inference)
- 15:19 "a rise" → "Arize" (slide "Arize AX", VOCABULARY.md)
- 17:22 "standout data set" → "held-out data set" (context)

## Open Questions

- Which computer-use benchmark is "Co- Bench" [?] (03:08)? Not resolved from the frames kept.
- Snorkel's "Harbor-style" layout (`oracle/`, `verifiers/`, `metadata.toml`, `baselines/`) differs from the Harbor layout Xander Song describes (`task.toml`, `solution/`, `tests/`, `reward.txt`) ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). Inference: Snorkel's slide shows its own variant of the abstraction, not Harbor's literal file names.
- Outcome or path? Snorkel's verifiers include `trace_checks.py` and judges of trace quality and planning, while Song calls outcome-only verifiers canonical ([[2026-10-26 How to Test Your Agents on Real Tasks With Harbor]]). See [[Evaluation Engineering#Open Questions]].
- The talk gives no numbers on how well simulated results predict production, and no detail on how a trace is turned into a reconstructed environment (snapshotting the database state, mocking APIs) beyond the patterns; the description's "rebuild the database state, tools, and files the agent touched" is the claim, not a shown method.
- He refers twice to a "previous speaker" (agents should not know they are in simulation; train/validation split) without naming them. Inference: possibly Lyft's talk in the same track ([[2026-07-19 Build Evals That Actually Matter]]); not confirmed.
