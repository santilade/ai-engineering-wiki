---
type: concept
created: 2026-11-30
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-10-10-the-lethal-trifecta-is-already-on-your-laptops-michael-patte]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]"]
related: ["[[Lethal Trifecta]]", "[[Prompt Injection]]", "[[Harness Engineering]]", "[[Agent Sandboxing]]", "[[Agent Permissions]]", "[[Human-in-the-Loop]]", "[[Simon Willison]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]", "[[Agent Security]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[Guardrail Classifiers]]"]
supersedes: []
superseded_by: []
tags: [software-factories, agent-security, harness-engineering, security]
aliases: [Rule of Two]
---

The Agents Rule of Two is Meta AI's rule (2025-10-31) that one agent session should have at most two of three properties: [A] it processes untrusted input, [B] it can access private data or sensitive systems, [C] it can change state or communicate externally. A task that needs all three must not run autonomously ([[2026-11-30 Harness Engineering Research]]).

## Explanation

- It generalizes [[Simon Willison]]'s [[Lethal Trifecta]] to a design rule for each session ([[2026-11-30 Harness Engineering Research]]).
- If a task needs all three properties in one session, add human approval or another reliable check instead of running it autonomously ([[2026-11-30 Harness Engineering Research]]).
- The configuration can change within a session: do research with web access first, then disable external communication before the agent touches internal systems ([[2026-11-30 Harness Engineering Research]]).
- Meta lists Llama Firewall and Prompt Guard as input filters next to the rule ([[2026-11-30 Harness Engineering Research]]).

## Examples

- [AB] Travel agent: web content plus private data; a human confirms bookings, so the agent cannot act on its own ([[2026-11-30 Harness Engineering Research]]).
- [AC] Browsing assistant: web content plus actions; it runs in a sandbox with no session data ([[2026-11-30 Harness Engineering Research]]).
- [BC] Internal coder: production access plus actions; no untrusted input reaches it ([[2026-11-30 Harness Engineering Research]]).
- Bloomberg's guiding principle (Andrey Rybka, October 2026): a rule-of-two review on every agent, with human sign-off when a task needs all three; his code-freeze incident had only two of the three and "still went wrong", a reminder that the rule bounds injection, not agent error ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).

## Related Ideas

- [[Lethal Trifecta]]: names the exfiltration risk; the Rule of Two turns it into allowed session configurations and counts "change state" as risky too ([[2026-11-30 Harness Engineering Research]]).
- [[Agent Permissions]] and [[Agent Sandboxing]] are the harness tools that enforce a chosen configuration ([[2026-11-30 Harness Engineering Research]]).

## Open Questions

- Is it enough? Willison calls it the best practical advice available (2025-11-02). Meta says it does not cover hallucination, excessive privilege or a user who blindly confirms a warning. Critics (Ken Huang) say it does not stop one compromised agent from affecting a connected system ([[2026-11-30 Harness Engineering Research]]).
- Stricter view: [[Michael Patterson]] ([[Coder]], July 2026) says allowing two of the three trifecta legs "is not acceptable in the enterprise (but manageable in less secure contexts)", against the Rule of Two's allowance of any two per session ([[2026-10-10 The Lethal Trifecta Is Already on Your Laptops]]). His legs are the trifecta's (no "change state"), so the two rules are not directly comparable.
