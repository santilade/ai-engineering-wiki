---
type: entity
created: 2026-11-30
updated: 2026-12-31
confidence: high
status: current
sources: ["[[raw/llm-wiki-pattern-notes]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/self-hosting/ai-engineer/2026-05-04-training-an-llm-from-scratch-locally-angelos-perivolaropoulo]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/evals/ai-engineer/2026-09-26-how-we-built-an-agent-that-improves-itself-zubin-aysola-weig]]", "[[raw/software-factories/ai-engineer/2026-05-31-can-llms-generate-enterprise-quality-code-prasenjit-sarkar-s]]", "[[raw/self-hosting/ai-engineer/2026-05-26-run-frontier-ai-at-home-alex-cheema-exo-labs]]", "[[raw/self-hosting/ai-engineer/2026-05-21-your-coding-agent-should-do-ai-system-engineering-ben-burten]]", "[[raw/self-hosting/ai-engineer/2026-04-08-let-llms-wander-engineering-rl-environments-stefano-fiorucci]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[LLM Wiki]]", "[[Context Engineering]]", "[[Prompt Engineering]]", "[[Loop Engineering]]", "[[Dark Factory]]", "[[Software Factory]]", "[[Philipp Schmid]]", "[[Matt Pocock]]", "[[poteto]]", "[[2026-11-28 LLM Wiki Pattern]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Harness Engineering Research]]", "[[Retrieval-Augmented Generation]]", "[[2026-04-17 State of the Claw]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Automatic Prompt Optimization]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-05-04 Training an LLM From Scratch Locally]]", "[[Pretraining]]", "[[Angelos Perivolaropoulos]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-09-26 How We Built an Agent That Improves Itself]]", "[[Weights & Biases]]", "[[2026-09-23 Building the Document Context Layer for AI Agents]]", "[[Post-Training]]", "[[2026-05-31 Can LLMs Generate Enterprise Quality Code]]", "[[2026-05-26 Run Frontier AI at Home]]", "[[2026-05-21 Your Coding Agent Should Do AI System Engineering]]", "[[2026-04-08 Let LLMs Wander Engineering RL Environments]]", "[[2026-12-03 From Filesystems to Databases]]"]
supersedes: []
superseded_by: []
tags: [software-factories, llm-wiki, ai-engineering, llm-agents, self-hosting, evals]
aliases: [Karpathy]
---

AI researcher who wrote the "LLM Wiki" idea file and helped popularize "context engineering" over "prompt engineering" in June 2025 ([[2026-11-28 LLM Wiki Pattern]]; [[2025-06-25 Karpathy Context Engineering Post]]). Sources also credit Karpathy with the terms "vibe coding" and "agentic engineering" ([[2026-10-13 Modern AI Engineering Workbook]]).

## Details

### LLM Wiki

- Wrote the [[LLM Wiki]] idea file as a GitHub gist, meant to be pasted into an LLM agent so it builds a concrete setup with the user ([[2026-11-28 LLM Wiki Pattern]]).
- Prefers to ingest one source at a time and stay involved ([[2026-11-28 LLM Wiki Pattern]]).
- Links the idea to Vannevar Bush's Memex (1945) ([[2026-11-28 LLM Wiki Pattern]]).

- swyx (April 2026) says Karpathy runs [[OpenClaw]] for his house and relates OpenClaw's dreaming to Karpathy's wiki idea ([[2026-04-17 State of the Claw]]).

### Context engineering

- On 2025-06-25 Karpathy +1'd "context engineering" over "prompt engineering" in an X post quoting Tobi Lutke, because people associate prompts with short task descriptions ([[2025-06-25 Karpathy Context Engineering Post]]).
- Definition: "the delicate art and science of filling the context window with just the right information for the next step" ([[2025-06-25 Karpathy Context Engineering Post]]).
- Says LLM apps are a thick software layer (control flow, context packing, model dispatch, verification UX, guardrails, evals, parallelism), so "ChatGPT wrapper" is the wrong term ([[2025-06-25 Karpathy Context Engineering Post]]).
- Credited with the analogy LLM = CPU, context window = RAM ([[2025-07-02 LangChain Context Engineering for Agents]]).
- His definition opens the context section of Brendan O'Leary's talk ([[Kilo Code]], April 2026) and closes its habits slide ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).

### Terms for AI-assisted coding

- Vibe coding (2 February 2025): unreviewed, prototype-quality code ([[2026-10-13 Modern AI Engineering Workbook]]).
- Agentic engineering (8 to 10 February 2026): agents write the code 99% of the time, but as a learnable craft ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Matt Pocock]] contrasts Karpathy's original vibe coding, where code "almost stops existing", with [[poteto]]'s setup, where code and environment are everything ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Cited for "auto-research", built on the hill-climbing idea: an agent improving against a rubric or score in a loop ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[Laurie Voss]] (July 2026) cites him, "one of OpenAI's founding engineers", for arguing that you should take yourself out of the loop because the human holds the system back; Voss's talk tests that claim against review data ([[2026-09-30 The Death of the Code Review]]). See [[Loop Engineering]].
- His 25 February 2026 post ("You're not typing computer code into an editor... that era is over. You're spinning up AI agents, giving them tasks *in English* and managing and reviewing their work in parallel") opens Sonar's AI Engineer Europe talk ([[2026-05-31 Can LLMs Generate Enterprise Quality Code]]).

### Autoresearch

- Anthropic's hill-climb skill for Claude Code is described as "taking ... Andrej Karpathy's [autoresearch] and sort of baking it into a skill that everybody can use" to iteratively improve prompts ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Automatic Prompt Optimization]].

- [[Weights & Biases]]' ARIA agent ran autoresearch for Karpathy's nanochat on CoreWeave H200s in a July 2026 demo, and W&B frames ARIA doing "auto research for itself" on its own eval harness ([[2026-09-26 How We Built an Agent That Improves Itself]]).
- [[Alex Cheema]] (April 2026) calls autoresearch "a really powerful tool" but warns that without a hypothesis and experiments "it's a slot machine" that can quietly hurt model quality when used to tune models for local hardware; he also quotes Karpathy's "not your weights, not your brain" ([[2026-05-26 Run Frontier AI at Home]]).

- Ben Burtenshaw ([[Hugging Face]], 2026) describes autoresearch as built on nanoGPT and nanochat, with Claude Code editing the training script per experiment to lower bits per byte, and distributes it across researcher, planner, worker and reporter agents (AutoLab) ([[2026-05-21 Your Coding Agent Should Do AI System Engineering]]).

### nanoGPT and training from scratch

- His nanoGPT, a few hundred lines of PyTorch that reproduce GPT-2 (124M params), is the blueprint of [[Angelos Perivolaropoulos]]'s llm-from-scratch workshop, which shrinks it to a ~10M model that trains on a laptop. The workshop's reading list adds his microgpt (a GPT in 200 lines of pure Python), the build-nanogpt video lecture (4 hours, GPT-2 from an empty file) and nanochat (a full ChatGPT-clone training pipeline) ([[2026-05-04 Training an LLM From Scratch Locally]]). See [[Pretraining]].

- RL quote: on the Dwarkesh Podcast Karpathy called reinforcement learning "sucking supervision bits through a straw", quoted on a slide by [[Daniel Han]] (July 2026) ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Post-Training#Outcome versus process rewards]].

## Relationships

- [[Philipp Schmid]] extends the CPU and RAM analogy with the harness as operating system ([[2026-11-30 Harness Engineering Research]]).
- The vault follows Karpathy's LLM Wiki pattern. Inference from the vault's own layout.
- Quoted on RL environments as the way past "statistical expert imitation" ([[2026-04-08 Let LLMs Wander Engineering RL Environments]]).
