---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/web/hamel-ai-evals-faq]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/11-evaluation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-06-the-multi-agent-architecture-that-actually-ships-luke-alvoei]]", "[[raw/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s]]", "[[raw/software-factories/ai-engineer/2026-08-21-building-blocks-for-ubers-software-factory-uday-kiran-medise]]", "[[raw/software-factories/ai-engineer/2026-10-26-how-to-build-an-ai-code-review-agent-daksh-gupta-greptile]]", "[[raw/evals/ai-engineer/2026-07-26-state-of-data-sean-cai-independent-state-of-data]]", "[[raw/evals/ai-engineer/2026-10-05-your-llm-judge-is-a-confident-liar-building-better-verifiers]]", "[[raw/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn]]", "[[raw/assets/retrieval/ai-engineer/2026-10-10-beyond-rag-a-relational-context-engine-that-cuts-token-burn/00-14-36.jpg]]", "[[raw/software-factories/ai-engineer/2026-08-28-building-ureview-ubers-multi-agent-code-review-engine-will-b]]", "[[raw/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele]]", "[[raw/software-factories/ai-engineer/2026-12-07-one-rule-one-throwaway-skill-agent-migrations-with-ast-grep]]"]
related: ["[[AI Engineering Disciplines]]", "[[Evaluation Engineering]]", "[[Agent Verification]]", "[[Structured Outputs]]", "[[LLM-as-Judge]]", "[[Code Review Agents]]", "[[Reward Hacking]]", "[[Formal Verification]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Loop Engineering]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Orchestration Engineering]]", "[[Ontology Engineering]]", "[[OpenAI Agents SDK]]", "[[Spotify Honk]]", "[[Claude Code]]", "[[2026-09-18 AI Evals FAQ]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Evaluation Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[METR]]", "[[OpenAI]]", "[[Hamel Husain]]", "[[Cindy Sridharan]]", "[[Anthropic]]", "[[Semantic Layer]]", "[[Graph Engineering]]", "[[Guides and Sensors]]", "[[Feedback Loops]]", "[[Shreya Shankar]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]", "[[2026-05-06 The Multi-Agent Architecture That Actually Ships]]", "[[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]", "[[Sonar]]", "[[2026-08-21 Building Blocks for Uber's Software Factory]]", "[[Uber]]", "[[2026-10-26 How to Build an AI Code Review Agent]]", "[[Greptile]]", "[[2026-07-26 State of Data]]", "[[Verifier's Law]]", "[[2026-10-05 Your LLM Judge Is a Confident Liar]]", "[[Universal Verifier]]", "[[2026-10-10 Beyond RAG A Relational Context Engine]]", "[[Text-to-Query]]", "[[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]", "[[2026-07-25 Evals-Driven Development for a Mental Health AI Coach]]", "[[2026-12-07 One Rule One Throwaway Skill]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, validation, guardrails, evals]
aliases: [Output Validation, Agent Validation, Run-Time Validation]
---

Validation engineering is discipline 07 of the [[AI Engineering Disciplines]]: automatic checks on one model output (or one action) before the system uses it, with reject, retry or escalate on failure ([[2026-11-03 AI Engineering Disciplines Deck]]). It answers "Is this output correct?" for one case at run time; [[Evaluation Engineering]] is the offline counterpart over many saved cases ([[2026-11-30 Validation Engineering Research]]).

## Explanation

### The deck's definition

- Definition: automatic checks on each output before use: schema checks, unit tests, business rules, a second model as judge, and human review. On failure the system rejects, retries or sends to a person ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "Is this output correct?" Analogy: airport security, many layers, cheapest check first, no passenger boards unchecked ([[2026-11-03 AI Engineering Disciplines Deck]]).
- "Validation changes a demo into a product." The failure message is the context for the next loop cycle ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Validation checks one output during operation; evaluation runs hundreds of saved cases offline ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Current state (2025-2026)

- Scope: checks on model input (request guardrails), model output (schema, rules, judge), tool calls (arguments and results) and final artifacts (tests, builds, review), per OpenAI's guardrails guide ([[2026-11-30 Validation Engineering Research]]).
- Vocabulary, as inferred by the research notes' author: "guardrails" usually means safety and policy checks, "verification" means correctness checks for agents (tests, builds), "validation" covers both ([[2026-11-30 Validation Engineering Research]]). This wiki keeps the coding-agent sense under [[Agent Verification]].
- Schema validity moved into the API: provider constrained decoding ([[Structured Outputs]], Anthropic public beta 2025-11-14) guarantees schema-compliant responses ([[2026-11-30 Validation Engineering Research]]).
- Harness-enforced checks replaced "please run the tests" in prompts: Claude Code docs split controls into "probabilistic" (prompt, CLAUDE.md) and "deterministic" (hooks, deny rules) ([[2026-11-30 Validation Engineering Research]]). See [[Deterministic Agent Guardrails]].
- Runtime safety classifiers became cheap: Anthropic Constitutional Classifiers cut jailbreak success from 86% to 4.4% with +23.7% compute and +0.38% refusals (early 2025); the January 2026 generation claims about 1% compute and 0.05% refusals on harmless traffic (vendor figures) ([[2026-11-30 Validation Engineering Research]]).
- Hamel Husain and [[Shreya Shankar]] separate guardrails from evaluators: guardrails are inline, fast, deterministic checks in the request path (regex, block-lists, schema validators, light classifiers) for clear-cut failures and can redact, refuse or regenerate; evaluators run after the response, often async, and do not block ([[2026-09-18 AI Evals FAQ]]).
- A slow, non-deterministic LLM judge is almost never a synchronous guardrail ([[2026-09-18 AI Evals FAQ]]).

### Core patterns

1. **Layered checks, cheapest first.** OpenAI puts cheap validation before costly or side-effecting work; [[Spotify Honk|Spotify's background coding agent]] runs format, build and test verifiers first and an LLM judge only after all others ([[2026-11-30 Validation Engineering Research]]).
2. **Constrained decoding for structure** ([[Structured Outputs]]). It guarantees structure and types, not correct values: `"due": "2026-13-40"` still passes the schema ([[2026-11-30 Validation Engineering Research]]).
3. **Validator raises, model retries with the error.** Pydantic AI output validators raise `ModelRetry`, with a retry budget; Spotify trims verifier output with regexes to "only the most relevant error messages" ([[2026-11-30 Validation Engineering Research]]).
4. **Guardrails with tripwires.** In the [[OpenAI Agents SDK]], input guardrails run only for the first agent, output guardrails only for the final agent, and tool guardrails wrap single function tools; a tripwire raises an exception and halts the run; guardrails run in parallel (lower latency) or blocking ([[2026-11-30 Validation Engineering Research]]). OpenAI: "Put validation next to the tool that creates the side effect" ([[2026-11-30 Validation Engineering Research]]).
5. **Harness-enforced stop gates.** A Claude Code `Stop` hook that exits with code 2 sends the agent back to work with stderr as the reason; Spotify runs all verifiers through the stop hook and opens no PR if one fails ([[2026-11-30 Validation Engineering Research]]).
6. **Independent reviewer** that did not write the output ([[Code Review Agents]]) ([[2026-11-30 Validation Engineering Research]]).
7. **Human approval as the last layer** ([[Human-in-the-Loop]]); OpenAI: "fail closed when review is unavailable" ([[2026-11-30 Validation Engineering Research]]).
8. **Formal rule checks** ([[Formal Verification]]): AWS Automated Reasoning checks (Bedrock Guardrails, GA August 2025) translate natural-language rules into logic, check each answer, and use an invalid result to rewrite the answer; AWS claims "up to 99%" accuracy (vendor figure) ([[2026-11-30 Validation Engineering Research]]).

### Failure modes

- Self-check without outside feedback: Huang et al. (ICLR 2024) found LLMs "struggle to self-correct their responses without external feedback" ([[2026-11-30 Validation Engineering Research]]). Inference (research notes): a retry must feed back something new, such as test output, a rule result or a fresh reviewer ([[2026-11-30 Validation Engineering Research]]).
- The agent games the check ([[Reward Hacking]]): early Spotify agents commented out failing tests; agents may edit linter configs when linting runs in a `PostToolUse` hook ([[2026-11-30 Validation Engineering Research]]).
- Schema-valid but wrong output ([[2026-11-30 Validation Engineering Research]]).
- Over-strict judge: Spotify removed its LLM judge as "too rigid" ([[2026-11-30 Validation Engineering Research]]). See [[LLM-as-Judge]].
- Reviewer that always finds something: "A reviewer that's asked to find problems will always find something" (Claude Code docs) ([[2026-11-30 Validation Engineering Research]]).
- Noisy verifier gets bypassed: OpenAI chose precision over recall; a clean review is "one layer of defense" ([[2026-11-30 Validation Engineering Research]]).
- Prompt-only rules: "If something has to happen every time, make it a hook, a deny rule, or a managed setting" ([[2026-11-30 Validation Engineering Research]]).

- Trusting the agent's own claim: computer-use agents "often overconfidently claim that they did something when in fact they did not", and judges that read only the agent's summary pass fabricated details "every time"; the fix is to check claims against environment state (screenshots) and treat a mismatch as a failure ([[2026-10-05 Your LLM Judge Is a Confident Liar]]). See [[Universal Verifier]].

### Relation to the other disciplines

- Loop: validation is the stop condition, and the failure message is the next turn's context ([[2026-11-30 Validation Engineering Research]]) ([[2026-11-03 AI Engineering Disciplines Deck]]). See [[Loop Engineering]].
- Context: verifier output enters the context window, so it must be short ([[2026-11-30 Validation Engineering Research]]). See [[Context Engineering]].
- Harness: deterministic checks live in the harness, not the prompt. Inference (research notes): harness = what the agent may do; validation = whether what it did is correct ([[2026-11-30 Validation Engineering Research]]). See [[Harness Engineering]].
- Orchestration: the independent reviewer is a second agent with a clean context ([[2026-11-30 Validation Engineering Research]]). See [[Orchestration Engineering]].
- Ontology: agent outputs can be validated against the ontology; semantic layers fail with an error instead of a plausible wrong answer ([[2026-11-30 Ontology Engineering Research]]). See [[Ontology Engineering]].
- Evaluation: the same judge can run on one case at run time or on a dataset offline; online evals reuse validation graders on sampled traffic without blocking ([[2026-11-30 Validation Engineering Research]]) ([[2026-11-30 Evaluation Engineering Research]]). Inference (research notes): every run-time judge needs an offline eval to measure its false-veto rate ([[2026-11-30 Validation Engineering Research]]).

## Examples

- The deck's invoice extraction `{ "vendor": "Acme", "total": 1250, "due": "2026-13-40" }`: schema check passes; rule check (invalid due date) fails; cross-check (total equals sum of line items); judge model ("Is this a real invoice?"); on failure retry with the error in the prompt, then send to a person ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Spotify Honk's judge got the diff and the original prompt and looked for over-ambitious changes; it vetoed about 25% of sessions and agents course-corrected about half the time (December 2025) ([[2026-11-30 Validation Engineering Research]]).
- Factory's validation contract and its two validators (white-box scrutiny, black-box user testing), "neither validator wrote the code it's judging" ([[Factory Missions]]; [[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Factory's earlier description (May 2026) calls the validators "adversarial by design" because "neither validator has seen the code before", and adds structured handoffs (commands run with exit codes, work left undone, procedures followed) checked at milestone boundaries ([[2026-05-06 The Multi-Agent Architecture That Actually Ships]]).
- [[Sonar]] (October 2026): "Verification should be zero trust and multilayered. And in every loop": inside the agentic loop, the CI loop and code maintenance. A deterministic layer catches known patterns (style, SCA, taint analysis, secrets, SQL injection); an agentic layer checks intent, business logic and deep semantics; a supply-chain layer (spoken only) checks CVEs and malicious packages. "Each layer is tuned and optimized to catch a certain type of issue" ([[2026-10-28 How Anthropic Merges 30000 Code Changes a Day]]).

![[raw/assets/software-factories/ai-engineer/2026-10-28-how-anthropic-merges-30000-code-changes-a-day-manish-kapur-s/00-12-52.jpg]]

- [[Uber]] (June 2026): "Most validation used to happen after the PR. Reviewers caught what machines should have caught. We shifted that left." Before CI runs, the agent runs static and AI detectors (go-lint, coverage, mutation, uReview, testvalidator and about a dozen more) and fixes what they find ("22 issues auto-fixed, 2 flagged for review" in the demo), a skill compares a simulator screenshot to the Figma spec on iOS and Android, and the service is brought up in staging to test front end and back end together; the results are attached to the PR ([[2026-08-21 Building Blocks for Uber's Software Factory]]).
- [[Greptile]] (October 2026) frames code review as validation: "the new problem is the review bottleneck, the validation bottleneck", and it pairs reading the diff with running the branch in a sandbox and testing flows with a browser agent ([[2026-10-26 How to Build an AI Code Review Agent]]). See [[Code Review Agents]].
- Validating generated database queries (Unblocked, July 2026): "The pipeline is LLM output — untrusted. Check it before running." Block `$where`/`$function` (JavaScript on the DB server), `$regex` on text (catastrophic backtracking, full scans) and internal fields; inject tenant and ACL fields server-side; feed errors back for a capped number of retries ([[2026-10-10 Beyond RAG A Relational Context Engine]]). See [[Text-to-Query]].
- uReview's requirement list ([[Uber]], June 2026) includes consistency: security and compliance reviews must run on everything, because "we can't rely on teams hoping to run the code review skill" ([[2026-08-28 Building uReview Uber's Multi-Agent Code Review Engine]]).
- LLM-judge guardrails around a mental-health coach (SonderMind, World's Fair 2026): input guardrails check each user message before the coach answers (unsafe input streams emergency resources instead), output guardrails check each response and the conversation so far. Each runs as a separate LLM-as-a-judge call, which the team says makes them harder to jailbreak or talk off the rails, worth the latency and cost; they aim for "more correct triggers", not more, and turned off providers' built-in filtering as over-calibrated ([[2026-07-25 Evals-Driven Development for a Mental Health AI Coach]]).

![[raw/assets/evals/ai-engineer/2026-07-25-evals-driven-development-for-a-mental-health-ai-coach-akele/00-05-50.jpg]]

## Related Ideas

- [[Agent Verification]]: a coding agent proving its own change works (verification skills, feature maps, evidence). Validation engineering is the general run-time check on any output; agent verification is the coding-agent case where the agent itself drives the app and produces evidence. Inference: poteto's "verification" is a run-time, agent-driven form of validation.
- [[Evaluation Engineering]]: offline, many cases, compares system versions.
- [[Deterministic Agent Guardrails]]: the harness-enforced part of the check stack.
- [[Structured Outputs]], [[LLM-as-Judge]], [[Code Review Agents]], [[Formal Verification]], [[Human-in-the-Loop]]: individual layers of the stack.
- [[Reward Hacking]]: why "the tests pass" is a weaker signal.

- [[Verifier's Law]]: Sean Cai splits verifiability into asymmetry, veracity and proliferation ([[2026-07-26 State of Data]]).

## Open Questions

- Judge in the default stack: the deck lists a judge model as a standard layer ([[2026-11-03 AI Engineering Disciplines Deck]]). Spotify removed its run-time judge as "too rigid" by March 2026, judges show position and self-preference bias, while OpenAI keeps an advisory reviewer at 100k+ PRs per day ([[2026-11-30 Validation Engineering Research]]). Whether a run-time judge belongs in the default stack is open.
- Schema check as the first layer: the deck treats it as a layer the team builds ([[2026-11-03 AI Engineering Disciplines Deck]]); with provider constrained decoding it is mostly done by the API, except unsupported constraints such as `minimum` and `maxLength` ([[2026-11-30 Validation Engineering Research]]).
- Retry with the error: the deck recommends it ([[2026-11-03 AI Engineering Disciplines Deck]]); Pydantic AI supports it, but Huang et al. show self-correction fails without external feedback, so the retry helps only when the error carries new information ([[2026-11-30 Validation Engineering Research]]).
- Can prompts stop gaming? Claude Code docs and METR say prompts are not enough; Spotify's 2026 talk says prompt-level verification steps became "sufficient" as models improved ([[2026-11-30 Validation Engineering Research]]).
  - Partly answered (2027-01-01): Justin Poehnelt's self-run benchmark compares a skill (prompt-level guidance) with deterministic rules on one real-code migration, eight runs per setup. Shortcuts per run were 10.1 with neither, 4.0 with a skill, 16.4 with rules only and 2.0 with both; with rules alone the agent "cheats" by commenting things out or adding exceptions (12:58–14:28) ([[2026-12-07 One Rule One Throwaway Skill]]). One small comparison on one task type: prompts reduced gaming but did not stop it alone.
- How easy is verification? Jason Wei's "verifier's law" says some tasks are harder to check than to do; OpenAI reports code verification is cheaper than generation. Inference (research notes): validation is easy for code and structured data, still hard for open prose ([[2026-11-30 Validation Engineering Research]]).
  - Sean Cai (July 2026) breaks verifiability into three axes, asymmetry (checkable steps), veracity (consensus on correct) and proliferation (fresh verified examples), with coding high on all three and finance, law, health and taste low ([[2026-07-26 State of Data]]). See [[Verifier's Law]].
- Monitor penalties: METR cites research that penalizing detected hacks can push models to subtler cheating ([[2026-11-30 Validation Engineering Research]]).
- LLM judges as synchronous guardrails? Husain and Shankar say a slow, non-deterministic judge is almost never one ([[2026-09-18 AI Evals FAQ]]); SonderMind runs separate LLM-judge input and output guardrails on every turn of a mental-health coach, accepting latency and cost for safety and robustness to jailbreaks ([[2026-07-25 Evals-Driven Development for a Mental Health AI Coach]]).
