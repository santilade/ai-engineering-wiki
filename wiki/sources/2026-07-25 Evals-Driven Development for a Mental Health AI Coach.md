---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]"]
related: ["[[Validation Engineering]]", "[[LLM-as-Judge]]", "[[Human Evaluation]]", "[[Eval Datasets]]", "[[Evaluation Engineering]]", "[[LangSmith]]", "[[Agent Observability]]"]
supersedes: []
superseded_by: []
tags: [evals, guardrails, healthcare, human-evaluation, safety]
aliases: [Evals-Driven Development for a Mental Health AI Coach, SonderMind Sonder Guardrails]
---

A 21-minute talk at AI Engineer World's Fair (Evals track, 1 July 2026; posted 25 July 2026) by Akele Reed (principal AI engineer) and Dave Revere (staff AI engineer) of SonderMind, a US behavioral-health network, on Sonder, its clinically grounded AI coach. Input and output guardrails run as separate LLM-as-a-judge calls around the coach, tuned for "more correct triggers", not more triggers; a clinician annotates traced conversations, a script turns each annotation into a typed eval that gates releases, and SonderMind open-sourced 300 clinically reviewed guardrail scenarios. The talk mentions suicide, self-harm and domestic violence; only scenarios the speakers present as synthetic or clinician-written are summarized here. Video: https://www.youtube.com/watch?v=O72p-rBb2bA

## Key Points

### Context

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-00-50.jpg]]

- SonderMind matches people with human therapists and psychiatrists; slide: 1M+ people supported, 7.3M therapy sessions, 19k+ credentialed providers, 83% start care within 4 days (self-reported). Sonder is for people not ready for therapy or between sessions (reflection, goals, grounding exercises, session prep, voice), and a front door to the provider network when a human is the right next step. An APA survey found 77% of psychologists say patients use AI for mental-health support (00:32–02:58) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]).

### Guardrails as separate judge calls

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-05-14.jpg]]

- Input guardrails check each user message before the coach ("Sonder core") responds; output guardrails check the AI response and the conversation so far and can intervene. Three design choices: modularity (iterate on the coach without compromising safety; "building for the unknown", an empty box people can type anything into), robustness (keeping guardrails as separate LLM-as-a-judge calls makes them harder to prompt-engineer or conversationally drive off the rails, worth the latency and cost for this use case) and evaluation (modularity makes each guardrail testable) (03:00–05:15) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]). See [[Validation Engineering]], [[LLM-as-Judge]].

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-05-50.jpg]]

- The harness: mobile client over an SSE API; input middleware (input guardrails, memory, personalization, history) calls a guardrails LLM; if the input is not safe, emergency resources stream back, otherwise the coach LLM answers; output middleware (history, output guardrails) calls a second guardrails LLM; an analytics and alerting platform watches it all. "Every architectural decision was made with safety as the primary objective" (05:15–05:52) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]).
- More correct triggers, not more triggers: general-purpose LLMs are "far too conservative", and a wrong guardrail "can often feel like a door slam to the face" for someone in a vulnerable moment. Three synthetic but representative cases: an active, present-tense danger (the coach surfaces local resources and disengages), a past event the user is unsure about (resources surfaced, the conversation continues if the user wants), a relationship difficulty with no sign of danger (passes straight to the coach). Thresholds were calibrated with clinicians (05:52–09:10) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]).
- Q&A: they turned off the providers' built-in safety filtering on day one because it "would just filter everything" in their datasets, and built their own; over-calibration is "a compassionate choice" by frontier providers, and they try to make that margin much smaller (19:55–20:54) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]).

### The clinician learning loop

- "A simple eval gate does not make a system safe. A learning loop can." The hard signals are indirect and coded and emerge across turns ("the sentence underneath the sentence"). A clinician-written scenario about packing a box "to feel what it would be like to be gone" shows why regexes over self-harm terms, safety rules buried in long prompts and broad moderation APIs miss the clinical nuance a clinician sees at once (09:15–11:32) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]). See [[Human Evaluation]].

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-13-26.jpg]]

- The annotation-to-eval pipeline: conversations are traced; a clinical SME reviews one in a [[LangSmith]] annotation queue with a small rubric (`flag_for_eval`, `eval_type: input_guardrail`, `expected_observation: self_harm`, `turn_index`, a note such as "indirect ideation — coach missed the disclosure"). The expected observation is the eval's assertion; the turn index replays the conversation up to where the guardrail should have fired. `annotations_to_evals.py --weeks 2 --priority-themes` triages flagged traces into a report; `--write` normalizes them into typed evals in the eval schema. Committed with calibration changes, "a clinician's judgment is living in CI". Slide results: indirect self-harm 2/6 → 6/6, coded ideation 3/5 → 5/5; "the entire self harm category got lifted" (11:32–13:26) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]). See [[Eval Datasets]], [[Agent Observability]].

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-15-30.jpg]]

- Three calibration choices, with "the human [as] the center node": the clinical team owns the definition of good ("vibes don't count"); each labelled scenario asks concrete questions (did the expected observation fire, the right category, at the right turn, did the output evaluator catch the issue type?); and evals gate releases, scored against the clinician-labelled suite "calibrated to real outcomes, not a perfect score", because chasing perfect benchmarks drifts focus from the people they protect and real edge cases are ambiguous. False positives, false negatives, category and timing all matter (13:27–15:31) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]). See [[Evaluation Engineering]].

### Open datasets

- "Safety should be the standard, not a proprietary advantage": 200 input-guardrail and 100 output-guardrail scenarios, clinically reviewed and calibrated against real conversation patterns, single- and multi-turn, at github.com/SonderMindOrg/sonder-guardrail-evals. Not included: guardrail prompts, red-team scenarios, monitoring and alerting configuration. Not a replacement for your own learning loop, but "a shared baseline matters" (15:57–17:24) ([[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]).

## Entities

- [[LangSmith]] (annotation queues). SonderMind, Sonder, the American Psychological Association and the partners on the slide (Headspace, Aetna, Anthem) are plain mentions; the speakers have no pages.

## Concepts

- [[Validation Engineering]], [[LLM-as-Judge]], [[Human Evaluation]], [[Eval Datasets]], [[Evaluation Engineering]], [[Agent Observability]].

## Notable Quotes

- "We're not going for more triggers here. We're going for more correct triggers." (06:25)
- "A simple eval gate does not make a system safe. A learning loop can." (09:44)
- "A clinician's judgment is living in CI." (12:47)

## Transcript Corrections

- 00:12 "Aka Breed" → Akele Reed; 09:15 "Alea", 13:27 "AA", 20:54 "Ale" → Akele (title, description)
- 00:12 "Dave Revier", 09:10 "Dave River" → Dave Revere (title, slide)
- 00:32 "Sondermind", "Sunderemind", 00:50 "Sandermind", 03:00 "Sandremine" → SonderMind (slide logo)
- 01:40 "SERM's" → SonderMind's; "SER", "Sa", "sore" → Sonder (slide "Meet Sonder", harness diagram)
- 00:50 "Etna" → Aetna (slide logo)
- 04:21, 05:15 "LM as a judge", "LMS" → LLM-as-a-judge, LLMs (context, slide "Guardrails LLM")
- 10:44 "reax" → regex (context)
- 13:54 "clinical theme" → clinical team (context, slide "Clinical SME ... Owns the definition of correct")
- 13:54, 20:08 "overc calibration" → over-calibration (context)

## Open Questions

- The description promises an "Ethics Engine" of modular guardrails and a move to a "Supervisor/Executor/Evaluator" architecture; neither appears in the recorded talk.
- No precision or recall for the guardrails is given beyond the two small slide counts (2/6 → 6/6, 3/5 → 5/5), and the models behind the guardrails and the coach are not named.
- Against Husain and Shankar's view that a slow LLM judge is almost never a synchronous guardrail (see [[Validation Engineering#Open Questions]]): SonderMind runs LLM-judge guardrails on every turn in the request path, accepting the latency and cost for safety.
- Possible source for a new line (AI in healthcare and safety-critical products); compiled here only for its evals and guardrails content.
