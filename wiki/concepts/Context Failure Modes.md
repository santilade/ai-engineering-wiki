---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]", "[[raw/software-factories/ai-engineer/2026-04-07-agentic-engineering-working-with-ai-not-just-using-it-brenda]]", "[[raw/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h]]", "[[raw/software-factories/ai-engineer/2026-08-11-claude-managed-agents-and-evolution-of-agentic-surfaces-gaga]]", "[[raw/self-hosting/ai-engineer/2026-10-10-small-models-big-results-training-a-finance-agent-for-under]]", "[[raw/retrieval/ai-engineer/2026-10-05-from-raw-documents-to-ai-ready-data-leo-platzer-jeff-koss]]"]
related: ["[[Context Engineering]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Prompt Engineering]]", "[[Manus]]", "[[Lethal Trifecta]]", "[[LangChain]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Retrieval-Augmented Generation]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-18 Build Agents That Run for Hours]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[2026-10-16 Why One AI Agent Isn't Enough]]", "[[CJ Avilla]]", "[[Multi-Agent Systems]]", "[[Generator-Evaluator Loop]]", "[[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]", "[[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]", "[[2026-10-05 From Raw Documents to AI-Ready Data]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents, retrieval]
aliases: [Context Poisoning, Context Distraction, Context Confusion, Context Clash, Context Collapse, Context Anxiety, Agentic Laziness, Goal Drift]
---

Named ways a long context makes an agent fail. Drew Breunig's four (poisoning, distraction, confusion, clash) are the common base, and later writers added context collapse, brevity bias and self-imitation ([[2026-11-30 Context Engineering Research]]; [[2025-07-02 LangChain Context Engineering for Agents]]).

## Explanation

Drew Breunig ("How Long Contexts Fail", 2025-06-22) named four failures ([[2026-11-30 Context Engineering Research]]):

- Poisoning: an error such as a hallucination enters the context and keeps being referenced. ([[2026-11-30 Context Engineering Research]])
- Distraction: the model over-focuses on a long history and neglects what it learned in training. ([[2026-11-30 Context Engineering Research]])
- Confusion: irrelevant content, such as too many tools, leads to worse answers. ([[2026-11-30 Context Engineering Research]])
- Clash: parts of the context contradict each other. ([[2026-11-30 Context Engineering Research]])

[[LangChain]]'s context-engineering post uses the same four ([[2025-07-02 LangChain Context Engineering for Agents]]).

Later additions:

- Context collapse and brevity bias (ACE paper): repeated summarization rewrites erode detail and drop domain insight ([[2026-11-30 Context Engineering Research]]).
- Self-imitation ([[Manus]]): uniform, repetitive context makes the agent copy its own pattern; "the more uniform your context, the more brittle your agent becomes". A 20-resume batch drifted this way ([[2026-11-30 Context Engineering Research]]).
- Context anxiety ([[Anthropic]] Applied AI, May 2026): near the end of its window the model "gets kind of nervous" and hurries to finish what it is doing. Anthropic reset context between sessions to work around it and dropped the resets once Opus 4.6 no longer showed it; the talk's slide calls it "largely gone" with Opus 4.5, while the speaker attributes "really bad context anxiety" to Opus 4.5 ([[2026-05-18 Build Agents That Run for Hours]]). Anthropic's prompting docs give the related advice to tell the model when the harness compacts, or it may wrap up early near the limit ([[2026-11-30 Claude Prompting Best Practices]]).
- The research notes also list lossy compaction, cache busting, unscoped hand-offs between agents, and untrusted content next to private data (the [[Lethal Trifecta]]) ([[2026-11-30 Context Engineering Research]]).

- Long-job failures ([[Anthropic]], October 2026; slide "On big jobs, agents struggle in three ways"): **agentic laziness**, where the agent "stops at 35 of 50 items and calls it done" because "As it fills up, 35 starts to look like done"; **self-preferential bias**, where it "grades its own work kindly" (see [[Generator-Evaluator Loop]]); and **goal drift**, where it "loses the original constraints along the way, most of all after compaction": "'Don't touch prod' is the kind of line that gets lost". Their fix is structural: one agent per item in a fresh context with code doing the counting, and the goal written into the plan once so each agent gets its brief straight from it ([[2026-10-16 Why One AI Agent Isn't Enough]]). See [[Multi-Agent Systems]].
- Budget anxiety: Anthropic does not tell agents their budget in Flows because "if you tell it the budget, Claude can get a little bit anxious" ([[2026-10-16 Why One AI Agent Isn't Enough]]). Inference: a cousin of context anxiety above.

![[raw/assets/software-factories/ai-engineer/2026-10-16-why-one-ai-agent-isnt-enough-and-how-to-run-1000-cj-avilla-h/01-15-24.jpg]]

## Examples

- Contradictory prompt rules, a form of clash, cost GPT-5 reasoning tokens and lower quality ([[2026-11-30 Prompt Engineering Research]]).
- Tool confusion in numbers: DeepSeek-v3 tool selection nearly always failed above 100 tools, and Llama 3.1 8B failed with 46 tools but succeeded with 19 ([[2026-11-30 Context Engineering Research]]).
- Factory's list of context bloat from tools: every MCP tool schema in every prompt, attention dilution, wrong tool picks between similar tools, and a window that "fills faster -> loss of evidence" through compaction; enterprises use hundreds of tools (Figma, Notion, Gmail, Drive, Slack) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Poisoning in practice (Brendan O'Leary, [[Kilo Code]], April 2026; slide "Once bad information enters the context window, the model treats it as ground truth — and builds on it"): task mixing, outdated comments (stale docs and TODOs), massive debug logs and compounding hallucinations. Steering a derailed agent back fails because the wrong turns stay in context and "you see those negative patterns creeping back in"; the fix is "Start a new session ... Don't try to fix it — reset it" ([[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]).
- Context anxiety, Applied AI slide (June 2026): "Sonnet 4.5 required harness edits to work around context anxiety": the agent rushed and skipped steps near the limit with headroom left; Opus 4.5 no longer showed it, and the context resets became overhead ([[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]]).
- Context flooding by the agent itself (Snorkel AI, June 2026): SQL agents issuing `SELECT *` fill their own context, next to schema hallucination and repeating a failed strategy instead of reading the error ([[2026-10-10 Small Models Big Results Training a Finance Agent for Under 500 Dollars]]).
- Context pollution in retrieval (Leo Platzer, Deasy Labs, 2026, vendor-run): near-duplicate copies cluster around the query and fill every top-k slot, and stale versions compete with current ones. He claims 30% stale or duplicated documents can mean up to 80% stale context; on 319 multi-hop questions, deduplicating 1,205 documents to 905 raised Recall@1 from 22.9% to 48.9%, and a stale twin had outranked the gold document 45.5% of the time ([[2026-10-05 From Raw Documents to AI-Ready Data]]).

## Related Ideas

- Breunig's fixes ("How to Fix Your Context", 2025-06-26): select (RAG, tool loadout; "RAG is very much alive"), quarantine, prune, summarize, offload ([[2026-11-30 Context Engineering Research]]). These map onto the techniques on [[Context Engineering]].
- [[Context Rot]] is the general length effect; these modes describe how it shows up. Inference.
- [[Context Compaction]] fixes distraction but can cause collapse ([[2026-11-30 Context Engineering Research]]).

## Open Questions

- Which model had context anxiety: [[2026-08-11 Claude Managed Agents and Evolution of Agentic Surfaces]] says Sonnet 4.5 had it and Opus 4.5 did not, matching the May slide ("largely gone" with Opus 4.5) but not Ash Prabaker's spoken remark that Opus 4.5 "exhibited really bad context anxiety" ([[2026-05-18 Build Agents That Run for Hours]]). Inference: Prabaker's remark is likely the slip.
