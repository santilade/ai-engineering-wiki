---
type: concept
created: 2026-11-30
updated: 2026-11-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]"]
related: ["[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Prompt Injection]]", "[[Agents Rule of Two]]", "[[Loop Engineering]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Orca Repo]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Hermes Agent]]", "[[One-Way and Two-Way Doors]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-security]
aliases: [Approval Fatigue, Permission Modes, Auto Mode]
---

Agent permissions are the action layer of a harness: which tool calls run freely, which need a human or a classifier to approve them, and when control goes back to a human. Practice in 2025-2026 moved away from asking the user for each risky action, because users approve almost every prompt ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- The [[AI Engineering Disciplines]] deck's harness example: ask before `rm`, `git push` and network access ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Approval fatigue: users approve about 93% of [[Claude Code]] permission prompts, and experienced users auto-approve about twice as often as new users; asking for everything trains the human to click "yes" ([[2026-11-30 Harness Engineering Research]]).
- OWASP Top 10 for Agentic Applications (December 2025): ASI02 is Tool Misuse; the principle is "least agency"; mitigations are least-privilege tools, authorization for every high-impact action, and monitoring for unusual tool use ([[2026-11-30 Harness Engineering Research]]).
- Prompt-level counterpart: authorize safe local work explicitly and confirm only external writes, destructive actions, purchases or scope changes; repeated "ask first" rules cause too many approval requests (OpenAI GPT-5.6 guidance) ([[2026-11-30 Prompt Engineering Research]]).
- The workbook's practical order: pick a permission mode, add deny rules and a sandbox, move must-hold rules into hooks ([[2026-10-13 Modern AI Engineering Workbook]]).

## Examples

- Claude Code auto mode (2026-03-24/25) sends risky actions to a model-based classifier instead of the user. Tiers: (1) read-only tools on an allowlist run freely; (2) file edits inside the project skip the classifier; (3) shell, web fetch and external integrations go to the classifier. Broad "allow arbitrary code" rules are dropped in auto mode ([[2026-11-30 Harness Engineering Research]]).
- Two-layer classifier: a server-side prompt-injection probe scans tool outputs; a transcript classifier (Sonnet 4.6) checks each action. Stage 1 is a fast filter tuned to block; Stage 2 reasons only on flagged actions. The classifier is "reasoning-blind": it sees user messages and tool calls, not the agent's own text or tool outputs ([[2026-11-30 Harness Engineering Research]]).
- Reported results: 0.4% false positives on real traffic (n=10,000); 17% false negatives on real overeager actions (n=52); 5.7% false negatives on synthetic exfiltration (n=1,000). Most misses happen when the classifier sees a dangerous command but wrongly decides that earlier user approval covered it ([[2026-11-30 Harness Engineering Research]]).
- Escalation: 3 consecutive or 20 total denials hand control back to the human; in headless mode the process ends ([[2026-11-30 Loop Engineering Research]]).
- [[Codex]] has `approval_policy` next to its sandbox modes; `workspace-write` uses on-request approvals ([[2026-11-30 Harness Engineering Research]]).
- Multi-agent trust: a Claude Code teammate "can't approve a permission prompt or supply consent on your behalf"; teammates start in the lead's permission mode ([[2026-11-30 Orchestration Engineering Research]]).
- [[Orca]] launches each agent with its permission-bypass flag by default (`--dangerously-skip-permissions`, `--dangerously-bypass-approvals-and-sandbox`, `--yolo`); one setting flips all to Manual, and the docs suggest Manual unless the agent and task are trusted ([[2026-11-30 Orca Repo]]).

## Related Ideas

- [[Agent Sandboxing]] is the environment layer; permissions are the action layer. A sandbox cut prompts by 84% in Anthropic's internal use ([[2026-11-30 Harness Engineering Research]]).
- [[Deterministic Agent Guardrails]]: a `PreToolUse` hook can deny a call, but "staying silent doesn't approve it" ([[2026-11-30 Harness Engineering Research]]).
- [[Agents Rule of Two]]: a task that needs all three risky properties in one session needs human approval or another reliable check ([[2026-11-30 Harness Engineering Research]]).
- Inference: [[Human-in-the-Loop]] approval prompts are one form of human checkpoint; the approval-fatigue numbers show the limit of that checkpoint when it fires on every action.

## Open Questions

- Deck vs current practice: the deck asks before `rm`, `git push` and network access; the research notes report approval fatigue (93% approved) and a move to sandboxes and classifiers ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).
- Classifier vs human approval: Anthropic says auto mode "is not a drop-in replacement for careful human review on high-stakes infrastructure". A secondary source reports that Johann Rehberger published a chain in August 2026 that got auto mode to run attacker code (not verified) ([[2026-11-30 Harness Engineering Research]]).
- Inference: Orca's bypass-by-default choice puts all safety on the environment layer, which its own docs say a worktree does not give.
