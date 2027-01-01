---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]"]
related: ["[[Context Engineering]]", "[[AI Engineering Disciplines]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Context Compaction]]", "[[Progressive Disclosure]]", "[[Tool Search]]", "[[Code Mode]]", "[[Prompt Caching]]", "[[Retrieval-Augmented Generation]]", "[[Manus]]", "[[Google ADK]]", "[[Cursor]]", "[[Claude Code]]", "[[Agent Skills]]", "[[Model Context Protocol]]", "[[Lethal Trifecta]]", "[[Simon Willison]]", "[[Prompt Engineering]]", "[[Tool Engineering]]", "[[Memory Engineering]]", "[[Loop Engineering]]", "[[Codex]]", "[[Philipp Schmid]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[Dex Horthy]]", "[[HumanLayer]]", "[[Agentic Search]]", "[[Responses API]]", "[[2026-04-07 Agentic Engineering Working With AI Not Just Using It]]", "[[Research Plan Implement]]", "[[2026-10-05 Agentic Search vs Vector Search for Coding Agents]]", "[[Jediah Katz]]", "[[Bitter Lesson]]", "[[Harness Engineering]]"]
supersedes: []
superseded_by: []
tags: [software-factories, context-engineering, ai-engineering-disciplines, research-notes]
---

Research notes on the state of [[Context Engineering]] in 2025-2026, compiled by Claude from web sources on 2026-11-30 as background for the [[AI Engineering Disciplines]] deck. Main message: long context windows degrade ([[Context Rot]]), so production agents select, isolate, prune, compact and offload context, and vendors moved these controls into their APIs ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Summary

- Secondary source: every claim in the raw notes links to a web page; original URLs are kept below where a claim depends on one. The notes say the vault already held Karpathy's post, LangChain's "Context engineering for agents" and Anthropic's "Effective context engineering", and add complementary sources ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Definition: context engineering selects what goes into the context window for each model call (instructions, facts, history, tool definitions, tool results) and what stays out. The deck asks "What data does the model need?" ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- [[Google ADK]]'s team: "Context is a compiled view over a richer stateful system." Sessions, memory and artifacts are the sources, ordered processors are the compiler, the working context is the per-call output ([Google Developers Blog](https://developers.googleblog.com/architecting-efficient-context-aware-multi-agent-framework-for-production/)) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Drew Breunig: "Every token in the context influences the model's behavior, for better or worse." Chroma: how information is presented matters as much as whether it is present ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Key Points

### What changed in 2025-2026

- Long windows proved not to be enough: Chroma tested 18 models (Claude, GPT, Gemini, Qwen) in mid-2025 and performance fell as input grew in every experiment, even on simple tasks ("models do not use their context uniformly"). The term [[Context Rot]] came from a Hacker News comment; [[Simon Willison]] put the decline around 100k tokens for Gemini 2.5 ([Chroma: Context Rot](https://www.trychroma.com/research/context-rot)) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- A failure vocabulary appeared: Breunig named poisoning, distraction, confusion and clash (see [[Context Failure Modes]]) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Production write-ups set the patterns: [[Manus]] (July 2025) made KV-cache hit rate the key metric and the file system the external context; HumanLayer (August 2025) described "frequent intentional compaction" for coding agents ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Vendors moved context management into the API ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]):
  - Anthropic shipped context editing (clears stale tool results) and the memory tool on 2025-09-29.
  - Anthropic shipped server-side [[Context Compaction]] in beta (`compact_20260112`, header `compact-2026-01-12`); its docs prefer server-side over client-side SDK compaction.
  - OpenAI's Responses API offers server-side compaction via `context_management` with `compact_threshold`, and a stateless `/responses/compact` endpoint that returns an encrypted compaction item.
- Tool definitions became a context problem: Anthropic saw tool definitions use 134K tokens before optimization; one Jira server alone uses about 17K. Its [[Tool Search]] Tool (2025-11-24) loads deferred tools only when found ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- [[Code Mode]] moved data out of context: Anthropic (2025-11-04) exposed MCP servers as code files; the agent writes code that filters data before it reaches the model ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Just-in-time discovery became the default in coding agents: [[Cursor]] (2026-01-06) calls it "dynamic context discovery": "we've found success by providing fewer details up front" (see [[Progressive Disclosure]]) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- The ACE paper (Agentic Context Engineering, October 2025, ICLR 2026, [arXiv 2510.04618](https://arxiv.org/abs/2510.04618)) treats context as an evolving "playbook" built by generate, reflect and curate steps ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

### Core techniques

- Select: retrieve only relevant facts and only relevant tools; Breunig says [[Retrieval-Augmented Generation]] is "very much alive" ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Isolate (context quarantine): give subtasks their own thread or sub-agent. In Google ADK agents-as-tools, the callee gets a focused prompt with no history; in agent transfer, `include_contents` sets how much history passes, and earlier messages are reframed so a new agent does not take another agent's actions as its own ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Prune and clear: remove stale tool results and thinking blocks (Anthropic context editing). The Provence pruner cut 95% of a Wikipedia article and kept the relevant part ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Compact: replace old turns with a summary at a threshold. ADK compacts asynchronously over a sliding window and writes the summary back to the session log; OpenAI advises compacting "after major milestones" ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Frequent intentional compaction: HumanLayer designs its research-plan-implement workflow around context, keeps window use at 40-60% and writes progress to a markdown artifact between phases. Dex Horthy said the sequence may change; compaction and avoiding overloaded windows are the lasting principles ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Offload to files with restorable handles: Manus drops a page's content but keeps its URL, drops a document but keeps its path. Cursor writes long shell and MCP outputs to files for `tail`/`grep`, and after summarization gives the agent a link to the full chat-history file. ADK keeps large files as named, versioned artifacts loaded on request ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Design for the KV cache (see [[Prompt Caching]]): stable prefix (no second-precision timestamp at the top), append-only context, deterministic JSON serialization; mask tools with logits instead of removing them mid-task (Manus). ADK puts stable content first with a "static instruction" primitive ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Recitation: Manus rewrites a todo.md so the global plan sits at the end of the context, where attention is strongest ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Keep errors in: "Erasing failure removes evidence. And without evidence, the model can't adapt." (Manus) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Add controlled variation: "the more uniform your context, the more brittle your agent becomes" (Manus) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Progressive disclosure of tools and skills: tool search with `defer_loading`, keeping the 3-5 most used tools always loaded; Cursor syncs MCP tool descriptions to a folder so only names load up front; [[Agent Skills]] load bodies on demand ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Agentic search instead of a pre-built index: Boris Cherny reportedly said early [[Claude Code]] used RAG with a vector index, but glob and grep worked better (index staleness, complexity, privacy); Cherny called the evidence "mostly vibes". Relayed by secondary sources only ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

### Numbers

- Chroma, LongMemEval subset: every model scored notably higher with a focused prompt (~300 tokens) than with the full prompt (~113k tokens) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Chroma: shuffled haystacks beat coherent ones in all 18 models ("structural coherence consistently hurts model performance"); one distractor lowers accuracy, four lower it more ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Tool count (via Breunig): DeepSeek-v3 tool selection became critical above 30 tools and nearly always failed above 100; selecting under 30 tools via RAG gave up to 3x better selection. Llama 3.1 8B failed with 46 tools and succeeded with 19 ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- A Gemini Pokémon agent began repeating past actions past ~100k tokens ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Manus: input-to-output token ratio about 100:1; cached input $0.30/MTok vs $3/MTok uncached on Claude Sonnet (10x); about 50 tool calls per typical task; framework rebuilt four times ([Manus](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Anthropic context editing (vendor-reported): 84% fewer tokens in a 100-turn web-search eval; context editing alone +29%, with the memory tool +39% over baseline ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Anthropic code execution with MCP: ~150,000 to ~2,000 tokens (98.7%) on a Google Drive to Salesforce workflow ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Anthropic tool search: 85% fewer tool tokens; MCP eval accuracy Opus 4 49% to 74%, Opus 4.5 79.5% to 88.1%. Programmatic tool calling: 43,588 to 27,297 tokens (37%) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Cursor: on-demand MCP tool loading cut total agent tokens by 46.9% in runs that called an MCP tool (A/B test, high variance) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- ACE: +10.6% on agent tasks and +8.6% on finance; matched the top AppWorld production agent with a smaller open model ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

### Failure modes

- The four [[Context Failure Modes]]: poisoning (an error enters and keeps being referenced), distraction (over-focus on a long history, neglecting training), confusion (irrelevant content such as too many tools), clash (parts of the context contradict each other) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Context collapse and brevity bias: repeated summarization erodes detail and drops domain insight (ACE) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Lossy compaction drops details that matter later; Cursor keeps a pointer to the full history file ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Cache busting: timestamps at the top, non-deterministic JSON key order, adding or removing tools mid-task ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Self-imitation: Manus's 20-resume batch drifted because repetitive context made the agent copy its own pattern ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Unscoped hand-offs: a sub-agent that sees another agent's history may think it took those actions ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Untrusted content in the same window as private data: context engineering also decides exposure to the [[Lethal Trifecta]] ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

### Tools and standards

- Anthropic: context editing, memory tool, server-side compaction, tool search tool, programmatic tool calling. OpenAI: Responses API with `previous_response_id`, server-side compaction, `/responses/compact`. Google ADK: working context / session / memory / artifacts tiers, processors, compaction, `include_contents`, `LoadArtifactsTool`. Also [[Model Context Protocol]] plus code execution, and Agent Skills. Chroma's context-rot code is public for replication ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

### Relation to the other disciplines

- [[Prompt Engineering]]: the prompt is the stable prefix of the context ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- [[Tool Engineering]]: tool definitions and results are the largest context consumers ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- [[Memory Engineering]]: memory is the write side, context the read side; Anthropic pairs the memory tool with context editing and compaction so facts survive summarization ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- [[Loop Engineering]]: compaction thresholds are loop events; long loops are where context rot appears ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Orchestration: sub-agents are a context-isolation tool. Evaluation: focused-vs-full comparisons and token A/B tests measure context changes ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Entities

- [[Manus]], [[Google ADK]], [[Cursor]], [[Claude Code]], [[Agent Skills]], [[Model Context Protocol]], [[Simon Willison]] ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Passing mentions: Drew Breunig, Chroma, HumanLayer and Dex Horthy, Boris Cherny, Anthropic, OpenAI, Hamel Husain ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Concepts

- [[Context Engineering]], [[Context Rot]], [[Context Failure Modes]], [[Context Compaction]], [[Progressive Disclosure]], [[Tool Search]], [[Code Mode]], [[Prompt Caching]], [[Retrieval-Augmented Generation]], [[Lethal Trifecta]], [[AI Engineering Disciplines]] ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Notable Quotes

- "Context is a compiled view over a richer stateful system." (Google ADK) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- "models do not use their context uniformly" (Chroma) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- "Erasing failure removes evidence." (Manus) ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).

## Open Questions

- Long context vs retrieval: Chroma's data says longer input degrades quality even when the fact is present; Chroma sells a retrieval database, so it benefits from this conclusion ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Vector RAG vs agentic search: coding agents (Claude Code, Codex) favor grep and file reads; RAG supporters say this does not scale to non-code corpora ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Short summary vs rich playbook: HumanLayer and API compaction compress; ACE says contexts should grow into detailed, itemized playbooks. Inference (by the notes' author): compress task state, keep and curate reusable strategy ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Hide errors or keep them: Manus keeps failures; context editing clears old tool results. Inference (by the notes' author): compatible if recent errors stay and only stale results go ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Server-side vs client-side control: vendor compaction is easy but opaque (OpenAI returns an encrypted item); ADK and Manus keep the full event log on the client ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Why context rot happens is still unknown; architecture and attention are suspected ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Conflicting count: these notes say Manus rebuilt its framework four times (from the Manus post), while [[2026-11-30 Tool Engineering Research]] and [[2026-11-30 Harness Engineering Research]] say Manus rebuilt its harness five times in six months (from Philipp Schmid). The two may count different periods ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
- Deck vs notes: the deck lists the methods as retrieval, memory, summaries and order; the notes add isolation, pruning, offloading to files, cache-aware layout and agentic search, and report that coding agents moved away from vector retrieval ([[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]).
