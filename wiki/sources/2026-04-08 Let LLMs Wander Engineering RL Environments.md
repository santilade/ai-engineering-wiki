---
type: source
created: 2026-12-31
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-01-32.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-06-38.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-09-46.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-13-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-16-56.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-25-40.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-26-30.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-28-18.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-30-54.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-34-58.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-35-12.jpg]]", "[[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-35-30.jpg]]"]
related: ["[[verifiers]]", "[[prime-rl]]", "[[Prime Intellect]]", "[[Liquid AI]]", "[[Post-Training]]", "[[Small Language Models]]", "[[Fine-Tuning]]", "[[Reward Hacking]]", "[[Andrej Karpathy]]", "[[Model Context Protocol]]", "[[2026-07-13 Modern Post-Training Deep Dive]]", "[[2026-04-29 Training Frontier Small Models]]"]
supersedes: []
superseded_by: []
tags: [self-hosting, post-training, reinforcement-learning, rl-environments, small-language-models]
aliases: [Let LLMs Wander]
---

A 40-minute recorded talk (posted 8 April 2026) by Stefano Fiorucci, AI engineer at deepset (Haystack maintainer), on building RL environments as software with [[Prime Intellect]]'s [[verifiers]] library, ending in a worked example: Liquid AI's LFM2-2.6B, which barely plays tic-tac-toe, is SFT-warmed up and RL-trained until it draws an optimal opponent 97% of the time, beating its GPT-5 mini teacher. The most useful part is the environment design for low-noise GRPO and his lessons from failed runs. Independent practitioner talk; code and a free course are on GitHub (anakin87/llm-rl-environments-lil-course). Video: https://www.youtube.com/watch?v=71V3fTaUp2Q

## Key Points

### Why environments

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-01-32.jpg]]

- Environments let models learn by interacting, exploring and improving from feedback, natural gyms for tool-using agents; startups building them get major funding and work with labs. The DeepSeek-V3.2 report generated over 1,800 distinct environments and 85,000 complex prompts for agentic RL, and MiniMax's M2.1 report built 100,000 coding environments from real GitHub issues (slide 01:32) (00:34–01:33) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- [[Andrej Karpathy]] (slide 00:34): environments give the LLM "an opportunity to actually interact, take actions, see outcomes", so you can hope to do better than "statistical expert imitation" (09:46) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

### From RL concepts to LLMs

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-06-38.jpg]]

- RLVR (DeepSeek R1): the model produces reasoning and an answer, a deterministic verifier checks it against ground truth, and the reward drives an RL optimizer (GRPO, lighter than PPO). Unlike SFT, which imitates curated examples and stays near their distribution, RLVR explores trajectories and favours those that earn reward, so it is not capped by human example quality; anything automatically verifiable (a correct answer, a won game, a successful tool call) can be the signal (05:56–07:58) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]). See [[Post-Training#Reinforcement learning]].

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-09-46.jpg]]

- Mapping (slide 09:46, after the CWM paper): agent → language model, action → LM response (text or tool call), environment → data, harnesses and scoring rules. For tic-tac-toe the environment is the game engine: it prompts, tracks the board, plays the opponent, ends the game and rewards (+1 win, 0 loss) (07:58–10:12) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

### Building with verifiers (April 2026 API)

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-13-12.jpg]]

- [[verifiers]]: environments are installable Python packages for evaluation and training; base classes for single-turn, multi-turn and tool environments; parsers and reward functions bundled into a `Rubric` of weighted rewards; it expects an OpenAI-compatible endpoint (OpenAI, OpenRouter, local vLLM), runs parallel rollouts, and trains with its own trainer or [[prime-rl]], Tinker and SkyRL (10:12–11:52) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Single turn, `reverse-text`: `load_environment` loads 1,000 paragraphs, maps them to question and reversed answer, an `XMLParser` extracts the `<reversed_text>` tag, and the reward is the longest-common-subsequence ratio. `prime eval run reverse-text -m gpt-4.1-mini -n 5 -r 3` runs 5 examples × 3 rollouts = 15 and reports reward distributions; training is the same loop plus weight updates (11:52–14:32) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Multi turn, `double-check`: after a math answer the environment asks "Are you sure?"; `MultiTurnEnv` adds a per-rollout `state` dict (`setup_state`), `env_response` for the environment's reply, and `@vf.stop` methods checked every turn to end the rollout (14:32–16:09). `ToolEnv` adds Python-function tools on the same loop; the `wiki-search` environment is the realistic example (16:09–17:00) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-16-56.jpg]]

- More (slide 16:56): MCP tool env (connects to MCP servers), stateful tool env (per-rollout state such as a DB connection), sandbox env, recursive language models env, and integrations with TextArena, Reasoning Gym and OpenEnv. The Environments Hub shares them; its purpose is to fight environment fragmentation ("locked into specific training stacks") and keep open models from lagging "because they lack the right playgrounds", as a closed environment market emerges (17:00–18:52) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]). See [[Model Context Protocol]].

### Designing the tic-tac-toe environment

- Why it: simple and deterministic, yet multi-turn, hard to capture in a static dataset, and small models still struggle (19:06) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- First version: model plays X and starts, outputs a cell 0-8 in `<move>` tags, random opponent; invalid moves lose immediately; rewards are win (weight 1) and XML format (weight 0.2). Start simple, run evaluations, iterate (19:37–21:15) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-25-40.jpg]]

- Improvements (slide 25:40): vary who starts; a minimax opponent whose strength is controllable through a per-example random-move probability between `min_random_move_prob` and `max_random_move_prob`, because a perfect opponent too early means the model never sees a win; a format reward that also requires `<think>` tags; invalid moves cost a flat −0.1 and play continues (capped at 8 turns) so small models still get signal (21:15–23:28) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Noise control for group RL: GRPO compares rollouts from the same start, so reward differences should come from the model, not the environment. A per-example seed fixes the starting player and a per-turn seed derived from it and the board makes the opponent answer identically in identical positions; stratified sampling gives every batch a balanced mix of opponent strengths so the average reward does not swing between batches (23:28–25:42) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

### Training LFM2-2.6B

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-26-30.jpg]]

- Baselines (slide 26:30), vs random: gpt-5-mini 90% wins, 100% format, 0% games with invalid moves; [[Liquid AI]]'s LFM2-2.6B 40% wins, 27.8% format, 40% invalid. Vs optimal: gpt-5-mini 76% draws, 24% losses; LFM2 11% draws, 89% losses (25:42–26:33) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Why LFM2: good for its size, and an instruct model is a good start to make into a reasoning model (26:33) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-28-18.jpg]]

- SFT warm-up for format and valid moves: the environment generated 200 games with gpt-5-mini (`prime eval run tictactoe -m openai/gpt-5-mini -n 200 ... --save-to-hf-hub`), losing games were filtered out, and [[prime-rl]] SFT ran a few minutes on one RTX PRO 6000 96 GB (30 steps, seq_len 700, batch 32, lr 1e-5). Result: format 99.8%, invalid 11%, wins vs random 74%, draws vs optimal 52% (27:01–28:19) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]). See [[Fine-Tuning]].

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-30-54.jpg]]

- RL: CISPO ("an improvement over GRPO") with the verifiers RL trainer on one inference and one training GPU; opponent random-move probability 20% to 70% (no purely random or optimal players) to learn attack and defence; batch sizes below 256 gave unstable training and collapse. Win and total reward rose steadily and the invalid-move penalty went to zero (28:19–31:26); evaluation: wins vs random 86%, draws vs optimal 85%, invalid moves 1% (31:26) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Second RL run against fork traps found by inspecting rollouts: a stronger opponent (0% to 25% random) and higher temperature for exploration; training only against perfect opponents made the model over-defensive. Reward first dropped (an exploratory phase) and then recovered to new highs (32:24–34:24) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-35-12.jpg]]

- Final (slides 34:58, 35:12): vs random 90% wins, 0% losses; vs optimal 97% draws, 3% losses, against gpt-5-mini's 76% and 24%, so the 2.6B student beat its teacher against the optimal player and matched it against the random one (34:58–35:29) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]). See [[Small Language Models]].

### Lessons from failed runs

![[raw/assets/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci/00-35-30.jpg]]

- Batch size is key: large batches learn slowly but stably; small batches over diverse games reinforce suboptimal strategies or collapse (35:30) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Watch for hidden biases in environments: a minimax that always picked the first of several equally optimal moves gave great benchmark numbers, but the model had memorized that one opponent and was "clueless" when he played it (35:57–36:27) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]). See [[Reward Hacking]].
- Model choice: reasoning models emit long traces that get truncated under short limits, wasting budget and possibly damaging the model, so start from an instruct model; very small models (under 2B) may never reach competence; pick a base that shows promising behaviour in your environment even if its numbers are poor (36:27–37:27) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Always inspect rollouts; validate the trained model on the real task, not only metrics; watch early logs for OOM and instability, then stop micromanaging: "start training and go for a walk" (37:27–38:40) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).
- Conclusion: "small models trained with RL in verifiable environments can beat [big models] on specific tasks, at a fraction of the cost"; next he suggests training a small model on two or three tools you use, starting from the wiki-search example (39:05–40:20) ([[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]).

## Entities

- [[verifiers]], [[prime-rl]], [[Prime Intellect]], [[Liquid AI]] (LFM2), [[Andrej Karpathy]]. Stefano Fiorucci and deepset/Haystack have no pages; DeepSeek, MiniMax, OpenAI (o1), Tinker, SkyRL and TextArena are plain mentions.

## Concepts

- [[Post-Training]], [[Small Language Models]], [[Fine-Tuning]], [[Reward Hacking]], [[Model Context Protocol]].

## Notable Quotes

- "We did not just show the model how to play. We gave it a space to play and guided it through rewards." (39:05)
- "Start training and go for a walk." (38:26)

## Transcript Corrections

- 00:06 "Let's Learn Wander" → "Let LLMs Wander" (title)
- 00:14 "Deepset" → "deepset" (description, VOCABULARY.md)
- 10:12 "software active X", 38:40 "various files ... as of Flo R active base" → "software artifacts", "verifiers ... software artifacts" (slide 10:28, description)
- 11:02 "via the LLM" → "via vLLM" (Inference: context)
- 15:35 "via stop decorator" → "`@vf.stop` decorator" (slide 16:08)
- 17:00 "NCP environment" → "MCP environment" (slide 16:56)
- 21:15 "while eating was during training" → "while iterating during training" (Inference: context)
- 25:42, 26:33 "LFM-2" → "LFM2" (slide 26:30)
- 28:50 "CISPO" kept (MiniMax's RL objective; spelling from context)
- 30:18 "either parameters" → "hyperparameters" (context)
- 39:37 "LLM RL environment link course" → "LLM RL Environments Lil Course" (description)

## Open Questions

- The talk uses the pre-V1 verifiers API (`Rubric`, `SingleTurnEnv`, `MultiTurnEnv`, `ToolEnv`); Prime Intellect's V1 (July 2026) removed `Rubric` and recomposed environments as taskset × harness × runtime ([[2026-07-13 Modern Post-Training Deep Dive]]), so the code shown may not run unchanged on current versions.
- Each evaluation table reflects one run with no variance reported; he says to allow "for some statistical variability".
