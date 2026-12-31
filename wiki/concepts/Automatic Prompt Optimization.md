---
type: concept
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/evals/ai-engineer/2026-07-24-building-closed-loop-evals-for-a-multimodal-agent-at-scale-s]]", "[[raw/evals/ai-engineer/2026-10-25-how-to-write-your-first-ai-eval-sallyann-delucia-arize-ai]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t]]", "[[raw/evals/ai-engineer/2026-08-12-improving-agents-is-a-data-mining-problem-vivek-trivedy-lang]]", "[[raw/evals/ai-engineer/2026-10-26-agents-that-self-improve-while-you-sleep-fuad-ali-arize-ai]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]", "[[raw/self-hosting/ai-engineer/2026-10-14-how-to-actually-tokenmaxx-and-save-millions-alvin-pane-outri]]", "[[raw/self-hosting/ai-engineer/2026-10-19-the-model-swap-workshop-gpt-55-vs-kimi-vs-deepseek-vs-mistra]]", "[[raw/self-hosting/ai-engineer/2026-09-26-beating-rl-with-reflection-gepa-and-optimize-anything-lakshy]]"]
related: ["[[Prompt Engineering]]", "[[Evaluation Engineering]]", "[[Codex]]", "[[OpenAI]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Claude Code]]", "[[Andrej Karpathy]]", "[[CJ Avilla]]", "[[Self-Improvement Loop]]", "[[Claude Managed Agents]]", "[[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]", "[[Uber]]", "[[Soumya Gupta]]", "[[2026-10-25 How to Write Your First AI Eval]]", "[[Arize AI]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[Zubin Aysola]]", "[[2026-10-05 From Vibes to Production]]", "[[Laurie Voss]]", "[[2026-08-12 Improving Agents Is a Data Mining Problem]]", "[[Vivek Trivedy]]", "[[2026-10-26 Agents That Self-Improve While You Sleep]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[2026-10-14 How to Actually Tokenmaxx and Save Millions]]", "[[2026-10-19 The Model Swap Workshop]]", "[[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]", "[[Lakshya Agrawal]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, evals, self-hosting]
aliases: [Prompt Optimization, GEPA, Hill Climb, Hill-Climb Skill, DSPy, optimize_anything, gskill]
---

Using an algorithm or a model to search for and rewrite prompts against a metric, instead of writing them by hand. GEPA is the main research example, and vendors ship prompt optimizers for model migrations ([[2026-11-30 Prompt Engineering Research]]).

## Explanation

- GEPA (Agrawal et al., July 2025, ICLR 2026 oral, arXiv 2507.19457) reflects in natural language on agent traces and rewrites the prompts ([[2026-11-30 Prompt Engineering Research]]).
- Reported results: GEPA beat GRPO reinforcement learning by 6% on average (up to 20%) across six tasks with up to 35x fewer rollouts, and beat the MIPROv2 optimizer by over 10% (for example +12% on AIME-2025). Version 1 of the paper said +10% on four tasks. The code is open source ([[2026-11-30 Prompt Engineering Research]]).
- The results are on benchmark tasks with clear metrics ([[2026-11-30 Prompt Engineering Research]]).

### GEPA and optimize_anything

From its creator [[Lakshya Agrawal]] (World's Fair 2026, self-reported) ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]):

- **Loop**: run the system on a few examples and collect score plus text feedback; an LLM or agent reflects on the full traces (reasoning, tool calls, errors) and proposes a new prompt; keep a Pareto pool of every candidate that wins on at least one example. On HotpotQA, IFBench, HoVer and PUPA the pool reached +12.44 aggregate over baseline versus +6.05 for keeping only the best candidate and +5.11 for beam search.
- **Against RL**: with Qwen3-8B optimizing itself, one reflection round on three examples gave twice the gain GRPO reached after 25,000 rollouts. The learned prompts read like problem specifications (what the input means, the step's purpose, lessons from the data), not model tricks.
- **`optimize_anything`**: any text artifact with a fitness function, which returns a score and "actionable side information" (compiler and profiler output, tool errors, expert notes). Three modes: single-task search, multi-task search, and generalization ("build a skill"). Results he reports: a four-line ARC-AGI program grown into a six-step agent (Gemini Flash 32.5% to 89.5%), an AMD NPU coding agent 4.25% to 30.52% by prompt alone, cloud scheduling policies 40% cheaper than expert heuristics.
- **gskill**: learns a repository skill from trajectories; GPT-5 mini on Mini-SWE-Agent went from 24% to 93% on a Go repository, and the same skills lifted Claude Sonnet 4.5 to 100% while cutting resolution time by about half. See [[Agent Skills]].
- **Judges**: annotate about 50 production traces, optimize the LLM-as-judge prompt with GEPA, then optimize the agent against that judge. See [[LLM-as-Judge]].
- **Better models, more benefit**: he argues prompt optimization gains grow with model capability; in [[Databricks]]' report the lift on Claude Opus 4.1 exceeded the lift on open models, and GEPA-optimized gpt-oss-120b beat unoptimized Opus 4.1 at about 90x lower serving cost.

## Examples

- [[OpenAI]] offers a Prompt Optimizer in the Playground for migrating and improving prompts; [[Codex]] can migrate a project's prompts to a new model with an `$openai-docs migrate this project to gpt-5.5` command ([[2026-11-30 Prompt Engineering Research]]).
- Metaprompting is a manual form: ask the model for "minimal edits/additions" that fix one bad behaviour ([[2026-11-30 Prompt Engineering Research]]).

- Skill optimization ([[Tessl]], May 2026): `tessl skill review --optimize ./arduinoskill` rewrites a skill from eval feedback, from a 33% to a 96% "skill quality score" in 3 automated iterations (adding concrete best practices, code examples and evals); [[Patrick Debois]] frames it as a Code Action that runs "fix this context" ([[2026-05-03 Context Is the New Code]]). The score is Tessl's own metric.

- Hill-climb skill ([[Anthropic]], October 2026): `/claude-api hill-climb` in [[Claude Code]] takes a prompt, asks what to optimize for (tokens, capability, a custom criterion) and "grind[s] until it gets like a really nice prompt"; [[CJ Avilla]] calls it [[Andrej Karpathy]]'s autoresearch "baked into a skill". It can be human-driven: it generates two outputs, you pick one, and it updates its prompt; for a charades game it built a recording tool to tune frames per second and the prompt ([[2026-10-16 Why One AI Agent Isn't Enough]]).

- Production prompt optimizer ([[Uber]], July 2026): every agent in Uber Eats' photo pipeline is tuned by one loop. The target agent runs on unseen human-labeled samples; matched and mismatched predictions go to a Prompt Optimizer with two sub-agents, Reflect ("Diagnose disagreements", remove noise, find systemic issues) and Synthesize ("Rewrite framing & guidelines" in the agent config); the new version is benchmarked and registered in an agent config store if it passes ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]). Inference: a GEPA-style reflect-and-rewrite loop whose metric is agreement with human labels.

- Optimizing the judge prompt ([[Arize AI]], October 2026): Arize's agent Alyx runs a user's eval in the playground, reads the results and explanations, updates the judge prompt and repeats; the workshop prompt asks it to "Suggest one change and re-run it", and the slide keeps the human in charge: "You still own the criteria" ([[2026-10-25 How to Write Your First AI Eval]]).
- Optimizing an eval template for the cheapest model (Fuad Ali, [[Arize AI]], October 2026): for a qualitative feature (Alyx's AI-written trace filters), combine session behaviour (did the user ask again, how many more filters) with a PM's hand annotations, have a coding agent write the eval template, then treat it as prompt optimization: "how good can I get this eval template on the lowest cost model so I can run this at scale?" ([[2026-10-26 Agents That Self-Improve While You Sleep]]).

- Agent hill-climbing against trace-derived tasks ([[Weights & Biases]], July 2026): ARIA reviews its own rollouts, drafts a regression task from a production trace and proposes a candidate variant; in the demo the candidate was "a tight little prompt that we injected into the system prompt or in one of the skills" and beat production 0.9960 to 0.9933 on that one task. [[Zubin Aysola]] says he "mostly prompt engineer[s] these days" instead of RL because frontier models are good enough at W&B's tasks, and defines variants in YAML so many run in parallel ([[2026-09-26 How We Built an Agent That Improves Itself]]). Unlike Uber's optimizer, the iterate and benchmark steps keep a human in the loop "today" (see [[Self-Improvement Loop]]).
- Data-driven prompt rewriting ([[Laurie Voss]], [[Arize AI]], 2026): collect the actionability judge's explanation for every failing trace and ask Claude to "Find the RECURRING THEMES across these explanations and rewrite the two prompts ... Keep the changes faithful to the REQUIREMENTS - improve the product, not just the eval score"; rerun the agent with the new prompts as an experiment on the failure dataset. The demo went from all failures to average actionability 1 in one try, which he calls luck after many attempts ([[2026-10-05 From Vibes to Production]]).

![[raw/assets/evals/ai-engineer/2026-10-05-from-vibes-to-production-evaluating-and-shipping-ai-agents-t/01-34-12.jpg]]

- Autoresearch as a fit function ([[Vivek Trivedy]], [[LangChain]], July 2026): slide "Fit Functions" lists harness engineering with auto-research ("propose · measure · read traces · repeat") beside model fine-tuning (RL, SFT, DPO), next to an autoresearch chart of 83 experiments with 15 kept improvements. With a score, "agents are pretty good at making that number go up. They might cheat a little bit" ([[2026-08-12 Improving Agents Is a Data Mining Problem]]). See [[Reward Hacking]].

- Autoresearch building a verifier (Microsoft Research and Browserbase, July 2026): against fixed human labels, Claude Code with Opus 4.6 searched prompts, code and model endpoint; from blank it reached κ ≈ 0.55 in about a day, where the human experts took 32 experiments over three weeks to reach κ ≈ 0.7 ("70% of expert quality in 5% of the time"); started from the experts' best version it surpassed their peak ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). "Humans discover the principles; agents extract the remaining performance." See [[Universal Verifier]].
- [[Uber]]'s uReview deep multi-file reviewer is labelled a "GEPA-tuned agent skill" on its review-stack slide (June 2026); the talk gives no details of the tuning ([[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]).

- Shrinking a production prompt (Alvin Pane, OutRival, October 2026): define the DSPy interface (transcript in; reasoning plus one category out; score and feedback), let GEPA revise instructions against labels from production; it replaced worked examples with compact rules, 4,850 → 2,380 instruction tokens on a synthetic proxy. The same loop with a small model as the target often overfit and was not good enough to release ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]).

- Prompts per model, found by search (Pamela Fox, June 2026): DSPy with GEPA (student plus reflection model) hill-climbed for about six minutes to a system prompt that let Mistral Large 3, the weakest model in her tests, satisfy a multi-constraint task; "your spec is your code. The prompt is an output." She points to Dropbox and Shopify talks on moving to smaller models this way ([[2026-10-19 The Model Swap Workshop]]).

## Related Ideas

- [[Prompt Engineering]]: optimization automates the edit step of the write-test-edit cycle ([[2026-11-30 Prompt Engineering Research]]).
- [[Evaluation Engineering]]: the notes infer that an optimizer needs an eval set, so it depends on evaluation engineering ([[2026-11-30 Prompt Engineering Research]]).

## Open Questions

- Do GEPA-style gains carry over to open-ended agent tasks without a clear metric? The research notes report results only on benchmark tasks with clear metrics ([[2026-11-30 Prompt Engineering Research]]).
- Uber runs prompt optimization in production on a multimodal task but shows no before/after agreement numbers ([[2026-07-24 Building Closed-Loop Evals for a Multimodal Agent at Uber]]), so it does not yet answer whether gains carry over outside benchmarks.
- Optimizing on one task: W&B's demo picks the next hill-climb from a +0.0027 score delta on a single trace-derived task ([[2026-09-26 How We Built an Agent That Improves Itself]]); the talk does not show whether such edits hold across its 886 tasks.
- Incremental or structural? The autoresearch rebuild of the Universal Verifier made only "conservative and incremental" edits and never found the structural changes (rubric redesign, outcome relabeling) behind the experts' step gains ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). Inference: other optimizers in this page report wins without saying whether any were structural.
- Partly answered (September 2026): for subjective tasks Agrawal learns the metric first, a GEPA-optimized judge trained on about 50 annotated production traces ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]); no before/after numbers for such a learned judge are shown.
- GEPA versus GRPO: +6% average with up to 35x fewer rollouts across six tasks in the paper notes ([[2026-11-30 Prompt Engineering Research]]) versus "twice the gain of 25,000 GRPO rollouts after one reflection round on three examples" in the talk ([[2026-09-26 Beating RL With Reflection GEPA and Optimize Anything]]); the talk's figure is its best single case. And on small target models Pane saw GEPA overfit ([[2026-10-14 How to Actually Tokenmaxx and Save Millions]]) where Agrawal shows GPT-4.1 mini overtaking GPT-4.1.
