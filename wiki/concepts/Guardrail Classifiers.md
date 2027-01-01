---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]", "[[raw/self-hosting/ai-engineer/2026-05-19-what-breaks-when-you-build-ai-under-sovereignty-constraints]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/security/ai-engineer/2026-10-27-300-agents-60-people-how-we-secured-our-own-ai-agents-aiden]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/self-hosting/ai-engineer/2026-09-19-weight-folding-cuda-streams-and-the-bug-that-made-my-model-s]]", "[[raw/self-hosting/ai-engineer/2026-11-21-what-runs-where-local-ai-in-production-ahmad-osman-osmantic]]", "[[raw/security/ai-engineer/2026-07-13-ive-never-seen-anything-scarier-than-an-llm-with-tool-calls]]", "[[raw/product/ai-engineer/2026-08-28-productionizing-llm-gateways-architecture-tradeoffs-and-hard]]"]
related: ["[[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]", "[[Prompt Injection]]", "[[Deterministic Agent Guardrails]]", "[[LLM-as-Judge]]", "[[Agent Permissions]]", "[[Model Gateway]]", "[[Agent Security]]", "[[Fine-Tuning]]", "[[Small Language Models]]", "[[Self-Hosted Inference]]", "[[NVIDIA]]", "[[Simon Willison]]", "[[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]", "[[2026-11-21 What Runs Where Local AI in Production]]", "[[Lethal Trifecta]]", "[[Agents Rule of Two]]", "[[Ahmad Osman]]", "[[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]", "[[Formal Verification]]", "[[2026-08-28 Productionizing LLM Gateways]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, guardrails, prompt-injection, fine-tuning, self-hosting, product]
aliases: [Safety Classifier, Safety Classifiers, Guardrail Classifier, Prompt Injection Classifier, Injection Classifier, Injection Detector, Prompt Injection Detection, Safety Discriminator, Discriminators, Learned Guardrails, Input Filters, PangolinGuard, ModernBERT Guardrail, Prompt Guard, Llama Guard]
---

A guardrail classifier is a small trained model that labels an input or output (safe/unsafe, injected/benign) at a checkpoint around an LLM, fast enough to run on every request. Unlike [[Deterministic Agent Guardrails]], it is learned and probabilistic: it can catch injections no rule describes, but it misses some and can be fooled. The sources treat it as one layer in depth, not a boundary ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]) ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- Where it sits: at least on user input and model response; with more autonomy also on retrieved chunks, MCP tool descriptions, context and memory, and agent plans. "The more autonomy, the more checkpoints are needed" (Diego Carpintero, April 2026) ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).
- Why a classifier and not a judge: checking is classification, and an encoder reads the whole input in one forward pass and decides from its CLS token, about 35 ms per check in Carpintero's fine-tuned ModernBERT, while several [[LLM-as-Judge]] checks per request "compound" into seconds. It can be retrained in hours as attacks change, and self-hosted so requests and intermediate steps do not leave the network or cost tokens ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).
- Long context matters for guardrails: some attacks are local (a gibberish suffix, a line in an issue title), others only show in a long tool description or plan; ModernBERT's 8,192-token window (local plus periodic global attention) covers roughly 10–20 pages per check without truncation ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).
- Learned versus deterministic: a classifier's verdict is a probability. For actions, Ahmad Osman's line on [[Agent Permissions]] applies: "a probability is not a permission", a classifier may route but the irreversible step needs a deterministic check ([[2026-11-21 What Runs Where Local AI in Production]]). Inference: a guardrail classifier is a sensor that lowers the rate of attacks reaching the model; the hard limits on what a successful attack can do still come from permissions, sandboxes and the [[Lethal Trifecta]].
- Why learned checks at all: "safe answer" and "proper question" are not mathematical properties, so no formal proof of them can be written; hence LLM judges and alignment baked into weights, which are routinely jailbroken (Erik Meijer, July 2026). He moves the formal check to the agent's actions, where a policy can be stated ([[2026-07-13 Never Seen Anything Scarier Than an LLM With Tool Calls]]); see [[Formal Verification#Proof-Carrying Plans]].

## Examples

- PangolinGuard (Carpintero, AI Engineer Europe, April 2026): ModernBERT-large (395M) fine-tuned on InjectGuard (75K prompts from 20 open sources) with a two-class head; bf16 and fused AdamW; 84.7% accuracy on BIPIA, NotInject, WildGuard-Benign and PINT at 35 ms per check (speaker's own run); the recipe is on [[Fine-Tuning]] and the architecture on the source page ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).
- deepset's sovereign agent (May 2026): NVIDIA's NemoGuard 8B content-safety model, self-hosted, routes each input to "safe" or "unsafe" before the agent runs, with an output guardrail against leaks ([[2026-05-19 What Breaks When You Build AI Under Sovereignty Constraints]]).
- Claude Code auto mode: a server-side prompt-injection probe scans tool outputs before a transcript classifier checks each action; Meta ships Llama Firewall and Prompt Guard as input filters next to the [[Agents Rule of Two]] ([[2026-11-30 Harness Engineering Research]]).
- Runlayer (vendor, October 2026): inbound classifiers for injected instructions at its gateway, alongside outbound PII rules and blocks on private reads, "none fully effective" ([[2026-10-27 300 Agents 60 People How We Secured Our Own AI Agents]]).
- Policy models as one job type (September 2026 slide): "check policy" with Llama Guard 3, ShieldGemma or NemoGuard, next to embedders and rerankers, in a fleet of small self-hosted models ([[2026-09-19 Weight Folding CUDA Streams and the Bug That Made My Model Speak Backwards]]).
- A bypass (Andrey Rybka, Bloomberg, 2026): a guardrail checked the plain text of a Morse-code request but not the decoded instruction, which told a trading bot to move about 3 billion tokens; the fix was a deterministic invocation broker, human approval and hard limits ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- Operating guardrails as a dependency (Kanish Manuja, Twilio, June 2026): a guardrail can go down like a provider, so each needs a fail-open or fail-closed default (a toxicity filter can fail open; "the default choice should be the worst case that you can live with"), a hard time budget so the check never becomes the app's latency, a fallback (secondary check or cached decision), and a placement: pre-hook (safest, serial latency), in parallel with the model gating the response (his preferred default; do not stream structured output then) or post-hook (output monitoring and audit) ([[2026-08-28 Productionizing LLM Gateways]]).

## Related Ideas

- [[Prompt Injection]]: the main target; the sources agree detection helps but the defense is architectural.
- [[Deterministic Agent Guardrails]]: code-enforced checks; the classifier is the learned counterpart.
- [[LLM-as-Judge]]: the slower, more flexible option at the same checkpoints.
- [[Model Gateway]]: a natural place to run classifiers on every call.
- [[Small Language Models]] and [[Self-Hosted Inference]]: guardrail models are small, cheap and usually self-hosted.

## Open Questions

- How good is good enough? Carpintero reports 84.7% accuracy and calls it "a baseline" ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]); [[Simon Willison]] calls catching "95% of attacks" "very much a failing grade" ([[2026-11-30 Harness Engineering Research]]). No source in the wiki reports a guardrail classifier's false-negative rate against adaptive attackers, which is what decides its worth as a security control.
- Classifier against judge: Carpintero argues encoders beat LLM-as-judge on latency and retraining cost ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]), while Claude Code's action check is an LLM (Sonnet 4.6) behind a fast first stage ([[2026-11-30 Harness Engineering Research]]); no source compares the two on the same attacks.
- Encodings and transforms: the Morse-code bypass shows a classifier on raw text can miss an instruction the model decodes ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]); no source says how classifier guardrails handle encoded or multi-turn attacks.
