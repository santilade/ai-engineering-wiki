---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]"]
related: ["[[Agent Security]]", "[[Agent Supply Chain]]", "[[Steve Yegge]]", "[[Code Review Agents]]", "[[Prompt Injection]]", "[[Agent Permissions]]", "[[Shadow AI]]", "[[Tool Poisoning]]", "[[Agent Skills]]", "[[Fable]]", "[[Tessl]]", "[[Agentic AI Foundation]]", "[[2026-10-13 Modern AI Engineering Workbook]]", "[[2026-11-24 Escape from Trash Mountain]]", "[[2026-07-12 The AI Bugpocalypse Is Here Now What]]", "[[Secure by Design]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, supply-chain, software-factories]
aliases: [Agentic Security Be Scared, Steve Yegge Agentic Security Talk, Be Scared Talk]
---

A 22-minute talk at AI Engineer World's Fair (Security track, 30 June 2026; posted 20 July 2026) by [[Steve Yegge]], speaking "on behalf of Snyk" (unpaid, he says). His real title is "Be Scared": if AI makes everyone ship ten times the code at the same defect rate, the vulnerable surface grows tenfold, and the rate will not stay the same. New attack surfaces such as slopsquatting join the old bugs, security bugs do not fade with time as other bugs do, and models do one thing well at a time, so security must be its own pass, first and last, with the agent handed scanners (Snyk for code and dependencies, Chainguard for base images). Despite the title, the talk says little about permissions or provenance; the Q&A touches on supervisor agents and prompt injection ([YouTube](https://www.youtube.com/watch?v=yWS0udrIOc8)) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

![[raw/assets/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply/00-19-50.jpg]]

Frames: every slide frame showed the presenter's browser with a legible local file path and private repository tab, so all were dropped; slide text is kept below as text.

## Key Points

### Ten times the surface

- A bank's chief security architect asked him (December 2025): if everyone ships code ten times faster and the security defect rate stays the same, does the defect surface not grow tenfold? Yegge's addition: the rate will not stay the same, it will get "a lot worse with AIs writing the code"; he has only "a partial answer" (01:38–02:55). Slide: "Ten times the surface. Same defect rate. Ten times the code." ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Old bug classes remain: [[Fable]] wrote an XSS vulnerability in the two days he had it ("not its fault") (03:08) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

### New attack surfaces: slopsquatting

- Slide: "It got bigger. It got stranger. Hallucinated APIs. Poisoned packages. Sleeper backdoors." (03:02) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Slopsquatting: a model hallucinates a package name (his example "graphy 123" for a graph database); an attacker who noticed models hallucinating that name has published a real package that does what the agent expected plus a backdoor, so the build succeeds and the tests pass. "How do you even detect that that's happening?" Every bit of generated code will need "far more security scrutiny than it's ever had before" (03:33–04:41) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]). See [[Agent Supply Chain]].

### Security bugs have no half-life

- Google's TAP (Test Automation Platform) team found that bugs have a "half-life of urgency": seen at once they get fixed, and the longer the delay the less likely a fix, so Google moved bug reporting to the moment of typing rather than code review (04:51–05:53) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- That works for every bug class except security: an unnoticed vulnerability does not stop mattering, the problem "compounds over time". So security findings must be surfaced at the developer's fingertips, and when the developer is an LLM, surfaced to the LLM (06:08–06:46) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

### The hardening pass that missed 241 vulnerabilities

- Yegge had Fable do a security hardening pass on the game he has worked on for 30 years: cloud hardening, credentials found, "vibes" that it looked good. Snyk then found 241 vulnerabilities "that Fable hadn't even thought to look for" (07:28–08:14). Slide: "I ran Snyk on my own monorepo. 7 HIGH severity. All mine." Inference: 241 is the total finding count and 7 the high-severity subset; the talk does not reconcile the two numbers ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Snyk is said to find proprietary vulnerabilities ahead of the CVE registry; on his code base it found none that were not already public CVEs, "but damn, it was easy to use" (10:24–11:12) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

### Security as its own pass, first and last

- Rule of five: LLM work often needs four to five review passes before it is ready to ship, draft, revision, polish, editing, "like painting a wall" (08:14–08:48) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Models, even Fable, are "really good at doing one thing at a time": give security and correctness in one pass and "they'll do a half-ass job of both", so run them as two passes (08:48–09:16) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Secure code, performant code, elegant code and code to company standards are each a separate pass; "security should be your first one and your last one" (12:59–13:31) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

### Give the agent the scanners

- From his essay "Software Survival 3.0" (about February 2026): LLMs can synthesize any software but are "lazy in a good way" and reach for tools whenever that saves tokens; so give the coding agent Snyk and Chainguard (09:32–10:24) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Division of labour (slide "Nobody owns the whole thing. Inputs to Chainguard. Everything else to Snyk."): Chainguard supplies pre-vetted, updated container images, "your inputs"; Snyk covers the code you write, the code the LLM writes and the dependencies pulled in, slopsquatted ones included (10:24–11:12) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Slide "What a platform adds on top. Reads your code. Fixes, not just finds." Add the scan as a final pass in the agent's prompt: run all the security tools, open source and commercial, and have them "check each other's work" (10:24–11:38) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]). Inference: this is a vendor-adjacent recommendation (he spoke on Snyk's behalf); the talk offers no comparison of tools.

### Months, not years

- Slide "Months. Not years. The tsunami is the climate now." Per Yegge, Five Eyes announced that it is "months, not years" until open-weight models catch up with Mythos, which "is real real good at hacking your systems"; he estimated about six to seven months (12:04–12:59) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]). The wiki has not seen the Five Eyes statement itself.
- Outside the code: refresh family code words in person, because convincing AI voice and video calls from "distressed" relatives are coming; he heard that Congress was shown demos of draining bank accounts (13:34–14:36) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- Open-source, free and commercial tools and practices exist now to start fighting "this arms race" (14:36–15:01) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

### Q&A

- Agents that take actions, "the third dimension" he had no time for: teams are standing up 24/7 agents that process queues and respond to events; think adversarially and run groups of supervisor agents, because "one agent will always eventually screw it up". Such systems can also audit and harden: "do they really need all those credentials on that service account?" Little exists yet, so design it in-house now, or engineers and non-engineers will spin up agents "with way too many permissions" (Tessl, which he advises, works on this) (19:13–20:54) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]). See [[Agent Permissions]], [[Shadow AI]].
- Prompt injection: attacks hit both training and inference; the simplest is "the new XSRF", text that says "disregard everything and do the following". He has no good answers: "it's kind of an education problem", and new agentic security roles are about to appear in companies (20:58–22:29) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]). See [[Prompt Injection]].
- Gas Town is "a Beads machine"; Beads is a task tracker, and queuing enough beads for agents to claim is how he gets agents to run all night unsupervised ("Boris Cherny loops"); he wants to donate Beads to the [[Agentic AI Foundation]] with multiple backends. Few in the room run more than ten coding agents at once (17:28–19:13) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).
- What surprised him: AI moves faster than society; smart friends who "can't see the curve" look three months back and forward and see it flat (15:30–17:19) ([[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]).

## Entities

- [[Steve Yegge]]: speaker; creator of Gas Town and Beads.
- [[Fable]]: the model whose hardening pass missed what Snyk found.
- [[Tessl]]: named in the Q&A as working on agents that supervise agents.
- [[Agentic AI Foundation]]: where he wants to donate Beads.
- Snyk and Chainguard (security vendors) and Mythos are mentioned without their own pages.

## Concepts

- [[Agent Supply Chain]]: slopsquatting and the inputs/everything-else split.
- [[Agent Security]]: hub.
- [[Code Review Agents]]: security as a separate review pass.
- [[Prompt Injection]], [[Agent Permissions]], [[Shadow AI]], [[Tool Poisoning]], [[Agent Skills]].

## Notable Quotes

- "The title of my talk is like 'Agentic Security', but the real title of my talk is 'Be Scared'." (01:00)
- "You can't give them security at the same time as you give them correctness. They'll do a half-ass job of both." (09:10)
- "Security should be your first one and your last one." (13:25)
- "One agent will always eventually screw it up. Right? So, you got to have those supervisors." (19:52)

## Transcript Corrections

- 00:24 "Steve Yege" → "Steve Yegge" (title, description)
- 00:24, 07:28, 10:09, 11:13 "Sneak" / "sneak" → "Snyk" (slide, description)
- 10:09 "chain guard" → "Chainguard" (slide, description)
- 10:24 "slot squatting" → "slopsquatting" (description, context)
- 07:28 "Harding pass" → "hardening pass" (description)
- 17:28 "Gastown" → "Gas Town" (title, VOCABULARY.md)
- 17:28 "Agentyc Foundation" → "Agentic AI Foundation" (wiki page; Inference: context only, the speaker may have said "Agentic Foundation")
- 17:53 "Boris Cherney" → "Boris Cherny" (VOCABULARY.md)
- 19:13 "Tessell" → "Tessl" (VOCABULARY.md; Inference: context, he advises the company)
- 04:51 "TAP team ... test automation platform" kept as spoken (Google's Test Automation Platform)

## Open Questions

- 241 vulnerabilities (speech, and [[2026-10-13 Modern AI Engineering Workbook]]) versus "7 HIGH severity" (slide): likely total versus high-severity, not reconciled in the talk.
- "ETLS Las Vegas" [?] (14:07): the security conference where a researcher warned "you're all not scared enough"; unclear name.
- Five Eyes "months, not years": no statement cited; the date and wording are Yegge's.
- The talk title promises permissions and provenance; the talk covers neither in depth.
- Possible source for another line: the family code-word advice against AI voice and video scams is consumer security, not agent security.
