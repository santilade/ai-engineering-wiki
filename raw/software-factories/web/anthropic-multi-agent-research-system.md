# How we built our multi-agent research system

- URL: https://www.anthropic.com/engineering/multi-agent-research-system
- Author / org: Jeremy Hadfield, Barry Zhang, Kenneth Lien, Florian Scholz, Jeremy Fox and Daniel Ford, Anthropic (Engineering)
- Published: 2025-06-13
- Fetched: 2026-11-29

## Key points
- Claude's Research feature is a multi-agent system: a lead agent plans the research from the user query and uses tools to create parallel subagents that search at the same time. Multiple agents add challenges in coordination, evaluation and reliability.
- Research is open-ended and path-dependent, so a fixed path or a linear one-shot pipeline cannot handle it; agents must operate autonomously over many turns.
- Search is compression. Subagents work in parallel with their own context windows and condense the most important tokens for the lead agent; each subagent also gives separation of concerns (distinct tools, prompts, trajectories).
- On Anthropic's internal research eval, a system with Claude Opus 4 as lead and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2%, mainly on breadth-first queries.
- In BrowseComp analysis, three factors explained 95% of performance variance; token usage alone explained 80%, with number of tool calls and model choice as the other factors. Multi-agent systems work mainly because they spend enough tokens on the problem.
- Cost: agents use about 4x the tokens of chat, multi-agent systems about 15x. They need high-value tasks. Domains where all agents must share the same context, or with many inter-agent dependencies (most coding tasks), are not a good fit today.
- Architecture: orchestrator-worker. The LeadResearcher plans, saves its plan to Memory (context beyond 200,000 tokens is truncated), spawns subagents, synthesizes results, decides whether more research is needed, then passes findings to a CitationAgent that attributes claims to sources.
- Contrasts with static RAG retrieval: multi-step search that adapts to new findings.
- Early failures: spawning 50 subagents for simple queries, endless searching for nonexistent sources, agents distracting each other with excessive updates. Prompt engineering was the main lever.
- Prompting principles: think like your agents (simulate with the exact prompts and tools); teach the orchestrator to delegate (each subagent needs an objective, output format, tool and source guidance, and clear task boundaries); scale effort to query complexity with explicit rules (1 agent and 3-10 tool calls for simple fact-finding, more than 10 subagents for complex research).
- Tool design and selection are critical; bad tool descriptions send agents down wrong paths. A tool-testing agent that rewrote a flawed MCP tool description gave a 40% decrease in task completion time for later agents.
- Start wide then narrow; use extended thinking as a scratchpad for planning and interleaved thinking after tool results; parallel tool calling (3-5 subagents in parallel, subagents using 3+ tools in parallel) cut research time by up to 90% for complex queries.
- Prompts encode heuristics, not rigid rules, plus explicit guardrails against agents spiraling out of control, with a fast iteration loop backed by observability and test cases.
- Evaluation: agents take different valid paths, so judge outcomes and a reasonable process rather than prescribed steps. Start immediately with small samples (about 20 queries) because early effect sizes are large.
- LLM-as-judge with a rubric (factual accuracy, citation accuracy, completeness, source quality, tool efficiency): a single LLM call with one prompt outputting 0.0-1.0 scores and a pass-fail grade was most consistent and aligned with human judgment, compared with multiple judges.
- Human evaluation catches what automation misses, for example agents preferring SEO content farms over authoritative sources. Multi-agent systems have emergent behaviors; small lead-agent changes can change subagent behavior unpredictably.
- Production: agents are stateful and errors compound, so the system resumes from where errors occurred and combines model adaptability with deterministic safeguards (retry logic, checkpoints). Full production tracing supports debugging; rainbow deployments avoid breaking running agents.
- Lead agents run subagents synchronously, which simplifies coordination but creates bottlenecks; asynchronous execution would add parallelism but also challenges in result coordination, state consistency and error propagation.
- The gap between prototype and production is often wider than anticipated; one failing step can send agents down entirely different trajectories.
- Appendix: for agents that mutate state, evaluate end state (with discrete checkpoints) rather than turn-by-turn; manage long conversations by summarizing phases into external memory and spawning fresh subagents; let subagents write outputs to a filesystem and pass lightweight references to reduce the "game of telephone".

## Quotes
- "Multi-agent systems work mainly because they help spend enough tokens to solve the problem."
- "In our data, agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats."
- "For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time."
- "Each subagent needs an objective, an output format, guidance on the tools and sources to use, and clear task boundaries."
- "Instead, we need flexible evaluation methods that judge whether agents achieved the right outcomes while also following a reasonable process."
- "In agentic systems, minor changes cascade into large behavioral changes"
- "We combine the adaptability of AI agents built on Claude with deterministic safeguards like retry logic and regular checkpoints."
- "When building AI agents, the last mile often becomes most of the journey."
