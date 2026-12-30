---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-05-30-how-i-deleted-95-of-my-agent-skills-and-got-better-results-n]]", "[[raw/software-factories/ai-engineer/2026-09-18-total-recall-agent-memory-and-harness-engineering-ignacio-ma]]", "[[raw/software-factories/ai-engineer/2026-07-25-loop-engineering-from-first-principles-kyle-mistele-humanlay]]"]
related: ["[[Loop Engineering]]", "[[LangChain Deep Agents]]", "[[Harness Engineering]]", "[[Inner Loop and Outer Loop]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Ralph Loop]]", "[[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]", "[[Case Harness]]", "[[2026-09-18 Total Recall Agent Memory and Harness Engineering]]", "[[2026-07-25 Loop Engineering from First Principles]]", "[[Agentic Control Loops]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, agent-loop]
aliases: [Doom Loops, Loop Detection, Stuck Detector]
---

A doom loop is an agent stuck repeating the same edit or the same failing tool call. Harnesses detect it by counting edits per file or by fingerprinting recent tool calls, then tell the agent to change approach ([[2026-11-30 Loop Engineering Research]]).

## Explanation

- [[LangChain Deep Agents]] `LoopDetectionMiddleware` counts edits per file and tells the agent to reconsider after N edits; it targets doom loops of 10+ similar edits ([[2026-11-30 Loop Engineering Research]]).
- Fingerprinting: hash each (tool name, normalised arguments) pair, track a sliding window of recent calls, then tell the agent to "try a fundamentally different approach". The OPENDEV terminal-agent paper (arXiv 2603.05344) and open-source detectors such as Hugging Face's ml-intern `doom_loop.py` use this ([[2026-11-30 Loop Engineering Research]]).
- OPENDEV catches stuck loops within 3 repetitions in a window of the 20 most recent calls; it found plain iteration counters "too coarse" (via a secondary summary) ([[2026-11-30 Loop Engineering Research]]).
- "When Agents Do Not Stop" (arXiv 2607.01641, July 2026) studies infinite agentic loops; the notes saw only the abstract ([[2026-11-30 Loop Engineering Research]]).
- Practitioners list a stuck detector as one of four requirements for any unattended run, next to an exit predicate, an external verifier and a budget ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- Deck: stop the "make the tests pass" loop when the same error appears two times in sequence, or after 5 cycles ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Steve Kinney reported a summariser that cost $437 after listing one directory 14,000 times ([[2026-10-13 Modern AI Engineering Workbook]]). Inference: this is a doom loop that no detector caught.
- Detection after the run: [[Case Harness|Case]]'s retro agent reads session transcripts and flags the same tool call made three times in a row with nothing changed, "getting in a doom loop", then writes a hint into memory for the next run ([[2026-05-30 How I Deleted 95 Percent of My Agent Skills]]).

- Patience budget ([[Ignacio Martinez]], [[Oracle]], 2026): the harness needs a cutoff "because we don't have infinite money"; for the model in his workshop 8 to 12 tool calls before giving up worked, depending on the model's accuracy. He holds it in "a hysteresis variable that holds the amount of patience that the harness will get with the model" ([56:41](https://www.youtube.com/watch?v=xs-ob87TTzg&t=3401s)) ([[2026-09-18 Total Recall Agent Memory and Harness Engineering]]). Inference: a fixed cap, the coarse counter the research notes warn about, though tuned per model.

## Related Ideas

- [[Loop Engineering]]: doom loops are one of its main failure modes, next to stopping too early and having no cap ([[2026-11-30 Loop Engineering Research]]).
- [[Harness Engineering]]: loop detection runs in the harness as middleware, not in the prompt ([[2026-11-30 Loop Engineering Research]]).
- Inference: at the level of PRs, [[Kyle Mistele]]'s failure cases are the same shape: a loop without a tuned controller makes too large or wrong a change, "and if you put that in a loop, you're in trouble pretty quickly", and loop PRs stacked up and conflicted while the team was away until a one-open-PR rule stopped new runs ([[2026-07-25 Loop Engineering from First Principles]]). See [[Agentic Control Loops]].

## Open Questions

- Deck vs notes: the deck detects a stuck loop by "the same error two times in sequence" plus a 5-cycle cap; the research notes say counters are "too coarse" and use fingerprint windows or per-file edit counts ([[2026-11-30 Loop Engineering Research]]).
