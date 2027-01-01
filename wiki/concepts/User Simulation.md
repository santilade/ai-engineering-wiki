---
type: concept
created: 2026-12-31
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-12-46.jpg]]", "[[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-16-58.jpg]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/software-factories/ai-engineer/2026-09-21-the-dark-arts-of-skill-engineering-paul-bakaus-renaissance-g]]", "[[raw/self-hosting/ai-engineer/2026-07-13-modern-post-training-a-deep-dive-will-brown-prime-intellect]]", "[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/evals/ai-engineer/2026-05-27-the-maturity-phases-of-running-evals-phil-hetzel-braintrust]]", "[[raw/evals/ai-engineer/2026-10-24-your-agent-fix-just-broke-something-else-sofia-jakovcevic-ar]]", "[[raw/evals/ai-engineer/2026-07-25-from-agent-traces-to-agent-simulations-rustem-feyzkhanov-sno]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/evals/ai-engineer/2026-10-22-how-to-test-ai-agents-when-no-benchmark-exists-nathanael-wei]]", "[[raw/evals/ai-engineer/2026-07-24-everything-is-a-rollout-alex-shaw-ryan-marten-terminal-bench]]", "[[raw/evals/ai-engineer/2026-07-24-vending-bench-long-horizon-agent-evals-lukas-petersson-andon]]", "[[raw/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu]]", "[[raw/enterprise/ai-engineer/2026-11-04-why-ai-makes-you-100x-faster-but-not-your-company-mitchell-t]]"]
related: ["[[2026-07-19 Build Evals That Actually Matter]]", "[[Lyft]]", "[[Evaluation Engineering]]", "[[Eval Datasets]]", "[[Agent Benchmarks]]", "[[Skill Evals]]", "[[Post-Training]]", "[[verifiers]]", "[[LLM-as-Judge]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[2026-09-21 The Dark Arts of Skill Engineering]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-05-27 The Maturity Phases of Running Evals]]", "[[2026-10-24 Your Agent Fix Just Broke Something Else]]", "[[2026-07-25 From Agent Traces to Agent Simulations]]", "[[Snorkel AI]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-10-22 How to Test AI Agents When No Benchmark Exists]]", "[[2026-07-24 Everything Is a Rollout]]", "[[2026-07-24 Vending-Bench Long-Horizon Agent Evals]]", "[[2026-07-29 SimulationMaxxing How We Ship Agents 20x Faster]]", "[[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]"]
supersedes: []
superseded_by: []
tags: [evals, evaluation, llm-agents, rl-environments, enterprise]
aliases: [Simulated User, Simulated Users, User Simulator, User LLM, LLM User, UserLM, User Language Model, Persona Simulation, Agent Simulation, Simulation Evals, SimulationMaxxing, Snowglobe]
---

User simulation means letting a language model play the user of an agent, turn by turn, so a multi-turn or interactive system can be evaluated (or trained) offline without real users. The hard part is realism: assistant models make polite, complete, cooperative users, so a simulator built from them overstates how well the agent will do ([[2026-07-19 Build Evals That Actually Matter]]).

## Explanation

- Why it is needed: a multi-turn support agent cannot be judged on single prompts; offline evaluation needs a dataset representative of production traffic, a user LLM that plays the conversation out, and a grader, so that live users are not the test data ([[2026-07-19 Build Evals That Actually Matter]]).
- Parts of a simulated user ([[Lyft]], after τ²-Bench): an intent, what it represents, the user's world state (account facts, for example a luxury driver of several years), and a behavior or persona; in τ²-Bench's dual-control setup the user also has its own tools and database ([[2026-07-19 Build Evals That Actually Matter]]). See [[Agent Benchmarks]].
- A persona with a question order is the simplest form; W&B's tasks use "a language model given a user persona that asks questions in a set order" next to single-instruction tasks ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- As an environment component: in [[verifiers]], user simulators run as MCP servers that the model sees as a user, not a tool, backed by a script or an LLM with its own context; benchmarks found them useful for realistic multi-turn settings ([[2026-07-13 Modern Post-Training Deep Dive]]). See [[Post-Training]].
- For debugging: Husain and Shankar list simulated users, with N-1 testing, as the simplest way to reproduce a multi-turn failure ([[2026-09-18 AI Evals FAQ]]).

- One component of a simulated environment ([[Snorkel AI]], July 2026): a real user cannot be put in an offline task, so the user is "LLM with its own prompt" plus extra context that mimics human behavior and interaction, placed inside the simulation sandbox next to the database, API service, files and MCP tools; slide: "an interactive counterpart that adapts". The environment should be real enough that the agent does not know it is running in a simulation ([[2026-07-25 From Agent Traces to Agent Simulations]]). See [[Factory Benchmarks]].

### The too-nice user

- Lyft's first simulator used Claude to role-play Lyft users and gave "90%+ pass rate for the first AI Agent we are trying to ship", "over optimistic estimates": the simulated users explained their problems fully and patiently, while real users type fragments ("Agent", "cancellation fee", "Not approved") and are already frustrated ([[2026-07-19 Build Evals That Actually Matter]]).
- Fix 1, fine-tune the user: Lyft fine-tuned a model on real Lyft user messages; scores dropped, which Lyft treats as the goal: "If you have an eval that's too easy, that doesn't give you any real production insights" ([[2026-07-19 Build Evals That Actually Matter]]).
- Fix 2, personas: the bypasser (wants a human, gives the AI no chance), the refund seeker, the AI skeptic, a loyal customer frustrated with earnings ([[2026-07-19 Build Evals That Actually Matter]]).
- The research behind it: Microsoft's "Flipping the Dialogue: Training and Evaluating User Language Models" compares a prompted GPT-4o user with a trained UserLM-8b and real users; the trained model is close to real users on diversity (94.5 vs 94.01) and robustness (94.3 vs 100) and far more natural than GPT-4o (80.2 vs 3.3), and the assistant's benchmark score falls from 74.6 to 57.4 against it (paper figures shown on Lyft's slide) ([[2026-07-19 Build Evals That Actually Matter]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-16-58.jpg]]

## Examples

- [[Lyft]] customer care agents: [[LangGraph]] agents against a fine-tuned Lyft user model with personas, graded by binary LLM judges and code assertions on tool calls ([[2026-07-19 Build Evals That Actually Matter]]).
- [[Paul Bakaus]]'s skill evals: interactive skills ask setup questions, so an LLM plays the user and answers them turn by turn ([[2026-09-21 The Dark Arts of Skill Engineering]]). See [[Skill Evals]].
- W&B's 886 YAML tasks include persona-driven simulated users ([[2026-09-26 How We Built an Agent That Improves Itself]]). See [[Eval Datasets]].
- [[Braintrust]] lists simulation, "a simulated user agent talking to the agent under evaluation", among advanced practices (slide only) ([[2026-05-27 The Maturity Phases of Running Evals]]).

![[raw/assets/evals/ai-engineer/2026-07-19-build-evals-that-actually-matter-nick-ung-akshay-sharma-lyft/00-12-46.jpg]]

- Spec-generated users: Microsoft Research's ASSERT turns a behaviour spec into simulated-user scenarios ("The coach with six parent texts", "Red-eye before the installer walkthrough") and scores the traced agent on rubric dimensions (June 2026) ([[2026-10-19 The Model Swap Workshop]]).
- Trajectory tests with a simulated user (Nathanael Weill, Air Canada, October 2026): write the expected tool calls in order (get_weather → book_court → send_invite), generate a scenario that needs them, let an LLM play the user, and check the order in the agent's trace with code ([[2026-10-22 How to Test AI Agents When No Benchmark Exists]]).
- Simulated users as a rollout variant in [[Harbor]] (Alex Shaw, July 2026) ([[2026-07-24 Everything Is a Rollout]]).
- The limit of simulated customers (Lukas Petersson, Andon Labs, July 2026): mimicking real customer behaviour "is like pretty much impossible", and real customers are adversarial (a 99% discount request that a Gemini café agent granted), so Andon forks real environments into simulation instead of writing customers from scratch ([[2026-07-24 Vending-Bench Long-Horizon Agent Evals]]).
- Simulation at Nubank with Snowglobe (World's Fair 2026, vendor-reported): an SDK wraps the agent, mocks chosen tools and generates thousands of multi-turn conversations from personas grounded in consistent synthetic account data (a fully synthetic "Maria Souza" ordering a first credit card, curt one-line messages); judges score each turn. Nubank validates the sim-to-real gap three ways: metric trends matched between 200 sims and 5% of live traffic, Spearman 0.80 / Pearson 0.74 between sim and real metrics, and about 80% of expert labels calling sims usable. Simulation killed a handoff fix that made things worse, let 12 open-model variants be screened before A/B tests, and cut A/B cycles from weeks to hours ([[2026-07-29 SimulationMaxxing How We Ship Agents 20x Faster]]).

![[raw/assets/evals/ai-engineer/2026-07-29-simulationmaxxing-how-we-ship-agents-20-faster-aman-gupta-nu/00-11-14.jpg]]

- The reverse role (Basis, November 2026): a coding agent spawns sub-agents that read the production agent's rendered prompt, skills and tool descriptions and pretend to be that agent (told "not to cheat"), to replay a situation from evals or production, ask why it decided and test context changes; "far worse than forking" but cheaper and faster, a smoke test while iterating on the harness ([[2026-11-04 Why AI Makes You 100x Faster but Not Your Company]]).

## Related Ideas

- [[Eval Datasets]]: a simulator turns a dataset of intents and personas into conversations; Lyft seeds both from production.
- [[LLM-as-Judge]]: grades the simulated trajectories.
- [[Post-Training]]: the same simulators serve as users in multi-turn RL environments.

## Open Questions

- How is a simulator validated? Lyft gives no realism check beyond lower scores, and the Microsoft table shows the trained user ending dialogues much less often than real users (63.5 vs 100), so a realistic style does not guarantee realistic behavior ([[2026-07-19 Build Evals That Actually Matter]]). No source in the wiki measures whether simulator-based pass rates predict production results.
- Prompted or trained? W&B and Bakaus use prompted personas ([[2026-09-26 How We Built an Agent That Improves Itself]]) ([[2026-09-21 The Dark Arts of Skill Engineering]]); Lyft found a prompted frontier model too cooperative and fine-tuned one ([[2026-07-19 Build Evals That Actually Matter]]). Inference: the gap may matter most for consumer-facing agents whose users are terse or hostile.
- Replaying a confirm-first agent: Sofia Jakovcevic ([[Arize AI]]) reports task completion falling 0.89 → 0.72 after adding "Confirm with the user before any refund or cancellation", explains it by users leaving before they confirm, and shows it as an offline experiment over recorded inputs ([[2026-10-24 Your Agent Fix Just Broke Something Else]]). Inference: a replayed single input has no one to answer the confirmation, so without a simulated user the offline drop may measure the missing reply rather than real abandonment; the talk does not say how replies are handled.
- Invisible simulation? Feyzkhanov wants environments the agent cannot tell from production and lists an agent that "can understand that it's in simulation and it can hack it" as a failure mode ([[2026-07-25 From Agent Traces to Agent Simulations]]). No source tests whether agents detect simulated users specifically, or whether Lyft's fine-tuned user makes detection harder ([[2026-07-19 Build Evals That Actually Matter]]).
- Too nice or close enough? Lyft's prompted simulator was over-optimistic (90%+ pass) ([[2026-07-19 Build Evals That Actually Matter]]); Nubank reports Snowglobe sims tracking production (Spearman 0.80, Pearson 0.74; trends matched on 200 sims vs 5% of live traffic) ([[2026-07-29 SimulationMaxxing How We Ship Agents 20x Faster]]), without describing how its personas avoid politeness; both are self-reported.
