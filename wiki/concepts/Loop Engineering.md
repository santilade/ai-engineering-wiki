---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: high
status: current
sources: ["[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/07-validation-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/08-graph-engineering]]", "[[raw/software-factories/web/anthropic-building-effective-agents]]", "[[raw/software-factories/web/anthropic-effective-context-engineering]]", "[[raw/software-factories/web/hashimoto-my-ai-adoption-journey]]", "[[raw/software-factories/web/langgraph-workflows-and-agents]]", "[[raw/software-factories/web/anthropic-writing-effective-tools]]", "[[raw/software-factories/web/huntley-ralph-wiggum-software-engineer]]", "[[raw/software-factories/poteto-x-matt-pocock/michelin-kitchen]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/repos/addyosmani-agent-skills]]", "[[raw/software-factories/repos/SNAPSHOT]]", "[[raw/software-factories/web/zmievsa-bitter-lesson-ate-your-ai-factory]]", "[[raw/software-factories/dex-horthy]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-13-50.jpg]]", "[[raw/software-factories/ai-engineer/2026-09-27-what-it-actually-takes-to-build-a-software-factory-tereza-tí]]", "[[raw/software-factories/ai-engineer/2026-09-30-the-death-of-the-code-review-what-the-data-actually-says-lau]]"]
related: ["[[2026-09-30 The Death of the Code Review]]", "[[AI Engineering Disciplines]]", "[[Inner Loop and Outer Loop]]", "[[Ralph Loop]]", "[[Doom Loop]]", "[[Long-Running Agents]]", "[[METR Time Horizon]]", "[[Validation Engineering]]", "[[Agent Verification]]", "[[Graph Engineering]]", "[[Harness Engineering]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Durable Execution]]", "[[LLM-as-Judge]]", "[[Feedback Loops]]", "[[Codex]]", "[[OpenAI Agents SDK]]", "[[Claude Agent SDK]]", "[[Google ADK]]", "[[LangChain Deep Agents]]", "[[LangGraph]]", "[[Claude Code]]", "[[Cursor]]", "[[Simon Willison]]", "[[Andrej Karpathy]]", "[[poteto]]", "[[pstack]]", "[[Matt Pocock Skills]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Validation Engineering Research]]", "[[2026-11-30 Graph Engineering Research]]", "[[2024-12-19 Building Effective Agents]]", "[[2025-09-29 Effective Context Engineering for AI Agents]]", "[[2026-02-05 My AI Adoption Journey]]", "[[2026-11-30 LangGraph Workflows and Agents]]", "[[2025-09-11 Writing Effective Tools for Agents]]", "[[2025-07-14 Ralph Wiggum as a Software Engineer]]", "[[2026-10-13 Michelin Kitchen Not Software Factory]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-23 Addy Osmani Agent Skills Repo]]", "[[2026-11-30 Memory Engineering Research]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Context Engineering Research]]", "[[Stripe Minions]]", "[[Geoffrey Huntley]]", "[[Steve Yegge]]", "[[Definition of Done]]", "[[Deterministic Agent Guardrails]]", "[[Offline Memory Consolidation]]", "[[Agent Permissions]]", "[[2026-10-26 The Bitter Lesson Ate Your AI Factory]]", "[[Bitter Lesson]]", "[[2026-12-06 12-Factor Factories and the War on Slop]]", "[[Forward Pressure and Back Pressure]]", "[[Dex Horthy]]", "[[2026-12-06 Why Software Factories Fail]]", "[[Thariq Shihipar]]", "[[Agentic Search]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-09-27 What It Actually Takes to Build a Software Factory]]", "[[Factory Missions]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, ai-engineering-disciplines, agent-loop]
aliases: [Agent Loop, Agentic Loop, Agentic Loop Design, Tool Loop, Autonomous Loop]
---

Loop engineering designs the cycle an agent repeats (act, observe, adjust) and the rules that end it: the definition of "done", hard caps and the feedback each cycle gets. It is the fifth of the [[AI Engineering Disciplines]] ([[2026-11-03 AI Engineering Disciplines Deck]]). The agent loop itself, a model calling tools until it stops, is the common definition of an agent across sources ([[2026-11-30 Loop Engineering Research]]).

## Explanation

### Deck definition

- The deck: the model does an action, monitors the result, adjusts and repeats; you set the number of cycles, the definition of "done", the stop condition and the feedback per cycle ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Question: "When does the loop stop?" Analogy: a thermostat measures, compares to the target and adjusts; a safety cutoff stops it ([[2026-11-03 AI Engineering Disciplines Deck]]).
- A bad loop does not stop, or stops at the first failure ([[2026-11-03 AI Engineering Disciplines Deck]]).
- A loop is one graph node that points to itself; validation failure messages are the context for the next cycle ([[2026-11-03 AI Engineering Disciplines Deck]]).

### The agent loop (mechanism)

- "An LLM agent runs tools in a loop to achieve a goal." ([[Simon Willison]]) ([[2026-11-30 Loop Engineering Research]]).
- Anthropic: agents are "typically just LLMs using tools based on environmental feedback in a loop"; they get ground truth from the environment each step, can pause for humans, and often stop at a maximum iteration count ([[2024-12-19 Building Effective Agents]]). Later Anthropic writing defines agents as LLMs autonomously using tools in a loop ([[2025-09-29 Effective Context Engineering for AI Agents]]).
- Mitchell Hashimoto: an agent is "the industry-adopted term for an LLM that can chat and invoke external behavior in a loop"; the minimum is reading files, running programs and making HTTP requests ([[2026-02-05 My AI Adoption Journey]]).
- [[Codex]] loop: build the prompt, call the model, run any requested tool, append the output, call again; the turn ends when the model returns a message with no tool call; one turn can hold hundreds of tool calls ([[2026-11-30 Loop Engineering Research]]).
- [[OpenAI Agents SDK]]: the run ends when the model "produces text output with the desired type, and there are no tool calls"; over `max_turns` it raises `MaxTurnsExceeded` unless an `error_handlers["max_turns"]` handler returns a controlled output; a third-party reference lists the default `max_turns` as 10 ([[2026-11-30 Loop Engineering Research]]).
- [[Google ADK]] `LoopAgent` stops at `max_iterations` or when a sub-agent sets `escalate = True` (usually through an `exit_loop` tool); with neither it runs forever ([[2026-11-30 Loop Engineering Research]]).
- [[LangGraph]]'s agent loops between an LLM node and a tool node through a conditional edge that ends when no tool call is made ([[2026-11-30 LangGraph Workflows and Agents]]).
- Anthropic's tool evals run as simple while-loops alternating LLM API calls and tool calls, one per task ([[2025-09-11 Writing Effective Tools for Agents]]).
- The [[Claude Agent SDK]] loop slide: gather context, take action, verify work. [[Thariq Shihipar]]: "not the only way to build an agent, but ... a pretty good way to think about it"; a plan, when wanted, goes between gathering context and acting, at a latency cost; the steps are suggested in the prompt, not enforced, because a read-only question needs no verification ([[2026-01-05 Claude Agent SDK Workshop]]).
- His "meta learning for designing an agent loop": "read the transcripts over and over again" and ask what the agent is doing and how to help it ([[2026-01-05 Claude Agent SDK Workshop]]).

![[raw/assets/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic/00-22-20.jpg]]

### Current state (2025-2026)

- Simon Willison (2025-09-30) called designing agentic loops "a critical new skill" ([[2026-11-30 Loop Engineering Research]]).
- Two loops ([[Inner Loop and Outer Loop]]): the inner loop is the model-tool cycle in one turn; the outer loop restarts the agent on the same goal until an external check passes ([[Ralph Loop]], [[Cursor]]'s planner/worker/judge cycles). The notes' author infers the deck covers the inner loop, while the 2025-2026 change is in the outer loop, loop detection and surviving a full context window ([[2026-11-30 Loop Engineering Research]]).
- Loops got longer: see [[METR Time Horizon]] and [[Long-Running Agents]] ([[2026-11-30 Loop Engineering Research]]).
- Loop control moved into hooks: [[Claude Code]] Stop hooks can block the agent from stopping; `stop_hook_active` prevents blocking forever, and Claude Code caps consecutive continuations at 8 ([[2026-11-30 Loop Engineering Research]]).
- Anthropic's Agent SDK cycle: "gather context -> take action -> verify work -> repeat"; verification in order of reliability: rules (lint, types), visual feedback (Playwright screenshots), then [[LLM-as-Judge]], "generally not a very robust method" ([[2026-11-30 Loop Engineering Research]]).
- Validation is the loop's stop condition: a Stop hook keeps the loop running "until the typecheck passes or the block limit is reached" ([[2026-11-30 Validation Engineering Research]]).
- Good loop problems have clear success criteria and need trial and error (failing tests, performance tuning, dependency upgrades); "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it." ([[2026-11-30 Loop Engineering Research]]).
- Huang et al. (ICLR 2024): LLMs "cannot improve their reasoning performance through intrinsic self-correction" without external feedback, so loops need real signals ([[2026-11-30 Loop Engineering Research]]).

### Stop conditions (combine several)

- An external success signal (tests pass, checklist met, judge says done); a completion token (Ralph's `--completion-promise "DONE"`); hard caps on iterations, turns, time and money (Willison's $5 Fly.io budget); escalation to a human after repeated denials (Claude Code auto mode: 3 consecutive or 20 total) ([[2026-11-30 Loop Engineering Research]]).
- Stop conditions and "don't stop while a next step remains" are written in the prompt ([[2026-11-30 Prompt Engineering Research]]).
- Pre-exit checks and loop detection: [[LangChain Deep Agents]] `PreCompletionChecklistMiddleware` and `LoopDetectionMiddleware`, fingerprinting of recent tool calls, and time-budget warnings (see [[Doom Loop]]) ([[2026-11-30 Loop Engineering Research]]).
- Practitioner rule: every unattended run needs a machine-checkable exit predicate, an external verifier, a budget in turns, money and wall-clock, and a stuck detector; "a duration is not a finish condition" (pstack guide) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Ralph loops should restart only at recorded task boundaries: "A process exit is not evidence that a task passed" ([[2026-11-23 Addy Osmani Agent Skills Repo]]).
- [[Tejas Kumar]] counts the agent loop as one part of the harness, which is "the stuff around the agent loop ... it could be a loop around your agent loop". His demo has both: an inner `while (true)` loop capped by `maxIterations`, and an outer `runHarness` loop that reruns the whole attempt until verification passes, a fatal failure, or `maxAttempts` ("enforcing the max steps, but at the harness level for safety") ([[2026-05-17 Harnesses in AI a Deep Dive]]).

### Context across cycles

- Keep one context and compact it ([[Codex]], [[Claude Agent SDK]]; see [[Context Compaction]]), or restart with fresh context each cycle and keep state in files and git ([[Ralph Loop]], Cursor) ([[2026-11-30 Loop Engineering Research]]).
- Codex keeps the prompt append-only so each request hits the [[Prompt Caching|prompt cache]]; without caching the JSON sent grows quadratically ([[2026-11-30 Loop Engineering Research]]).
- LangChain's "reasoning sandwich": extra-high reasoning for planning and verification, high for building; on Terminal Bench 2.0 all-xhigh scored 53.9% (timeouts), all-high 63.6%, the sandwich 66.5% ([[2026-11-30 Loop Engineering Research]]).

## Examples

- Deck, "Make the tests pass": edit code, run tests, read errors, back with the errors; stop when all tests pass; stop after 5 cycles or the same error two times in sequence; each cycle gets only the failed-test output, not the full log ([[2026-11-03 AI Engineering Disciplines Deck]]).
- poteto: verification is what makes an agent loop a loop. Hill climbing is the same loop driven by a rubric or score instead of yes/no; poteto first used it for agents-window performance, and [[Andrej Karpathy]]'s auto-research builds on the same idea ([[2026-10-13 Michelin Kitchen Not Software Factory]]).
- [[pstack]] loop playbooks: `autonomous-run` ("plateau is not a stop"), `hillclimb` (target plus a minimum number of iterations), `orchestrate` (TIMEBOX in every brief; stop spawning at about 70% of budget), `autopilot-full` (hourly audit tick), `babysit` (one retry after flake classification) ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Matt Pocock Skills]]: `diagnosing-bugs` phase gates (no Phase 2 without a red-capable command), `wayfinder` (one ticket per session), Ralph caps of 5-10 iterations for small tasks and 30-50 for larger, a Docker sandbox ([[2026-10-13 Modern AI Engineering Workbook]]).
- Vendor caps: Claude Code `/goal` "or stop after 20 turns", `max_turns`, `max_budget_usd`; Stripe allows at most two CI rounds ([[2026-10-13 Modern AI Engineering Workbook]]).
- Runaway costs (Steve Kinney): overnight loops billed about $858 and $960 on consecutive nights, one about $6,000, a summariser $437 after listing one directory 14,000 times; `max_iterations: 0` produced 1,966 attempts ([[2026-10-13 Modern AI Engineering Workbook]]).
- Anthropic: an evaluator loop is worth it "only when a task sits beyond what the model reliably handles alone" ($200 full harness vs $9 solo) ([[2026-10-13 Modern AI Engineering Workbook]]).
- Huntley's Ralph is an outer Bash loop that restarts the agent on the same prompt forever ([[2025-07-14 Ralph Wiggum as a Software Engineer]]).
- Factory (Sep 2026): "Factory Missions run loops in the loop": each agent runs its own loop inside the mission's big loop; the loop's core (iterator, exits, entry conditions) is "the same" from induction to software factories, and the open problem is verifiable exit conditions ([[Factory Missions]]; [[2026-09-27 What It Actually Takes to Build a Software Factory]]).
- Loops instead of review: [[Laurie Voss]] (July 2026) relays Peter Steinberger (OpenClaw) that you should design the loops that prompt your agents rather than prompt them, and [[Andrej Karpathy]] on taking yourself out of the loop. The bet is "that loop design substitutes for inspection", and whether a loop can review your code "depends entirely on what the loop can see": tests cannot see external users, an unowned cron job or 13,044 `unsafe` blocks ([[2026-09-30 The Death of the Code Review]]).

## Related Ideas

- [[Validation Engineering]] supplies the stop condition and the feedback for each cycle; [[Agent Verification]] is the coding-agent form of the same signal ([[2026-11-30 Validation Engineering Research]]).
- [[Graph Engineering]]: graphs contain loops; a loop is a node with an edge to itself ([[2026-11-30 Graph Engineering Research]]).
- [[Harness Engineering]]: caps, hooks, time warnings and denial escalation are harness features; LangChain counts its loop middleware as harness engineering ([[2026-11-30 Loop Engineering Research]]).
- [[Memory Engineering]]: fresh-restart loops depend on state in files and git ([[2026-11-30 Loop Engineering Research]]).
- [[Ralph Loop]], [[Long-Running Agents]] and [[Doom Loop]] are specific outer-loop techniques and failure modes; [[Inner Loop and Outer Loop]] names the two levels. Inference: [[Feedback Loops]] covers the developer-side meaning of loops rather than the agent's run loop.
- Anti-patterns: agent-writable done markers (`touch done`), a verifier the worker can edit; "A loop you don't trust just produces unchecked work faster" ([[2026-10-13 Modern AI Engineering Workbook]]).
- [[Forward Pressure and Back Pressure]]: [[Dex Horthy]] says "loops" is more useful as the interplay of what starts work and what improves output before a person sees it ([[2026-12-06 12-Factor Factories and the War on Slop]]).

## Open Questions

- Deck vs notes: the deck stops "after 5 cycles, or the same error two times in sequence". The research notes say plain iteration counters are "too coarse" (OPENDEV) and that detectors use a fingerprint window (3 repetitions within the last 20 calls) or per-file edit counts ([[2026-11-30 Loop Engineering Research]]).
- Deck vs notes: the deck covers only the inner loop; the outer loop (fresh restarts, judge agents, Stop hooks) is absent ([[2026-11-30 Loop Engineering Research]]).
- Deck vs notes: the deck orders Loop (05) before Harness (06); a survey cited in the graph notes orders prompt, context, harness, loop, graph ([[2026-11-30 Graph Engineering Research]]).
- Who decides "done", code or a model? Anthropic ranks LLM-as-judge least robust; Cursor uses a judge agent to decide whether to continue ([[2026-11-30 Loop Engineering Research]]).
- One long compacted context vs fresh restarts: no source compares both on the same task ([[2026-11-30 Loop Engineering Research]]).
- Where do limits live? The workbook lists loop limits inside skills as an anti-pattern because the harness owns limits ([[2026-10-13 Modern AI Engineering Workbook]]), while the deck puts the cycle cap in loop design and the research notes also write stop conditions into the prompt ([[2026-11-03 AI Engineering Disciplines Deck]]) ([[2026-11-30 Prompt Engineering Research]]). Inference: these may be compatible (caps in the harness, "done" criteria in the prompt), but no source says so.
- [[Stanislav Zmiev]] dates the end of the Ralph loop and loop engineering to GPT-5.4, which kept track of long task lists without them ([[2026-10-26 The Bitter Lesson Ate Your AI Factory]]). The research notes treat loop design as current practice.
