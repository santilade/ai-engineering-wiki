---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/03-tools-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/04-memory-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]"]
related: ["[[Prompt Engineering]]", "[[Context Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Validation Engineering]]", "[[Graph Engineering]]", "[[Orchestration Engineering]]", "[[Ontology Engineering]]", "[[Evaluation Engineering]]", "[[Ubiquitous Language]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[Domain-Driven Design]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [The Many Disciplines of AI Engineering, Eleven Disciplines, 11 Disciplines]
---

A layered map of eleven "X engineering" disciplines (prompt, context, tools, memory, loop, harness, validation, graph, orchestration, ontology, evaluation). Each one changes a different layer of the system around the same model, with the goal of making LLM agents reliable ([[2026-11-03 AI Engineering Disciplines Deck]]). A companion workbook uses the same eleven layers as a diagnostic map from a failure symptom to the layer that owns the fix ([[2026-10-13 Modern AI Engineering Workbook]]).

## Explanation

- The deck is subtitled "How to make LLM agents reliable, layer by layer". Its core idea: "Each prefix answers a different question. The model is the same. Each discipline changes a different layer of the system" ([[2026-11-03 AI Engineering Disciplines Deck]]).
- The list is read top to bottom; "each layer needs the layers above it" ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Each discipline slide has a one-line definition, a question, an analogy and a worked example ([[2026-11-03 AI Engineering Disciplines Deck]]).

### The map

| # | Discipline | Question it answers | Analogy |
| --- | --- | --- | --- |
| 01 | [[Prompt Engineering]] | How do I ask the model? | A clear work order for a contractor you cannot speak to |
| 02 | [[Context Engineering]] | What data does the model need? | One correct folder to a meeting |
| 03 | [[Tool Engineering]] | Which tools can the model use? | Labelled drawers in a workshop |
| 04 | [[Memory Engineering]] | What must the model know in the next session? | A good waiter's notebook |
| 05 | [[Loop Engineering]] | When does the loop stop? | A thermostat with a safety cutoff |
| 06 | [[Harness Engineering]] | What can the model do safely? | A new employee's laptop, badge and access rights |
| 07 | [[Validation Engineering]] | Is this output correct? | Airport security |
| 08 | [[Graph Engineering]] | Which step comes next? | An org chart plus a flowchart |
| 09 | [[Orchestration Engineering]] | Which agent does each part? | A film crew |
| 10 | [[Ontology Engineering]] | What is the exact meaning of this term? | One glossary and one family tree |
| 11 | [[Evaluation Engineering]] | Did the change make the system better? | A product test suite with scores |

([[2026-11-03 AI Engineering Disciplines Deck]])

### Relations between layers

- Stated in the deck: tool descriptions are prompts in the context window; memory (write) and context (read back) are "two sides of one window"; validation failures are the next loop cycle's context; a loop is a graph node that points to itself; orchestration applies when a graph node is a full agent; evaluation is the top layer and shows which of the other ten to change next ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Added by the research notes: the prompt is the stable prefix of the context; tool and skill descriptions are small prompts; compaction thresholds are loop events; caps, hooks and denial escalation are harness features that end loops; every prompt change needs an eval rerun ([[2026-11-30 Prompt Engineering Research]]; [[2026-11-30 Context Engineering Research]]; [[2026-11-30 Loop Engineering Research]]; [[2026-11-30 Harness Engineering Research]]).
- Harness and infrastructure settings can move eval scores by up to 6 points, so an eval must fix or report the harness ([[2026-11-30 Evaluation Engineering Research]]).

### The research notes

- Eleven research notes, compiled on 2026-11-30 from web sources as background for the deck, map the current state of each discipline. Each has a section on how the discipline relates to the others ([[2026-11-30 Prompt Engineering Research]]; [[2026-11-30 Evaluation Engineering Research]]).
- A recurring conclusion of the notes: the deck covers the "classic" core of each discipline, and most 2025-2026 change sits in parts the deck does not show, such as tool-set loading and MCP, the outer loop, and the steering harness ([[2026-11-30 Tool Engineering Research]]; [[2026-11-30 Loop Engineering Research]]; [[2026-11-30 Harness Engineering Research]]).

## Examples

The workbook maps a symptom to a layer and a first fix ([[2026-10-13 Modern AI Engineering Workbook]]):

- Prompt: the agent does what you literally said. Reword for a literal reader, drop capitals and "if in doubt" defaults, write success criteria and a small eval. ([[2026-10-13 Modern AI Engineering Workbook]])
- Context: forgetting and quality drop as the session grows. Check context use, clear after two failed corrections, set a compaction policy. ([[2026-10-13 Modern AI Engineering Workbook]])
- Tools: wrong tool or parameters, hallucinated IDs. Write 3-4 sentence descriptions, consolidate tools, return names not IDs, defer rare tools. ([[2026-10-13 Modern AI Engineering Workbook]])
- Memory: a rule is silently ignored. Confirm the file loads (index limit 200 lines / 25 KB) and remove conflicts. ([[2026-10-13 Modern AI Engineering Workbook]])
- Loop: false success, spinning with no diff, budget burn. Put a verifier outside the model and cap iterations, turns and money. ([[2026-10-13 Modern AI Engineering Workbook]])
- Harness: destructive actions, reachable credentials, approval fatigue. Use permission modes, deny rules, a sandbox and hooks. ([[2026-10-13 Modern AI Engineering Workbook]])
- Validation: tests pass but the code is wrong. Use red-first and mutation testing, separate the judge from the worker, require evidence. ([[2026-10-13 Modern AI Engineering Workbook]])
- Graph: steps repeat, no stop. Set a recursion limit, typed state and structured router output. ([[2026-10-13 Modern AI Engineering Workbook]])
- Orchestration: duplicate searches, overwritten files. Write a delegation contract, isolate files per worker, add a verification step. ([[2026-10-13 Modern AI Engineering Workbook]])
- Ontology: same word, different numbers. Keep one schema file, strict outputs and a glossary. ([[2026-10-13 Modern AI Engineering Workbook]])
- Evaluation: you cannot tell whether a change helped. Run with and without a baseline, 3 trials, and a judge calibrated on human labels. ([[2026-10-13 Modern AI Engineering Workbook]])

The workbook also maps Matt Pocock's four failure modes onto the layers: misalignment (Prompt, Context), verbosity (Ontology), broken code (Loop, Validation), ball of mud (Harness as environment design) ([[2026-10-13 Modern AI Engineering Workbook]]).

- [[Tejas Kumar]]'s demo matches the workbook's Loop row: an agent reports false success, and the fix is a verifier outside the model plus iteration caps. His single "harness" covers what the map splits into tools (03), context (02), loop (05), harness (06) and validation (07) ([[2026-05-17 Harnesses in AI a Deep Dive]]). Inference: the mapping to numbered layers is not his.

## Related Ideas

- Each discipline has its own page: [[Prompt Engineering]], [[Context Engineering]], [[Tool Engineering]], [[Memory Engineering]], [[Loop Engineering]], [[Harness Engineering]], [[Validation Engineering]], [[Graph Engineering]], [[Orchestration Engineering]], [[Ontology Engineering]], [[Evaluation Engineering]].
- [[Ubiquitous Language]] is the code-level form of the ontology layer ([[2026-10-13 Modern AI Engineering Workbook]]).

## Open Questions

Disagreements between the deck and the research notes, one line per discipline:

- Order: a 35-author survey (Feng et al., August 2026) gives the sequence prompt, context, harness, loop, graph; the deck puts Loop (05) before Harness (06). The notes call the two sequences "almost the same" ([[2026-11-30 Graph Engineering Research]]).
- Prompt: the deck limits prompt engineering to one message; the notes count persistent instruction files and skills as prompts ([[2026-11-30 Prompt Engineering Research]]).
- Context: the deck lists retrieval, memory, summaries and order; the notes add isolation, pruning, offloading, cache-aware layout and agentic search ([[2026-11-30 Context Engineering Research]]).
- Tools: the deck says "A skill is a set of tools with instructions"; the Agent Skills specification says a skill need not contain tools ([[2026-11-30 Tool Engineering Research]]).
- Memory: the deck says a tool usually reads memory back; in Anthropic's model and in Claude Code part of memory loads automatically at session start ([[2026-11-30 Memory Engineering Research]]).
- Loop: the deck stops after 5 cycles or the same error twice; the notes call iteration counters "too coarse" and the deck shows no outer loop ([[2026-11-30 Loop Engineering Research]]).
- Harness: the deck defines the harness as safety limits; most 2026 writing means a steering harness too, and the deck's claim that most reliability gains come from the harness is contested ([[2026-11-30 Harness Engineering Research]]).
- Validation: the deck puts a judge model in the default check stack and a team-built schema check first; Spotify removed its run-time judge, and providers now guarantee schemas by constrained decoding ([[2026-11-30 Validation Engineering Research]]).
- Graph and orchestration: the deck separates them as vendors do; the survey folds multi-agent coordination into "graph engineering" ([[2026-11-30 Graph Engineering Research]]).
- Orchestration: the deck says each agent box has its own harness; Codex subagents inherit the parent sandbox ([[2026-11-30 Orchestration Engineering Research]]).
- Ontology: the deck gives each term one meaning for the full system; DDD practice gives one meaning per bounded context ([[2026-11-30 Ontology Engineering Research]]).
- Evaluation: the deck defines evaluation as offline only and compares single scores with no error bars; the notes add online evals and estimate one standard error at about 3.5 points for 200 cases ([[2026-11-30 Evaluation Engineering Research]]).
- The deck gives no sources for its definitions ([[2026-11-03 AI Engineering Disciplines Deck]]).
