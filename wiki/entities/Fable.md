---
type: entity
created: 2026-12-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/software-factories/ai-engineer/2026-11-24-software-factories-escape-from-trash-mountain-steve-yegge-ga]]", "[[raw/software-factories/ai-engineer/2026-09-11-building-ambitious-software-jonathan-kelley-dioxus-labs-cogn]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel]]", "[[raw/assets/self-hosting/ai-engineer/2026-07-17-special-topics-in-kernels-rl-reward-hacking-in-agents-daniel/00-40-06.jpg]]", "[[raw/self-hosting/ai-engineer/2026-08-07-local-models-trust-control-optimization-carter-abdallah-nvid]]", "[[raw/self-hosting/ai-engineer/2026-09-04-why-ai-agents-need-million-token-context-thomas-wolf-olive-s]]", "[[raw/retrieval/ai-engineer/2026-09-23-from-ingestion-to-agents-how-ai-teams-build-on-document-inte]]", "[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/software-factories/ai-engineer/2026-12-02-closing-the-agentic-loop-kent-c-dodds]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/self-hosting/ai-engineer/2026-08-07-compression-at-the-edge-nvidia-unsloth-huggingface-ollama]]"]
related: ["[[Anthropic]]", "[[Claude Code]]", "[[Thariq Shihipar]]", "[[2026-07-06 Field Guide to Fable]]", "[[Capability Overhang]]", "[[Finding Your Unknowns]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Agent Benchmarks]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[Steve Yegge]]", "[[2026-09-11 Building Ambitious Software]]", "[[Dioxus]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[Model Routing]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Generator-Evaluator Loop]]", "[[2026-07-11 State of the Union Why Local Why Now]]", "[[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]", "[[Daniel Han]]", "[[2026-08-07 Local Models Trust Control Optimization]]", "[[Arcee AI]]", "[[2026-09-04 Why AI Agents Need Million-Token Context]]", "[[2026-09-23 From Ingestion to Agents Document Intelligence]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[2026-12-02 Closing the Agentic Loop]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-12-07 One Rule One Throwaway Skill]]", "[[2026-10-17 The AI Bill Is Too Damn High Tokenomics 101]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[2026-08-07 Compression at the Edge]]", "[[2026-09-27 GLM-5.2 Open Weights Near-Frontier Intelligence]]"]
supersedes: []
superseded_by: []
tags: [software-factories, models, anthropic, self-hosting, retrieval]
aliases: [Claude Fable, Fable 5, Fable 5.1, Fable 5.2]
---

Fable is a family of [[Anthropic]] models, alongside the Opus line, that the wiki's 2026 sources treat as a new, more capable class: Anthropic began rolling it out in July 2026 ([[2026-07-06 Field Guide to Fable]]), and later versions Fable 5.1 and 5.2 followed ([[2026-11-12 Rethinking Claude Code Best Practices]]).

## Details

- [[Thariq Shihipar]] introduced it at the AI Engineer World's Fair on rollout day ("Fable is back") as a model "you're just going to remember", like Sonnet 3.5 new, Opus 4 and Opus 4.5; "the map is opening up", like leaving an RPG's tutorial for the open world ([[2026-07-06 Field Guide to Fable]]).
- How to work with it, per Shihipar: find what the harness can now reach ([[Capability Overhang]]); use a smaller system prompt with tool search and no examples, because examples constrain a model "more imaginative than the examples we give it"; and find your own unknowns before a run, because it "is going to traverse such a large area" ([[Finding Your Unknowns]]) ([[2026-07-06 Field Guide to Fable]]).
- With Opus 4.8 and Fable, Claude "could build the interview": an HTML report with AskUserQuestion-style questions embedded ([[2026-07-06 Field Guide to Fable]]).
- Shihipar built his 40-slide keynote deck in about four hours with it ([[2026-07-06 Field Guide to Fable]]).
- Anthropic's vendor-reported SWE-bench Pro (test settings vary by model): Fable 5 (June 2026) 80%, Fable 5.1 (September) 81%, against Opus 5 79% and Opus 5.5 90%; Fable 5.2 launched in November 2026 ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[Agent Benchmarks]].
- [[Lydia Hallie]] (November 2026) says Fable "is also really good at verifying its own output" and recommends it for the orchestrating session in Claude Code projects, "a model really good at deciding what to do and judging what comes back", with Opus 5.5 doing the work in the threads ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- In a UC Berkeley harness study shown by [[Jediah Katz]], Claude Fable 5 scored 96.7%, 96.7% and 97.8% on SWE-Bench-Lite in Pi, Codex and [[Claude Code]] ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Steve Yegge]] (November 2026) claims Fable 5.2 "writes better code when told it owns the codebase", and predicts distillation will bring "Fable-class models for all by mid-2027" ([[2026-11-24 Escape from Trash Mountain]]).
- Jonathan Kelley ([[Dioxus]], July 2026): "with [Fable]-level tools, the actual code quality itself is so high, provided you properly communicate your intent, that proper software architecture will probably take the vast majority of time in the future" ([[2026-09-11 Building Ambitious Software]]).

- Review-phase model (October 2026): Anthropic's workshop suggests Haiku for a cheap scan phase and "a Fable agent at the review phase", two or three per ticker, when details are being missed ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Model Routing]].

- Memory (June 2026, [[Lance Martin]]'s slide): on Continual Learning Bench's database task, Fable 5 went from 0.555 stateless to 0.839 with a memory store, ahead of Opus 4.7 (0.383 → 0.700) and Sonnet 4.6 (0.330 → 0.364) ([[2026-07-22 Claude for Long-Horizon Tasks]]). See [[Memory Engineering#Open Questions]] for a different top row in the November research notes.

- Cost-quality Pareto ([[Daniel Han]], late June 2026): on Arena score versus cost Fable leads, but users mostly saw gains in front-end and UI design, so Han recommends it for design, HTML and JavaScript work and other models for the rest "because it is very expensive" ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]). See [[Model Routing]].
- Han reads a multi-week dip in Margin Labs' daily Claude Code SWE-bench Pro tracker before Fable's release (Inference on his part about testing traffic or system prompts) and says Fable is "still banned for the majority of everyone" amid US government control of Fable and GPT-5.6 ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]).
- Documents (Adit Abraham, [[Reducto]], June 2026): Fable 5 scores about 30% on Surge AI's GDP.pdf benchmark of decisions from PDFs; in Reducto's vendor-run rerun, Opus 4.8 with Reducto's parse (34%) beats Fable 5 on the PDF alone. Fable was not rerun because "our access was cut" ([[2026-09-23 From Ingestion to Agents Document Intelligence]]).
- Jarred Sumner names Opus 5.5 and Fable 5.2 as the models with which he switched from dynamic workflows to long-lived subagents, "one agent per idea, for days" ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- [[Kent C. Dodds]] mentions "we got Fable 5.2 yesterday" in a talk dated 10 Nov 2026 ([[2026-12-02 Closing the Agentic Loop]]).
- Fable 5.2 launch experiment (Nov 2026): a 1,000-agent Fable 5.2 team formalized Fermat's Last Theorem in about 30 hours with no domain harness; Fable 5's Pokémon memory directory is much tighter and more strategic than Claude 3.7 Sonnet's ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).
- Justin Poehnelt (Nov 2026) expected Fable 5 to handle a naive "migrate to Effect" prompt on an agent-written monorepo; it compiled and passed tests but left a mess of swallowed errors and duplicate APIs ([[2026-12-07 One Rule One Throwaway Skill]]).
- [[Ahmad Osman]] (November 2026) uses Fable and GPT-6 Astra as the large frontier against which Opus 5.5 is "a small and specialized model"; Fable 5.2 (max) scores 65 on the Artificial Analysis v5 index on his slide ([[2026-11-21 What Runs Where Local AI in Production]]).

- Used as the frontier yardstick on a compression panel: "most of the jobs still do not require like a Fable level thing" (Merve Noyan, August 2026) ([[2026-08-07 Compression at the Edge]]).

## Relationships

- Made by [[Anthropic]]; used in [[Claude Code]] ([[2026-07-06 Field Guide to Fable]], [[2026-11-12 Rethinking Claude Code Best Practices]]).

## Open Questions

- Version mapping: Shihipar's July 2026 talk gives no version number; Hallie's slide dates Fable 5 to June 2026. Inference: the talk's model is Fable 5 ([[2026-07-06 Field Guide to Fable]], [[2026-11-12 Rethinking Claude Code Best Practices]]).
- Shihipar calls it a "Mithril class model" [?] (as heard); no source spells the class name ([[2026-07-06 Field Guide to Fable]]).
- Availability: Han (state of 30 June 2026) says Fable was released, then "now it's banned" for most users under government control ([[2026-07-17 Special Topics in Kernels RL and Reward Hacking]]); [[Thariq Shihipar]] presents Anthropic's rollout of Fable at the same World's Fair ([[2026-07-06 Field Guide to Fable]]). The wiki has no source on what the restriction was or how long it lasted.

- More on availability: Lucas Atkins ([[Arcee AI]]) says that "as soon as Anthropic had to put Fable away", many enterprises moved to Chinese open models for guaranteed access, and speaks of a "Fable and GPT-5.6 ... embargo" decided "behind closed doors" over "the last couple weeks", at the same summit where the opening panel heard "Fable just came back" ([[2026-08-07 Local Models Trust Control Optimization]]). Still no source on what the restriction was.
- Thomas Wolf (Hugging Face, same World's Fair) left Fable out of the Artificial Analysis ranking "because nobody can use it" ([[2026-09-04 Why AI Agents Need Million-Token Context]]).
