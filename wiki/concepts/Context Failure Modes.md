---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-05-18-anthropic-workshop-build-agents-that-run-for-hours]]"]
related: ["[[Context Engineering]]", "[[Context Rot]]", "[[Context Compaction]]", "[[Prompt Engineering]]", "[[Manus]]", "[[Lethal Trifecta]]", "[[LangChain]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[Retrieval-Augmented Generation]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[2026-05-18 Build Agents That Run for Hours]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Context Poisoning, Context Distraction, Context Confusion, Context Clash, Context Collapse, Context Anxiety]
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

## Examples

- Contradictory prompt rules, a form of clash, cost GPT-5 reasoning tokens and lower quality ([[2026-11-30 Prompt Engineering Research]]).
- Tool confusion in numbers: DeepSeek-v3 tool selection nearly always failed above 100 tools, and Llama 3.1 8B failed with 46 tools but succeeded with 19 ([[2026-11-30 Context Engineering Research]]).
- Factory's list of context bloat from tools: every MCP tool schema in every prompt, attention dilution, wrong tool picks between similar tools, and a window that "fills faster -> loss of evidence" through compaction; enterprises use hundreds of tools (Figma, Notion, Gmail, Drive, Slack) ([[2026-09-27 What It Actually Takes to Build a Software Factory]]).

## Related Ideas

- Breunig's fixes ("How to Fix Your Context", 2025-06-26): select (RAG, tool loadout; "RAG is very much alive"), quarantine, prune, summarize, offload ([[2026-11-30 Context Engineering Research]]). These map onto the techniques on [[Context Engineering]].
- [[Context Rot]] is the general length effect; these modes describe how it shows up. Inference.
- [[Context Compaction]] fixes distraction but can cause collapse ([[2026-11-30 Context Engineering Research]]).
