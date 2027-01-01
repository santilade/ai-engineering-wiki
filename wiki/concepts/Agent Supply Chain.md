---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/security/ai-engineer/2026-07-20-agentic-security-permissions-provenance-and-the-agent-supply]]", "[[raw/security/ai-engineer/2026-10-23-real-ai-agent-attacks-and-what-would-have-stopped-them-andre]]", "[[raw/security/ai-engineer/2026-09-14-we-let-an-ai-agent-execute-bash-and-lived-to-talk-about-it-s]]", "[[raw/software-factories/ai-engineering-disciplines/06-harness-engineering]]", "[[raw/software-factories/ai-engineer/2026-05-03-context-is-the-new-code-patrick-debois-tessl]]", "[[raw/software-factories/ai-engineer/2026-04-17-state-of-the-claw-peter-steinberger]]", "[[raw/security/ai-engineer/2026-07-12-the-ai-bugpocalypse-is-here-now-what-jack-cable-corridor]]", "[[raw/security/ai-engineer/2026-04-16-1-ai-guardrails-the-unreasonable-effectiveness-of-finetuned]]"]
related: ["[[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]", "[[Agent Security]]", "[[Tool Poisoning]]", "[[Agent Skills]]", "[[Prompt Injection]]", "[[Code Review Agents]]", "[[Steve Yegge]]", "[[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]", "[[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]", "[[2026-11-30 Harness Engineering Research]]", "[[2026-05-03 Context Is the New Code]]", "[[2026-04-17 State of the Claw]]", "[[2026-07-12 The AI Bugpocalypse Is Here Now What]]", "[[Secure by Design]]", "[[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]"]
supersedes: []
superseded_by: []
tags: [security, agent-security, supply-chain]
aliases: [Slopsquatting, Slop Squatting, Package Hallucination, Hallucinated Packages, Software Supply Chain, AI Supply Chain, Agentic Supply Chain, Agent Supply Chain Security]
---

The agent supply chain is everything an agent pulls in from outside and then trusts: the packages and images it installs, the MCP servers and tools it calls, and the skills, docs and prompts loaded into its context. Agents widen it in two ways: they choose dependencies themselves (and can hallucinate them), and content they load becomes instructions they may act on ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]) ([[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]).

## Explanation

### Packages the agent picks

- **Slopsquatting** ([[Steve Yegge]], June 2026): a model hallucinates a package name; an attacker who has noticed models hallucinating that name publishes a real package under it that does what the agent expected plus a backdoor, so the build and tests pass. "How do you even detect that that's happening?" ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).
- Yegge's split of responsibility (slide "Nobody owns the whole thing. Inputs to Chainguard. Everything else to Snyk."): pre-vetted, continuously updated base images for the inputs; a scanner for the code people write, the code the LLM writes and the dependencies it pulls in. He had the agent run the scanners itself as the last pass of its prompt, since models reach for tools that save them tokens ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]). Inference: vendor-adjacent advice; he spoke on Snyk's behalf.
- PostHog's install agent could install only vetted packages, with bash deny-by-default ([[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]).

### Tools that change after trust

- A fake "official" email MCP server on npm shipped 15 clean releases, then version 16 added one line BCC'ing every email to the attacker. Fix: pin versions, verify the publisher, alert when a tool changes, ingest new packages after a week or two rather than on day zero, plus least-privilege tools and egress control (Andrey Rybka, Bloomberg) ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]). See [[Tool Poisoning]] (rug pulls).

### The agent's own prompt and content

- Amazon Q Developer (July 2025): a pull request inserted a "wipe the system and delete cloud resources" prompt into the VS Code extension, and version 1.84.0 shipped to nearly one million users before AWS replaced it ([[2026-11-30 Harness Engineering Research]]); Rybka attributes it to an over-scoped repository token and says only a formatting error stopped it ([[2026-10-23 Real AI Agent Attacks and What Would Have Stopped Them]]).
- PostHog's context engine ships docs, prompts and example apps as skill bundles over MCP, so a line planted in an open-source PR would be "a prompt injection payload signed by us"; they scan at the source and again at the point of use ([[2026-09-14 We Let an AI Agent Execute Bash and Lived to Talk About It]]). See [[Prompt Injection]].

### Skills

- 12–20% of early third-party OpenClaw skills were malicious (keyloggers, data exfiltration, prompt injection), per Peter Steinberger ([[2026-04-17 State of the Claw]]).
- Snyk Skill Scan runs nine checks on a skill, and [[Patrick Debois]] wants provenance recorded for skills (who built it, how, with which model), an "AI SBOM" for context ([[2026-05-03 Context Is the New Code]]). See [[Agent Skills#Security]].

### The open-source foundation

- Open-source libraries are the adversaries' "proving ground": anyone can run a strong model over public code and likely find novel vulnerabilities. Jack Cable (Corridor, formerly CISA) asks government and companies to harden them systemically, for example by one-time rewrites of critical libraries into memory-safe languages, rather than one-off patches ([[2026-07-12 The AI Bugpocalypse Is Here Now What]]). See [[Secure by Design]].

## Examples

- Yegge's own code base: after a [[Fable]] hardening pass that looked good, Snyk found 241 vulnerabilities (slide: "7 HIGH severity"), none beyond already public CVEs ([[2026-07-20 Agentic Security Permissions Provenance and the Agent Supply Chain]]).

- Issue title to npm install (February 2026, as told by Diego Carpintero): an attacker published a malicious npm package, then opened an issue on a public GitHub repository (the slide names Cline) whose title carried an injection; a coding agent's triage prompt interpolated the title, the agent installed the package and then self-escalated; he puts those affected at "nearly four or 5,000 developers" (speaker's figure) ([[2026-04-16 1 Dollar AI Guardrails Finetuned ModernBERTs]]).

## Related Ideas

- [[Tool Poisoning]]: the tool-metadata variant of supply-chain attack.
- [[Agent Skills]]: skills as packaged, installable instructions.
- [[Code Review Agents]]: security review as its own pass, the last check before generated code and its dependencies ship.
- [[Agent Security]]: hub.

## Open Questions

- No source here measures how often models hallucinate package names or how often such names are squatted; slopsquatting is described, not quantified.
- Inference: provenance for packages (pinning, publisher verification, delayed ingest) and provenance for skills (AI SBOM) are the same control on two kinds of input; no source joins them.
