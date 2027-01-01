---
type: concept
created: 2026-12-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-07-09-the-golden-age-of-ai-engineering-alexander-embiricos-romain]]", "[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-24-how-to-ship-millions-of-lines-of-agent-written-code-jarred-s]]", "[[raw/software-factories/ai-engineer/2026-11-09-how-one-founder-manages-20-ai-coding-agents-at-once-ryan-car]]", "[[raw/software-factories/ai-engineer/2026-11-25-1000-claude-agents-formalized-fermats-last-theorem-lance-mar]]", "[[raw/security/ai-engineer/2026-11-17-2026-in-llms-simon-willison]]", "[[raw/product/ai-engineer/2026-08-27-how-anthropic-builds-lessons-from-labs-mike-krieger-anthropi]]", "[[raw/product/ai-engineer/2026-09-27-get-out-of-the-models-way-kevin-hou-google-antigravity]]"]
related: ["[[2026-07-06 Field Guide to Fable]]", "[[Thariq Shihipar]]", "[[Fable]]", "[[Harness Engineering]]", "[[Bash Is All You Need]]", "[[Agentic Search]]", "[[Prompt Engineering]]", "[[Bitter Lesson]]", "[[Data Flywheel]]", "[[Finding Your Unknowns]]", "[[2026-07-09 The Golden Age of AI Engineering]]", "[[Peter Steinberger]]", "[[2026-07-22 Claude for Long-Horizon Tasks]]", "[[Claude Tag]]", "[[Claude Code]]", "[[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]", "[[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[2026-11-17 2026 in LLMs]]", "[[2026-08-27 How Anthropic Builds Lessons from Labs]]", "[[AI Product Engineering]]", "[[2026-09-27 Get Out of the Model's Way]]", "[[Generative UI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, model-capabilities, harness-engineering, security, product]
aliases: [Unhobbling, Unhobbling Claude, Spiky Capabilities, Claude Gets Smarter in Spiky Ways]
---

Capability overhang is the gap between what a model can do and what the harness, tools and prompts around it let it reach. [[Thariq Shihipar]] ([[Anthropic]]) says models get smarter "in spiky ways", so each new model leaves abilities to discover; "unhobbling" is the work of finding and unleashing them ([[2026-07-06 Field Guide to Fable]]).

## Explanation

- "Models are grown, not designed": no one targets a benchmark score; capabilities emerge from data, feedback and compute and are found by use. "What contains them is us — the harness we put them in, and the way we prompt them", so the harness is "a function of our understanding of Claude" ([[2026-07-06 Field Guide to Fable]]).
- The test case: a chat model, asked which Pokémon names end in "aw", says none, although it knows every name; [[Claude Code]] answers (Croconaw, Drednaw) by fetching the full list and filtering with a script. The ability was there; a code execution tool made it reachable ([[2026-07-06 Field Guide to Fable]]).
- With each model, part of the job is "figuring out this capability overhang. What is now possible?" Shihipar calls it "closer to a biology than a physics": empirical, with an intuition to build ([[2026-07-06 Field Guide to Fable]]).

![[raw/assets/software-factories/ai-engineer/2026-07-06-field-guide-to-fable-thariq-shihipar-anthropic/00-04-28.jpg]]

## Examples

All from [[2026-07-06 Field Guide to Fable]]:

- Agents: chat "has to be given context"; Claude Code is "given arms to execute" and builds and searches its own context (see [[Agentic Search]]); Claude Tag "acts proactively", waking itself to work in multiplayer settings.
- System prompts: small with many examples (Sonnet 3.5 new), then large with many examples and tools, then for the newest class smaller, with tool search and no examples; Claude Code cut 80% of its system prompt.
- AskUserQuestion: Opus 4 "could call it", Opus 4.5 "could interview you", Opus 4.8 and [[Fable]] "could build the interview" as an HTML report.
- Output: Markdown first for the model itself, then for the user (plan mode), now in-depth HTML reports.

- [[Lance Martin]] ([[Anthropic]], June 2026): Claude is a light source and products are windows; as the model's task horizon grows, "the window that you need to actually kind of see the light of the model kind of shifts", from autocomplete and chat to synchronous coding agents to async agents and org-level harnesses such as [[Claude Tag]] ([[2026-07-22 Claude for Long-Horizon Tasks]]).
- [[Peter Steinberger]] ([[OpenAI]], July 2026): "Models are advancing faster than the harnesses and organizations around them"; the next problem is designing those, including an agent that designs its own loop ([[2026-07-09 The Golden Age of AI Engineering]]). Inference: the same overhang, seen from the organization rather than one harness.
- Jarred Sumner ([[Bun]], Nov 2026): the opening prompt ended "Be ambitious!", and later prompts said "I don't think you're being nearly ambitious enough … you're not believing in yourself enough, Claude"; without that push "the models will start having 0.1% improvements instead of 10% improvements". Of the ideas Claude sized up, 3,277 were rejected before being built, and he suspects many should be retried ([[2026-11-24 How to Ship Millions of Lines of Agent-Written Code]]).
- Ryan Carson (Oct 2026), citing an OpenAI speaker: "set up the roles and then unhobble the model"; telling his merge manager "make all this better" works ([[2026-11-09 How One Founder Manages 20 AI Coding Agents at Once]]).
- [[Lance Martin]] (Nov 2026): "agents are now sufficiently advanced that they can actually build primitives that they need to solve hard problems": a Fable 5.2 lead invented its own coordination tables for 999 helpers ([[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]).
- Asking for the quality directly ([[Simon Willison]], November 2026): a dull vibe-coded strategy game became fun once he told Opus 5.5 "This game isn't fun enough yet. Make it a LOT more fun"; it ran 12 hours and play-tested 1,000 simulated battles ([[2026-11-17 2026 in LLMs]]).
- Product side of unhobbling (Mike Krieger, 2026): first-generation AI products "put them too much in a box", so users learned to ask small; give the model room (a VM with bash in Cowork) and teach users to be unreasonable. His example: a weekend port of a couple hundred thousand lines from Python to TypeScript ([[2026-08-27 How Anthropic Builds Lessons from Labs]]). See [[AI Product Engineering]].
- Research-product flywheel (Kevin Hou, 2026): Antigravity's parallel-agent product taught Gemini to lead teams, which then made agent teams a product primitive ([[2026-09-27 Get Out of the Model's Way]]).

## Related Ideas

- [[Harness Engineering]]: the overhang is what a better harness unlocks; Shihipar's removal of system prompt is the same move [[Jediah Katz]] describes as models absorbing what harnesses patched ([[2026-10-19 Is the Agent Harness Dead]]).
- [[Data Flywheel]]: Katz's loop has the harness open a frontier and the model then absorb it ([[2026-10-19 Is the Agent Harness Dead]]). Inference: capability overhang is the other direction, a model ahead of its harness.
- [[Bitter Lesson]]: both say general model gains outrun hand-built scaffolding (Inference).
- [[Bash Is All You Need]]: the Pokémon example is a bash-and-script answer ([[2026-07-06 Field Guide to Fable]]).
- [[Finding Your Unknowns]]: Shihipar's next step, "you also need to unhobble yourself" ([[2026-07-06 Field Guide to Fable]]).

## Open Questions

- Only one source names the concept in the wiki; the term is used informally, with no measurement of how large an overhang is.
