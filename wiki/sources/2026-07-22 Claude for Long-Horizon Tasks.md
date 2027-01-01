---
type: source
created: 2026-12-30
updated: 2027-01-01
confidence: high
status: current
sources: ["[[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-02-06.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-05-20.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-48.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-08-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-11-00.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-12-02.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-13-18.jpg]]", "[[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-14-02.jpg]]"]
related: ["[[Lance Martin]]", "[[Anthropic]]", "[[Claude Managed Agents]]", "[[Claude Tag]]", "[[Claude Agent SDK]]", "[[Claude Code]]", "[[Fable]]", "[[LangChain]]", "[[METR Time Horizon]]", "[[Long-Running Agents]]", "[[Brain and Hands Separation]]", "[[Context Compaction]]", "[[Generator-Evaluator Loop]]", "[[Memory Engineering]]", "[[Offline Memory Consolidation]]", "[[Continual Learning]]", "[[Bitter Lesson]]", "[[Harness Engineering]]", "[[Capability Overhang]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-07-06 Field Guide to Fable]]", "[[METR]]", "[[OpenAI]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[2026-11-25 1000 Claude Agents Formalized Fermat's Last Theorem]]", "[[Continual Learning Bench]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]"]
supersedes: []
superseded_by: []
tags: [software-factories, long-running-agents, agent-harness, memory, anthropic]
aliases: [Claude for Long-Horizon Tasks Lance Martin, Towards Asynchronous Agents, Lance Martin Long-Horizon Talk]
---

A 25-minute talk by [[Lance Martin]] ([[Anthropic]], Claude Platform) at AI Engineer World's Fair, Track 1 "Claws & Personal Agents" (30 June 2026; posted 22 July 2026), slide title "Towards asynchronous agents". Longer task horizons make asynchronous agents worth building, and he gives four themes for their harnesses: decouple the brain (harness) from the hands (sandboxes) around an append-only session log; verify in a separate context; let Claude write its own memory and fix it offline by "dreaming"; and move from personal to org-level harnesses such as [[Claude Tag]] ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). Video: https://www.youtube.com/watch?v=9QebvrrY3KY

## Key Points

### Task horizon decides the product surface

- Metaphor (00:34): Claude is a light source and products are windows the light passes through; as the model changes, the window you need to "see the light" shifts ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- History (00:54): in the Opus 3 days (2024) models did "maybe 10 to 20 minutes" of autonomous work as measured by [[METR]], so only autocomplete and chat made sense, with the human steering constantly. Over the past year synchronous coding agents such as [[Claude Code]] did about an hour, running locally where you could still steer them. Martin worked on async agents in that period, but "when models can only do like an hour of work, async as an experience is kind of bad": the agent hits an error and comes back to you. Async needed longer horizons, which are now arriving ([01:26](https://www.youtube.com/watch?v=9QebvrrY3KY&t=86s)) ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[METR Time Horizon]].
- API surfaces followed the horizon (02:06, slide with axes "Harness" and "Deployment"): the Messages API (about two years old) is prompt-response with neither harness nor deployment, so you roll and deploy your own harness; the [[Claude Agent SDK]] and Tool Runner give you a harness ("a way to programmatically call Claude Code"); Sandboxes give deployment without a harness; [[Claude Managed Agents]] (since April 2026) packages "both the harness as well as all the managed deployment infrastructure" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-02-06.jpg]]

### Theme 1: decouple the brain from the hands

- The first Managed Agents design put the harness and the sandbox in one container. If the harness or container died, the session was lost, which is "kind of tricky for long horizon agents"; and credentials in the same container as an agent left alone for 10 hours "can be a little bit spooky", more so as models get more capable (03:19) ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- The fix ([04:21](https://www.youtube.com/watch?v=9QebvrrY3KY&t=261s)): the harness (brain) is a stateless process that talks to a **session**, an append-only event log, and reaches out to **hands**, which are just containers. One harness can drive many hands, which Claude manages "very easily". If the harness or a sandbox dies, the session survives in the log, and credentials never enter the sandbox; they sit in a separate vault ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[Brain and Hands Separation]].
- The architecture slide (05:20, from the Anthropic Engineering Blog) puts the Harness at the centre, linked to Session, Sandbox, Tools (+Resources/MCP) and Orchestration ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-05-20.jpg]]

- The session as context ([05:20](https://www.youtube.com/watch?v=9QebvrrY3KY&t=320s)): as in the recursive language models work, the session becomes "an external context object that the model interrogates". Ordinary [[Context Compaction]] keeps some context and discards the rest; here the log stays "persistent and ... unadulterated", append-only and non-destructive, so the model "can always go back and fetch old context". Anthropic has found this "quite nice" for long-horizon context engineering ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

### Theme 2: use verifiers

- When the same context does the work and grades it, you get "odd artifacts and confabulation"; a window full of the work is not tuned for critical verification (06:25). The slide quotes the Anthropic Engineering Blog: "Separating the agent doing the work from the agent judging it proves to be a strong lever to address this issue" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-02.jpg]]

- The loop (07:02, slide "Build context" ⇄ "Judge context", arrows "Proposal" and "Signal ~ reward"): a build agent and a verifier agent with a goal or rubric, looping until verification passes; "this is really the big idea behind this whole loops trend" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[Generator-Evaluator Loop]].

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-07-48.jpg]]

- Primitives ([07:48](https://www.youtube.com/watch?v=9QebvrrY3KY&t=468s)): goal in [[Claude Code]] and Outcomes in [[Claude Managed Agents]] follow the same principles: a measurable end state, an independent context that grades, and a loop that exits only when the independent verifier confirms the outcome ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- Parameter golf ([08:18](https://www.youtube.com/watch?v=9QebvrrY3KY&t=498s)): an [[OpenAI]] benchmark of ML research skill that asks a model to train a small model on eight H100 GPUs in under 10 minutes. Martin ran a Managed Agents verifier loop with Outcomes on Opus 4.7 and a "Mythos class" frontier model until the outcome was met: exactly 20 iterations satisfying the benchmark's experimental criteria. Slide: "20 experiments · val_bpb, lower is better"; Opus 4.7 reaches a best of 1.2178, while the unlabelled frontier line drops to about 1.16 through kept changes such as `TRAIN_SEQ_LEN=2048` (−0.0179), overlapped sliding-window eval (−0.0207), int6 QAT (−0.0163) and fp16 passthrough tied embedding (−0.0063) ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-08-18.jpg]]

- Why it works (09:21): "instead of encoding steering [in] me as the human, you're encoding the signal into the environment", so the model self-corrects from the verifier's feedback. Loops plus high-capacity models are "a very good general primitive for long-running asynchronous work" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

### Theme 3: self-learning, in-band and out-of-band memory

- Analogy (10:14): the hippocampus writes fast short-term traces during the day (what you had for lunch); at night an out-of-band process, dreaming, moves important details to long-term memory in the cortex ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- In-band memory writing: give Claude memory tools, which means "the ability to write to a file system, that is basically a memory directory. That's really it" (11:00). In Claude Plays Pokémon, Claude Sonnet 3.5 with a memory directory wrote "tactical notes", not strategic ones, and progress was limited (slide: "Stuck in the 2nd town — memory is sparse and surface-level", game progress 10%, with a `caterpie_weedle_info` note listing which caterpillar Pokémon are poisonous); a later 4.6 model wrote much more strategic notes and got much further (11:46) ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-11-00.jpg]]

- Continual Learning Bench ([12:02](https://www.youtube.com/watch?v=9QebvrrY3KY&t=722s)): an open-source benchmark; Martin took a task of sequential question answering over a SQL database with memory writes between steps. Slide "Continual Learning Bench 1.0, Database exploration", final scores (mean reward, stateless baseline → with memory store): [[Fable]] 5 0.555 → 0.839, Opus 4.7 0.383 → 0.700, Sonnet 4.6 0.330 → 0.364. The gain from memory grows with model capability ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-12-02.jpg]]

- What differs between models (12:35): the distillation step. Higher-capacity models choose which abstraction to save: not "a specific fact" but "how does this generalize to future sessions?" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[Memory Engineering]].
- Why dreaming ([13:19](https://www.youtube.com/watch?v=9QebvrrY3KY&t=799s)): in-band writes can be wrong, or "locally optimal, but not globally optimal", useful for the current task and not for future ones. Dreaming is an offline process that consolidates and improves memory. Slide: transcripts from agents' daily sessions → Dreaming ("periodic batch process") → updated memory state (new insights, organized structure) → "Next day's agent sessions are automatically more intelligent" (link: "Dreaming Docs") ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[Offline Memory Consolidation]].

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-13-18.jpg]]

- Pokémon trapdoor ([14:02](https://www.youtube.com/watch?v=9QebvrrY3KY&t=842s)): Claude wrote a wrong location note, mislocalized and fell through a trapdoor in five of five replicates with the raw memory store; with dreaming the error was corrected and it moved on. Slide: "RAW MEMORY, stored note is WRONG" (the agent "walks south 'toward Cerulean'") vs "MEMORY + DREAMING, offline pass corrected the note" ("walks north, back to the cave entrance"). On the progress traces (15:04), the no-memory baseline stays stuck, raw memory keeps backtracking and dreaming runs reach the next level. Dreaming reads the memory store and all prior sessions to find and fix errors that would otherwise "get stuck in memory" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

![[raw/assets/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic/00-14-02.jpg]]

### Theme 4: towards org-level harnesses

- [[Claude Tag]] drew "Ah, Slack bot" reactions; what matters is the system underneath (16:21). Agents have been single-player: Claude Code on your machine with your local context. Claude Tag is "a harness that everyone in the organization has access to", multiplayer, with its own identity and credentials not tied to a user, and organisation-level context ([16:49](https://www.youtube.com/watch?v=9QebvrrY3KY&t=1009s)) ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- Uses (17:20): check others' work before running an experiment, deduplicate findings, do internal research, and give every new employee a well-developed harness on day one, where configuring a personal harness and its connectors can take weeks or months; "org level harnesses are [a] real leveler of the playing field" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- Predictions (18:16): harnesses that work across organisations and many users on longer time frames; async agents that are proactive rather than reactive (configure Claude Tag to alert you to things in the org context you might need to know); and one harness steered by many people at once, "an important shift in agent UX" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

### Q&A

- Why frontier labs lead on long horizons ([20:00](https://www.youtube.com/watch?v=9QebvrrY3KY&t=1200s)): frontier models (Mythos-class models, strong OpenAI models) are in a "12 plus hour regime" on METR. Martin is "not necessarily sure" why others are not, but says long-horizon agents need more than the model: memory (preferences encoded so a 12-hour agent knows when to reach out if stuck), security (prompt-injection resistance) and agent architecture (brain and hands decoupled), and frontier labs invested in all of these ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).
- Memory substrate ([22:05](https://www.youtube.com/watch?v=9QebvrrY3KY&t=1325s)): a file system is not required; a database "could work fine". What matters is something "highly programmable with simple primitives" the model manipulates. What fails is prescribing the structure: a memory schema or pre-populated memory types. "Let the model structure and maintain its own memory. Don't give it a prescribed memory schema", which he calls "very classically bitter lesson [pilled]" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]). See [[Bitter Lesson]].
- Is dreaming correct? (24:26): Anthropic has run "a lot of different evals" showing dreaming improves performance, but run evals in your own context "to confirm it's actually worth the offline compute" ([[raw/software-factories/ai-engineer/2026-07-22-claude-for-long-horizon-tasks-lance-martin-anthropic]]).

## Entities

- [[Lance Martin]]: speaker; Anthropic Member of Technical Staff on the Claude Platform (Managed Agents, the claude-api skill in Claude Code), formerly early at [[LangChain]].
- [[Anthropic]], [[Claude Managed Agents]] (Outcomes, Dreams, vaults), [[Claude Tag]], [[Claude Agent SDK]] (and Tool Runner), [[Claude Code]] (goal), [[Fable]] (Fable 5 on the benchmark slide).
- [[METR]] (time-horizon measure), [[OpenAI]] (parameter golf; strong long-horizon models).
- Passing mentions: Messages API, Sandboxes, Opus 3, Opus 4.7, Sonnet 3.5, Sonnet 4.6, Mythos, Codex, Claude Plays Pokémon, recursive language models, Slack.

## Concepts

- [[Long-Running Agents]] and [[METR Time Horizon]]: longer horizons make async worthwhile.
- [[Brain and Hands Separation]]: stateless harness, session log, many hands, vaulted credentials.
- [[Context Compaction]]: an append-only session as a non-destructive alternative.
- [[Generator-Evaluator Loop]]: build and judge contexts; goal and Outcomes.
- [[Memory Engineering]], [[Continual Learning]] and [[Offline Memory Consolidation]]: in-band writing, Continual Learning Bench, dreaming.
- [[Bitter Lesson]]: no prescribed memory schema.
- [[Harness Engineering]]: org-level, multiplayer harnesses.
- [[Capability Overhang]]: products as windows on the model.

## Notable Quotes

- "When models can only do like an hour of work, async as an experience is kind of bad." (01:26)
- "The session becomes an external context object that the model interrogates." (05:20)
- "Instead of encoding steering [in] me as the human, you're encoding the signal into the environment." (09:21)
- "Those mistakes get stuck in memory unless you have an offline process to kind of correct them." (16:02)
- "Org level harnesses are [a] real leveler of the playing field." (17:47)
- "Let the model structure and maintain its own memory. Don't give it a prescribed memory schema." (23:26)

## Transcript Corrections

- 00:54, 20:00 "meter" → "METR" (VOCABULARY.md)
- 01:26, 02:34, 07:48, 16:49 "Claude code" → "Claude Code" (VOCABULARY.md)
- 02:34 "Agent SDK" → "Claude Agent SDK" (slide "Agent SDK, Tool Runner"; wiki page)
- 04:21, 07:48, 08:45 "manage agents" → "Managed Agents" (slide; VOCABULARY.md)
- 08:18 "eight with eight 8100 GPUs" → "eight H100 GPUs" (context: parameter golf's 8×H100 limit). Inference: probable.
- 08:45, 20:00 "mythos" → "Mythos" (wiki pages)
- 11:00 "Claude's on it 3.5" → "Claude Sonnet 3.5" (slide)
- 11:46 "4 6" → "4.6" (context); which model (Sonnet 4.6 or Opus 4.6) is unclear, see Open Questions.
- 18:43 "Cloud Tag" → "Claude Tag" (VOCABULARY.md; slide context)
- 20:00 "Codex like 56" → "[?]" (unclear; see Open Questions)
- 23:00 "bitter lesson pill" → "bitter lesson pilled" (context)

## Open Questions

- Which model is the unlabelled frontier line on the parameter-golf slide? Martin says "one of our frontier models like mythos class models"; the Continual Learning Bench slide in the same talk labels [[Fable]] 5. Inference: possibly Fable 5, which Anthropic rolled out days later ([[2026-07-06 Field Guide to Fable]]); the wiki has no page on "Mythos" and does not know whether it names a model or a class.
- Benchmark numbers differ: this slide (June 2026) shows Fable 5 0.555 → 0.839, while the research notes on Anthropic's November 2026 memory post give Opus 5.5 0.655 → 0.838 for the database task, with the same Opus 4.7 and Sonnet 4.6 numbers ([[2026-11-30 Memory Engineering Research]]). Both kept; see [[Memory Engineering#Open Questions]].
- The "4 6" model at 11:46 (Sonnet 4.6 or Opus 4.6) is not on any kept frame; the captured frame at that moment still shows the Sonnet 3.5 slide.
- "Codex like 56" (20:00) is unclear: perhaps a Codex or GPT model version in the 12+ hour METR regime. Not compiled as a claim.
- Self-grading: Martin says same-context self-grading causes confabulation, while [[Lydia Hallie]] (November 2026) calls Fable "really good at verifying its own output" ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[Generator-Evaluator Loop#Open Questions]].
- Prescribed memory schemas: Martin says they are "a common failure"; other sources design typed memory layers and schemas (see [[Memory Engineering#Open Questions]]).
- All results (parameter golf, Continual Learning Bench, Pokémon) are Anthropic-run demos; the five-of-five trapdoor result is five replicates of one game situation.
