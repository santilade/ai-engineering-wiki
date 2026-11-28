---
type: concept
created: 2026-11-28
updated: 2026-11-28
confidence: medium
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]"]
related: ["[[Context Engineering]]", "[[Harness Engineering]]", "[[Agent Loop]]", "[[Agent Verification]]", "[[Agent Orchestration Patterns]]", "[[Ontology Engineering]]", "[[Agent Evaluation]]", "[[Agent Skills]]", "[[Code Review Agents]]", "[[Retrieval-Augmented Generation]]", "[[Encode Lessons in Structure]]", "[[Software Factory]]", "[[2026-10-08 AI Engineering Disciplines]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-10-16 AI Kitchen Operating Model]]", "[[Factory Project]]", "[[Kitchen Project]]", "[[Retrospective Loop]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, taxonomy, diagnosis]
aliases: [Eleven Disciplines, Eleven Layers of AI Engineering]
---
A taxonomy, probably by the vault owner, of eleven layers of building agent systems: prompt, context, tools, memory, loop, harness, validation, graph, orchestration, ontology and evaluation. Each layer answers one question and assumes the layers above it exist; its main use is to diagnose a failure by symptom, then pick the layer to fix ([[2026-10-08 AI Engineering Disciplines#The map (slides 1-2)]], [[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).

## Explanation

| Layer | Question it answers | Symptom when it fails | Page |
| --- | --- | --- | --- |
| Prompt | How do I ask? | Right output, wrong format | — |
| Context | What does it need to know? | Makes up facts it should know | [[Context Engineering]] |
| Tools | What can it call? | Wrong function or misuse | [[Agent Skills]] |
| Memory | What does it keep between sessions? | Asks the same questions every session | — |
| Loop | How many times does it try? | Runs forever or quits too soon | [[Agent Loop]] |
| Harness | What can it do, and safely? | Did something it should not be able to | [[Harness Engineering]] |
| Validation | Did this one answer work? | Bad answers reach users unnoticed | [[Agent Verification]] |
| Graph | Which step comes after which? | One prompt juggles too many jobs | — |
| Orchestration | Who does which part? | Agents duplicate or undo each other's work | [[Agent Orchestration Patterns]] |
| Ontology | What do the words mean, everywhere? | Parts disagree on a term | [[Ontology Engineering]] |
| Evaluation | Did that change help? | Cannot tell if the last change helped | [[Agent Evaluation]] |

([[2026-10-08 AI Engineering Disciplines#The map (slides 1-2)]], [[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]])

- Thesis: same model, different layer of the system; "each layer assumes the ones above it already exist" ([[2026-10-08 AI Engineering Disciplines#Summary]], [[2026-10-08 AI Engineering Disciplines#The map (slides 1-2)]]).
- Boundaries between neighbours ([[2026-10-08 AI Engineering Disciplines#The eleven disciplines (slides 3-13)]]):
  - Tool engineering is prompt engineering aimed at one decision (call this or not); skills bundle tools with instructions.
  - Memory decides what is written, context what is read back: "two sides of one window".
  - Validation feeds the loop: the failure message is the next round's context.
  - "A loop is one node that points at itself; a graph is the whole map"; orchestration starts when a graph node is itself an agent.
  - Validation checks one output live; evaluation replays hundreds of cases offline. Evals sit on top and decide which other layer to touch next.
- Diagnostic habit: name the symptom first, then the layer; if unsure, "start at the top and work down" ([[2026-10-08 AI Engineering Disciplines#Takeaway: diagnose by symptom (slide 16)]]).

## Examples

- Contract management: a deep-research RAG agent over contracts mapped onto all eleven layers, with hybrid retrieval from Milvus and Neo4j, a reflect loop of at most 3 rounds, schema-checked outputs and an offline RAGAS evaluation set ([[2026-10-08 AI Engineering Disciplines#Example 1: contract management (slide 14)]]). See [[Retrieval-Augmented Generation]].
- AI code review: seven parallel reviewers in lanes, read-only tools, a jailed harness, quote-must-exist validation, a refuting second agent and online resolved-vs-dismissed evaluation ([[2026-10-08 AI Engineering Disciplines#Example 2: AI code review (slide 15)]]). See [[Code Review Agents]].
- The workbook reuses the eleven layers as a symptom table with a first check per layer, for example Loop: a verifier outside the model and caps on iterations, turns and money ([[2026-10-13 Modern AI Engineering Workbook#Inputs and the diagnostic habit]]).
- The kitchen POC's planned guardrail loop (as of 2026-10-16) tags every failure with a `layer::` label chosen by symptom; clusters of labels show the weakest layer ([[2026-10-16 AI Kitchen Operating Model#Review-quality and guardrail loops]]).

## Related Ideas

- [[Encode Lessons in Structure]]: once the layer is known, the fix should go as low in the stack as possible (code and checks before prose).
- [[Software Factory]]: the factory POC designs use the same vocabulary (loop, harness, validation, evaluation).

## Open Questions

- The deck names no author. Its speaker notes tell the presenter to "point at the repo", so the examples are the presenter's own projects; the vault owner is the likely author, but the deck does not prove it ([[2026-10-08 AI Engineering Disciplines#Open Questions]]).
- The deck's evaluation slide has blank placeholders, so it gives no measured results ([[2026-10-08 AI Engineering Disciplines#Open Questions]]).
- The kitchen POC raw plan lists ten `layer::` labels, without evaluation ([[raw/software-factories/poteto-x-matt-pocock/ai-kitchen-operating-model]]). Inference: evaluation is left out because it measures the whole system rather than locating one failure.
