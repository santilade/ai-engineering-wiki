---
type: concept
created: 2026-11-30
updated: 2026-12-30
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/05-loop-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/01-prompt-engineering]]", "[[raw/software-factories/ai-engineering-disciplines/09-orchestration-engineering]]", "[[raw/software-factories/AI Engineering Disciplines 2026-11-03.pptx]]", "[[raw/software-factories/repos/stablyai-orca]]", "[[raw/software-factories/poteto-x-matt-pocock/ai-engineering-workbook]]", "[[raw/software-factories/ai-engineer/2026-01-05-claude-agent-sdk-full-workshop-thariq-shihipar-anthropic]]", "[[raw/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic]]", "[[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-00.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai]]", "[[raw/assets/software-factories/ai-engineer/2026-10-19-is-the-agent-harness-dead-jediah-katz-spacexai/00-12-56.jpg]]", "[[raw/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm]]", "[[raw/assets/software-factories/ai-engineer/2026-05-17-harnesses-in-ai-a-deep-dive-tejas-kumar-ibm/00-16-02.jpg]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]"]
related: ["[[Harness Engineering]]", "[[AI Engineering Disciplines]]", "[[Agent Sandboxing]]", "[[Deterministic Agent Guardrails]]", "[[Human-in-the-Loop]]", "[[Prompt Injection]]", "[[Agents Rule of Two]]", "[[Loop Engineering]]", "[[Claude Code]]", "[[Codex]]", "[[Orca]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-11-30 Loop Engineering Research]]", "[[2026-11-30 Prompt Engineering Research]]", "[[2026-11-30 Orchestration Engineering Research]]", "[[2026-11-03 AI Engineering Disciplines Deck]]", "[[2026-11-30 Orca Repo]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[Hermes Agent]]", "[[One-Way and Two-Way Doors]]", "[[Thariq Shihipar]]", "[[Bash Is All You Need]]", "[[2026-01-05 Claude Agent SDK Workshop]]", "[[2026-11-12 Rethinking Claude Code Best Practices]]", "[[Lydia Hallie]]", "[[2026-10-19 Is the Agent Harness Dead]]", "[[Jediah Katz]]", "[[2026-05-17 Harnesses in AI a Deep Dive]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Shadow AI]]"]
supersedes: []
superseded_by: []
tags: [software-factories, harness-engineering, agent-security]
aliases: [Approval Fatigue, Permission Modes, Auto Mode]
---

Agent permissions are the action layer of a harness: which tool calls run freely, which need a human or a classifier to approve them, and when control goes back to a human. Practice in 2025-2026 moved away from asking the user for each risky action, because users approve almost every prompt ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- The [[AI Engineering Disciplines]] deck's harness example: ask before `rm`, `git push` and network access ([[2026-11-03 AI Engineering Disciplines Deck]]).
- Approval fatigue: users approve about 93% of [[Claude Code]] permission prompts, and experienced users auto-approve about twice as often as new users; asking for everything trains the human to click "yes" ([[2026-11-30 Harness Engineering Research]]).
- Alert fatigue is the monitoring counterpart: platform teams want every agent call to an LLM provider in an observability tool, but once alerts fire everywhere "everything AI is doing just becomes noise" and critical events are missed ([[Michael Patterson]], [[Coder]]) ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
- Least privilege is the usual casualty: agents get access to nearly everything "because it needs access to do the work", so an injection escalates to whatever the agent can touch; the fix is tightly scoped credentials ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]).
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
- Anthropic's "Swiss cheese defense" ([[Thariq Shihipar]]): model alignment, then harness permissions and prompting, including an AST parser for the bash tool ("definitely not something you want to build yourself"), then sandboxing ([[2026-01-05 Claude Agent SDK Workshop]]).
- Approval drives tool choice: [[Claude Code]] writes files with a dedicated tool instead of bash so the user can see and approve the output ([[2026-01-05 Claude Agent SDK Workshop]]).
- Role-based access sits in credential provisioning: temporary, scoped API keys per agent, sometimes a proxy that inserts keys, and back-end checks that give the agent feedback; for a database, broad access plus write rules and feedback when the agent hits them ([[2026-01-05 Claude Agent SDK Workshop]]).
- Anthropic does not use YOLO mode internally ("a higher security posture") ([[2026-01-05 Claude Agent SDK Workshop]]).

- Auto mode became Claude Code's default permission mode in August 2026; by default it trusts only the current folder and repo, so a push to a separate deploy repo is blocked. The fix is an `autoMode` block in settings written in plain English, which is what the classifier receives: trusted `environment` (source-control orgs, buckets, internal domains), `allow` ("Deploying to staging is allowed") and `hard_deny` ("Never send code to third-party APIs") ([[Lydia Hallie]]) ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Deny rules are the guarantee: Claude Code checks them before the classifier, and a matching call never reaches it. Her test for what needs a rule: "If [Claude] gets this wrong once, can I take it back?" Edits and anything git can revert stay with the model; deleting for good, exposing a secret or sending something outside become rules, for example `Bash(git reset --hard *)` and `Read(./.env)` ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[One-Way and Two-Way Doors]].
- Anthropic's August 2026 study (1,053 paid testers, one dangerous command swapped in per session): about 14% of people caught it, auto mode blocked 89%, and about one in ten still got through ([[2026-11-12 Rethinking Claude Code Best Practices]]).
- Limit: "Permissions only decide if a tool call runs, but they cannot limit what it can reach once it's running": `npm test` is safe to allow, but the code it runs (dependencies, quick scripts) can still read `.env`; that is the sandbox's job ([[2026-11-12 Rethinking Claude Code Best Practices]]). See [[Agent Sandboxing]].
- [[Jediah Katz]]: trust and security is a harness part the model cannot absorb; companies need permissions scoped to specific agents and specific people (slide: "Agent would like to access Slack", "control this Mac", "access GitHub" dialogs), and everyone needs guardrails against a catastrophic action or "a $10,000 API fee" ([[2026-10-19 Is the Agent Harness Dead]]).

![[raw/assets/software-factories/ai-engineer/2026-11-12-rethinking-claude-code-best-practices-lydia-hallie-anthropic/00-06-00.jpg]]
- Credentials kept out of the model: [[Tejas Kumar]]'s harness detects a login page and fills the credentials itself, "programmatically from the harness, not from the agent, deterministically and securely because this file has access to any secrets I want it to", rather than putting them in the system prompt. The agent only receives a note that it is now logged in ([[2026-05-17 Harnesses in AI a Deep Dive]]).

## Related Ideas

- [[Agent Sandboxing]] is the environment layer; permissions are the action layer. A sandbox cut prompts by 84% in Anthropic's internal use ([[2026-11-30 Harness Engineering Research]]).
- [[Deterministic Agent Guardrails]]: a `PreToolUse` hook can deny a call, but "staying silent doesn't approve it" ([[2026-11-30 Harness Engineering Research]]).
- [[Agents Rule of Two]]: a task that needs all three risky properties in one session needs human approval or another reliable check ([[2026-11-30 Harness Engineering Research]]).
- Inference: [[Human-in-the-Loop]] approval prompts are one form of human checkpoint; the approval-fatigue numbers show the limit of that checkpoint when it fires on every action.

## Open Questions

- Deck vs current practice: the deck asks before `rm`, `git push` and network access; the research notes report approval fatigue (93% approved) and a move to sandboxes and classifiers ([[2026-11-03 AI Engineering Disciplines Deck]], [[2026-11-30 Harness Engineering Research]]).
- Classifier vs human approval: Anthropic says auto mode "is not a drop-in replacement for careful human review on high-stakes infrastructure". A secondary source reports that Johann Rehberger published a chain in August 2026 that got auto mode to run attacker code (not verified) ([[2026-11-30 Harness Engineering Research]]).
- Inference: Orca's bypass-by-default choice puts all safety on the environment layer, which its own docs say a worktree does not give.
- Auto mode's miss rate differs by study: 17% false negatives on real overeager actions (n=52) and 5.7% on synthetic exfiltration ([[2026-11-30 Harness Engineering Research]]) vs about 11% of swapped-in dangerous commands getting through in the August 2026 study ([[2026-11-12 Rethinking Claude Code Best Practices]]). Different datasets; neither source compares them.
