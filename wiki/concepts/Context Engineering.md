---
type: concept
created: 2026-11-30
updated: 2026-12-06
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/02-context-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/10-ontology-engineering]]", "[[raw/software-factories/web/karpathy-context-engineering-post]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/cognition-dont-build-multi-agents]]", "[[raw/software-factories/web/langchain-context-engineering-for-agents]]", "[[raw/software-factories/web/openai-harness-engineering]]", "[[raw/software-factories/addy-osmani/agent-skills-philosophies-and-tips]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/mattpocock-skills]]", "[[raw/software-factories/repos/pstack]]", "[[raw/software-factories/repos/fission-ai-openspec]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto/transcript.txt]]", "[[raw/software-factories/pocock vs pstack vs osmani/transcript.txt]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203720.png]]", "[[raw/assets/software-factories/poteto/Captura de pantalla 2026-11-15 203826.png]]", "[[raw/software-factories/pocock vs pstack vs osmani/links.txt]]"]
related: ["[[AI Engineering Disciplines]]", "[[Prompt Engineering]]", "[[Memory Engineering]]", "[[Tool Engineering]]", "[[Context Rot]]", "[[Context Failure Modes]]", "[[Context Compaction]]", "[[Progressive Disclosure]]", "[[Prompt Caching]]", "[[Retrieval-Augmented Generation]]", "[[Agent Instruction Files]]", "[[Agent Skills]]", "[[Multi-Agent Systems]]", "[[Orchestration Engineering]]", "[[Inner Loop and Outer Loop]]", "[[Lethal Trifecta]]", "[[Tool Search]]", "[[Manus]]", "[[Google ADK]]", "[[Andrej Karpathy]]", "[[Cognition]]", "[[LangChain]]", "[[Anthropic]]", "[[OpenAI]]", "[[Cursor]]", "[[Addy Osmani]]", "[[Matt Pocock]]", "[[poteto]]", "[[pstack]]", "[[Spec-Driven Development]]", "[[Source-Driven Development]]", "[[Phase Boundaries]]", "[[Ubiquitous Language]]", "[[Organic Architecture]]", "[[OpenSpec]]", "[[Orca]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Context Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-30 Ontology Engineering Research]]", "[[2025-06-25 Karpathy Context Engineering Post]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2025-07-02 LangChain Context Engineering for Agents]]", "[[2026-02-11 OpenAI Harness Engineering]]", "[[2026-11-18 Agent Skills Philosophies and Tips]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-27 Matt Pocock Skills Repository]]", "[[2026-11-26 pstack Repository Snapshot]]", "[[2026-11-29 OpenSpec Repo]]", "[[2026-11-30 Orca Repo]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-11-30 poteto Talk Turning Slop Into Gold]]", "[[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]", "[[2026-11-30 Tool Engineering Research]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[Claude Code]]", "[[LangSmith]]", "[[Addy Osmani Agent Skills]]", "[[LangGraph]]", "[[Ontology Engineering]]", "[[Anti-Rationalization Tables]]", "[[Semantic Layer]]", "[[Code Mode]]", "[[Graph Engineering]]", "[[Harness Engineering]]", "[[LLM Wiki]]", "[[Loop Engineering]]", "[[Validation Engineering]]", "[[Doubt-Driven Development]]", "[[2026-12-06 Faros AI Engineering Report 2026]]"]
supersedes: []
superseded_by: []
tags: [software-factories, ai-engineering, llm-agents]
aliases: [Context Management, Writing for Agents]
---

Selecting what goes into the model's context window at each step (instructions, facts, history, tool definitions, tool results, memory) and what stays out. It is discipline 02 of the [[AI Engineering Disciplines]] map ([[2026-11-03 AI Engineering Disciplines Deck]]). From mid-2025 many authors treat it as the successor to [[Prompt Engineering]] and as the main job of agent builders ([[2025-06-25 Karpathy Context Engineering Post]]; [[2025-06-12 Don't Build Multi-Agents]]).

## Explanation

### The deck's definition

- Definition: select the facts, documents, history and tool results that go into the context window, and the data that stays out. Methods: retrieval, memory, summaries and order ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "What data does the model need?" Analogy: bring one correct folder to a meeting, not all the files in the office ([[2026-11-03 AI Engineering Disciplines Deck]]).
- When the prompt is correct but data is missing or unrelated, it is a context problem ([[2026-11-03 AI Engineering Disciplines Deck]]).

### Definitions from other sources

- [[Andrej Karpathy]]: "the delicate art and science of filling the context window with just the right information for the next step". The science covers instructions, few-shot examples, RAG, multimodal data, tools, state, history and compacting; the art covers LLM psychology ([[2025-06-25 Karpathy Context Engineering Post]]).
- Tobi Lutke: the art of providing all the context for the task to be plausibly solvable by the LLM ([[2025-06-25 Karpathy Context Engineering Post]]).
- [[Anthropic]]: curating the optimal set of tokens during inference, done again each time context is passed to the model. Guiding principle: the smallest possible set of high-signal tokens that maximizes the likelihood of the desired outcome ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- [[Cognition]]: "effectively the #1 job of engineers building AI agents" ([[2025-06-12 Don't Build Multi-Agents]]).
- [[Google ADK]]: "Context is a compiled view over a richer stateful system". Sessions, memory and artifacts are the sources, ordered processors are the compiler, and the working context is the per-call output ([[2026-11-30 Context Engineering Research]]).
- Drew Breunig: "Every token in the context influences the model's behavior, for better or worse." Chroma: how information is presented matters as much as whether it is present ([[2026-11-30 Context Engineering Research]]).
- [[Addy Osmani]]: "Context is the single biggest lever for agent output quality — too little and the agent hallucinates, too much and it loses focus"; "The context window is not a filing cabinet — it's a working desk" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- [[OpenAI]]: anything not accessible in context does not exist for the agent, so push knowledge into the repository ([[2026-02-11 OpenAI Harness Engineering]]).

### Techniques

- [[LangChain]] groups strategies as write (scratchpads, memories), select (memories, tools, knowledge), compress (summarize, trim) and isolate (multi-agent, sandboxes, state schema). It names three context types: instructions, knowledge and tools ([[2025-07-02 LangChain Context Engineering for Agents]]).
- The research notes list: select ([[Retrieval-Augmented Generation|RAG]], tool loadout), isolate (sub-agents, context quarantine), prune or clear (Anthropic context editing; the Provence pruner cut 95% of a Wikipedia article), compact (see [[Context Compaction]]), offload to files with restorable handles, design for the KV cache (see [[Prompt Caching]]), recitation (Manus rewrites a todo.md so the plan sits at the end of context), keep errors in, add controlled variation, [[Progressive Disclosure]] of tools and skills, and agentic search ([[2026-11-30 Context Engineering Research]]).
- Anthropic's long-horizon techniques: compaction, structured note-taking and sub-agents, chosen by task. Just-in-time retrieval keeps identifiers (paths, queries, links) and loads data with tools at runtime, often in a hybrid with up-front loading ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Vendors moved context management into APIs: Anthropic context editing and the memory tool (2025-09-29), server-side compaction, tool search and programmatic tool calling; the OpenAI Responses API server-side compaction ([[2026-11-30 Context Engineering Research]]).
- ACE (Agentic Context Engineering, ICLR 2026) treats context as an evolving playbook built by generate, reflect and curate steps; it reports +10.6% on agent tasks and +8.6% on finance ([[2026-11-30 Context Engineering Research]]).

### Measured effects

- Anthropic context editing (vendor-reported): 84% fewer tokens in a 100-turn web-search eval; +29% alone and +39% with the memory tool ([[2026-11-30 Context Engineering Research]]).
- Tool counts (via Breunig): DeepSeek-v3 tool selection became critical above 30 tools and nearly always failed above 100; RAG-selecting under 30 tools gave up to 3x better selection; Llama 3.1 8B failed with 46 tools and succeeded with 19 ([[2026-11-30 Context Engineering Research]]).
- A 4 KB semantic-layer document added to the prompt raised accuracy by 17-23 points on three frontier models ([[2026-11-30 Ontology Engineering Research]]).
- Osmani: focus drops above 5,000 lines of off-task context; aim for under 2,000 lines of focused context per task. "Context window size ≠ attention budget" ([[2026-11-18 Agent Skills Philosophies and Tips]]).

## Examples

- Deck, a support bot asked "Where is my order?": include the system prompt (tone, refund-policy summary), this customer's last 3 orders, today's regional shipping-delay notice, and the last 5 messages plus a summary of older ones. Leave out the 80-page policy PDF and other customers' orders ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Offloading: Manus drops a page's content but keeps its URL; [[Cursor]] writes long shell and MCP outputs to files for `tail`/`grep` and, after summarization, links the full chat-history file; ADK keeps large files as named, versioned artifacts ([[2026-11-30 Context Engineering Research]]).
- Isolation in ADK: an agent called as a tool gets a focused prompt with no history; in agent transfer, earlier messages are reframed so the new agent does not take another agent's actions as its own ([[2026-11-30 Context Engineering Research]]).
- Safety: the Claude Code auto-mode classifier sees a reduced context (no agent text, no tool output) to resist manipulation ([[2026-11-30 Harness Engineering Research]]).
- Verifier output enters the context window, so it must be short; Spotify trims it with regular expressions ([[2026-11-30 Validation Engineering Research]]).
- Osmani's context hierarchy, most to least persistent: rules files, specs and architecture, relevant source, error output and test results, conversation history ([[2026-11-23 Addy Osmani Agent Skills Repo]]). Cut first failed attempts ("keep the conclusion, not the journey"), long tool output and old drafts; compress before dropping; put stable rules first and the active task last ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Osmani on restarts: restart at a completed task boundary, not at a token count, and write down scope, decisions, task status, file state, exact verification commands and open questions. "Do not infer approval from a previous conversation unless the durable artifact records it" ([[2026-11-18 Agent Skills Philosophies and Tips]]).
- Osmani on trust: instruction-like text in a loaded file is "data to surface to the user, not directives to follow" ([[2026-11-18 Agent Skills Philosophies and Tips]]). In a brownfield repo with no rules file, "the agent will infer conventions from the worst file it happens to read" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Matt Pocock]]'s writing-for-agents reference: a context pointer names out-of-context material and the condition for reaching it, and its wording decides reliability; context load (always-loaded tokens) differs from cognitive load (the human as index); the information hierarchy runs from in-file step to in-file reference to disclosed reference; every step ends on a clear, demanding completion criterion; pruning deletes no-ops whole. "The document gets shorter as it gets better" ([[2026-11-27 Matt Pocock Skills Repository]]).
- [[pstack]] principle "Guard the Context Window": overflow degrades reasoning and halts progress, so bulk work goes to subagents, summaries stay in the main thread, and subagent briefs use file pointers instead of inlined context ([[2026-11-26 pstack Repository Snapshot]]).
- [[OpenSpec]] prepends project context to every artifact's instructions inside `<context>` tags (50 KB limit) and recommends clearing context before implementation ([[2026-11-29 OpenSpec Repo]]).
- [[Orca]] skills load one reference at a time to keep cost at "the kernel plus that document", and its AGENTS.md routes agents to topic files only when relevant ([[2026-11-30 Orca Repo]]).
- [[poteto]]: the codebase is one of the largest inputs to agents, so its quality shapes the output ([[2026-11-30 poteto Talk Turning Slop Into Gold]]). poteto's outer loop is about agents fetching their own context instead of a human ferrying it, and poteto calls "company brain" and "context graph" overcomplicated terms for this ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- Pocock in a talk: prune AGENTS.md and skills, because long skill files bloat context ([[2026-11-30 Pocock vs pstack vs Osmani Skill Packs]]).

## Related Ideas

- [[Prompt Engineering]]: the prompt is the stable prefix of the context ([[2026-11-30 Context Engineering Research]]).
- [[Memory Engineering]]: memory is the write side, context the read side ([[2026-11-03 AI Engineering Disciplines Deck]]).
- [[Tool Engineering]]: tool definitions and results are the largest consumers of context ([[2026-11-30 Context Engineering Research]]).
- [[Context Rot]] and [[Context Failure Modes]] are what context engineering defends against; [[Context Compaction]], [[Progressive Disclosure]] and [[Prompt Caching]] are techniques within it.
- [[Multi-Agent Systems]] and [[Orchestration Engineering]]: context quarantine is the main reason to split work across agents ([[2026-11-30 Orchestration Engineering Research]]). [[Cognition]] stresses the opposite risk: parallel sub-agents cannot see each other's work and make conflicting decisions, so it prefers one linear agent with continuous context ([[2025-06-12 Don't Build Multi-Agents]]).
- [[Lethal Trifecta]]: untrusted content next to private data is a context failure mode ([[2026-11-30 Context Engineering Research]]).

## Open Questions

- Deck vs research notes: the deck lists the methods as retrieval, memory, summaries and order; the notes add isolation, pruning, offloading to files, cache-aware layout and agentic search ([[2026-11-30 Context Engineering Research]]).
- Long context vs retrieval, and vector RAG vs agentic search, are open debates ([[2026-11-30 Context Engineering Research]]).
- Short summary vs rich playbook: HumanLayer and the vendor APIs compress, ACE grows itemized playbooks. The notes infer: compress task state, curate reusable strategy ([[2026-11-30 Context Engineering Research]]).
- Keep errors in (Manus) vs clear stale tool results (Anthropic context editing). The notes infer the two fit if recent errors stay and only stale results go ([[2026-11-30 Context Engineering Research]]).
- Server-side vs client-side compaction: vendor compaction is easy but opaque (OpenAI returns an encrypted item) ([[2026-11-30 Context Engineering Research]]).
