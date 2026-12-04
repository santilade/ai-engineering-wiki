# Context engineering: state of practice (research notes)

Compiled by Claude (web research) on 2026-11-30 for the AI Engineering Disciplines deck. Secondary source: every claim links to the page it came from.

Note: the vault already holds Karpathy's post, LangChain's "Context engineering for agents" and Anthropic's "Effective context engineering". These notes add sources that complement them.

## Definition and scope

- Context engineering selects what goes into the context window for each model call (instructions, facts, history, tool definitions, tool results) and what stays out. The deck frames it as "What data does the model need?" (Deck slide 4, not a web source.)
- Google's ADK team gives the most precise current definition: "Context is a compiled view over a richer stateful system." Sessions, memory and artifacts are the sources; ordered processors are the compiler; the working context is the per-call output. ([Google Developers Blog: context-aware multi-agent framework](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- Drew Breunig's summary of the stakes: "Every token in the context influences the model's behavior, for better or worse." ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- Chroma's report ends with the same claim from data: how information is presented in the window matters as much as whether it is present. ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot))

## What changed in 2025-2026

- **Long windows proved not to be enough (mid-2025).** Chroma tested 18 models (Claude, GPT, Gemini, Qwen) and found performance falls as input grows in every experiment, even on simple tasks: "models do not use their context uniformly." ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot)) The term "context rot" came from a Hacker News comment; Simon Willison put the decline around 100k tokens for Gemini 2.5. ([Simon Willison: context rot](https://simonwillison.net/2025/Jun/18/context-rot/))
- **A vocabulary of failures appeared.** Breunig named four: poisoning, distraction, confusion and clash. ([Breunig: How long contexts fail](https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html))
- **Production write-ups set the patterns.** Manus (July 2025) made KV-cache hit rate the key metric and the file system the external context. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)) HumanLayer (August 2025) described "frequent intentional compaction" for coding agents. ([HumanLayer: advanced context engineering](https://humanlayer.dev/blog/advanced-context-engineering))
- **Vendors moved context management into the API (late 2025 to 2026).**
  - Anthropic shipped context editing (clears stale tool results) and the memory tool on 2025-09-29. ([Anthropic: context management](https://www.anthropic.com/news/context-management))
  - Anthropic shipped server-side compaction in beta (`compact_20260112`, header `compact-2026-01-12`); the docs say server-side compaction is generally preferred over client-side SDK compaction. ([Claude docs: compaction](https://platform.claude.com/docs/en/build-with-claude/compaction.md); [Claude docs: context editing](https://platform.claude.com/docs/en/build-with-claude/context-editing))
  - OpenAI's Responses API offers server-side compaction via `context_management` with `compact_threshold`, and a stateless `/responses/compact` endpoint that returns an encrypted compaction item. ([OpenAI docs: compaction](https://developers.openai.com/api/docs/guides/compaction))
- **Tool definitions became a context problem.** Anthropic saw tool definitions use 134K tokens before optimization; one Jira server alone uses about 17K. Its Tool Search Tool (2025-11-24) loads deferred tools only when found. ([Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- **"Code mode" moved data out of context.** Anthropic (2025-11-04) showed MCP servers exposed as code files on a filesystem; the agent writes code that filters data before it reaches the model. ([Anthropic: code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- **Just-in-time discovery became the default in coding agents (2026).** Cursor (2026-01-06) calls it "dynamic context discovery": "we've found success by providing fewer details up front." ([Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery))
- **Research formalized evolving contexts.** The ACE paper (October 2025, ICLR 2026) treats context as an evolving "playbook" built by generate, reflect and curate steps. ([ACE, arXiv 2510.04618](https://arxiv.org/abs/2510.04618))

## Core techniques and patterns

- **Select (RAG and tool loadout).** Retrieve only relevant facts and only relevant tools. Breunig says RAG is "very much alive". ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- **Isolate (context quarantine).** Give subtasks their own thread or sub-agent. ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html)) ADK scopes by default: in agents-as-tools the callee gets a focused prompt with no history; in agent transfer `include_contents` sets how much history passes, and earlier messages are reframed so a new agent does not mistake another agent's actions for its own. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **Prune and clear.** Remove stale tool results and thinking blocks (Anthropic context editing). ([Anthropic: context management](https://www.anthropic.com/news/context-management)) The Provence pruner cut 95% of a Wikipedia article and kept the relevant part. ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- **Compact (summarize).** Replace old turns with a summary once a threshold is reached. ADK compacts asynchronously over a sliding window and writes the summary back to the session log. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)) OpenAI advises compacting "after major milestones". ([OpenAI GPT-5.6 guidance](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6))
- **Frequent intentional compaction.** HumanLayer designs the whole workflow (research, plan, implement) around context, keeping window use in the 40-60% range and writing progress to a markdown artifact between phases. ([HumanLayer: advanced context engineering](https://humanlayer.dev/blog/advanced-context-engineering)) Dex Horthy said the research-plan-implement sequence may change; compaction and avoiding overloaded windows are the lasting principles. ([AI Engineer talk page](https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases))
- **Offload to files with restorable handles.** Manus drops a web page's content but keeps its URL, drops a document but keeps its path. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)) Cursor writes long shell and MCP outputs to files and lets the agent `tail` or `grep` them; after summarization the agent gets a link to the full chat-history file to recover lost details. ([Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery)) ADK keeps large files as named, versioned artifacts and loads them only on request. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **Design for the KV cache.** Keep the prefix stable (no second-precision timestamp at the top), keep context append-only, serialize JSON deterministically. Mask tools with logits instead of removing them mid-task. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)) ADK puts stable content first and dynamic content last, with a "static instruction" primitive. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **Recitation.** Manus rewrites a todo.md so the global plan sits at the end of the context, where attention is strongest. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **Keep errors in.** "Erasing failure removes evidence. And without evidence, the model can't adapt." ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **Add controlled variation.** Uniform, repetitive context makes the agent imitate itself; "the more uniform your context, the more brittle your agent becomes." ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **Progressive disclosure of tools and skills.** Tool search with `defer_loading` (keep the 3-5 most used tools always loaded). ([Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use); [Claude docs: tool search tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool)) Cursor syncs MCP tool descriptions to a folder so only names load up front. ([Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery))
- **Agentic search instead of a pre-built index (coding agents).** Boris Cherny reportedly said early Claude Code used RAG with a vector index, but "agentic search" (glob and grep) worked better; reasons given were index staleness, complexity and privacy. He admitted the evidence was "mostly vibes". This is relayed by secondary sources. ([officechai summary](https://officechai.com/ai/claude-researcher-explains-how-agentic-search-performed-better-than-rag-for-code-generation/); [labuladong: why coding agents don't use RAG](https://labuladong.online/en/interview/agent/coding-agent-rag/))

## Tools, frameworks and standards

- **Anthropic:** context editing, memory tool, server-side compaction, tool search tool, programmatic tool calling. ([Anthropic: context management](https://www.anthropic.com/news/context-management); [Claude docs: compaction](https://platform.claude.com/docs/en/build-with-claude/compaction.md); [Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- **OpenAI:** Responses API with `previous_response_id`, server-side compaction and `/responses/compact`. ([OpenAI docs: compaction](https://developers.openai.com/api/docs/guides/compaction))
- **Google ADK:** working context / session / memory / artifacts tiers, processors, compaction, `include_contents`, `LoadArtifactsTool`. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **MCP plus code execution** ("code mode") and **Agent Skills** (SKILL.md, progressive disclosure). ([Anthropic: code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp); [Agent Skills spec](https://agentskills.io/home))
- **Benchmarks:** Chroma's context-rot code is public on GitHub for replication. ([Chroma context-rot repo](https://github.com/chroma-core/context-rot))

## Numbers and evidence

- Chroma, LongMemEval subset: every model scored notably higher with a focused prompt (~300 tokens) than with the full prompt (~113k tokens). ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot))
- Chroma, surprise result: shuffled haystacks beat coherent ones in all 18 models: "structural coherence consistently hurts model performance." One distractor lowers accuracy; four lower it more. ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot))
- Tool count: DeepSeek-v3 tool selection became critical above 30 tools and nearly always failed above 100; selecting under 30 tools via RAG gave up to 3x better selection. Llama 3.1 8B failed with 46 tools and succeeded with 19. ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- Gemini Pokémon agent: past ~100k tokens it began repeating past actions. ([Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- Manus: input-to-output token ratio about 100:1; cached input $0.30/MTok vs $3/MTok uncached on Claude Sonnet (10x); about 50 tool calls per typical task; framework rebuilt four times. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- Anthropic context editing: 84% fewer tokens in a 100-turn web-search eval; context editing alone +29%, with the memory tool +39% over baseline (vendor-reported). ([Anthropic: context management](https://www.anthropic.com/news/context-management))
- Anthropic code execution with MCP: ~150,000 to ~2,000 tokens (98.7%) on a Google Drive to Salesforce workflow. ([Anthropic: code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- Anthropic tool search: 85% fewer tool tokens; MCP eval accuracy Opus 4 49% to 74%, Opus 4.5 79.5% to 88.1%. Programmatic tool calling: 43,588 to 27,297 tokens (37%). ([Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use))
- Cursor: on-demand MCP tool loading cut total agent tokens by 46.9% in runs that called an MCP tool (A/B test, high variance). ([Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery))
- ACE: +10.6% on agent tasks and +8.6% on finance; matched the top AppWorld production agent with a smaller open model. ([ACE, arXiv 2510.04618](https://arxiv.org/abs/2510.04618))

## Failure modes and anti-patterns

- **Context poisoning:** an error (for example a hallucination) enters the context and keeps being referenced. ([Breunig: How long contexts fail](https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html))
- **Context distraction:** the model over-focuses on a long history and neglects what it learned in training. ([Breunig: How long contexts fail](https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html))
- **Context confusion:** irrelevant content (for example too many tools) leads to worse answers. ([Breunig: How long contexts fail](https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html))
- **Context clash:** parts of the context contradict each other. ([Breunig: How long contexts fail](https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html))
- **Context collapse and brevity bias:** repeated summarization rewrites erode detail over time and drop domain insight. ([ACE, arXiv 2510.04618](https://arxiv.org/abs/2510.04618))
- **Lossy compaction:** aggressive summaries drop details that matter later. ([QED analysis of ACE-FCA](https://szermer.github.io/QED/analysis/ace-fca-context-engineering-analysis.html)) Cursor's mitigation: keep a pointer to the full history file. ([Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery))
- **Cache busting:** timestamps at the top, non-deterministic JSON key order, or adding/removing tools mid-task invalidate the KV cache. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **Self-imitation:** repetitive context makes the agent copy its own pattern (Manus's 20-resume batch drifted). ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **Unscoped hand-offs:** a sub-agent that sees another agent's history may think it took those actions. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **Untrusted content in the same window as private data.** Context engineering also decides exposure to prompt injection. ([Simon Willison: the lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))

## Open debates

- **Long context vs retrieval.** Windows keep growing, but Chroma's data says longer input degrades quality even when the needed fact is present. ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot)) Caveat: Chroma sells a retrieval database, so it benefits from this conclusion. ([W&B news summary](https://wandb.ai/byyoung3/ml-news/reports/Chroma-Research-Warns-of-Context-Rot-as-LLMs-Falter-with-Long-Inputs--VmlldzoxMzczMjQ4MQ))
- **Vector RAG vs agentic search.** Coding agents (Claude Code, Codex) favor grep and file reads; RAG supporters say this does not scale to non-code corpora. The Claude Code evidence is "mostly vibes" by its author's own words. ([officechai summary](https://officechai.com/ai/claude-researcher-explains-how-agentic-search-performed-better-than-rag-for-code-generation/); [Breunig: How to fix your context](https://dbreunig.com/2025/06/26/how-to-fix-your-context.html))
- **Short summary vs rich playbook.** HumanLayer and API compaction compress; ACE argues contexts should grow into detailed, itemized playbooks because summaries lose insight. ([HumanLayer](https://humanlayer.dev/blog/advanced-context-engineering); [ACE, arXiv 2510.04618](https://arxiv.org/abs/2510.04618)) Inference: the answer depends on whether the content is task state (compress) or reusable strategy (keep and curate).
- **Hide errors or keep them.** Manus keeps failures in context; context editing tools clear old tool results. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus); [Anthropic: context management](https://www.anthropic.com/news/context-management)) Inference: these are compatible if recent errors stay and only stale results go.
- **Server-side vs client-side control.** Vendor compaction is easy but opaque (OpenAI returns an encrypted compaction item); ADK and Manus keep the full event log on the client. ([OpenAI docs: compaction](https://developers.openai.com/api/docs/guides/compaction); [Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **Why context rot happens** is still unknown; architecture and attention are suspected. ([Chroma coverage summary, Hamel](https://hamel.dev/notes/llm/rag/p6-context_rot.html))

## How it relates to the other disciplines

- **01 Prompt:** the prompt is the stable prefix of the context; prompt layout decides cache behavior. ([Manus: lessons](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus))
- **03 Tools:** tool definitions and tool results are the largest context consumers; tool search and code mode are context techniques. ([Anthropic: advanced tool use](https://www.anthropic.com/engineering/advanced-tool-use); [Anthropic: code execution with MCP](https://www.anthropic.com/engineering/code-execution-with-mcp))
- **04 Memory:** memory is the write side, context the read side; Anthropic pairs the memory tool with context editing and compaction so facts survive summarization. ([Claude docs: memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool))
- **05 Loop:** compaction thresholds and milestones are loop events; long loops are where context rot appears. ([OpenAI GPT-5.6 guidance](https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6))
- **09 Orchestration:** sub-agents are a context-isolation tool; what passes in a hand-off is a context decision. ([Google ADK blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/))
- **11 Evaluation:** focused-vs-full comparisons (Chroma) and token-cost A/B tests (Cursor) are how teams measure context changes. ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot); [Cursor: dynamic context discovery](https://cursor.com/blog/dynamic-context-discovery))

## Sources

- How Long Contexts Fail, Drew Breunig, 2025-06-22, https://dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html (accessed 2026-11-30)
- How to Fix Your Context, Drew Breunig, 2025-06-26, https://dbreunig.com/2025/06/26/how-to-fix-your-context.html (accessed 2026-11-30)
- Context rot, Simon Willison, 2025-06-18, https://simonwillison.net/2025/Jun/18/context-rot/ (accessed 2026-11-30)
- Context Rot: How Increasing Input Tokens Impacts LLM Performance, Chroma (Hong, Troynikov, Huber), 2025-07-14, https://www.trychroma.com/research/context-rot (accessed 2026-11-30)
- context-rot (replication code), Chroma, 2025, https://github.com/chroma-core/context-rot (accessed 2026-11-30)
- Chroma research warns of context rot, Weights & Biases news, 2025, https://wandb.ai/byyoung3/ml-news/reports/Chroma-Research-Warns-of-Context-Rot-as-LLMs-Falter-with-Long-Inputs--VmlldzoxMzczMjQ4MQ (accessed 2026-11-30)
- P6: Context Rot, Hamel Husain, undated, https://hamel.dev/notes/llm/rag/p6-context_rot.html (accessed 2026-11-30)
- Context Engineering for AI Agents: Lessons from Building Manus, Yichao "Peak" Ji (Manus), 2025-07-18, https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus (accessed 2026-11-30)
- Advanced Context Engineering for Coding Agents, Dex Horthy (HumanLayer), 2025-08-29, https://humanlayer.dev/blog/advanced-context-engineering (accessed 2026-11-30)
- Context engineering for complex codebases (talk page), AI Engineer Code 2025, 2025, https://ai.engineer/talks/rmvDxxNubIg-context-engineering-for-complex-codebases (accessed 2026-11-30)
- Analysis: ACE-FCA, QED, undated, https://szermer.github.io/QED/analysis/ace-fca-context-engineering-analysis.html (accessed 2026-11-30)
- Managing context on the Claude Developer Platform, Anthropic, 2025-09-29, https://www.anthropic.com/news/context-management (accessed 2026-11-30)
- Compaction, Anthropic Claude docs, undated (beta 2026-01-12), https://platform.claude.com/docs/en/build-with-claude/compaction.md (accessed 2026-11-30)
- Context editing, Anthropic Claude docs, undated, https://platform.claude.com/docs/en/build-with-claude/context-editing (accessed 2026-11-30)
- Code execution with MCP: Building more efficient agents, Anthropic (Adam Jones, Conor Kelly), 2025-11-04, https://www.anthropic.com/engineering/code-execution-with-mcp (accessed 2026-11-30)
- Introducing advanced tool use on the Claude Developer Platform, Anthropic (Bin Wu et al.), 2025-11-24, https://www.anthropic.com/engineering/advanced-tool-use (accessed 2026-11-30)
- Tool search tool, Anthropic Claude docs, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/tool-search-tool (accessed 2026-11-30)
- Memory tool, Anthropic Claude docs, undated, https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool (accessed 2026-11-30)
- Compaction, OpenAI API docs, undated, https://developers.openai.com/api/docs/guides/compaction (accessed 2026-11-30)
- Prompt guidance for GPT-5.6, OpenAI, undated (2026), https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6 (accessed 2026-11-30)
- Architecting efficient context-aware multi-agent framework for production, Hangfei Lin (Google), 2025-12-04, https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/ (accessed 2026-11-30)
- Agentic Context Engineering: Evolving Contexts for Self-Improving Language Models, Zhang, Hu, Zou, Olukotun et al., 2025-10 (ICLR 2026), https://arxiv.org/abs/2510.04618 (accessed 2026-11-30)
- Dynamic context discovery, Jediah Katz (Cursor), 2026-01-06, https://cursor.com/blog/dynamic-context-discovery (accessed 2026-11-30)
- Agent Skills specification, agentskills.io, undated, https://agentskills.io/home (accessed 2026-11-30)
- Claude researcher explains how agentic search performed better than RAG, OfficeChai, 2025, https://officechai.com/ai/claude-researcher-explains-how-agentic-search-performed-better-than-rag-for-code-generation/ (accessed 2026-11-30)
- Why don't coding agents use RAG to search code?, labuladong, undated, https://labuladong.online/en/interview/agent/coding-agent-rag/ (accessed 2026-11-30)
- The lethal trifecta for AI agents, Simon Willison, 2025-06-16, https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/ (accessed 2026-11-30)
