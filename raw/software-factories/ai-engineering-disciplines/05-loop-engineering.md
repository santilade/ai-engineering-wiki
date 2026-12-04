# Loop engineering: state of practice (research notes)

Compiled by Claude (web research) on 2026-11-30 for the AI Engineering Disciplines deck. Secondary source: every claim links to the page it came from.

## Definition and scope

- Loop engineering designs the cycle an agent repeats (act, observe, adjust) and the rules that end it: the definition of "done", the hard caps, and the feedback each cycle gets. Simon Willison calls "designing agentic loops" "a critical new skill" and "a very new skill" (2025-09-30). ([Designing agentic loops](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/))
- The common definition of an agent is itself a loop: "An LLM agent runs tools in a loop to achieve a goal." ([Simon Willison, agentic engineering guide](https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/))
- There are two loops to engineer. The **inner loop** is the model-tool cycle inside one turn; it ends when the model stops calling tools. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) The **outer loop** restarts the agent on the same goal across turns or sessions until an external check passes (for example the Ralph loop or Cursor's planner/worker/judge cycles). ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop)) ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- Inference: the deck slide covers the inner loop well (stop on pass, cap at N cycles, feed only failing output). The 2025-2026 changes are mostly in the outer loop, in loop-detection, and in how loops survive a full context window.

## What changed in 2025-2026

- **Loops got much longer.** METR's time-horizon measure (the human task length a model finishes 50% of the time) doubles about every 196 days across all models, every 131 days for models since 2023, and every 89 days for models since 2024 (TH1.1, 2026-01-29). Claude Opus 4.5 scored 320 minutes and GPT-5 214 minutes. ([Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1)) Anthropic said Claude Sonnet 4.5 kept focus "for more than 30 hours" on complex tasks in internal tests (2025-09-29). ([Introducing Claude Sonnet 4.5](https://www.anthropic.com/news/claude-sonnet-4-5))
- **The outer loop became a product feature.** The "Ralph Wiggum" technique (re-feed the same prompt until done) is now an Anthropic-verified Claude Code plugin with about 196,500 installs. A Stop hook blocks exit and re-feeds the prompt; the loop ends on a completion phrase or `--max-iterations`. ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop))
- **Loop control moved into hooks.** Claude Code Stop hooks can block the agent from stopping and give it a reason to continue. The hook input carries `stop_hook_active` so the hook can avoid blocking forever, and Claude Code caps this at 8 consecutive continuations (configurable with `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP`). Hooks can also be `prompt` or `agent` type, so a model decides whether the work is done. ([Claude Code hooks reference](https://code.claude.com/docs/en/hooks))
- **Multi-agent outer loops at scale.** Cursor (2026-01-14) ran hundreds of agents for about a week to build a browser (over 1 million lines in about 1,000 files). At the end of each cycle a judge agent decides whether to continue, and "the next cycle then starts fresh" to fight drift and tunnel vision. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- **Compaction became the standard way to keep one loop alive.** Codex compacts automatically when the token count passes `auto_compact_limit`, using a `/responses/compact` endpoint. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) The Claude Agent SDK also compacts as the context limit nears. ([Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk))

## Core techniques and patterns

**Inner loop mechanics**
- The Codex loop: build prompt, call model, run any requested tool, append output, call again. The turn ends when the model returns an assistant message with no tool call. One turn can hold hundreds of tool calls. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/))
- OpenAI Agents SDK: the run ends when the model "produces text output with the desired type, and there are no tool calls". Handoffs and tool calls send it round again. Over `max_turns` the runner raises `MaxTurnsExceeded`; an `error_handlers["max_turns"]` handler can return a controlled final output instead of an error. ([Running agents](https://openai.github.io/openai-agents-python/running_agents/)) A third-party reference lists the default `max_turns` as 10 (not stated on the docs page). ([pypi openai-agents reference](https://tessl.io/registry/tessl/pypi-openai-agents))
- Google ADK `LoopAgent`: the loop stops at `max_iterations` or when a sub-agent sets `escalate = True`, usually through an `exit_loop` tool that the critic calls "ONLY when the critique indicates no further changes are needed". ([ADK loop agents](https://google.github.io/adk-docs/agents/workflow-agents/loop-agents)) Without `max_iterations` and with no escalate path, the loop runs forever. ([ADK LoopAgent analysis](https://pub.towardsai.net/google-adks-loopagent-only-stops-on-one-signal-and-adk-2-0-is-already-replacing-it-f8f118895e96))

**The shape of one cycle**
- Anthropic's Agent SDK loop: "gather context -> take action -> verify work -> repeat" (2025-09-29). ([Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk))
- Verify with, in order of reliability: rules (lint, type checks, explicit failed-rule reports), visual feedback (screenshots via Playwright), and LLM-as-judge, which Anthropic calls "generally not a very robust method". ([Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk))
- Good loop problems have clear success criteria and need trial and error: failing tests, performance tuning, dependency upgrades, shrinking Docker images. "If you can reduce a problem to a robust test suite you can set a coding agent loop loose on it." ([Designing agentic loops](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/)) ([Dries Buytaert summary](https://dri.es/node/6061))

**Stop conditions (combine several)**
- Success signal from outside the model: tests pass, checklist met, judge agent says done. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- A completion token the model must emit (Ralph's `--completion-promise "DONE"`). ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop))
- Hard caps: iteration count, turn count, time budget, money budget. Willison gave a test agent a dedicated Fly.io organisation with a $5 budget. ([Designing agentic loops](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/))
- Escalation to a human after repeated denials: Claude Code auto mode hands control back after 3 consecutive or 20 total blocked actions; in headless mode the process ends. ([Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode))

**Pre-exit checks and loop detection**
- LangChain's `PreCompletionChecklistMiddleware` intercepts the agent before it exits and forces a verification pass against the task spec. It targets agents that stop after only re-reading their own code. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))
- LangChain's `LoopDetectionMiddleware` counts edits per file and tells the agent to reconsider after N edits, aimed at "doom loops" of 10+ similar edits. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))
- Fingerprinting: hash each (tool name, arguments) pair and track a window of recent calls. The OPENDEV terminal agent paper (March 2026) and open-source "doom loop" detectors use this; detectors normalise arguments first and then tell the agent to "try a fundamentally different approach". ([Building Effective AI Coding Agents for the Terminal](https://arxiv.org/abs/2603.05344)) ([ml-intern doom_loop.py](https://huggingface.co/spaces/smolagents/ml-intern/blob/main/agent/core/doom_loop.py))
- Time-budget warnings injected by the harness make the agent wrap up and switch to verification. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))

**Fresh context vs one long context**
- Keep one context and compact it (Codex, Claude Agent SDK). ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) ([Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk))
- Or restart with fresh context each cycle and keep state in files and git (Ralph, Cursor). ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop)) ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- Codex keeps the prompt append-only so each new prompt is an exact prefix of the last and hits the prompt cache. Changing tools, model, sandbox or working directory mid-loop breaks the cache, so Codex appends a new message instead of editing old ones. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/))

**Reasoning budget per phase**
- LangChain's "reasoning sandwich" uses extra-high reasoning for planning and verification and high reasoning for building. All-xhigh scored 53.9% (timeouts); all-high 63.6%; the sandwich 66.5% on Terminal Bench 2.0. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))

## Tools, frameworks and standards

- **Claude Code hooks** (`Stop`, `SubagentStop`, `stop_hook_active`, 8-continuation cap, prompt/agent hooks). ([Claude Code hooks reference](https://code.claude.com/docs/en/hooks))
- **Ralph Loop plugin** for Claude Code (`/ralph-loop`, `--max-iterations`, `--completion-promise`, `/cancel-ralph`). ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop))
- **OpenAI Agents SDK** (`Runner`, `max_turns`, `MaxTurnsExceeded`, `error_handlers`). ([Running agents](https://openai.github.io/openai-agents-python/running_agents/))
- **OpenAI Codex CLI** (turn-based loop, auto-compaction via `/responses/compact`). ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/))
- **Google ADK** (`LoopAgent`, `max_iterations`, `escalate`). ([ADK loop agents](https://google.github.io/adk-docs/agents/workflow-agents/loop-agents))
- **LangChain Deep Agents** middleware (pre-completion checklist, loop detection). ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))
- **METR time horizons** as the main public measure of how long a loop can run usefully. ([Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1))

## Numbers and evidence

- METR TH1.1 doubling time: 196.5 days (all models), 130.8 days (since 2023), 88.6 days (since 2024). The suite grew from 170 to 228 tasks; only 5 of 31 long (8h+) tasks have measured human baselines. METR warns the trend "is somewhat sensitive to task composition". ([Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1))
- Cursor: browser built in about a week (1M+ lines); a Solid-to-React migration ran over three weeks (+266K/-193K lines); a long-running agent made video rendering 25x faster. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- Cursor: with flat self-coordination, 20 agents produced the throughput of 2-3 agents because they waited on locks. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- LangChain: harness-only changes (self-verification loop, pre-completion checklist, loop detection, time budget, reasoning sandwich) raised Terminal Bench 2.0 from 52.8% to 66.5% with the model fixed (gpt-5.2-codex). The post gives no per-change scores except for reasoning budgets. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))
- OPENDEV paper: fingerprint-based detection catches stuck loops within 3 repetitions, using a sliding window of the 20 most recent calls; iteration counters were "too coarse" (figures reported in a secondary summary of the paper). ([Building Effective AI Coding Agents for the Terminal](https://arxiv.org/abs/2603.05344))
- Older classic: Huang et al. (Google DeepMind, ICLR 2024) found that LLMs "cannot improve their reasoning performance through intrinsic self-correction" without external feedback, and that self-correction can make results worse. Use real feedback (code execution, tools, verifiers). ([Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798))

## Failure modes and anti-patterns

- **No external signal.** A loop that asks the model "are you done?" with no test or tool result relies on intrinsic self-correction, which does not work well. ([Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798))
- **Stopping too early.** Agents stop after re-reading their own code instead of testing it. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)) Cursor saw Opus 4.5 "stop early and take shortcuts" on very long tasks, while GPT-5.2 stayed focused. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- **Doom loops.** The agent repeats the same edit or the same failed call. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering)) ([When Agents Do Not Stop](https://huggingface.co/papers/2607.01641))
- **No cap.** ADK loops with no `max_iterations` and no escalate path run forever. ([ADK LoopAgent analysis](https://pub.towardsai.net/google-adks-loopagent-only-stops-on-one-signal-and-adk-2-0-is-already-replacing-it-f8f118895e96)) The Ralph plugin's default `--max-iterations` is reported as 0 (unlimited) in one code analysis. ([DeepWiki: ralph-wiggum plugin](https://deepwiki.com/anthropics/claude-code/4.5-ralph-wiggum-plugin))
- **Stop hook that never resolves.** A hook that blocks on a condition that cannot be met keeps the session alive; one bug report describes a Stop-hook loop running about 50 minutes. Check `stop_hook_active`. ([Claude Code hooks reference](https://code.claude.com/docs/en/hooks)) ([Claude Code hooks guide](https://dev.to/nishilbhave/claude-code-hooks-12-production-patterns-and-the-stop-hook-trap-3kib))
- **Context growth in one long loop.** Each cycle resends the whole history; Codex notes the JSON sent grows quadratically without caching. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) Stop-hook loops in one session pile up context and can degrade through compaction. ([Claude Code hooks guide](https://dev.to/nishilbhave/claude-code-hooks-12-production-patterns-and-the-stop-hook-trap-3kib))
- **Drift and tunnel vision over long runs.** Cursor still needs periodic fresh starts; some agents "run far too long". ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- **Lost result at the cap.** A forum report says hitting `max_turns` mid tool-chain loses the last tool result; use an error handler to return a controlled final output. ([OpenAI community report](https://community.openai.com/t/maxturnsexceeded-error-during-agent-tool-execution-unable-to-retrieve-final-output/1370708)) ([Running agents](https://openai.github.io/openai-agents-python/running_agents/))

## Open debates

- **One long context vs fresh restarts.** Codex and the Claude Agent SDK compact a single context. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/)) Ralph and Cursor restart fresh and keep state in files. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)) No source compares both on the same task.
- **Who decides "done": code or a model?** Anthropic ranks LLM-as-judge as the least robust check. ([Building agents with the Claude Agent SDK](https://claude.com/blog/building-agents-with-the-claude-agent-sdk)) Cursor uses a judge agent to decide whether to continue. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents)) Inference: use code checks where they exist and a judge only for the goal-level "is the project done" question.
- **Is the time-horizon trend real?** METR says it is sensitive to task choice and that its scaffold change (Vivaria to Inspect) moved some scores. ([Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1)) Critics suggest the faster trend may be an artifact of the tasks chosen. ([LessWrong discussion](https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year))
- **How much structure?** Cursor found "too little structure causes conflicts and duplicated work, and too much causes fragility", and that removing an integrator role helped. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- **Single "30 hours" claims.** The Sonnet 4.5 30-hour figure is from Anthropic's internal tests and has no independent check. ([Introducing Claude Sonnet 4.5](https://www.anthropic.com/news/claude-sonnet-4-5))

## How it relates to the other disciplines

- **Context (02):** every cycle adds tokens; compaction, append-only prompts and fresh restarts are context choices made for the loop. ([Unrolling the Codex agent loop](https://openai.com/index/unrolling-the-codex-agent-loop/))
- **Memory (04):** fresh-restart loops depend on state in files and git between iterations. ([Ralph Loop plugin](https://claude.com/plugins/ralph-loop))
- **Harness (06):** caps, hooks, time warnings and denial-escalation are harness features; LangChain counts its loop middleware as harness engineering. ([Improving Deep Agents with harness engineering](https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering))
- **Validation (07):** the stop condition is a validation check; the loop is only as good as the test or rule that ends it. ([Designing agentic loops](https://simonwillison.net/2025/Sep/30/designing-agentic-loops/))
- **Orchestration (09):** Cursor's planner/worker/judge is an outer loop run by several agents. ([Scaling long-running autonomous coding](https://cursor.com/blog/scaling-agents))
- **Evaluation (11):** METR time horizons and Terminal Bench measure how far loops get. ([Time Horizon 1.1](https://metr.org/blog/2026-1-29-time-horizon-1-1))
- Already in the vault and not repeated here: Huntley's original Ralph post (2025-07), Anthropic's long-running harness post (initializer agent, progress file; 2025-11), Anthropic's Building Effective Agents (evaluator-optimizer loop; 2024-12).

## Sources

- Designing agentic loops, Simon Willison, 2025-09-30, https://simonwillison.net/2025/Sep/30/designing-agentic-loops/ (accessed 2026-11-30)
- What is agentic engineering (guide), Simon Willison, undated, https://simonwillison.net/guides/agentic-engineering-patterns/what-is-agentic-engineering/ (accessed 2026-11-30)
- Software as clay on the wheel (summary of Willison's loop), Dries Buytaert, undated, https://dri.es/node/6061 (accessed 2026-11-30)
- Unrolling the Codex agent loop, Michael Bolin / OpenAI, 2026-01-23, https://openai.com/index/unrolling-the-codex-agent-loop/ (accessed 2026-11-30)
- Building agents with the Claude Agent SDK, Anthropic, 2025-09-29, https://claude.com/blog/building-agents-with-the-claude-agent-sdk (accessed 2026-11-30)
- Running agents, OpenAI Agents SDK docs, undated, https://openai.github.io/openai-agents-python/running_agents/ (accessed 2026-11-30)
- pypi openai-agents reference, Tessl registry, undated, https://tessl.io/registry/tessl/pypi-openai-agents (accessed 2026-11-30)
- MaxTurnsExceeded error during agent tool execution, OpenAI community forum, undated, https://community.openai.com/t/maxturnsexceeded-error-during-agent-tool-execution-unable-to-retrieve-final-output/1370708 (accessed 2026-11-30)
- Loop agents, Google ADK docs, undated, https://google.github.io/adk-docs/agents/workflow-agents/loop-agents (accessed 2026-11-30)
- Google ADK's LoopAgent only stops on one signal, Towards AI, 2026, https://pub.towardsai.net/google-adks-loopagent-only-stops-on-one-signal-and-adk-2-0-is-already-replacing-it-f8f118895e96 (accessed 2026-11-30)
- Claude Code hooks reference, Anthropic, undated (current), https://code.claude.com/docs/en/hooks (accessed 2026-11-30)
- Claude Code hooks: 12 production patterns and the Stop hook trap, DEV Community, 2026, https://dev.to/nishilbhave/claude-code-hooks-12-production-patterns-and-the-stop-hook-trap-3kib (accessed 2026-11-30)
- Ralph Loop plugin, Anthropic (claude.com plugins), undated, https://claude.com/plugins/ralph-loop (accessed 2026-11-30)
- Ralph Wiggum plugin (code analysis), DeepWiki, undated, https://deepwiki.com/anthropics/claude-code/4.5-ralph-wiggum-plugin (accessed 2026-11-30)
- Scaling long-running autonomous coding, Wilson Lin / Cursor, 2026-01-14, https://cursor.com/blog/scaling-agents (accessed 2026-11-30)
- Improving Deep Agents with harness engineering, Vivek Trivedy / LangChain, 2026-02-17, https://www.langchain.com/blog/improving-deep-agents-with-harness-engineering (accessed 2026-11-30)
- Building Effective AI Coding Agents for the Terminal (OPENDEV), Nghi D. Q. Bui (arXiv 2603.05344), 2026-03-05, https://arxiv.org/abs/2603.05344 (accessed 2026-11-30)
- doom_loop.py (ml-intern), Hugging Face smolagents space, undated, https://huggingface.co/spaces/smolagents/ml-intern/blob/main/agent/core/doom_loop.py (accessed 2026-11-30)
- When Agents Do Not Stop: Uncovering Infinite Agentic Loops in LLM Agents, arXiv 2607.01641, 2026-07, https://huggingface.co/papers/2607.01641 (accessed 2026-11-30; abstract only)
- Time Horizon 1.1, METR, 2026-01-29, https://metr.org/blog/2026-1-29-time-horizon-1-1 (accessed 2026-11-30)
- METR time horizons: now 10x/year (discussion), LessWrong, 2026, https://www.lesswrong.com/posts/EYb2K9acKfyG2bome/metr-time-horizons-now-10x-year (accessed 2026-11-30)
- Introducing Claude Sonnet 4.5, Anthropic, 2025-09-29, https://www.anthropic.com/news/claude-sonnet-4-5 (accessed 2026-11-30)
- Claude Code auto mode, John Hughes / Anthropic, 2026-03-25, https://www.anthropic.com/engineering/claude-code-auto-mode (accessed 2026-11-30)
- Large Language Models Cannot Self-Correct Reasoning Yet, Huang et al. (Google DeepMind / UIUC), 2023-10 (ICLR 2024; older classic), https://arxiv.org/abs/2310.01798 (accessed 2026-11-30)
