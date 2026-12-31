---
type: source
created: 2026-11-30
updated: 2026-12-31
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]"]
related: ["[[Loop Engineering]]", "[[AI Engineering Disciplines]]", "[[Inner Loop and Outer Loop]]", "[[Ralph Loop]]", "[[Doom Loop]]", "[[METR Time Horizon]]", "[[Context Compaction]]", "[[Prompt Caching]]", "[[Claude Code]]", "[[Codex]]", "[[Google ADK]]", "[[Cursor]]", "[[LangChain Deep Agents]]", "[[Simon Willison]]", "[[Context Engineering]]", "[[Memory Engineering]]", "[[Harness Engineering]]", "[[METR]]", "[[Geoffrey Huntley]]", "[[OpenAI Agents SDK]]", "[[Claude Agent SDK]]", "[[Definition of Done]]", "[[Deterministic Agent Guardrails]]", "[[Long-Running Agents]]", "[[Agent Permissions]]", "[[Vivek Trivedy]]"]
supersedes: []
superseded_by: []
tags: [software-factories, loop-engineering, agent-loop, ai-engineering-disciplines, research-notes]
---

Research notes on the state of [[Loop Engineering]] in 2025-2026, compiled by Claude from web sources on 2026-11-30 as background for the [[AI Engineering Disciplines]] deck. Main message: agent loops got much longer, the outer loop became a product feature ([[Ralph Loop]], Stop hooks, judge agents), and harnesses added loop detection and pre-exit checks ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Summary

- Secondary source: every claim in the raw notes links to a web page; original URLs are kept below where a claim depends on one ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Definition: loop engineering designs the cycle an agent repeats (act, observe, adjust) and the rules that end it: the definition of "done", the hard caps, and the feedback each cycle gets. [[Simon Willison]] called "designing agentic loops" "a critical new skill" (2025-09-30, [link](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/)) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- The common definition of an agent is a loop: "An LLM agent runs tools in a loop to achieve a goal." (Willison) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Two loops ([[Inner Loop and Outer Loop]]): the inner loop is the model-tool cycle inside one turn and ends when the model stops calling tools; the outer loop restarts the agent on the same goal across turns or sessions until an external check passes (Ralph loop, [[Cursor]]'s planner/worker/judge cycles) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Inference (by the notes' author): the deck covers the inner loop well (stop on pass, cap at N cycles, feed only failing output); the 2025-2026 changes are mostly in the outer loop, loop detection, and how loops survive a full context window ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Key Points

### What changed in 2025-2026

- Loops got much longer: [[METR Time Horizon]] (TH1.1, 2026-01-29) doubles about every 196 days across all models, 131 days for models since 2023, 89 days for models since 2024; Claude Opus 4.5 scored 320 minutes and GPT-5 214 minutes. Anthropic said Claude Sonnet 4.5 kept focus "for more than 30 hours" in internal tests (2025-09-29) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- The outer loop became a product feature: the [[Ralph Loop]] ("Ralph Wiggum" technique: re-feed the same prompt until done) is an Anthropic-verified [[Claude Code]] plugin with about 196,500 installs. A Stop hook blocks exit and re-feeds the prompt; the loop ends on a completion phrase or `--max-iterations` ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop)) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Loop control moved into hooks: Claude Code Stop hooks can block the agent from stopping and give a reason to continue. Hook input carries `stop_hook_active` to avoid blocking forever; Claude Code caps this at 8 consecutive continuations (`CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`). Hooks can be `prompt` or `agent` type, so a model decides whether the work is done ([Claude Code hooks](https://code.claude.com/docs/en/hooks)) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Multi-agent outer loops at scale: Cursor (2026-01-14) ran hundreds of agents for about a week to build a browser (over 1 million lines in about 1,000 files). A judge agent decides at the end of each cycle whether to continue, and "the next cycle then starts fresh" to fight drift and tunnel vision ([Cursor](https://cursor.com/blog/scaling-agents)) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- [[Context Compaction]] became the standard way to keep one loop alive: [[Codex|OpenAI Codex]] compacts when tokens pass `auto_compact_limit`, via `/responses/compact`; the Claude Agent SDK compacts as the context limit nears ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Inner loop mechanics

- The Codex loop ([[Loop Engineering|Agent Loop]]): build prompt, call model, run any requested tool, append output, call again. The turn ends when the model returns an assistant message with no tool call; one turn can hold hundreds of tool calls ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- OpenAI Agents SDK: the run ends when the model "produces text output with the desired type, and there are no tool calls". Over `max_turns` the runner raises `MaxTurnsExceeded`; an `error_handlers["max_turns"]` handler can return a controlled final output. A third-party reference lists the default `max_turns` as 10 ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- [[Google ADK]] `LoopAgent`: stops at `max_iterations` or when a sub-agent sets `escalate = True`, usually through an `exit_loop` tool the critic calls "ONLY when the critique indicates no further changes are needed". With no `max_iterations` and no escalate path, the loop runs forever ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### The shape of one cycle

- Anthropic's Agent SDK loop: "gather context -> take action -> verify work -> repeat" (2025-09-29) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Verification in order of reliability: rules (lint, type checks, explicit failed-rule reports), visual feedback (screenshots via Playwright), then LLM-as-judge, which Anthropic calls "generally not a very robust method" ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Good loop problems have clear success criteria and need trial and error: failing tests, performance tuning, dependency upgrades, shrinking Docker images. "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it." (Willison) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Stop conditions (combine several)

- A success signal from outside the model: tests pass, checklist met, judge agent says done ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- A completion token the model must emit (Ralph's `--completion-promise "DONE"`) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Hard caps: iterations, turns, time, money. Willison gave a test agent a dedicated Fly.io organisation with a $5 budget ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Escalation to a human after repeated denials: Claude Code auto mode hands control back after 3 consecutive or 20 total blocked actions; in headless mode the process ends ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Pre-exit checks and loop detection

- [[LangChain Deep Agents]] `PreCompletionChecklistMiddleware` intercepts the agent before exit and forces a verification pass against the task spec, aimed at agents that stop after only re-reading their own code ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- LangChain `LoopDetectionMiddleware` counts edits per file and tells the agent to reconsider after N edits, aimed at [[Doom Loop|doom loops]] of 10+ similar edits ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Fingerprinting: hash each (tool name, arguments) pair and track a window of recent calls. The OPENDEV terminal-agent paper (March 2026, [arXiv 2603.05344](https://arxiv.org/abs/2603.05344)) and open-source doom-loop detectors use this; they normalise arguments and then tell the agent to "try a fundamentally different approach" ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Time-budget warnings injected by the harness make the agent wrap up and switch to verification ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Fresh context vs one long context

- Keep one context and compact it (Codex, Claude Agent SDK), or restart with fresh context each cycle and keep state in files and git (Ralph, Cursor) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Codex keeps the prompt append-only so each new prompt is an exact prefix of the last and hits the prompt cache; changing tools, model, sandbox or working directory mid-loop breaks the cache, so Codex appends a new message instead of editing old ones (see [[Prompt Caching]]) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Reasoning budget per phase

- LangChain's "reasoning sandwich": extra-high reasoning for planning and verification, high for building. On Terminal Bench 2.0, all-xhigh scored 53.9% (timeouts), all-high 63.6%, the sandwich 66.5% ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Numbers

- METR TH1.1: doubling time 196.5 days (all models), 130.8 (since 2023), 88.6 (since 2024). The suite grew from 170 to 228 tasks; only 5 of 31 long (8h+) tasks have measured human baselines; METR says the trend "is somewhat sensitive to task composition" ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Cursor: browser in about a week (1M+ lines); a Solid-to-React migration over three weeks (+266K/-193K lines); video rendering made 25x faster. With flat self-coordination, 20 agents produced the throughput of 2-3 because they waited on locks ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- LangChain: harness-only changes (self-verification loop, pre-completion checklist, loop detection, time budget, reasoning sandwich) raised Terminal Bench 2.0 from 52.8% to 66.5% with the model fixed (gpt-5.2-codex); no per-change scores except for reasoning budgets ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- OPENDEV: fingerprint detection catches stuck loops within 3 repetitions using a sliding window of the 20 most recent calls; iteration counters were "too coarse" (via a secondary summary) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Huang et al. (Google DeepMind, ICLR 2024, [arXiv 2310.01798](https://arxiv.org/abs/2310.01798)): LLMs "cannot improve their reasoning performance through intrinsic self-correction" without external feedback, and self-correction can make results worse ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Failure modes

- No external signal: asking the model "are you done?" with no test or tool result relies on intrinsic self-correction ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Stopping too early: agents stop after re-reading their own code. Cursor saw Opus 4.5 "stop early and take shortcuts" on very long tasks while GPT-5.2 stayed focused ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- [[Doom Loop|Doom loops]]: the same edit or failed call repeated ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- No cap: ADK loops with no `max_iterations` and no escalate path run forever; the Ralph plugin's default `--max-iterations` is reported as 0 (unlimited) in one code analysis ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- A Stop hook that never resolves keeps the session alive (one bug report: about 50 minutes); check `stop_hook_active` ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Context growth: each cycle resends the whole history; Codex notes the JSON sent grows quadratically without caching. Stop-hook loops in one session pile up context and can degrade through compaction ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Drift and tunnel vision over long runs: Cursor still needs periodic fresh starts ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Lost result at the cap: hitting `max_turns` mid tool-chain can lose the last tool result (forum report); use an error handler ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

### Relation to the other disciplines

- [[Context Engineering]]: compaction, append-only prompts and fresh restarts are context choices made for the loop ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- [[Memory Engineering]]: fresh-restart loops depend on state in files and git ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- [[Harness Engineering]]: caps, hooks, time warnings and denial escalation are harness features; LangChain counts its loop middleware as harness engineering ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Validation: the stop condition is a validation check. Orchestration: Cursor's planner/worker/judge is an outer loop run by several agents. Evaluation: METR time horizons and Terminal Bench measure how far loops get ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- The notes say the vault already held Huntley's original Ralph post (2025-07), Anthropic's long-running harness post (2025-11) and Anthropic's Building Effective Agents (2024-12) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Entities

- [[Claude Code]], [[Codex|OpenAI Codex]], [[Google ADK]], [[Cursor]], [[LangChain Deep Agents]], [[Simon Willison]] ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Passing mentions: METR, OpenAI Agents SDK, Claude Agent SDK, Geoffrey Huntley, Wilson Lin, Michael Bolin ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Concepts

- [[Loop Engineering]], [[Loop Engineering|Agent Loop]], [[Inner Loop and Outer Loop]], [[Ralph Loop]], [[Doom Loop]], [[METR Time Horizon]], [[Context Compaction]], [[Prompt Caching]], [[AI Engineering Disciplines]] ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Notable Quotes

- "An LLM agent runs tools in a loop to achieve a goal." (Simon Willison) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it." (Simon Willison) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- LLM-as-judge is "generally not a very robust method" (Anthropic) ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).

## Open Questions

- One long context vs fresh restarts: no source compares both on the same task ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Who decides "done", code or a model? Anthropic ranks LLM-as-judge as the least robust check; Cursor uses a judge agent to decide whether to continue. Inference (by the notes' author): code checks where they exist, a judge only for the goal-level question ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Is the time-horizon trend real? METR says it is sensitive to task choice and its scaffold change (Vivaria to Inspect) moved some scores; critics say the faster trend may be an artifact of task selection ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- How much structure? Cursor: "too little structure causes conflicts and duplicated work, and too much causes fragility"; removing an integrator role helped ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- The Sonnet 4.5 "30 hours" figure is from internal tests with no independent check ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
- Deck vs notes: the deck's loop example stops "after 5 cycles, or the same error two times in sequence". The notes report that plain iteration counters are "too coarse" (OPENDEV) and that detectors use a fingerprint window (3 repetitions within the last 20 calls) or per-file edit counts. The deck's analogy and example cover only the inner loop; the outer loop (restarts with fresh context, judge agents, Stop hooks) is absent from the deck ([[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]).
