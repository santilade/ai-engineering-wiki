---
type: source
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]"]
related: ["[[Orchestration Engineering]]", "[[AI Engineering Disciplines]]", "[[Graph Engineering]]", "[[Agent Verification]]", "[[Code Review Agents]]", "[[Context Engineering]]", "[[Harness Engineering]]", "[[Evaluation Engineering]]", "[[Claude Code]]", "[[Cognition]]", "[[OpenAI Agents SDK]]", "[[Codex]]", "[[Microsoft Agent Framework]]", "[[Google ADK]]", "[[LangChain]]", "[[A2A Protocol]]", "[[Model Context Protocol]]", "[[Anthropic]]", "[[OpenAI]]", "[[Agentic AI Foundation]]", "[[2025-06-13 How We Built Our Multi-Agent Research System]]", "[[2025-06-12 Don't Build Multi-Agents]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[LangChain Deep Agents]]", "[[Durable Execution]]", "[[Multi-Agent Systems]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[LLM-as-Judge]]", "[[Agent Permissions]]", "[[Ontology Engineering]]", "[[Walden Yan]]", "[[2026-11-18 40x More Merged PRs at Cognition]]", "[[Agent Tool Protocols]]", "[[MCP Tasks]]"]
supersedes: ["[[Cognition#2025 post: Don't Build Multi-Agents]]", "[[Claude Code#Subagents, agent teams and dynamic workflows]]"]
superseded_by: []
tags: [software-factories, ai-engineering-disciplines, orchestration, multi-agent, research-notes]
aliases: []
---

Research notes compiled by Claude from web sources on 2026-11-30 for discipline 09 (orchestration) of the [[AI Engineering Disciplines]] deck. They cover what came after Anthropic's multi-agent research system ([[2025-06-13 How We Built Our Multi-Agent Research System]]) and Cognition's "Don't Build Multi-Agents" ([[2025-06-12 Don't Build Multi-Agents]]), both from June 2025. Consensus: one agent by default; several agents for wide, parallel, verifiable work. Secondary source: each claim depends on the linked original page ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Summary

- Orchestration engineering decides how many agents run, who controls them, what each one sees and how results merge ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]). See [[Orchestration Engineering|Agent Orchestration Patterns]].
- Google's 2026 study names five architectures: single agent; independent (parallel, no communication, merged at the end); centralized (an orchestrator delegates and synthesizes); decentralized (peers talk directly); hybrid ([Google Research](https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/), 2026-01-28) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[LangChain]] (Sydney Runkle) names four building blocks: subagents (a supervisor calls stateless agents as tools), skills (one agent loads specialist prompts on demand), handoffs (the active agent changes with conversation state), router (classify, query specialists in parallel, synthesize) ([Choosing the right multi-agent architecture](https://www.langchain.com/blog/choosing-the-right-multi-agent-architecture), 2026-01-14) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- OpenAI frames the core choice as "who owns the reply": with handoffs a specialist takes over the conversation; with agents-as-tools the manager keeps the reply and calls specialists as bounded helpers ([Orchestration and handoffs](https://developers.openai.com/api/docs/guides/agents/orchestration)) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Key Points

### What changed in 2025-2026

- **The default is still one agent.** OpenAI: "Start with one agent whenever you can." LangChain: "Many agentic tasks are best handled by a single agent with well-designed tools." [[Anthropic]] (2026-01-23): teams spent months on multi-agent designs, then found better prompting on one agent gave equal results ([Building multi-agent systems: when and how](https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them)) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **[[Cognition]] changed its position, partly (2026-04-22).** [[Walden Yan]]: the 2025 warning still holds for parallel writers, but "a narrower class" now works, where extra agents add intelligence while "writes stay single-threaded". Reasons: better models at tool use and self-managed context, and about 8x growth in enterprise Devin usage over six months ([Multi-Agents: What's Actually Working](https://cognition.com/blog/multi-agents-working)) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **First controlled scaling study** (Google, Kim et al., December 2025 paper [arXiv 2512.08296](https://arxiv.org/abs/2512.08296), January 2026 blog): 180 configurations, three model families, four benchmarks. Multi-agent helped on parallel tasks and hurt on sequential ones ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Coding agents ship built-in orchestration.** [[Codex|OpenAI Codex]] subagents launched 4 March 2026, now on by default; Codex spawns them only when the user asks or when AGENTS.md or a skill says so. [[Claude Code]] agent teams (experimental) add a lead, teammates, a shared task list and mailboxes. Claude Code dynamic workflows (28 May 2026, now GA) let Claude write an orchestration script for "tens to hundreds of parallel subagents" ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **The model, not the developer, designs the team.** Before dynamic workflows, Claude Managed Agents needed a developer-configured coordinator and subagent roster; now Claude decides how to divide the work (Latent Space) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Framework consolidation.** [[Microsoft Agent Framework]] 1.0 (3 April 2026) merges Semantic Kernel and AutoGen and ships sequential, concurrent, handoff, group-chat and Magentic orchestration patterns. LangChain Deep Agents (July 2025) packages planning, a filesystem, subagents (via a `task` tool, for "context quarantine") and detailed prompts ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Agent-to-agent protocol matured.** [[A2A Protocol]] v1.0 shipped in March 2026 (multi-protocol bindings, version negotiation, multi-tenancy, signed agent cards). On 9 April 2026 the Linux Foundation reported 150+ supporting organizations. On 17 August 2026 A2A joined the [[Agentic AI Foundation]] (AAIF) next to MCP, AGENTS.md, goose and agentgateway ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **MCP got async tasks, then moved them out.** The 2025-11-25 [[Model Context Protocol]] spec added experimental Tasks ("call-now, fetch-later" handles for long jobs); SEP-2663 later moved Tasks from the core protocol to an extension (`io.modelcontextprotocol/tasks`) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Core techniques and patterns

- **Split by context, not by job title.** Anthropic: problem-centric splits (one agent for features, one for tests) are "often counterproductive" because each handoff loses context; context-centric splits are "usually effective": the agent that builds a feature also writes its tests ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Three situations where multi-agent wins** (Anthropic): context protection (subagents absorb large, mostly irrelevant tool output); parallelization (main benefit is thoroughness, not speed); specialization (often when one agent has 20+ tools or conflicting behavior rules). Outside these, coordination costs usually exceed benefits ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Verification subagent / generator-verifier.** The verifier gets the artifact, clear success criteria and tools, but not the build history (Anthropic). Cognition: "clean context leads to a notable improvement in capabilities when using a generator-verifier loop"; a bridge filters review findings against user instructions to stop loops and scope creep ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]). See [[Agent Verification]].
- **Single writer, many thinkers.** Keep writes in one agent; let others review, research or advise (Cognition) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **"Smart friend" escalation.** A small primary model calls a stronger model on hard cases, shares a fork of its full context, asks broad questions, and gets over-scoped guidance back (Cognition) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Manager/child split-execute-synthesize.** A manager Devin spawns child Devins through an internal MCP. Pitfalls: managers over-prescribe, assume shared state with children, and lack cross-agent messages by default ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Adversarial parallel agents.** Dynamic workflows have other agents "try to refute their findings" and iterate until answers converge; Claude Code docs suggest teammates that "try to disprove each other's theories" to beat anchoring in debugging ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Shared task list with dependencies.** Agent-team tasks are pending, in progress or completed; blocked tasks wait for dependencies; claims use file locking; hooks (`TaskCompleted`, `TeammateIdle`) can reject completion and send feedback ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Team size and task size.** Start with 3-5 teammates and 5-6 tasks per teammate; "Three focused teammates often outperform five scattered ones"; give each teammate its own files to avoid overwrites ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Trust boundaries between agents.** A teammate message is marked as coming from another Claude session; a teammate "can't approve a permission prompt or supply consent on your behalf" ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Pattern choice by requirement** (LangChain): parallel distinct domains → subagents; many specializations → skills; sequential, user-facing state changes → handoffs; parallel verticals then synthesis → router ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Tools, frameworks and standards

- Claude Code: subagents, agent teams (experimental, `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`), dynamic workflows ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- OpenAI Codex subagents: custom agents as TOML files in `~/.codex/agents/` or `.codex/agents/`; subagents inherit the parent sandbox ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[OpenAI Agents SDK]]: handoffs and `Agent.as_tool()`; the runner switches agents after handoffs and pauses for approval ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Microsoft Agent Framework 1.0: sequential, concurrent, handoff, group-chat, Magentic ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[Google ADK]] 2.0: "collaborative workflows" with coordinator agents and subagents ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- LangChain / Deep Agents: subagents, skills, handoffs, router; Deep Agents harness ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- A2A v1.0 (agent discovery, task delegation, result exchange; Linux Foundation / AAIF); MCP Tasks extension for long-running calls ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Numbers and evidence

- Token cost: multi-agent implementations "typically use 3-10x more tokens" than single-agent ones for the same task (Anthropic testing) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Google scaling study: centralized coordination +80.9% on Finance-Agent (parallel task); every multi-agent variant -39% to -70% on PlanCraft (sequential task); independent agents amplified errors up to 17.2x, centralized only 4.4x; a predictive model picked the best architecture for 87% of unseen configurations (R² = 0.513). Coordination gives diminishing or negative returns once the single-agent baseline passes about 45% ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- MAST failure taxonomy (Cemri et al., NeurIPS 2025, [arXiv 2503.13657](https://arxiv.org/abs/2503.13657)): 14 failure modes in three groups (specification issues, inter-agent misalignment, task verification), from 7 frameworks, 200+ tasks, 1,600+ annotated traces, Cohen's kappa 0.88. Many failures come from system design, not only model limits ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- LangChain call counts: for a repeat request, skills and handoffs saved 40% of model calls, router 25%, subagents 0%. On a three-domain query, subagents used about 9K tokens vs about 15K for skills ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Cognition: Devin Review finds about 2 bugs per PR, about 58% severe. Smart-friend escalation failed with SWE-1.5 as primary model; SWE-1.6 narrowed but did not close the gap ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Dynamic workflows: Bun's Zig-to-Rust port (about 750,000 lines) hit 99.8% test pass in eleven days with hundreds of agents. Third-party claims of "up to 1,000 subagents" are unverified ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Failure modes and anti-patterns

- Splitting sequential phases (plan, implement, test) of the same work; splitting tightly coupled parts; splitting work that needs shared state (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Early victory:** verifiers run one or two tests and declare success; fix with concrete criteria, negative tests and an explicit "run the full suite" ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Parallel writers and unstructured swarms:** Cognition calls agent swarms negotiating with each other "mostly a distraction"; Codex docs warn that agents editing code at the same time can conflict ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Independent agents without a checker** amplify errors (17.2x) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Splitting too early:** "Splitting too early creates more prompts, more traces, and more approval surfaces" (OpenAI) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **MAST examples:** disobeying role specification, ignoring other agents' input, failing to ask for clarification, loss of conversation history, premature termination, no or incomplete verification ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Agent-team limits (Claude Code):** task status can lag and block dependents; the lead can start doing the work itself or stop early; no nested teams; no session resume for in-process teammates ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Open debates

- **Does multi-agent help at all?** Anthropic, OpenAI and LangChain all say start with one agent, yet the same vendors ship large-scale orchestration. Inference (notes): the consensus is "one agent by default, many agents for wide, parallel, verifiable work", not "never" ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Do smarter models reduce the need?** Google's blog says smarter models "accelerate" the need for multi-agent systems, but only with the right architecture; the same paper finds negative returns once a single agent is strong (above about 45%). Anthropic says stronger orchestrators can judge subagent work directly, so separate verifiers matter less ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Subagents as tools vs true collaboration.** Yan argues many subagents behave like tool calls, and inter-agent communication is the main open problem; Claude Code agent teams add direct peer messaging as an experiment ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- **Who designs the team?** Developer-configured rosters (Managed Agents, LangChain patterns) vs model-designed teams (dynamic workflows) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

### Relation to the other disciplines

- [[Context Engineering|Context]] (02): the main reason to split is context isolation ("context quarantine"); Yan says context engineering stays hard in multi-agent setups ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Tools (03): agents-as-tools makes a subagent look like a tool; 20+ tools is a reason to specialize ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[Harness Engineering|Harness]] (06): subagents inherit the parent sandbox; teammates start in the lead's permission mode; relayed approvals are untrusted ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Validation (07): the verifier subagent and the orchestrator as a "validation bottleneck" contain errors ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[Graph Engineering|Graph]] (08): orchestration is the graph when nodes are full agents; Google's predictive model uses task structure (sequential dependencies, decomposability) to choose the team shape ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[Ontology Engineering|Ontology]] (10): MCP and A2A connect agents but do not give them shared meaning ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- [[Evaluation Engineering|Evaluation]] (11): MAST gives a failure taxonomy and an LLM-as-judge pipeline for multi-agent traces ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Entities

- [[Claude Code]], [[Codex|OpenAI Codex]], [[OpenAI Agents SDK]], [[Cognition]], [[Microsoft Agent Framework]], [[Google ADK]], [[LangChain]], [[A2A Protocol]], [[Model Context Protocol]], [[Anthropic]], [[OpenAI]] ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Mentioned in passing: Walden Yan, Sydney Runkle, Google Research (Yubin Kim, Xin Liu), Agentic AI Foundation, Linux Foundation, Latent Space ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Concepts

- [[Orchestration Engineering|Agent Orchestration Patterns]], [[Agent Verification]], [[Code Review Agents]], [[Context Engineering]], [[Graph Engineering]] ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Notable Quotes

- "Start with one agent whenever you can." (OpenAI) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- "Three focused teammates often outperform five scattered ones." (Claude Code docs) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Writes "stay single-threaded." (Walden Yan, Cognition) ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).

## Open Questions

- The deck ([[2026-11-03 AI Engineering Disciplines Deck]]; [[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]], slide 11) splits a market report by topic (pricing, competitors, regulation) with a reviewer that sees only summaries. Anthropic warns that problem-centric splits are often counterproductive, but LangChain maps parallel distinct domains to subagents; topic-split research fits the "parallelization" case. The deck does not mention the one-agent default or the 3-10x token cost ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- The deck's speaker note says each box has its own harness; these notes say Codex subagents inherit the parent sandbox and Claude Code teammates start in the lead's permission mode ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Separate verifier or not: Cognition reports clean-context verifiers help notably; Anthropic says stronger orchestrators make separate verifiers matter less ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
- Google: smarter models accelerate the need for multi-agent systems; the same paper: negative returns above about 45% single-agent baseline ([[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]).
